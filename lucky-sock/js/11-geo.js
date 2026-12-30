'use strict';
/* ───────────────────────── Geometry kit: every model in the game is built from these ─────────────────────────
   28 bytes a vertex: position f32×3 · normal i8×4 · uv u16×2 · colour u8×4 (a = tint mask) · material u8×4
   (roughness, metalness, glow, surface id).                                                                    */

/* Surface ids understood by the main fragment shader. 1–31 are layers of the pattern texture array. */
const ID = { NONE: 0, CHECK: 1, TERRAZZO: 2, HEX: 3, WOOD: 4, PENNY: 5, SUBWAY: 6, STRIPE: 7, BUBBLE: 8, ASPHALT: 9, SLAB: 10, BRICK: 11, ROOF: 12, PERF: 13, BRUSH: 14, KNIT: 15, GRASS: 16, HERRING: 17, SQUARE: 18, DAISY: 19, ZIG: 20, WEAVE: 21,
  ATLAS: 40, FACE: 41, LED: 42, FLOOR: 43, WALL: 44, CLOTH: 45, NEON: 46, SCREEN: 47, WINDOW: 48, PUDDLE: 49, RUGGY: 50, SKYGLASS: 51, BASKET: 53, SKY: 54 };

const MATS = {
  enamel: { c: '#ffffff', r: .24 }, gloss: { c: '#ffffff', r: .12 }, plastic: { c: '#ffffff', r: .42 }, matte: { c: '#ffffff', r: .82 }, rubber: { c: '#2c2f33', r: .7 },
  chrome: { c: '#eef2f4', r: .1, m: 1 }, steel: { c: '#c4cace', r: .34, m: 1 }, brushed: { c: '#d3d8da', r: .36, m: 1, id: ID.BRUSH }, brass: { c: '#e0b050', r: .24, m: 1 }, iron: { c: '#3a3f45', r: .5, m: .6 }, copper: { c: '#d08a5a', r: .28, m: 1 },
  wood: { c: '#c98d55', r: .52, id: ID.WOOD }, fabric: { c: '#ffffff', r: .95 }, knit: { c: '#ffffff', r: .95, id: ID.KNIT }, glow: { c: '#ffffff', r: .5, e: 2 }, skin: { c: '#ffffff', r: .55 }, leaf: { c: '#4f9d5a', r: .5 }, clay: { c: '#cf7a4e', r: .85 },
};

class Geo {
  constructor() { this.P = []; this.N = []; this.U = []; this.K = []; this.M = []; this.I = []; this.T = new Stack(); this.k = [255, 255, 255, 0]; this.q = [128, 0, 0, 0]; }
  get nv() { return this.P.length / 3; }
  push() { this.T.push(); return this; } pop() { this.T.pop(); return this; }
  t(x, y, z) { this.T.t(x, y, z); return this; } s(x, y, z) { this.T.s(x, y, z); return this; }
  rx(a) { this.T.rx(a); return this; } ry(a) { this.T.ry(a); return this; } rz(a) { this.T.rz(a); return this; }
  /* material by name; tint = how strongly the per-instance colour multiplies this part */
  m(name, hex, tint = 0, over) { const d = over ? { ...MATS[name], ...over } : MATS[name], c = rgb8(hex || d.c); this.k = [c[0], c[1], c[2], tint * 255]; this.q = [d.r * 255, (d.m || 0) * 255, clamp((d.e || 0) / 10) * 255, d.id || 0]; return this; }
  v(x, y, z, nx, ny, nz, u = 0, v = 0) {
    const m = this.T.m, l0 = m[0] * m[0] + m[4] * m[4] + m[8] * m[8], l1 = m[1] * m[1] + m[5] * m[5] + m[9] * m[9], l2 = m[2] * m[2] + m[6] * m[6] + m[10] * m[10];
    this.P.push(m[0] * x + m[1] * y + m[2] * z + m[3], m[4] * x + m[5] * y + m[6] * z + m[7], m[8] * x + m[9] * y + m[10] * z + m[11]);
    nx /= l0 || 1; ny /= l1 || 1; nz /= l2 || 1;
    const a = m[0] * nx + m[1] * ny + m[2] * nz, b = m[4] * nx + m[5] * ny + m[6] * nz, c = m[8] * nx + m[9] * ny + m[10] * nz, l = hypot(a, b, c) || 1;
    this.N.push(a / l, b / l, c / l); this.U.push(u, v); this.K.push(...this.k); this.M.push(...this.q);
    return this.P.length / 3 - 1;
  }
  _flip() { const m = this.T.m; return m[0] * (m[5] * m[10] - m[6] * m[9]) - m[1] * (m[4] * m[10] - m[6] * m[8]) + m[2] * (m[4] * m[9] - m[5] * m[8]) < 0; }
  tri(a, b, c) { this._flip() ? this.I.push(a, c, b) : this.I.push(a, b, c); }
  quad(a, b, c, d) { this.tri(a, b, c); this.tri(a, c, d); }

  /* Rounded box centred on the origin. skip: faces to leave out, e.g. '+z-y'; a capital ('+Z') keeps the rounded rim and drops only the flat middle */
  box(w, h, d, r = .02, seg = 2, skip = '') {
    const H = [w / 2, h / 2, d / 2]; r = min(r, H[0], H[1], H[2]); if (r <= 1e-5) { r = 0; seg = 0; }
    const ax = i => { const o = [], c = H[i] - r; if (!seg) return [-H[i], H[i]]; for (let k = seg; k >= 0; k--) o.push(-c - r * Math.tan(PI / 4 * k / seg)); for (let k = 0; k <= seg; k++) o.push(c + r * Math.tan(PI / 4 * k / seg)); return o; };
    const A = [ax(0), ax(1), ax(2)], nm = ['x', 'y', 'z'];
    for (let a = 0; a < 3; a++) for (const sg of [1, -1]) {
      if (skip.includes((sg > 0 ? '+' : '-') + nm[a])) continue; const hollow = skip.includes((sg > 0 ? '+' : '-') + nm[a].toUpperCase());
      const u = (a + 1) % 3, w2 = (a + 2) % 3, U = A[u], W = A[w2], id = [];
      for (let j = 0; j < W.length; j++) for (let i = 0; i < U.length; i++) {
        const p = [0, 0, 0]; p[a] = sg * H[a]; p[u] = U[i]; p[w2] = W[j];
        const q = p.map((x, k) => clamp(x, -(H[k] - r), H[k] - r)); let n = r ? [p[0] - q[0], p[1] - q[1], p[2] - q[2]] : [0, 0, 0]; if (!r) n[a] = sg;
        const l = hypot(...n) || 1; n = n.map(x => x / l);
        id.push(this.v(q[0] + n[0] * r, q[1] + n[1] * r, q[2] + n[2] * r, n[0], n[1], n[2], (U[i] / H[u] + 1) / 2, (W[j] / H[w2] + 1) / 2));
      }
      const n = U.length;
      for (let j = 0; j < W.length - 1; j++) for (let i = 0; i < n - 1; i++) { if (hollow && i === seg && j === seg) continue; const a0 = id[j * n + i], b0 = id[j * n + i + 1], c0 = id[(j + 1) * n + i + 1], d0 = id[(j + 1) * n + i]; sg > 0 ? this.quad(a0, b0, c0, d0) : this.quad(a0, d0, c0, b0); }
    }
    return this;
  }
  /* the same box, placed by its bottom centre */
  bx(x, y, z, w, h, d, r = .02, seg = 2, skip = '') { this.push().t(x, y + h / 2, z).box(w, h, d, r, seg, skip).pop(); return this; }

  /* Spin a profile [[radius, y], …] round the y axis. Go bottom→top for an outside surface, top→bottom for an inside one. */
  lathe(pr, seg = 24, a0 = 0, a1 = TAU, crease = .7) {
    const n = pr.length, sn = []; for (let i = 0; i < n - 1; i++) { const dr = pr[i + 1][0] - pr[i][0], dy = pr[i + 1][1] - pr[i][1], l = hypot(dr, dy) || 1; sn.push([dy / l, -dr / l]); }
    const at = (i, k) => { const s = sn[k], o = sn[i === k ? k - 1 : k + 1]; if (!o || s[0] * o[0] + s[1] * o[1] < crease) return s; const x = s[0] + o[0], y = s[1] + o[1], l = hypot(x, y) || 1; return [x / l, y / l]; };
    for (let k = 0; k < n - 1; k++) {
      const p = pr[k], q = pr[k + 1]; if (abs(p[0] - q[0]) < 1e-7 && abs(p[1] - q[1]) < 1e-7) continue;
      const np = at(k, k), nq = at(k + 1, k), ids = [];
      for (let i = 0; i <= seg; i++) { const a = lerp(a0, a1, i / seg), c = cos(a), s = sin(a); ids.push(this.v(p[0] * c, p[1], p[0] * s, np[0] * c, np[1], np[0] * s, i / seg, k / (n - 1)), this.v(q[0] * c, q[1], q[0] * s, nq[0] * c, nq[1], nq[0] * s, i / seg, (k + 1) / (n - 1))); }
      for (let i = 0; i < seg; i++) { const a = ids[i * 2], b = ids[i * 2 + 1], c = ids[i * 2 + 3], d = ids[i * 2 + 2]; if (p[0] > 1e-6) this.tri(a, b, d); if (q[0] > 1e-6) this.tri(b, c, d); }
    }
    return this;
  }
  cyl(r, h, seg = 24, b = .01, r2 = r) { b = min(b, r, h / 2); return this.lathe([[0, 0], [r - b, 0], [r - b * .3, b * .3], [r, b], [r2, h - b], [r2 - b * .3, h - b * .3], [r2 - b, h], [0, h]], seg, 0, TAU, .75); }
  cy(x, y, z, r, h, seg, b, r2) { this.push().t(x, y, z).cyl(r, h, seg, b, r2).pop(); return this; }
  sph(rx, ry = rx, rz = rx, seg = 20) { const pr = [], n = max(6, seg >> 1); for (let i = 0; i <= n; i++) { const a = -PI / 2 + PI * i / n; pr.push([max(0, cos(a)), sin(a)]); } this.push().s(rx, ry, rz).lathe(pr, seg, 0, TAU, -1).pop(); return this; }
  sp(x, y, z, r, ry, rz, seg) { this.push().t(x, y, z).sph(r, ry, rz, seg).pop(); return this; }
  /* ring lying in the XY plane, facing +z (what a porthole wants) */
  ring(R, r, segR = 40, segr = 10, a0 = 0, a1 = TAU) {
    const base = []; for (let i = 0; i <= segR; i++) { const a = lerp(a0, a1, i / segR), c = cos(a), s = sin(a); for (let j = 0; j <= segr; j++) { const b = TAU * j / segr, cb = cos(b), sb = sin(b); base.push(this.v((R + r * cb) * c, (R + r * cb) * s, r * sb, cb * c, cb * s, sb, i / segR, j / segr)); } }
    const n = segr + 1; for (let i = 0; i < segR; i++) for (let j = 0; j < segr; j++) this.quad(base[i * n + j], base[(i + 1) * n + j], base[(i + 1) * n + j + 1], base[i * n + j + 1]);
    return this;
  }
  /* round bar along a path of points */
  tube(pts, r, seg = 8, closed = false, r1 = r) {
    const n = pts.length, P = (i) => pts[closed ? (i + n) % n : clamp(i, 0, n - 1)], rings = []; let u = null; const cnt = closed ? n + 1 : n;
    for (let i = 0; i < cnt; i++) {
      const a = P(i - 1), b = P(i + 1), p = P(i); let t = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l = hypot(...t) || 1; t = t.map(x => x / l);
      if (!u) { const h = abs(t[1]) < .9 ? [0, 1, 0] : [1, 0, 0]; u = [h[1] * t[2] - h[2] * t[1], h[2] * t[0] - h[0] * t[2], h[0] * t[1] - h[1] * t[0]]; }
      const d = u[0] * t[0] + u[1] * t[1] + u[2] * t[2]; u = [u[0] - t[0] * d, u[1] - t[1] * d, u[2] - t[2] * d]; l = hypot(...u) || 1; u = u.map(x => x / l);
      const w = [t[1] * u[2] - t[2] * u[1], t[2] * u[0] - t[0] * u[2], t[0] * u[1] - t[1] * u[0]], R = lerp(r, r1, i / (cnt - 1)), ring = [];
      for (let j = 0; j <= seg; j++) { const g = TAU * j / seg, c = cos(g), s = sin(g), x = u[0] * c + w[0] * s, y = u[1] * c + w[1] * s, z = u[2] * c + w[2] * s; ring.push(this.v(p[0] + x * R, p[1] + y * R, p[2] + z * R, x, y, z, i / (cnt - 1), j / seg)); }
      rings.push(ring);
      if (!closed && (i === 0 || i === n - 1)) { const sg = i ? 1 : -1, e = this.v(p[0] + t[0] * R * .6 * sg, p[1] + t[1] * R * .6 * sg, p[2] + t[2] * R * .6 * sg, t[0] * sg, t[1] * sg, t[2] * sg); for (let j = 0; j < seg; j++) sg > 0 ? this.tri(ring[j], ring[j + 1], e) : this.tri(ring[j + 1], ring[j], e); }
    }
    for (let i = 0; i < rings.length - 1; i++) for (let j = 0; j < seg; j++) this.quad(rings[i][j], rings[i][j + 1], rings[i + 1][j + 1], rings[i + 1][j]);
    return this;
  }
  /* flat panel in the XY plane (facing +z) with a round hole: the front of every machine */
  holed(w, h, cx, cy, R, seg = 48, z = 0) {
    const an = []; for (let i = 0; i < seg; i++) an.push(TAU * i / seg); for (const [x, y] of [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]]) an.push((atan2(y - cy, x - cx) + TAU) % TAU); an.sort((a, b) => a - b); an.push(an[0] + TAU);
    const ids = an.map(a => { const c = cos(a), s = sin(a), tx = c > 1e-6 ? (w / 2 - cx) / c : c < -1e-6 ? (-w / 2 - cx) / c : 1e9, ty = s > 1e-6 ? (h / 2 - cy) / s : s < -1e-6 ? (-h / 2 - cy) / s : 1e9, t = min(tx, ty); return [this.v(cx + R * c, cy + R * s, z, 0, 0, 1), this.v(cx + t * c, cy + t * s, z, 0, 0, 1)]; });
    for (let i = 0; i < ids.length - 1; i++) this.quad(ids[i][0], ids[i][1], ids[i + 1][1], ids[i + 1][0]);
    return this;
  }
  /* any simple polygon pushed out along +z, with a rounded lip */
  poly(pts, depth, b = 0, z0 = 0) {
    let ar = 0; for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; ar += p[0] * q[1] - q[0] * p[1]; } if (ar < 0) pts = pts.slice().reverse();
    const n = pts.length, nr = pts.map((p, i) => { const a = pts[(i + n - 1) % n], c = pts[(i + 1) % n]; let x1 = p[1] - a[1], y1 = a[0] - p[0], x2 = c[1] - p[1], y2 = p[0] - c[0]; const l1 = hypot(x1, y1) || 1, l2 = hypot(x2, y2) || 1; x1 /= l1; y1 /= l1; x2 /= l2; y2 /= l2; let x = x1 + x2, y = y1 + y2; const l = hypot(x, y) || 1; x /= l; y /= l; return { x, y, k: 1 / max(.5, x * x1 + y * y1), x1, y1, x2, y2, sharp: x1 * x2 + y1 * y2 < .6 }; });
    const T = Geo.earcut(pts), st = b ? [[0, 0, 0], [0, depth - b, 0], [.13 * b, depth - .5 * b, .5], [.5 * b, depth - .13 * b, .85], [b, depth, 1]] : [[0, 0, 0], [0, depth, 0]];
    for (const [front, inset, z] of [[1, b, depth], [0, 0, 0]]) { const id = pts.map((p, i) => this.v(p[0] - nr[i].x * inset * nr[i].k, p[1] - nr[i].y * inset * nr[i].k, z0 + z, 0, 0, front ? 1 : -1)); for (let i = 0; i < T.length; i += 3) front ? this.tri(id[T[i]], id[T[i + 1]], id[T[i + 2]]) : this.tri(id[T[i]], id[T[i + 2]], id[T[i + 1]]); }
    for (let s = 0; s < st.length - 1; s++) for (let i = 0; i < n; i++) {
      const j = (i + 1) % n, A = nr[i], B = nr[j], a = pts[i], c = pts[j], v = (p, N, k, sh) => { const q = st[k], xy = sqrt(max(0, 1 - q[2] * q[2])); const nx = N.sharp ? sh[0] : N.x, ny = N.sharp ? sh[1] : N.y; return this.v(p[0] - N.x * q[0] * N.k, p[1] - N.y * q[0] * N.k, z0 + q[1], nx * xy, ny * xy, q[2]); };
      this.quad(v(a, A, s, [A.x2, A.y2]), v(c, B, s, [B.x1, B.y1]), v(c, B, s + 1, [B.x1, B.y1]), v(a, A, s + 1, [A.x2, A.y2]));
    }
    return this;
  }
  static earcut(p) {
    const idx = p.map((_, i) => i), out = [], cr = (a, b, c) => (p[b][0] - p[a][0]) * (p[c][1] - p[a][1]) - (p[b][1] - p[a][1]) * (p[c][0] - p[a][0]); let guard = 0;
    while (idx.length > 3 && guard++ < 4000) {
      let cut = false;
      for (let i = 0; i < idx.length; i++) { const a = idx[(i + idx.length - 1) % idx.length], b = idx[i], c = idx[(i + 1) % idx.length]; if (cr(a, b, c) <= 1e-12) continue; let ok = true; for (const q of idx) if (q !== a && q !== b && q !== c && cr(a, b, q) >= 0 && cr(b, c, q) >= 0 && cr(c, a, q) >= 0) { ok = false; break; } if (ok) { out.push(a, b, c); idx.splice(i, 1); cut = true; break; } }
      if (!cut) { idx.pop(); }
    }
    if (idx.length === 3) out.push(...idx); return out;
  }
  /* flat picture from the texture atlas, facing +z */
  decal(w, h, uv, x = 0, y = 0, z = 0, rough = .6) { const q = this.q, k = this.k; this.q = [rough * 255, 0, 0, ID.ATLAS]; const [a, b, c, d] = uv; this.quad(this.v(x - w / 2, y - h / 2, z, 0, 0, 1, a, d), this.v(x + w / 2, y - h / 2, z, 0, 0, 1, c, d), this.v(x + w / 2, y + h / 2, z, 0, 0, 1, c, b), this.v(x - w / 2, y + h / 2, z, 0, 0, 1, a, b)); this.q = q; this.k = k; return this; }
  plane(w, h, x = 0, y = 0, z = 0) { this.quad(this.v(x - w / 2, y - h / 2, z, 0, 0, 1, 0, 0), this.v(x + w / 2, y - h / 2, z, 0, 0, 1, 1, 0), this.v(x + w / 2, y + h / 2, z, 0, 0, 1, 1, 1), this.v(x - w / 2, y + h / 2, z, 0, 0, 1, 0, 1)); return this; }
  /* parametric sheet; th gives it thickness so it reads from both sides */
  surf(nu, nv, f, th = 0) {
    const mk = (off, sg) => { const id = []; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const u = i / nu, v = j / nv, e = 1e-3, p = f(u, v), a = f(min(1, u + e), v), b = f(max(0, u - e), v), c = f(u, min(1, v + e)), d = f(u, max(0, v - e)); const ux = a[0] - b[0], uy = a[1] - b[1], uz = a[2] - b[2], vx = c[0] - d[0], vy = c[1] - d[1], vz = c[2] - d[2]; let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l; id.push(this.v(p[0] + nx * off, p[1] + ny * off, p[2] + nz * off, nx * sg, ny * sg, nz * sg, u, v)); } const n = nu + 1; for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = id[j * n + i], b = a + 1, c = a + n + 1, d = a + n; sg > 0 ? this.quad(a, b, c, d) : this.quad(a, d, c, b); } return id; };
    const A = mk(th / 2, 1); if (!th) return this; const B = mk(-th / 2, -1), n = nu + 1; const edge = l => { for (let i = 0; i < l.length - 1; i++) this.quad(A[l[i]], B[l[i]], B[l[i + 1]], A[l[i + 1]]); };
    const e1 = [], e2 = [], e3 = [], e4 = []; for (let i = 0; i <= nu; i++) { e1.push(i); e3.push(nv * n + nu - i); } for (let j = 0; j <= nv; j++) { e2.push(j * n + nu); e4.push((nv - j) * n); } edge(e1); edge(e2); edge(e3); edge(e4); return this;
  }
  /* organic shapes: mesh the zero level of a distance function (naive surface nets) */
  sdf(f, lo, hi, res, colour) {
    const s = max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) / res, nx = ceil((hi[0] - lo[0]) / s) + 1, ny = ceil((hi[1] - lo[1]) / s) + 1, nz = ceil((hi[2] - lo[2]) / s) + 1;
    const g = new Float32Array(nx * ny * nz), id = new Int32Array(nx * ny * nz).fill(-1), at = (i, j, k) => i + nx * (j + ny * k);
    for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) g[at(i, j, k)] = f(lo[0] + i * s, lo[1] + j * s, lo[2] + k * s);
    const E = [[0, 1], [0, 2], [0, 4], [1, 3], [1, 5], [2, 3], [2, 6], [3, 7], [4, 5], [4, 6], [5, 7], [6, 7]], keep = this.k;
    for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
      const c = [0, 1, 2, 3, 4, 5, 6, 7].map(q => g[at(i + (q & 1), j + (q >> 1 & 1), k + (q >> 2))]); let mask = 0; for (let q = 0; q < 8; q++) if (c[q] < 0) mask |= 1 << q; if (!mask || mask === 255) continue;
      let x = 0, y = 0, z = 0, n = 0; for (const [a, b] of E) if (c[a] < 0 !== c[b] < 0) { const t = c[a] / (c[a] - c[b]); x += lerp(a & 1, b & 1, t); y += lerp(a >> 1 & 1, b >> 1 & 1, t); z += lerp(a >> 2, b >> 2, t); n++; }
      x = lo[0] + (i + x / n) * s; y = lo[1] + (j + y / n) * s; z = lo[2] + (k + z / n) * s;
      const e = s * .5; let gx = f(x + e, y, z) - f(x - e, y, z), gy = f(x, y + e, z) - f(x, y - e, z), gz = f(x, y, z + e) - f(x, y, z - e); const l = hypot(gx, gy, gz) || 1; gx /= l; gy /= l; gz /= l;
      const d = f(x, y, z); x -= gx * d * .8; y -= gy * d * .8; z -= gz * d * .8;
      if (colour) { const h = colour(x, y, z, gx, gy, gz); if (h) { const q = rgb8(h[0] === '#' ? h : h.c); this.k = [q[0], q[1], q[2], h.t !== undefined ? h.t * 255 : keep[3]]; } else this.k = keep; }
      id[at(i, j, k)] = this.v(x, y, z, gx, gy, gz, 0, 0);
    }
    this.k = keep;
    const Q = (a, b, c, d, fl) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; fl ? this.quad(a, b, c, d) : this.quad(a, d, c, b); };
    for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
      const o = g[at(i, j, k)] < 0; const x = g[at(i + 1, j, k)] < 0, y = g[at(i, j + 1, k)] < 0, z = g[at(i, j, k + 1)] < 0;
      if (o !== x) Q(id[at(i, j - 1, k - 1)], id[at(i, j, k - 1)], id[at(i, j, k)], id[at(i, j - 1, k)], o);
      if (o !== y) Q(id[at(i - 1, j, k - 1)], id[at(i - 1, j, k)], id[at(i, j, k)], id[at(i, j, k - 1)], o);
      if (o !== z) Q(id[at(i - 1, j - 1, k)], id[at(i, j - 1, k)], id[at(i, j, k)], id[at(i - 1, j, k)], o);
    }
    return this;
  }
  /* move already-built vertices (from index n0) and rebuild their normals */
  deform(n0, f) { for (let i = n0; i < this.nv; i++) { const p = f(this.P[i * 3], this.P[i * 3 + 1], this.P[i * 3 + 2], i); this.P[i * 3] = p[0]; this.P[i * 3 + 1] = p[1]; this.P[i * 3 + 2] = p[2]; } return this.renormal(n0); }
  renormal(n0) {
    const acc = new Map(), key = i => round(this.P[i * 3] * 4e3) + ',' + round(this.P[i * 3 + 1] * 4e3) + ',' + round(this.P[i * 3 + 2] * 4e3);
    for (let t = 0; t < this.I.length; t += 3) { const [a, b, c] = [this.I[t], this.I[t + 1], this.I[t + 2]]; if (a < n0) continue; const P = this.P, ux = P[b * 3] - P[a * 3], uy = P[b * 3 + 1] - P[a * 3 + 1], uz = P[b * 3 + 2] - P[a * 3 + 2], vx = P[c * 3] - P[a * 3], vy = P[c * 3 + 1] - P[a * 3 + 1], vz = P[c * 3 + 2] - P[a * 3 + 2], n = [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx]; for (const i of [a, b, c]) { const k = key(i), e = acc.get(k); if (e) { e[0] += n[0]; e[1] += n[1]; e[2] += n[2]; } else acc.set(k, n.slice()); } }
    for (let i = n0; i < this.nv; i++) { const e = acc.get(key(i)); if (!e) continue; const l = hypot(...e) || 1; this.N[i * 3] = e[0] / l; this.N[i * 3 + 1] = e[1] / l; this.N[i * 3 + 2] = e[2] / l; }
    return this;
  }
  /* pack for the GPU */
  pack() {
    const n = this.nv, buf = new ArrayBuffer(n * 28), f = new Float32Array(buf), i8 = new Int8Array(buf), u8 = new Uint8Array(buf), u16 = new Uint16Array(buf);
    for (let i = 0; i < n; i++) {
      f[i * 7] = this.P[i * 3]; f[i * 7 + 1] = this.P[i * 3 + 1]; f[i * 7 + 2] = this.P[i * 3 + 2]; const b = i * 28 + 12;
      i8[b] = round(this.N[i * 3] * 127); i8[b + 1] = round(this.N[i * 3 + 1] * 127); i8[b + 2] = round(this.N[i * 3 + 2] * 127); i8[b + 3] = 0;
      u16[(b + 4) / 2] = round(clamp(this.U[i * 2]) * 65535); u16[(b + 6) / 2] = round(clamp(this.U[i * 2 + 1]) * 65535);
      for (let q = 0; q < 4; q++) { u8[b + 8 + q] = this.K[i * 4 + q]; u8[b + 12 + q] = this.M[i * 4 + q]; }
    }
    return { buf, idx: n < 65536 ? new Uint16Array(this.I) : new Uint32Array(this.I), n: this.I.length };
  }
}

/* distance-function vocabulary */
const S = {
  ball: (x, y, z, cx, cy, cz, r) => hypot(x - cx, y - cy, z - cz) - r,
  egg: (x, y, z, cx, cy, cz, a, b, c) => { const k = hypot((x - cx) / a, (y - cy) / b, (z - cz) / c), g = hypot((x - cx) / (a * a), (y - cy) / (b * b), (z - cz) / (c * c)); return g < 1e-6 ? -min(a, b, c) : k * (k - 1) / g; },
  pill: (x, y, z, a, b, r, r2 = r) => { const px = x - a[0], py = y - a[1], pz = z - a[2], bx = b[0] - a[0], by = b[1] - a[1], bz = b[2] - a[2], h = clamp((px * bx + py * by + pz * bz) / (bx * bx + by * by + bz * bz)); return hypot(px - bx * h, py - by * h, pz - bz * h) - lerp(r, r2, h); },
  rbox: (x, y, z, cx, cy, cz, a, b, c, r) => { const qx = abs(x - cx) - a + r, qy = abs(y - cy) - b + r, qz = abs(z - cz) - c + r; return hypot(max(qx, 0), max(qy, 0), max(qz, 0)) + min(max(qx, qy, qz), 0) - r; },
  u: (a, b, k = .05) => { const h = max(k - abs(a - b), 0) / k; return min(a, b) - h * h * k * .25; },
  cut: (a, b, k = .03) => -S.u(-a, b, k),
  and: (a, b, k = .03) => -S.u(-a, -b, k),
};
