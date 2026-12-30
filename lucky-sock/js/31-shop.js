'use strict';
/* ───────────────────────── The shop floor: what stands where, and how to walk around it ───────────────────────── */
ITEMS.counter = { k: 'counter', n: 'The counter', kind: 'counter', w: 3, d: 1, layer: 'floor', fixed: 1, tint: '#2f8f8a', vibe: 0, day: 99, t: 'Dot sanded it herself.' };
let _uid = 1;
const WALLY = 1.66;

const Shop = {
  items: [], W: 10, D: 8, block: null, vibe: 0, vibeLv: 0,

  size(k, rot = 0) { const i = ITEMS[k]; return rot % 2 ? [i.d, i.w] : [i.w, i.d]; },
  /* world position of an item, and of a point in its own frame (local +z is its front) */
  pos(it) {
    const I = ITEMS[it.k]; if (I.layer === 'wall') { const u = it.x + I.w / 2, y = I.high ? 2.18 : I.neon ? 1.72 : WALLY; return it.wall === 'l' ? [.02, y, -u, PI / 2] : it.wall === 'r' ? [this.W - .02, y, -u, -PI / 2] : [u, y, -this.D + .02, 0]; }
    const [w, d] = this.size(it.k, it.rot); return [it.x + w / 2, I.layer === 'hang' ? (it.k === 'ufo' ? 1.75 : 2.15) : 0, -(it.r + d / 2), it.rot * PI / 2];
  },
  local(it, lx, lz) { const [x, , z, a] = this.pos(it), c = cos(a), s = sin(a); return [x + lx * c + lz * s, z - lx * s + lz * c]; },

  make(k, x, r, rot = 0, tint, extra) {
    const I = ITEMS[k], it = { id: _uid++, k, x, r, rot, tint: tint ?? I.tint ?? '#ffffff', ...extra }; this.runtime(it); return it;
  },
  /* live parts that are never saved */
  runtime(it) {
    const I = ITEMS[it.k]; it.I = I; it.pop = 0; it.hot = 0;
    if (I.kind === 'washer' || I.kind === 'dryer') { const M = MK[it.k]; it.wear ??= I.kind === 'washer' && it.k === 'washOld' ? .3 : 0; it.lint ??= 0; it.jam = 0; it.coins ??= 0; it.s = { t: rnd() * 9, shake: 0, led: -1, dig: 2, col: C(it.tint), ring: null, d: M.doors.map((q, i) => ({ i, st: 'idle', t: 0, dur: 1, load: null, drum: new Drum(M.drum ? .415 : .285), run: 0, level: 0, suds: 0, slosh: 0, open: .0, glow: .35, water: C('#8fc4e0') })) }; }
    if (I.kind === 'shelf') it.slots = Array(I.cap).fill(null);
    if (I.kind === 'seat') it.sit = Array(I.seats).fill(null);
    if (it.k === 'fish') it.f = [0, 1, 2].map(i => ({ a: i * 2.1, s: rnd.range(.5, .9), y: .2 + i * .13 }));
  },
  data(it) { const { id, k, x, r, rot, tint, wall, wear, lint } = it, o = { k, x, r, rot, tint }; if (wall) o.wall = wall; if (wear) o.wear = +wear.toFixed(3); if (lint) o.lint = +lint.toFixed(3); return o; },
  load(list, W) { this.W = W; this.items = list.map(d => this.make(d.k, d.x, d.r, d.rot || 0, d.tint, { wall: d.wall, wear: d.wear, lint: d.lint })); this.nav(); },
  find(f) { return this.items.filter(f); },
  has(k) { return this.items.some(i => i.k === k); },

  cells(it, out = []) { const [w, d] = this.size(it.k, it.rot); for (let i = 0; i < w; i++) for (let j = 0; j < d; j++) out.push([it.x + i, it.r + j]); return out; },
  /* tiles that must stay open: the doorway and the queue */
  keep(x, r) { return r === 0 && x >= 1 && x <= 8 || r === 1 && (x === 2 || x === 3); },

  nav(items = this.items) {
    const W = this.W, D = this.D, b = new Uint8Array(W * D); for (const it of items) if (ITEMS[it.k].layer === 'floor') for (const [x, r] of this.cells(it)) if (x >= 0 && x < W && r >= 0 && r < D) b[r * W + x] = 1; if (items === this.items) { this.block = b; this.mood(); } return b;
  },
  mood() { const seen = {}; let v = 0; for (const it of this.items) { const n = seen[it.k] = (seen[it.k] || 0) + 1; v += ITEMS[it.k].vibe / n; } v += (1 - World.dirt) * 18; this.vibe = round(v); let l = 0; while (l < VIBES.length - 1 && v >= VIBES[l + 1][1]) l++; this.vibeLv = l; this.vibeF = l + (l < VIBES.length - 1 ? inv(VIBES[l][1], VIBES[l + 1][1], v) : 0); },
  solid(x, z, b = this.block) { const i = floor(x), r = floor(-z); return i < 0 || r < 0 || i >= this.W || r >= this.D || !!b[r * this.W + i]; },
  free(x, z, rad = .2) { return !(this.solid(x - rad, z - rad) || this.solid(x + rad, z - rad) || this.solid(x - rad, z + rad) || this.solid(x + rad, z + rad)); },
  clear(ax, az, bx, bz, rad = .2) { const l = hypot(bx - ax, bz - az), n = ceil(l / .14); for (let i = 1; i < n; i++) { const t = i / n; if (!this.free(lerp(ax, bx, t), lerp(az, bz, t), rad)) return false; } return true; },

  /* A* on half-tiles, then pulled tight */
  path(ax, az, bx, bz) {
    const W = this.W * 2, D = this.D * 2, node = (x, z) => { let i = clamp(floor(x * 2), 0, W - 1), j = clamp(floor(-z * 2), 0, D - 1); if (!this.solid(i / 2 + .25, -j / 2 - .25)) return j * W + i; let best = -1, bd = 1e9; for (let r = 1; r < 6 && best < 0; r++) for (let dj = -r; dj <= r; dj++) for (let di = -r; di <= r; di++) { const a = i + di, c = j + dj; if (a < 0 || c < 0 || a >= W || c >= D || this.solid(a / 2 + .25, -c / 2 - .25)) continue; const d = hypot(a / 2 + .25 - x, -c / 2 - .25 - z); if (d < bd) { bd = d; best = c * W + a; } } return best; };
    const s = node(ax, az), e = node(bx, bz); if (s < 0 || e < 0) return null; if (this.clear(ax, az, bx, bz) && this.free(bx, bz, .12)) return [[bx, bz]];
    const g = new Float32Array(W * D).fill(1e9), from = new Int32Array(W * D).fill(-1), ei = e % W, ej = floor(e / W), open = [[0, s]], done = new Uint8Array(W * D); g[s] = 0; const h = n => { const dx = abs(n % W - ei), dz = abs(floor(n / W) - ej); return max(dx, dz) + .414 * min(dx, dz); };
    while (open.length) {
      let k = 0; for (let i = 1; i < open.length; i++) if (open[i][0] < open[k][0]) k = i; const [, n] = open[k]; open[k] = open[open.length - 1]; open.pop(); if (done[n]) continue; done[n] = 1; if (n === e) break; const i = n % W, j = floor(n / W);
      for (let dj = -1; dj <= 1; dj++) for (let di = -1; di <= 1; di++) { if (!di && !dj) continue; const a = i + di, c = j + dj; if (a < 0 || c < 0 || a >= W || c >= D) continue; const m = c * W + a; if (done[m] || this.solid(a / 2 + .25, -c / 2 - .25)) continue; if (di && dj && (this.solid(a / 2 + .25, -j / 2 - .25) || this.solid(i / 2 + .25, -c / 2 - .25))) continue; const q = g[n] + (di && dj ? 1.414 : 1); if (q < g[m]) { g[m] = q; from[m] = n; open.push([q + h(m), m]); } }
    }
    if (e !== s && from[e] < 0) return null; const pts = []; for (let n = e; n >= 0; n = from[n]) pts.push([(n % W) / 2 + .25, -floor(n / W) / 2 - .25]); pts.reverse(); if (this.free(bx, bz, .1) || dist2(bx, bz, ...pts[pts.length - 1]) < .8) pts.push([bx, bz]);
    const out = []; let cx = ax, cz = az, i = 0; while (i < pts.length) { let j = i; for (let k = pts.length - 1; k > i; k--) if (this.clear(cx, cz, pts[k][0], pts[k][1])) { j = k; break; } out.push(pts[j]); [cx, cz] = pts[j]; i = j + 1; } return out;
  },

  /* where to stand to use something: [x, z, facing] */
  access(it) {
    const I = ITEMS[it.k], pts = [], add = (lx, lz) => { const [x, z] = this.local(it, lx, lz), [cx, , cz] = this.pos(it), [fx, fz] = I.kind === 'counter' ? [x, cz] : I.w > 1 ? this.local(it, lx, 0) : [cx, cz]; pts.push([x, z, atan2(fx - x, fz - z), pen]); }; let pen = 0;
    if (it.k === 'fuse') { pts.push([.5, -2.5, -PI / 2]); return pts; } if (I.layer === 'wall') { const [x, , z, a] = this.pos(it); pts.push([x + sin(a) * .5, z + cos(a) * .5, a + PI]); return pts; }
    if (I.kind === 'counter') { add(-1, -.86); add(0, -.86); add(1, -.86); add(-1.86, 0); add(1.86, 0); } else if (I.acc === 'both') { add(-.45, .86); add(.45, .86); add(-.45, -.86); add(.45, -.86); } else if (I.kind === 'decor') { add(0, I.d / 2 + .34); add(I.w / 2 + .34, 0); add(-I.w / 2 - .34, 0); add(0, -I.d / 2 - .34); } else { add(0, I.d / 2 + .36); if (I.w > 1) { pen = 1.2; add(-.5, I.d / 2 + .36); add(.5, I.d / 2 + .36); } } return pts;
  },
  nearest(it, x, z) { let best = null, bd = 1e9; for (const p of this.access(it)) { if (!this.free(p[0], p[1], .1)) continue; const q = this.path(x, z, p[0], p[1]); if (!q) continue; let d = p[3] || 0, a = x, b = z; for (const [u, v] of q) { d += hypot(u - a, v - b); a = u; b = v; } if (d < bd) { bd = d; best = { p, q, d }; } } return best; },

  /* may this go here? returns '' or the reason why not */
  why(k, x, r, rot, wall, skip) {
    const I = ITEMS[k], W = this.W, D = this.D, others = this.items.filter(i => i !== skip);
    if (I.layer === 'wall') { const n = wall === 'b' ? W : D; if (x < (wall === 'b' ? 0 : 1) || x + I.w > n) return 'No wall there'; for (const o of others) { const J = ITEMS[o.k]; if (J.layer === 'wall' && o.wall === wall && !J.high === !I.high && o.x < x + I.w && o.x + J.w > x) return 'Something hangs there already'; } if (wall === 'l' && !I.high && x <= 2 && x + I.w > 2) return 'That\u2019s the fuse box'; return ''; }
    const [w, d] = this.size(k, rot); if (x < 0 || r < 0 || x + w > W || r + d > D) return 'Outside the shop'; const lay = o => ITEMS[o.k].layer; for (const o of others) if (lay(o) === I.layer) { const [ow, od] = this.size(o.k, o.rot); if (o.x < x + w && o.x + ow > x && o.r < r + d && o.r + od > r) return 'Something is in the way'; }
    if (I.layer !== 'floor') return ''; for (let i = 0; i < w; i++) for (let j = 0; j < d; j++) if (this.keep(x + i, r + j)) return 'Keep the queue clear';
    const probe = { k, x, r, rot, I }, all = [...others, probe], b = this.nav(all), seen = new Uint8Array(W * D), st = [[2, 0]]; seen[2] = 1; while (st.length) { const [a, c] = st.pop(); for (const [p, q] of [[a + 1, c], [a - 1, c], [a, c + 1], [a, c - 1]]) if (p >= 0 && q >= 0 && p < W && q < D && !b[q * W + p] && !seen[q * W + p]) { seen[q * W + p] = 1; st.push([p, q]); } }
    const at = (px, pz) => { const a = floor(px), c = floor(-pz); return a >= 0 && c >= 0 && a < W && c < D && seen[c * W + a]; }, ok = (px, pz) => at(px - .12, pz - .12) && at(px + .12, pz - .12) && at(px - .12, pz + .12) && at(px + .12, pz + .12); for (const o of all) { const J = ITEMS[o.k]; if (J.layer !== 'floor' || J.kind === 'decor') continue; if (!this.access(o).some(p => ok(p[0], p[1]))) return o === probe ? 'Nobody could reach it there' : `That would box in the ${J.n.toLowerCase()}`; if (J.kind === 'counter' && !ok(6.5, -2.5)) return 'You need to get behind the counter'; } return '';
  },
};

/* the tired little shop Dot leaves you */
const FIRST_SHOP = [
  { k: 'counter', x: 5, r: 1 }, { k: 'washOld', x: 1, r: 7 }, { k: 'washOld', x: 2, r: 7, tint: '#8fb7ad' }, { k: 'dryOld', x: 4, r: 7 }, { k: 'foldTable', x: 4, r: 4, tint: '#e9d9b0' }, { k: 'chairs', x: 0, r: 3, rot: 1 }, { k: 'trash', x: 9, r: 1 }, { k: 'plantS', x: 9, r: 7, tint: '#b8674a' }, { k: 'poster0', x: 0, r: 0, wall: 'b' },
];

/* ── someone who walks ── */
class Walker {
  constructor(look, x, z, a = 0) { this.look = look; this.x = x; this.z = z; this.a = a; this.p = new Pose(); this.v = 1.7; this.sp = 0; this.path = null; this.face = null; this.ox = this.oz = 0; this.scale = 1; }
  go(x, z, face = null, direct = false) { this.face = face; if (hypot(x - this.x, z - this.z) < .04) { this.path = null; return true; } const p = direct ? [[x, z]] : Shop.path(this.x, this.z, x, z); this.path = p; this.pi = 0; return !!p; }
  route(pts, face = null) { this.face = face; this.path = pts; this.pi = 0; }
  stop() { this.path = null; this.sp = 0; }
  get there() { return !this.path; }
  step(dt, k = 1) {
    let want = 0; if (this.path) { let left = this.v * k * dt; want = this.v * k; while (left > 0 && this.path) { const [tx, tz] = this.path[this.pi], dx = tx - this.x, dz = tz - this.z, d = hypot(dx, dz); if (d > .02) this.a = dampAng(this.a, atan2(dx, dz), 13, dt); if (d <= left) { this.x = tx; this.z = tz; left -= d; if (++this.pi >= this.path.length) this.path = null; } else { this.x += dx / d * left; this.z += dz / d * left; left = 0; } } } else if (this.face !== null) this.a = dampAng(this.a, this.face, 10, dt);
    this.sp = damp(this.sp, want, 16, dt); this.p.step(dt, this.sp);
  }
}
/* tiny scripts: people are generators that yield once a tick */
function* pause(t) { while (t > 0) t -= yield; }
function* walk(p, x, z, face = null, direct = false) { p.go(x, z, face, direct); while (p.path) yield; }
