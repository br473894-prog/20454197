'use strict';
/* ───────────────────────── What happens behind the glass ─────────────────────────
   Every load is a handful of soft discs in a turning drum: gravity, wall grip, and each other. At wash speed they climb
   the wall, let go past the side and flop; at spin speed they pin themselves to the rim, just like the real thing.   */
const LUMPS = ['lump0', 'lump1', 'lump2', 'lump3'];
class Drum {
  constructor(rad = .285) { this.R = rad; this.it = []; this.a = 0; this.w = 0; }
  add(col, k = rnd.pick(LUMPS), r) { const R0 = this.R; r = r || R0 * rnd.range(.27, .36); this.it.push({ x: rnd.range(-.3, .3) * R0, y: rnd.range(-.1, .4) * R0, vx: 0, vy: 0, r, z: rnd.range(-.24, -.06), rot: rnd() * TAU, sp: 0, tilt: rnd.range(-.7, .7), col, k }); return this; }
  clear() { this.it.length = 0; }
  step(dt, target, wet = 0) {
    this.w += (target - this.w) * (1 - exp(-2.6 * dt)); const it = this.it, n = 2, h = min(dt, .04) / n, R0 = this.R;
    for (let s = 0; s < n; s++) {
      this.a += this.w * h;
      for (const p of it) { p.vy -= (9.8 - wet * 3) * h; const dr = 1 - (.25 + wet * 2.2) * h; p.vx *= dr; p.vy *= dr; p.x += p.vx * h; p.y += p.vy * h; }
      for (let i = 0; i < it.length; i++) for (let j = i + 1; j < it.length; j++) { const a = it[i], b = it[j], dx = b.x - a.x, dy = b.y - a.y, m = (a.r + b.r) * .84, l = hypot(dx, dy) || 1e-4; if (l < m) { const k = (m - l) * .5, nx = dx / l, ny = dy / l; a.x -= nx * k; a.y -= ny * k; b.x += nx * k; b.y += ny * k; const v = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny; if (v < 0) { a.vx += nx * v * .5; a.vy += ny * v * .5; b.vx -= nx * v * .5; b.vy -= ny * v * .5; } const t = ((b.vx - a.vx) * -ny + (b.vy - a.vy) * nx) * .06; a.vx += -ny * t; a.vy += nx * t; b.vx -= -ny * t; b.vy -= nx * t; } }
      for (const p of it) { const l = hypot(p.x, p.y), lim = R0 - p.r * .92; if (l > lim) { const nx = p.x / l, ny = p.y / l; p.x = nx * lim; p.y = ny * lim; const vn = p.vx * nx + p.vy * ny; if (vn > 0) { p.vx -= vn * 1.12 * nx; p.vy -= vn * 1.12 * ny; } const vt = p.vx * -ny + p.vy * nx, g = 1 - exp(-22 * h), dv = (this.w * lim - vt) * g; p.vx += -ny * dv; p.vy += nx * dv; p.sp += (this.w - p.sp) * g; } else p.sp *= 1 - .8 * h; p.rot += p.sp * h; }
    }
  }
}

const COLS = { drumCool: C('#dfeaf2'), drumWarm: C('#ffb878'), white: C('#ffffff') };
/* Draw one machine at the current transform. s = live state (see Machine in the game code). */
function drawMachine(T, kind, s, hi) {
  const k = MK[kind], fz = k.d / 2, sh = s.shake || 0; T.push(); if (sh) T.t(sin(s.t * 61) * .006 * sh, abs(sin(s.t * 47)) * .008 * sh, 0).rz(sin(s.t * 53) * .007 * sh);
  const body = s.col || COLS.white, D = k.drum, fl = R.pen.f | (hi ? F.MASK : 0), inn = R.pen.f & F.MAIN; R.put(MESH[kind], T.m, body, 1, s.led ?? -1, s.dig || 2, 0, fl);
  k.doors.forEach((dr, i) => {
    const u = s.d[i]; T.push().t(dr.x, dr.y, fz - .02); const on = u.run ? 1 : 0, warm = k.dry ? COLS.drumWarm : COLS.drumCool;
    T.push().rz(u.drum.a); R.put(MESH['drum' + D], T.m, warm, on ? (k.dry ? .95 : .42) : .10, 0, 0, 0, inn); T.pop();
    for (const p of u.drum.it) { T.push().t(p.x, p.y, p.z - (D ? .06 : 0)).rz(p.rot).rx(p.tilt).s(p.r * .95); R.put(MESH[p.k], T.m, p.col, on ? .34 : .10, 0, 0, 0, inn); T.pop(); }
    if (u.level > .01) { T.push().t(0, 0, .03); R.put(MESH['water' + D], T.m, u.water || COLS.drumCool, u.suds || 0, lerp(-1.1, -.05, u.level), u.slosh || 0, 0, F.TRANS); T.pop(); }
    const O = dr.R + .07; T.push().t(-O, 0, .03).ry(-(u.open || 0) * 2.15); R.put(MESH[k.door], T.m, s.ring || body, u.glow ?? 1, 0, 0, 0, fl); R.put(MESH['glass' + D], T.m, COLS.white, 1, 0, 0, 0, F.TRANS); T.pop();
    T.pop();
  }); T.pop();
}
