'use strict';
/* ───────────────────────── Renderer ─────────────────────────
   Immediate-mode on the outside (R.put this mesh here, every frame), instanced on the inside.
   Frame: shadow map → room cubemap (one face a frame) → depth + SSAO → floor mirror → main (HDR, MSAA) → glass & particles → bloom → grade → icons. */
const F = { MAIN: 1, SHADOW: 2, REFL: 4, MASK: 8, ENV: 16, TRANS: 32, STD: 23, OUT: 3, GLASS: 32 };

const R = (() => {
  let gl, cv, hdr, big = new Float32Array(20 * 4096), ib, qvao, tex = {}, fb = {}, prog = {}, active = [], envFace = 0, envCur = 0, envReady = 0;
  const q = { dpr: 2, shadow: 2048, ao: true, refl: true, msaa: 4, env: true, tilt: 1, bloom: true };
  const api = { q, W: 1, H: 1, pw: 1, ph: 1, pen: { z: 0, f: F.STD }, stats: { draws: 0, inst: 0, tris: 0 }, cam: null };

  /* ── programs ── (samplers get fixed texture units, so sibling programs never disturb each other) */
  const UNITS = { uShadow: 0, uEnv: 1, uAtlas: 2, uPat: 3, uAO: 4, uRefl: 5, uT: 6, uB: 7, uD: 8, uBl: 9, uSoft: 10, uMask: 11 };
  function compile(type, src) { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; }
  function program(name, vs, fs) { const p = gl.createProgram(), v = compile(gl.VERTEX_SHADER, vs), f = compile(gl.FRAGMENT_SHADER, fs); gl.attachShader(p, v); gl.attachShader(p, f); gl.linkProgram(p); prog[name] = { p, v, f, u: null, name }; }
  function link(P) {
    if (P.u) return P; const p = P.p;
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) { const m = `shader ${P.name}: ${gl.getProgramInfoLog(p)}\n${gl.getShaderInfoLog(P.v) || ''}\n${gl.getShaderInfoLog(P.f) || ''}`; console.error(m); throw new Error(m); }
    P.u = {}; gl.useProgram(p);
    for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) {
      const a = gl.getActiveUniform(p, i), n = a.name.replace(/\[0\]$/, ''), l = gl.getUniformLocation(p, a.name), t = a.type;
      if (t === gl.FLOAT) P.u[n] = v => gl.uniform1f(l, v); else if (t === gl.FLOAT_VEC2) P.u[n] = v => gl.uniform2fv(l, v); else if (t === gl.FLOAT_VEC3) P.u[n] = v => gl.uniform3fv(l, v); else if (t === gl.FLOAT_VEC4) P.u[n] = v => gl.uniform4fv(l, v); else if (t === gl.FLOAT_MAT4) P.u[n] = v => gl.uniformMatrix4fv(l, false, v); else if (t === gl.INT) P.u[n] = v => gl.uniform1i(l, v);
      else { const k = UNITS[n], tg = t === gl.SAMPLER_CUBE ? gl.TEXTURE_CUBE_MAP : t === gl.SAMPLER_2D_ARRAY ? gl.TEXTURE_2D_ARRAY : gl.TEXTURE_2D; gl.uniform1i(l, k); P.u[n] = v => { gl.activeTexture(gl.TEXTURE0 + k); gl.bindTexture(tg, v); }; }
    } return P;
  }
  function use(P, U) { link(P); gl.useProgram(P.p); if (U) set(P, U); return P; }
  function set(P, U) { for (const k in U) { const f = P.u[k]; if (f) f(U[k]); } }

  /* ── meshes and instance buckets ── */
  /* A second, coarser triangle list over the same vertices, for passes nobody looks at closely: merge vertices that share a small cell, side and material. */
  function coarse(p, m) {
    const f = new Float32Array(p.buf), b = new Int8Array(p.buf), u = new Uint8Array(p.buf), n = f.length / 7; let lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { const v = f[i * 7 + k]; if (v < lo[k]) lo[k] = v; if (v > hi[k]) hi[k] = v; }
    const diag = m.diag = hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]); let c = max(.012, min(.055, diag * .045)), best = null; if (p.n < 600) return p.idx; for (let go = 0; go < 9 && c < diag * .13; go++, c *= 1.3) { const seen = new Map(), to = new Uint32Array(n);
    for (let i = 0; i < n; i++) { const o = i * 28, s = (b[o + 12] > 30 ? 1 : b[o + 12] < -30 ? 2 : 0) + (b[o + 13] > 30 ? 3 : b[o + 13] < -30 ? 6 : 0) + (b[o + 14] > 30 ? 9 : b[o + 14] < -30 ? 18 : 0), k = ((((round((f[i * 7] - lo[0]) / c) * 4096 + round((f[i * 7 + 1] - lo[1]) / c)) * 4096) + round((f[i * 7 + 2] - lo[2]) / c)) * 27 + s) * 64 + (u[o + 27] & 63); let j = seen.get(k); if (j === undefined) seen.set(k, j = i); to[i] = j; }
    const out = []; for (let i = 0; i < p.n; i += 3) { const x = to[p.idx[i]], y = to[p.idx[i + 1]], z = to[p.idx[i + 2]]; if (x !== y && y !== z && x !== z) out.push(x, y, z); } best = out; if (out.length < p.n * .42) break; } return best || p.idx;
  }
  class Mesh {
    constructor(geo, o = {}) {
      const p = geo.pack ? geo.pack() : geo; this.n = p.n; this.tris = p.n / 3; this.kind = o.limb ? 1 : 0; this.order = o.order || 0; this.b = []; let idx = p.idx; this.n1 = p.n; this.o1 = 0;
      this.tiny = !!o.tiny; if (!o.limb) { const lo = coarse(p, this); if (this.diag < .5) this.tiny = true; if (lo.length < p.n * .8) { const a = new p.idx.constructor(p.n + lo.length); a.set(p.idx); a.set(lo, p.n); idx = a; this.n1 = lo.length; this.o1 = p.n * (idx instanceof Uint32Array ? 4 : 2); } }
      this.type = idx instanceof Uint32Array ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT; this.vb = gl.createBuffer(); gl.bindVertexArray(null); gl.bindBuffer(gl.ARRAY_BUFFER, this.vb); gl.bufferData(gl.ARRAY_BUFFER, p.buf, gl.STATIC_DRAW); this.xb = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, this.xb); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, idx, gl.STATIC_DRAW);
    }
    free() { gl.deleteBuffer(this.vb); gl.deleteBuffer(this.xb); for (const b of this.b) if (b) gl.deleteVertexArray(b.vao); active = active.filter(b => b.mesh !== this); }
  }
  function bucket(mesh, f) {
    const vao = gl.createVertexArray(); gl.bindVertexArray(vao); gl.bindBuffer(gl.ARRAY_BUFFER, mesh.vb); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, mesh.xb);
    gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 28, 0); gl.vertexAttribPointer(1, 4, gl.BYTE, true, 28, 12); gl.vertexAttribPointer(2, 2, gl.UNSIGNED_SHORT, true, 28, 16); gl.vertexAttribPointer(3, 4, gl.UNSIGNED_BYTE, true, 28, 20); gl.vertexAttribPointer(4, 4, gl.UNSIGNED_BYTE, true, 28, 24);
    for (let i = 0; i < 10; i++) { gl.enableVertexAttribArray(i); if (i > 4) gl.vertexAttribDivisor(i, 1); } gl.bindVertexArray(null);
    return mesh.b[f] = { mesh, f, vao, d: new Float32Array(20 * 4), cap: 4, n: 0, off: 0 };
  }
  function slot(mesh, f) { const b = mesh.b[f] || bucket(mesh, f); if (b.n === 0) active.push(b); if (b.n === b.cap) { const d = new Float32Array(b.cap * 40); d.set(b.d); b.d = d; b.cap *= 2; } b.o = b.n++ * 20; return b; }
  const WHITE = [1, 1, 1];
  /* put a mesh in the world: matrix, colour, glow, four extras (meaning depends on surface id), flags */
  function put(mesh, m, col = WHITE, em = 1, x = 0, y = 0, w = 0, f = api.pen.f) {
    const b = slot(mesh, f), d = b.d, o = b.o; for (let i = 0; i < 12; i++) d[o + i] = m[i];
    d[o + 12] = col[0]; d[o + 13] = col[1]; d[o + 14] = col[2]; d[o + 15] = em; d[o + 16] = x; d[o + 17] = y; d[o + 18] = api.pen.z; d[o + 19] = w;
  }
  /* a bendy limb through three world points */
  function limb(mesh, a, ra, b, rb, c, rc, col, col2 = 0, split = 2, stripes = 0, f = api.pen.f) {
    const k = slot(mesh, f), d = k.d, o = k.o; d[o] = a[0]; d[o + 1] = a[1]; d[o + 2] = a[2]; d[o + 3] = ra; d[o + 4] = b[0]; d[o + 5] = b[1]; d[o + 6] = b[2]; d[o + 7] = rb; d[o + 8] = c[0]; d[o + 9] = c[1]; d[o + 10] = c[2]; d[o + 11] = rc;
    d[o + 12] = col[0]; d[o + 13] = col[1]; d[o + 14] = col[2]; d[o + 15] = 1; d[o + 16] = col2; d[o + 17] = split; d[o + 18] = api.pen.z; d[o + 19] = stripes;
  }
  function begin() { for (const b of active) b.n = 0; active.length = 0; P.n = 0; X.n = 0; }
  function upload() {
    let t = 0; for (const b of active) t += b.n; if (t * 20 > big.length) big = new Float32Array(t * 30); let o = 0; for (const b of active) { big.set(b.d.subarray(0, b.n * 20), o * 20); b.off = o; o += b.n; }
    gl.bindBuffer(gl.ARRAY_BUFFER, ib); gl.bufferData(gl.ARRAY_BUFFER, big.subarray(0, max(20, t * 20)), gl.DYNAMIC_DRAW);
    for (const b of active) { gl.bindVertexArray(b.vao); for (let i = 0; i < 5; i++) gl.vertexAttribPointer(5 + i, 4, gl.FLOAT, false, 80, b.off * 80 + i * 16); } api.stats.inst = t;
  }
  function pass(bit, rigid, limbP) {
    for (let k = 0; k < 2; k++) { const p = k ? limbP : rigid; let on = false; for (const b of active) if (b.f & bit && b.mesh.kind === k && !(bit === F.ENV && b.mesh.tiny)) { if (!on) { gl.useProgram(p.p); on = true; } gl.bindVertexArray(b.vao); const m = b.mesh, lo = bit !== F.MAIN || p === prog.depth || q.low; gl.drawElementsInstanced(gl.TRIANGLES, lo ? m.n1 : m.n, m.type, lo ? m.o1 : 0, b.n); api.stats.draws++; api.stats.tris += (lo ? m.n1 : m.n) / 3 * b.n; if (api.prof) { const o = api.prof, n = m.name || '?'; (o[n] = o[n] || {})[bit] = (o[n][bit] || 0) + (lo ? m.n1 : m.n) / 3 * b.n; } } }
  }

  /* ── particles and screen sprites ── */
  const P = { d: new Float32Array(12 * 3000), n: 0 }, X = { d: new Float32Array(20 * 1500), n: 0 };
  function part(k, x, y, z, s, col, a = 1, rot = 0, asp = 1, r = 0) { if (P.n >= 3000) return; const d = P.d, o = P.n++ * 12; d[o] = x; d[o + 1] = y; d[o + 2] = z; d[o + 3] = s; d[o + 4] = col[0]; d[o + 5] = col[1]; d[o + 6] = col[2]; d[o + 7] = a; d[o + 8] = k; d[o + 9] = rot; d[o + 10] = asp; d[o + 11] = r; }
  function spr(k, x, y, w, h, uv, col, a = 1, v = 0, rot = 0) { if (X.n >= 1500) return; const d = X.d, o = X.n++ * 20; d[o] = x; d[o + 1] = y; d[o + 2] = w; d[o + 3] = h; if (uv) { d[o + 4] = uv[0]; d[o + 5] = uv[1]; d[o + 6] = uv[2]; d[o + 7] = uv[3]; } d[o + 8] = col[0]; d[o + 9] = col[1]; d[o + 10] = col[2]; d[o + 11] = a; d[o + 12] = k; d[o + 13] = v; d[o + 14] = rot; }
  function quadVAO(store, attrs, stride) {
    const vao = gl.createVertexArray(), b = gl.createBuffer(), q0 = gl.createBuffer(); gl.bindVertexArray(vao); gl.bindBuffer(gl.ARRAY_BUFFER, q0); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(store), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, b); for (let i = 0; i < attrs; i++) { gl.enableVertexAttribArray(i + 1); gl.vertexAttribPointer(i + 1, 4, gl.FLOAT, false, stride, i * 16); gl.vertexAttribDivisor(i + 1, 1); } gl.bindVertexArray(null); return { vao, b };
  }

  /* ── textures and targets ── */
  function texture(w, h, ifmt, fmt, type, o = {}) { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texStorage2D(gl.TEXTURE_2D, o.mips || 1, ifmt, w, h); const f = o.near ? gl.NEAREST : gl.LINEAR; gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, o.mips > 1 ? gl.LINEAR_MIPMAP_LINEAR : f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); return t; }
  function target(w, h, o = {}) {
    const f = gl.createFramebuffer(), r = { f, w, h }; gl.bindFramebuffer(gl.FRAMEBUFFER, f);
    if (o.msaa) { r.rc = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, r.rc); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, o.msaa, o.fmt || gl.RGBA8, w, h); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.RENDERBUFFER, r.rc); }
    else if (!o.depthOnly) { r.t = texture(w, h, o.fmt || gl.RGBA8, 0, 0, o); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, r.t, 0); }
    if (o.depth) { r.rd = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, r.rd); o.msaa ? gl.renderbufferStorageMultisample(gl.RENDERBUFFER, o.msaa, gl.DEPTH_COMPONENT24, w, h) : gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, w, h); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, r.rd); }
    if (o.depthTex) { r.d = texture(w, h, gl.DEPTH_COMPONENT24, 0, 0, { near: !o.cmp }); if (o.cmp) { gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL); } gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, r.d, 0); if (o.depthOnly) { gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); } }
    r.ok = gl.checkFramebufferStatus(gl.FRAMEBUFFER) === gl.FRAMEBUFFER_COMPLETE; return r;
  }
  function drop(r) { if (!r) return; gl.deleteFramebuffer(r.f); if (r.t) gl.deleteTexture(r.t); if (r.d) gl.deleteTexture(r.d); if (r.rc) gl.deleteRenderbuffer(r.rc); if (r.rd) gl.deleteRenderbuffer(r.rd); }

  function init(canvas) {
    cv = canvas; gl = cv.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance', stencil: false, depth: false }); if (!gl) return false; api.gl = gl;
    const ext = gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'); gl.getExtension('OES_texture_float_linear'); api.aniso = gl.getExtension('EXT_texture_filter_anisotropic'); hdr = ext ? gl.RGBA16F : gl.RGBA8;
    const t = target(8, 8, { fmt: hdr }); if (!t.ok) hdr = gl.RGBA8; drop(t); const LV = GLSL.vert.replace('precision highp float;', 'precision highp float;\n#define LIMB');
    program('main', GLSL.vert, GLSL.main); program('mainL', LV, GLSL.main); program('depth', GLSL.vert, GLSL.depth); program('depthL', LV, GLSL.depth); program('trans', GLSL.vert, GLSL.trans); program('part', GLSL.partV, GLSL.partF); program('spr', GLSL.sprV, GLSL.sprF);
    for (const k of ['ssao', 'aoBlur', 'down', 'up', 'comp', 'snap']) program(k, GLSL.fs, GLSL[k]);
    program('mask', GLSL.vert, `#version 300 es\nprecision highp float; out vec4 o; void main(){o=vec4(1);}`); program('maskL', LV, `#version 300 es\nprecision highp float; out vec4 o; void main(){o=vec4(1);}`);
    ib = gl.createBuffer(); qvao = gl.createVertexArray(); P.v = quadVAO([-1, -1, 1, -1, -1, 1, 1, 1], 3, 48); X.v = quadVAO([-.5, -.5, .5, -.5, -.5, .5, .5, .5], 4, 80);
    white = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, white); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([255, 255, 255, 255])); black = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, black); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([0, 0, 0, 255]));
    const g = new Geo(), L = 12, SG = 10, add = (t, a, k, ax) => { for (let j = 0; j <= SG; j++) { const an = TAU * j / SG; g.P.push(cos(an), sin(an), t); g.N.push(cos(an) * k, sin(an) * k, ax); g.U.push(t, j / SG); g.K.push(255, 255, 255, 255); g.M.push(150, 0, 0, 52); } }; let rows = 0; for (let i = 0; i <= 3; i++) { const p = -PI / 2 + PI / 2 * i / 3; add(0, 0, cos(p), sin(p)); rows++; } for (let i = 1; i <= L; i++) { add(i / L, 0, 1, 0); rows++; } for (let i = 1; i <= 3; i++) { const p = PI / 2 * i / 3; add(1, 0, cos(p), sin(p)); rows++; } const n = SG + 1; for (let r = 0; r < rows - 1; r++) for (let j = 0; j < SG; j++) g.I.push(r * n + j, r * n + j + 1, (r + 1) * n + j + 1, r * n + j, (r + 1) * n + j + 1, (r + 1) * n + j); api.limbMesh = new Mesh(g, { limb: true });
    envInit(); return true;
  }
  let white, black;
  function envInit() {
    const N = 128; fb.env = [0, 1].map(() => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_CUBE_MAP, t); gl.texStorage2D(gl.TEXTURE_CUBE_MAP, 7, hdr, N, N); gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_MAG_FILTER, gl.LINEAR); return t; });
    fb.envF = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, fb.envF); const r = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, r); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, N, N); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, r); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  }
  function setAtlas(canvas) { if (!tex.atlas) tex.atlas = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex.atlas); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, canvas); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); if (api.aniso) gl.texParameterf(gl.TEXTURE_2D, api.aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8); }
  function setIcons(canvas) { if (!tex.icons) tex.icons = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex.icons); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, canvas); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); }
  function setPatterns(list, N) {
    tex.pat = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D_ARRAY, tex.pat); gl.texStorage3D(gl.TEXTURE_2D_ARRAY, floor(Math.log2(N)) + 1, gl.RGBA8, N, N, list.length); list.forEach((c, i) => gl.texSubImage3D(gl.TEXTURE_2D_ARRAY, 0, 0, 0, i, N, N, 1, gl.RGBA, gl.UNSIGNED_BYTE, c)); gl.generateMipmap(gl.TEXTURE_2D_ARRAY);
    gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_MAG_FILTER, gl.LINEAR); if (api.aniso) gl.texParameterf(gl.TEXTURE_2D_ARRAY, api.aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8);
  }
  function resize(w, h, dpr) {
    api.W = w; api.H = h; const k = min(dpr, q.dpr, Math.sqrt((q.px || 9e6) / (w * h))), pw = max(2, round(w * k)), ph = max(2, round(h * k)); if (pw === api.pw && ph === api.ph && fb.key === JSON.stringify(q)) return; api.pw = pw; api.ph = ph; api.k = k; fb.key = JSON.stringify(q); cv.width = pw; cv.height = ph;
    for (const k of ['ms', 'hdr', 'ao', 'ao2', 'pre', 'refl', 'mask', 'shadow']) { drop(fb[k]); fb[k] = null; } for (const a of [fb.dn, fb.up]) if (a) a.forEach(drop);
    let s = q.msaa ? min(q.msaa, gl.getParameter(gl.MAX_SAMPLES)) : 0; if (s) { fb.ms = target(pw, ph, { fmt: hdr, msaa: s, depth: true }); if (!fb.ms.ok) { drop(fb.ms); fb.ms = null; s = 0; } } fb.hdr = target(pw, ph, { fmt: hdr, depth: !s });
    const hw = max(2, pw >> 1), hh = max(2, ph >> 1); if (q.ao) { fb.pre = target(hw, hh, { depthTex: true, depthOnly: true }); fb.ao = target(hw, hh); fb.ao2 = target(hw, hh); } if (q.refl) { const m = floor(Math.log2(max(hw, hh))) + 1; fb.refl = target(hw, hh, { fmt: hdr, depth: true, mips: min(m, 6) }); }
    fb.mask = target(pw, ph, {}); fb.shadow = target(q.shadow, q.shadow, { depthTex: true, depthOnly: true, cmp: true }); fb.dn = []; fb.up = []; let a = hw, b = hh; for (let i = 0; i < 6 && a > 6 && b > 6; i++) { fb.dn.push(target(a, b, { fmt: hdr })); fb.up.push(target(a, b, { fmt: hdr })); a >>= 1; b >>= 1; } gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  }

  function uniforms(L, S) {
    const np = min(14, L.pl.length), PL = new Float32Array(56), PC = new Float32Array(42); for (let i = 0; i < np; i++) { const p = L.pl[i]; PL.set([p.x, p.y, p.z, p.r], i * 4); PC.set(p.c, i * 3); }
    return { uTime: L.time, uSun: L.sun, uKeyO: L.keyO, uKeyI: L.keyI, uSkyO: L.skyO, uGndO: L.gndO, uSkyI: L.skyI, uGndI: L.gndI, uRoom: L.room, uShadow: fb.shadow.d, uSVP: S, uShT: 1 / q.shadow, uEnvK: L.envK ?? 1, uPL: PL, uPC: PC, uNP: np, uAtlas: tex.atlas, uPat: tex.pat, uFlA: L.floor.a, uFlB: L.floor.b, uFlP: L.floor.p, uWlA: L.wall.a, uWlB: L.wall.b, uWlC: L.wall.c, uWlP: L.wall.p, uFog: L.fog, uFogC: L.fogC, uNight: L.night, uWet: L.wet || 0, uSkyLo: L.skyLo || L.fogC, uSkyHi: L.skyHi || L.fogC };
  }

  /* Photo booth: renders whatever has been put() to a small transparent picture (portraits, shop thumbnails). */
  function snap(N, L, cam) {
    const w = api.W, h = api.H, was = api.cam; if (!fb.sn || fb.sn.w !== N) { drop(fb.sn); drop(fb.sr); drop(fb.so); fb.sn = target(N, N, { fmt: hdr, msaa: min(4, gl.getParameter(gl.MAX_SAMPLES)), depth: true }); fb.sr = target(N, N, { fmt: hdr }); fb.so = target(N, N); }
    api.W = api.H = N; const c = setCam(cam); upload(); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.disable(gl.BLEND); gl.depthMask(true); gl.depthFunc(gl.LEQUAL); const S = shadowPass(L), U = { ...uniforms(L, S), uEnv: fb.env[envCur], uVP: c.VP, uCam: c.eye, uScr: [1, 1, 0, 0], uAO: white, uRefl: black };
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb.sn.f); gl.viewport(0, 0, N, N); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); use(prog.main, U); use(prog.mainL, U); pass(F.MAIN, prog.main, prog.mainL);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false); use(prog.trans, U); for (const b of active.filter(b => b.f & F.TRANS).sort((a, b) => a.mesh.order - b.mesh.order)) { gl.bindVertexArray(b.vao); gl.drawElementsInstanced(gl.TRIANGLES, b.mesh.n, b.mesh.type, 0, b.n); } gl.depthMask(true); gl.disable(gl.BLEND); gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE);
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, fb.sn.f); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, fb.sr.f); gl.blitFramebuffer(0, 0, N, N, 0, 0, N, N, gl.COLOR_BUFFER_BIT, gl.NEAREST); use(prog.snap, { uT: fb.sr.t, uK: L.grade.exp }); tri(fb.so);
    const px = new Uint8Array(N * N * 4); gl.readPixels(0, 0, N, N, gl.RGBA, gl.UNSIGNED_BYTE, px); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.bindVertexArray(null); api.W = w; api.H = h; api.cam = was;
    const cv = document.createElement('canvas'); cv.width = cv.height = N; const x = cv.getContext('2d'), im = x.createImageData(N, N); for (let y = 0; y < N; y++) im.data.set(px.subarray((N - 1 - y) * N * 4, (N - y) * N * 4), y * N * 4); x.putImageData(im, 0, 0); return cv;
  }
  function shadowPass(L) {
    const sc = L.shC, sr = L.shR, D = 30, S = M4.mul(M4.ortho(-sr, sr, -sr, sr, 1, 70), M4.look([sc[0] + L.sun[0] * D, sc[1] + L.sun[1] * D, sc[2] + L.sun[2] * D], sc, abs(L.sun[1]) > .98 ? [0, 0, -1] : [0, 1, 0]));
    const depth = link(prog.depth), depthL = link(prog.depthL);
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb.shadow.f); gl.viewport(0, 0, q.shadow, q.shadow); gl.clear(gl.DEPTH_BUFFER_BIT); use(depth, { uVP: S, uTime: L.time }); use(depthL, { uVP: S, uTime: L.time }); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.2, 2); pass(F.SHADOW, depth, depthL); gl.disable(gl.POLYGON_OFFSET_FILL); return S;
  }

  /* ── one frame ── */
  function tri(t) { gl.bindFramebuffer(gl.FRAMEBUFFER, t ? t.f : null); gl.viewport(0, 0, t ? t.w : api.pw, t ? t.h : api.ph); gl.bindVertexArray(qvao); gl.drawArrays(gl.TRIANGLES, 0, 3); }
  function setCam(c) {
    const asp = api.W / api.H; c.P = M4.persp(c.fov, asp, c.near || .5, c.far || 120); c.V = M4.look(c.eye, c.at); c.VP = M4.mul(c.P, c.V); c.IV = M4.inv(c.VP); c.R = [c.V[0], c.V[4], c.V[8]]; c.U = [c.V[1], c.V[5], c.V[9]]; api.cam = c; return c;
  }
  function render(L, o = {}) {
    const c = api.cam; api.stats.draws = 0; api.stats.tris = 0; upload(); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.disable(gl.BLEND); gl.depthMask(true); gl.depthFunc(gl.LEQUAL);
    const S = shadowPass(L), depth = prog.depth, depthL = prog.depthL;
    const U = uniforms(L, S);
    const main = prog.main, mainL = prog.mainL;
    /* room cubemap: one face a frame into the spare cube, swap when all six are done */
    if (q.env) {
      const faces = [[1, 0, 0, 0, -1, 0], [-1, 0, 0, 0, -1, 0], [0, 1, 0, 0, 0, 1], [0, -1, 0, 0, 0, -1], [0, 0, 1, 0, -1, 0], [0, 0, -1, 0, -1, 0]], nxt = 1 - envCur, e = L.envC; let k = envReady < 2 ? 6 : 1;
      while (k--) {
        const f = faces[envFace], VP = M4.mul(M4.persp(PI / 2, 1, .05, 60), M4.look(e, [e[0] + f[0], e[1] + f[1], e[2] + f[2]], [f[3], f[4], f[5]])); gl.bindFramebuffer(gl.FRAMEBUFFER, fb.envF); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_CUBE_MAP_POSITIVE_X + envFace, fb.env[nxt], 0); gl.viewport(0, 0, 128, 128); gl.clearColor(...L.skyC, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); const u = { uVP: VP, uCam: e, uEnv: fb.env[envCur], uScr: [1, 1, 0, 0], uAO: white, uRefl: black }; if (envReady < 1) u.uEnvK = 0; use(main, { ...U, ...u }); use(mainL, { ...U, ...u }); pass(F.ENV, main, mainL);
        if (++envFace === 6) { envFace = 0; gl.bindTexture(gl.TEXTURE_CUBE_MAP, fb.env[nxt]); gl.generateMipmap(gl.TEXTURE_CUBE_MAP); envCur = nxt; envReady++; }
      }
    } U.uEnv = fb.env[envCur];
    if (q.ao) {
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb.pre.f); gl.viewport(0, 0, fb.pre.w, fb.pre.h); gl.clear(gl.DEPTH_BUFFER_BIT); use(depth, { uVP: c.VP }); use(depthL, { uVP: c.VP }); pass(F.MAIN, depth, depthL); gl.disable(gl.DEPTH_TEST);
      use(prog.ssao, { uD: fb.pre.d, uP: [1 / c.P[0], 1 / c.P[5], c.P[10], c.P[14]], uS: [1 / fb.pre.w, 1 / fb.pre.h, c.P[5] * fb.pre.h * .5, .42] }); tri(fb.ao); use(prog.aoBlur, { uT: fb.ao.t, uD: [1 / fb.ao.w, 0] }); tri(fb.ao2); use(prog.aoBlur, { uT: fb.ao2.t, uD: [0, 1 / fb.ao.h] }); tri(fb.ao); gl.enable(gl.DEPTH_TEST);
    }
    if (q.refl && L.mirror) {
      const M = new Float32Array([1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]), VP = M4.mul(c.VP, M); gl.bindFramebuffer(gl.FRAMEBUFFER, fb.refl.f); gl.viewport(0, 0, fb.refl.w, fb.refl.h); gl.clearColor(...L.skyC, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.frontFace(gl.CW); const u = { uVP: VP, uCam: [c.eye[0], -c.eye[1], c.eye[2]], uScr: [1, 1, 0, 0], uAO: white, uRefl: black }; use(main, { ...U, ...u }); use(mainL, { ...U, ...u }); pass(F.REFL, main, mainL); gl.frontFace(gl.CCW); gl.bindTexture(gl.TEXTURE_2D, fb.refl.t); gl.generateMipmap(gl.TEXTURE_2D);
    }
    const T = fb.ms || fb.hdr; gl.bindFramebuffer(gl.FRAMEBUFFER, T.f); gl.viewport(0, 0, api.pw, api.ph); gl.clearColor(...L.fogC, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); const u = { uVP: c.VP, uCam: c.eye, uScr: [1 / api.pw, 1 / api.ph, q.ao ? 1 : 0, q.refl && L.mirror ? 1 : 0], uAO: q.ao ? fb.ao.t : white, uRefl: q.refl ? fb.refl.t : black }; use(main, { ...U, ...u }); use(mainL, { ...U, ...u }); pass(F.MAIN, main, mainL);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false); use(prog.trans, { ...U, ...u }); for (const b of active.filter(b => b.f & F.TRANS).sort((a, b) => a.mesh.order - b.mesh.order)) { if (b.mesh.order < 5) { gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(-1, -1); } else gl.disable(gl.POLYGON_OFFSET_FILL); gl.bindVertexArray(b.vao); gl.drawElementsInstanced(gl.TRIANGLES, b.mesh.n, b.mesh.type, 0, b.n); api.stats.draws++; } gl.disable(gl.POLYGON_OFFSET_FILL);
    if (P.n) { gl.disable(gl.CULL_FACE); use(prog.part, { uVP: c.VP, uR: c.R, uU: c.U, uTime: L.time, uAmb: [L.skyI[0] + L.keyI[0] * .3, L.skyI[1] + L.keyI[1] * .3, L.skyI[2] + L.keyI[2] * .3] }); gl.bindVertexArray(P.v.vao); gl.bindBuffer(gl.ARRAY_BUFFER, P.v.b); gl.bufferData(gl.ARRAY_BUFFER, P.d.subarray(0, P.n * 12), gl.DYNAMIC_DRAW); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, P.n); gl.enable(gl.CULL_FACE); }
    gl.depthMask(true); gl.disable(gl.BLEND);
    if (fb.ms) { gl.bindFramebuffer(gl.READ_FRAMEBUFFER, fb.ms.f); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, fb.hdr.f); gl.blitFramebuffer(0, 0, api.pw, api.ph, 0, 0, api.pw, api.ph, gl.COLOR_BUFFER_BIT, gl.NEAREST); gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER, [gl.COLOR_ATTACHMENT0, gl.DEPTH_ATTACHMENT]); }
    const hi = active.some(b => b.f & F.MASK); if (hi) { gl.disable(gl.DEPTH_TEST); gl.bindFramebuffer(gl.FRAMEBUFFER, fb.mask.f); gl.viewport(0, 0, api.pw, api.ph); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT); use(prog.mask, { uVP: c.VP, uTime: L.time }); use(prog.maskL, { uVP: c.VP, uTime: L.time }); pass(F.MASK, prog.mask, prog.maskL); }
    gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); let src = fb.hdr; const dn = fb.dn, up = fb.up; for (let i = 0; i < dn.length; i++) { use(prog.down, { uT: src.t, uP: [1 / src.w, 1 / src.h], uK: i ? 0 : 1 }); tri(dn[i]); src = dn[i]; } let last = dn[dn.length - 1]; for (let i = dn.length - 2; i >= 0; i--) { use(prog.up, { uT: last.t, uB: dn[i].t, uP: [1 / last.w, 1 / last.h], uK: .85 }); tri(up[i]); last = up[i]; }
    const g = L.grade; use(prog.comp, { uT: fb.hdr.t, uBl: q.bloom ? last.t : black, uSoft: dn[min(1, dn.length - 1)].t, uMask: hi ? fb.mask.t : black, uK: [g.bloom, g.exp, q.tilt * (o.tilt ?? 1), g.vig], uG: [g.sat, g.warm, o.fade || 0, hi ? (o.outline || 2.4) * api.k : 0], uPx: [1 / api.pw, 1 / api.ph], uOut: o.outCol || [1, .82, .3, 1], uTime: L.time, uFadeC: o.fadeCol || [.05, .09, .16] }); tri(null);
    if (X.n) { gl.enable(gl.BLEND); use(prog.spr, { uS: [api.W, api.H], uT: tex.icons || white }); gl.bindVertexArray(X.v.vao); gl.bindBuffer(gl.ARRAY_BUFFER, X.v.b); gl.bufferData(gl.ARRAY_BUFFER, X.d.subarray(0, X.n * 20), gl.DYNAMIC_DRAW); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, X.n); gl.disable(gl.BLEND); }
    gl.bindVertexArray(null);
  }
  function project(x, y, z) { const v = M4.vec(api.cam.VP, x, y, z), w = v[3] || 1e-6; return [(v[0] / w * .5 + .5) * api.W, (.5 - v[1] / w * .5) * api.H, w]; }
  function ray(px, py) { const x = px / api.W * 2 - 1, y = 1 - py / api.H * 2, a = M4.vec(api.cam.IV, x, y, -1), b = M4.vec(api.cam.IV, x, y, 1); const o = [a[0] / a[3], a[1] / a[3], a[2] / a[3]], d = [b[0] / b[3] - o[0], b[1] / b[3] - o[1], b[2] / b[3] - o[2]], l = hypot(...d); return { o, d: d.map(v => v / l) }; }
  Object.assign(api, { init, Mesh, put, limb, begin, render, snap, part, spr, setAtlas, setIcons, setPatterns, resize, setCam, project, ray, warm() { for (const k in prog) link(prog[k]); }, envReset() { envReady = 0; envFace = 0; } });
  return api;
})();
