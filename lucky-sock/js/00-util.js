'use strict';
/* ───────────────────────── Lucky Sock · maths and small helpers ───────────────────────── */
const PI = Math.PI, TAU = PI * 2;
const { sin, cos, abs, min, max, floor, ceil, round, sqrt, atan2, hypot, sign, pow, exp } = Math;
const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x;
const lerp = (a, b, t) => a + (b - a) * t;
const inv = (a, b, x) => clamp((x - a) / (b - a));
const smooth = (a, b, x) => { const t = inv(a, b, x); return t * t * (3 - 2 * t); };
const damp = (a, b, k, dt) => b + (a - b) * exp(-k * dt);          // framerate-independent follow
const wrapPi = a => { a = (a + PI) % TAU; return a < 0 ? a + PI : a - PI; };
const dampAng = (a, b, k, dt) => a + wrapPi(b - a) * (1 - exp(-k * dt));
const dist2 = (ax, az, bx, bz) => hypot(ax - bx, az - bz);

const Ease = {
  outBack: (t, s = 1.7) => 1 + (s + 1) * pow(t - 1, 3) + s * pow(t - 1, 2),
  inBack: (t, s = 1.7) => (s + 1) * t * t * t - s * t * t,
  outCubic: t => 1 - pow(1 - t, 3),
  inCubic: t => t * t * t,
  inOut: t => t < .5 ? 4 * t * t * t : 1 - pow(-2 * t + 2, 3) / 2,
  outElastic: t => t <= 0 ? 0 : t >= 1 ? 1 : pow(2, -10 * t) * sin((t * 10 - .75) * TAU / 3) + 1,
  outBounce: t => { const n = 7.5625, d = 2.75; if (t < 1 / d) return n * t * t; if (t < 2 / d) return n * (t -= 1.5 / d) * t + .75; if (t < 2.5 / d) return n * (t -= 2.25 / d) * t + .9375; return n * (t -= 2.625 / d) * t + .984375; },
};

/* Seedable random numbers, so a shop, a street and a customer always look the same twice. */
function RNG(seed) {
  let s = seed >>> 0 || 1;
  const f = () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  f.range = (a, b) => a + (b - a) * f();
  f.int = (a, b) => a + floor(f() * (b - a + 1));
  f.pick = a => a[floor(f() * a.length)];
  f.chance = p => f() < p;
  f.shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = floor(f() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  f.weighted = (items, w) => { let t = 0; for (const it of items) t += w(it); let r = f() * t; for (const it of items) { r -= w(it); if (r <= 0) return it; } return items[items.length - 1]; };
  return f;
}
const rnd = RNG((Date.now() ^ (Math.random() * 1e9)) >>> 0);

/* Colours: written as hex, used by the shaders as linear light. */
const _col = new Map();
function C(hex) {
  let c = _col.get(hex); if (c) return c;
  let h = hex.slice(1); if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
  const n = parseInt(h, 16), f = v => pow(v / 255, 2.2);
  c = [f(n >> 16 & 255), f(n >> 8 & 255), f(n & 255)]; c.hex = hex; _col.set(hex, c); return c;
}
const rgb8 = hex => { let h = hex.slice(1); if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2]; const n = parseInt(h, 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; };
const hex8 = (r, g, b) => '#' + [r, g, b].map(v => clamp(round(v), 0, 255).toString(16).padStart(2, '0')).join('');
const mixHex = (a, b, t) => { const p = rgb8(a), q = rgb8(b); return hex8(lerp(p[0], q[0], t), lerp(p[1], q[1], t), lerp(p[2], q[2], t)); };
const packHex = hex => { const [r, g, b] = rgb8(hex); return r * 65536 + g * 256 + b; };   // three bytes survive exactly in one float

/* 3×4 affine matrices, row-major: exactly the three vec4 rows the vertex shader wants. */
const Aff = {
  make: () => { const m = new Float32Array(12); m[0] = m[5] = m[10] = 1; return m; },
  id(m) { m.fill(0); m[0] = m[5] = m[10] = 1; return m; },
  mul(o, a, b) {
    for (let r = 0; r < 12; r += 4) {
      const x = a[r], y = a[r + 1], z = a[r + 2], w = a[r + 3];
      const c0 = x * b[0] + y * b[4] + z * b[8], c1 = x * b[1] + y * b[5] + z * b[9], c2 = x * b[2] + y * b[6] + z * b[10], c3 = x * b[3] + y * b[7] + z * b[11] + w;
      o[r] = c0; o[r + 1] = c1; o[r + 2] = c2; o[r + 3] = c3;
    } return o;
  },
};
class Stack {
  constructor() { this.a = [Aff.make()]; this.i = 0; this.m = this.a[0]; }
  reset() { this.i = 0; this.m = this.a[0]; Aff.id(this.m); return this; }
  push() { const p = this.m; if (++this.i === this.a.length) this.a.push(Aff.make()); this.m = this.a[this.i]; this.m.set(p); return this; }
  pop() { this.m = this.a[--this.i]; return this; }
  t(x, y, z) { const m = this.m; for (let r = 0; r < 12; r += 4) m[r + 3] += m[r] * x + m[r + 1] * y + m[r + 2] * z; return this; }
  s(x, y = x, z = x) { const m = this.m; for (let r = 0; r < 12; r += 4) { m[r] *= x; m[r + 1] *= y; m[r + 2] *= z; } return this; }
  rx(a) { const m = this.m, c = cos(a), s = sin(a); for (let r = 0; r < 12; r += 4) { const y = m[r + 1], z = m[r + 2]; m[r + 1] = y * c + z * s; m[r + 2] = z * c - y * s; } return this; }
  ry(a) { const m = this.m, c = cos(a), s = sin(a); for (let r = 0; r < 12; r += 4) { const x = m[r], z = m[r + 2]; m[r] = x * c - z * s; m[r + 2] = x * s + z * c; } return this; }
  rz(a) { const m = this.m, c = cos(a), s = sin(a); for (let r = 0; r < 12; r += 4) { const x = m[r], y = m[r + 1]; m[r] = x * c + y * s; m[r + 1] = y * c - x * s; } return this; }
  mul(b) { const o = Stack._t; Aff.mul(o, this.m, b); this.m.set(o); return this; }
  pt(x, y, z, o = [0, 0, 0]) { const m = this.m; o[0] = m[0] * x + m[1] * y + m[2] * z + m[3]; o[1] = m[4] * x + m[5] * y + m[6] * z + m[7]; o[2] = m[8] * x + m[9] * y + m[10] * z + m[11]; return o; }
}
Stack._t = Aff.make();

/* 4×4 column-major, for cameras. */
const M4 = {
  mul(a, b) { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3]; return o; },
  persp(fovY, asp, n, f) { const t = 1 / Math.tan(fovY / 2), o = new Float32Array(16); o[0] = t / asp; o[5] = t; o[10] = (f + n) / (n - f); o[11] = -1; o[14] = 2 * f * n / (n - f); return o; },
  ortho(l, r, b, t, n, f) { const o = new Float32Array(16); o[0] = 2 / (r - l); o[5] = 2 / (t - b); o[10] = -2 / (f - n); o[12] = -(r + l) / (r - l); o[13] = -(t + b) / (t - b); o[14] = -(f + n) / (f - n); o[15] = 1; return o; },
  look(e, c, u = [0, 1, 0]) {
    let zx = e[0] - c[0], zy = e[1] - c[1], zz = e[2] - c[2], l = hypot(zx, zy, zz); zx /= l; zy /= l; zz /= l;
    let xx = u[1] * zz - u[2] * zy, xy = u[2] * zx - u[0] * zz, xz = u[0] * zy - u[1] * zx; l = hypot(xx, xy, xz) || 1; xx /= l; xy /= l; xz /= l;
    const yx = zy * xz - zz * xy, yy = zz * xx - zx * xz, yz = zx * xy - zy * xx;
    return new Float32Array([xx, yx, zx, 0, xy, yy, zy, 0, xz, yz, zz, 0, -(xx * e[0] + xy * e[1] + xz * e[2]), -(yx * e[0] + yy * e[1] + yz * e[2]), -(zx * e[0] + zy * e[1] + zz * e[2]), 1]);
  },
  inv(m) {
    const o = new Float32Array(16), a = m;
    const b00 = a[0] * a[5] - a[1] * a[4], b01 = a[0] * a[6] - a[2] * a[4], b02 = a[0] * a[7] - a[3] * a[4], b03 = a[1] * a[6] - a[2] * a[5], b04 = a[1] * a[7] - a[3] * a[5], b05 = a[2] * a[7] - a[3] * a[6],
      b06 = a[8] * a[13] - a[9] * a[12], b07 = a[8] * a[14] - a[10] * a[12], b08 = a[8] * a[15] - a[11] * a[12], b09 = a[9] * a[14] - a[10] * a[13], b10 = a[9] * a[15] - a[11] * a[13], b11 = a[10] * a[15] - a[11] * a[14];
    const d = 1 / (b00 * b11 - b01 * b10 + b02 * b09 + b03 * b08 - b04 * b07 + b05 * b06);
    o[0] = (a[5] * b11 - a[6] * b10 + a[7] * b09) * d; o[1] = (a[2] * b10 - a[1] * b11 - a[3] * b09) * d; o[2] = (a[13] * b05 - a[14] * b04 + a[15] * b03) * d; o[3] = (a[10] * b04 - a[9] * b05 - a[11] * b03) * d;
    o[4] = (a[6] * b08 - a[4] * b11 - a[7] * b07) * d; o[5] = (a[0] * b11 - a[2] * b08 + a[3] * b07) * d; o[6] = (a[14] * b02 - a[12] * b05 - a[15] * b01) * d; o[7] = (a[8] * b05 - a[10] * b02 + a[11] * b01) * d;
    o[8] = (a[4] * b10 - a[5] * b08 + a[7] * b06) * d; o[9] = (a[1] * b08 - a[0] * b10 - a[3] * b06) * d; o[10] = (a[12] * b04 - a[13] * b02 + a[15] * b00) * d; o[11] = (a[9] * b02 - a[8] * b04 - a[11] * b00) * d;
    o[12] = (a[5] * b07 - a[4] * b09 - a[6] * b06) * d; o[13] = (a[0] * b09 - a[1] * b07 + a[2] * b06) * d; o[14] = (a[13] * b01 - a[12] * b03 - a[14] * b00) * d; o[15] = (a[8] * b03 - a[9] * b01 + a[10] * b00) * d;
    return o;
  },
  vec(m, x, y, z, w = 1) { return [m[0] * x + m[4] * y + m[8] * z + m[12] * w, m[1] * x + m[5] * y + m[9] * z + m[13] * w, m[2] * x + m[6] * y + m[10] * z + m[14] * w, m[3] * x + m[7] * y + m[11] * z + m[15] * w]; },
};

/* Value noise for organic shapes (clouds of lint, creased cloth, leaves). */
const _h3 = (x, y, z) => { let n = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(z, 2147483647 ^ 0x5bd1e995); n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296; };
function noise3(x, y, z) {
  const X = floor(x), Y = floor(y), Z = floor(z); x -= X; y -= Y; z -= Z;
  const u = x * x * (3 - 2 * x), v = y * y * (3 - 2 * y), w = z * z * (3 - 2 * z);
  return lerp(lerp(lerp(_h3(X, Y, Z), _h3(X + 1, Y, Z), u), lerp(_h3(X, Y + 1, Z), _h3(X + 1, Y + 1, Z), u), v), lerp(lerp(_h3(X, Y, Z + 1), _h3(X + 1, Y, Z + 1), u), lerp(_h3(X, Y + 1, Z + 1), _h3(X + 1, Y + 1, Z + 1), u), v), w);
}

/* Tiny pub/sub so systems (audio, UI, achievements) can listen to the game without being wired into it. */
const Bus = { m: {}, on(e, f) { (this.m[e] ||= []).push(f); return f; }, off(e, f) { const a = this.m[e]; if (a) a.splice(a.indexOf(f), 1); }, emit(e, ...a) { const l = this.m[e]; if (l) for (const f of l.slice()) f(...a); } };

const money = n => (n < 0 ? '-$' : '$') + abs(round(n)).toLocaleString('en-US');
const $ = (s, r = document) => r.querySelector(s);
const el = (html) => { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; };
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
