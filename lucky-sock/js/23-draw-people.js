'use strict';
/* ───────────────────────── Posing and drawing people ───────────────────────── */
const faceCode = (e, m) => e + m * 64, lookCode = (lx = 0, ly = 0) => round(clamp(lx, -1, 1) * 127 + 128) + 256 * round(clamp(ly, -1, 1) * 127 + 128);
const BLINKS = { [EYE.open]: EYE.blink, [EYE.lash]: EYE.lashBlink, [EYE.led]: EYE.ledBlink, [EYE.alien]: EYE.alienBlink, [EYE.tall]: EYE.blink, [EYE.vamp]: EYE.blink, [EYE.bead]: EYE.blink };

/* A pose is a handful of numbers that ease toward targets; nothing is keyframed. */
class Pose {
  constructor() { Object.assign(this, { ph: rnd() * TAU, wk: 0, sit: 0, carry: 0, up: 0, cross: 0, work: 0, phone: 0, lean: 0, tilt: 0, hy: 0, hp: 0, hop: 0, sq: 1, t: rnd() * 20, bl: rnd() * 4, lx: 0, ly: 0, eyes: EYE.open, mouth: MOUTH.smile, talk: 0, shock: 0, tx: 0 }); this.g = { wk: 0, sit: 0, carry: 0, up: 0, cross: 0, work: 0, phone: 0, lean: 0, tilt: 0, hy: 0, hp: 0, lx: 0, ly: 0 }; }
  step(dt, speed = 0) {
    const g = this.g; this.t += dt; g.wk = clamp(speed / 1.6); for (const k of ['wk', 'sit', 'carry', 'up', 'cross', 'work', 'phone']) this[k] = damp(this[k], g[k], k === 'wk' ? 14 : 10, dt); for (const k of ['lean', 'tilt', 'hy', 'hp', 'lx', 'ly']) this[k] = damp(this[k], g[k], 7, dt);
    this.ph += dt * (3.6 + speed * 2.75) * (speed > .05 ? 1 : 0); this.hop = max(0, this.hop - dt); this.talk = max(0, this.talk - dt); this.shock = max(0, this.shock - dt); this.bl -= dt; if (this.bl < -.13) this.bl = rnd.range(1.6, 5.2);
    if (rnd.chance(dt * .35)) this.tx = rnd.range(-1, 1);
  }
}
const _p = [0, 1, 2, 3, 4, 5, 6, 7].map(() => [0, 0, 0]);
function drawPerson(T, L, p, hi) {
  const fl = R.pen.f | (hi ? F.MASK : 0), sc = L.scale || 1, W = p.wk, S0 = p.sit * (1 - W), t = p.t; const ph = p.ph, idle = (1 - W) * (1 - S0);
  const hopY = p.hop > 0 ? abs(sin(p.hop * 9)) * .2 * min(1, p.hop * 2) : 0; T.push().s(sc); if (L.float) T.t(0, .12 + sin(t * 1.8) * .05, 0);
  const bob = abs(sin(ph)) * .035 * W + sin(t * 1.9) * .006 * idle, hipY = lerp(.345, .5, S0) + bob + hopY, sway = sin(ph) * .05 * W; const lean = p.lean + W * .1 - S0 * .04;
  if (L.special === 'ghost') { T.t(0, .98 + hopY, 0).rx(lean * 1.5).rz(sin(t * 1.3) * .05).ry(p.hy * .4); R.put(MESH.ghost, T.m, C(L.skin), 0, faceCode(p.bl < 0 ? EYE.blink : p.eyesNow ?? EYE.hollow, p.mouthNow ?? MOUTH.oh), lookCode(p.lx + p.tx * .4, p.ly), 0, fl); for (const s of [-1, 1]) { const a = T.pt(s * .27, -.2, .1, _p[0]), b = T.pt(s * .4, -.2 + p.up * .2, .22, _p[1]), c = T.pt(s * lerp(.38, .22, p.carry), lerp(-.32, -.36, p.carry) + p.up * .6, .34, _p[2]); R.limb(R.limbMesh, a, .075, b, .06, c, .045, C(L.skin), 0, 2, 0, fl); } T.pop(); return; }
  /* legs */
  if (!L.noLegs) for (const s of [-1, 1]) {
    const f = ph + (s > 0 ? PI : 0), lift = max(0, sin(f)) * .11 * W, fz = -cos(f) * .19 * W, hx = s * .088 * (L.wide || 1);
    const ax = hx * 1.12, ay = lerp(.075 + lift, .075 + hopY * .7, S0) + (idle ? hopY * .8 : 0), az = lerp(fz, .3, S0);
    const a = T.pt(hx, hipY + .02, 0, _p[0]), b = T.pt(hx * 1.1, lerp((hipY + ay) / 2 + .01, hipY + .1, S0), lerp(fz * .5 + .05 + lift * .7, .34, S0), _p[1]), c = T.pt(ax, ay, az, _p[2]);
    R.limb(R.limbMesh, a, .071 * sc * (L.wide || 1), b, .062 * sc, c, .05 * sc, C(L.legs), L.shorts ? packHex(L.skin) : 0, L.shorts || 2, L.legStripe || 0, fl);
    T.push().t(ax, ay - .075, az).ry(s * .13).rx(lift * 3 - max(0, -sin(f)) * 0).s(.92); R.put(MESH[L.boots ? 'boot' : 'shoe'], T.m, C(L.shoe), 1, 0, 0, 0, fl); T.pop();
  }
  /* body */
  T.t(sway * .25, hipY, S0 * -.02).rx(lean).ry(-cos(ph) * .1 * W).rz(sway * .35 + p.tilt * .3);
  const br = 1 + sin(t * 1.9) * .012; T.push().s((L.wide || 1) * br, 1 / br, (L.wide || 1) * br); R.put(MESH[L.body || 'torso'], T.m, C(L.top), 1, packHex(L.top2 || L.top), L.pat || 0, 0, fl); if (L.apron) { R.put(MESH.apron, T.m, C(L.apron), 1, 0, 0, 0, fl); T.push().t(0, .16, .222).rx(-.1); R.put(MESH.badge, T.m); T.pop(); } if (L.cape) { T.push().rx(-W * .35 - sin(t * 2.2) * .03 * (1 + W)); R.put(MESH.cape, T.m, C(L.cape), 1, 0, 0, 0, fl); T.pop(); } T.pop();
  /* arms: blend between hanging/swinging, carrying, waving, crossing, working and holding a phone */
  for (const s of [-1, 1]) {
    const f = ph + (s > 0 ? 0 : PI), wd = L.wide || 1, sx = s * .165 * wd, sy = .3; let hx = s * .255 * wd, hy = .0, hz = .03 - cos(f) * .2 * W, ex = s * .27 * wd, ey = .14, ez = -.03 - cos(f) * .07 * W; if (S0 > .01) { hx = lerp(hx, s * .1, S0); hy = lerp(hy, .06, S0); hz = lerp(hz, .24, S0); ez = lerp(ez, .08, S0); }
    const mix = (k, a, b, c, d, e, g) => { if (k < .01) return; hx = lerp(hx, a, k); hy = lerp(hy, b, k); hz = lerp(hz, c, k); ex = lerp(ex, d, k); ey = lerp(ey, e, k); ez = lerp(ez, g, k); };
    mix(p.cross, s * -.07, .19 + s * .02, .2, s * .26, .16, .12); mix(p.phone * (s > 0 ? 1 : .2), s * .08, .3, .26, s * .23, .12, .14); mix(p.carry, s * .25, .15, .31, s * .28, .12, .08); mix(p.work, s * (.13 + sin(t * 13 + s) * .03), .2 + sin(t * 13 + s * 1.6) * .07, .32, s * .28, .16, .1);
    const up = clamp(p.up - (s > 0 && p.up < 1.01 ? 0 : p.wave ? 1 : 0)); mix(up, s * (.3 + sin(t * 11) * .07), .72, .06, s * .36, .42, 0);
    const a = T.pt(sx, sy, 0, _p[0]), b = T.pt(ex, ey, ez, _p[1]), c = T.pt(hx, hy, hz, _p[2]); R.limb(R.limbMesh, a, .057 * sc * wd, b, .05 * sc, c, .04 * sc, C(L.sleeve === 0 ? L.skin : L.armCol || L.top), packHex(L.skin), L.sleeve ?? .5, L.pat === 1 ? 40 : 0, fl);
    T.push().t(hx, hy, hz).ry(s * -.4).rx(-1 * p.carry); R.put(s < 0 ? MESH.handL : MESH.hand, T.m, C(L.glove || L.skin), 1, 0, 0, 0, fl); T.pop();
    if (s > 0 && p.phone > .5) { T.push().t(.07, .34, .29).rx(-.5).s(1); R.put(MESH.phone, T.m); T.pop(); }
  }
  /* head */
  const eyes = p.shock > 0 ? EYE.wow : p.eyesNow ?? L.eyes ?? EYE.open, blink = p.bl < 0 && BLINKS[eyes] !== undefined, mouth = p.talk > 0 ? (sin(t * 21) > 0 ? MOUTH.talk : MOUTH.talk2) : p.shock > 0 ? MOUTH.oh : p.mouthNow ?? L.mouth ?? MOUTH.smile;
  T.push().t(0, L.neck || .585, .01).ry(p.hy + p.tx * .12 * idle).rx(p.hp - lean * .6 + sin(t * 1.9 + 1) * .012).rz(p.tilt + sin(ph) * .035 * W).s(L.head || 1);
  R.put(MESH[L.headMesh || 'head'], T.m, C(L.skin), L.blush ?? 1, faceCode(blink ? BLINKS[eyes] : eyes, mouth), lookCode(p.lx + p.tx * .5 * idle, p.ly), 0, fl);
  if (L.hair) R.put(MESH[HAIRS[L.hair]], T.m, C(L.hairCol), 1, 0, 0, 0, fl); if (L.acc) for (const [m, c] of L.acc) R.put(MESH[m], T.m, c ? C(c) : COLS.white, 1, 0, 0, 0, fl); if (L.visor) R.put(MESH.visor, T.m, COLS.white, 1, 0, 0, 0, F.TRANS);
  T.pop(); T.pop();
}

/* Lint, resident cat. mode: walk 0..1, sleep 0..1, sit 0..1 */
function drawCat(T, c, hi) {
  const fl = R.pen.f | (hi ? F.MASK : 0), col = C('#aab0bd'), W = c.wk, sl = c.sleep, st = c.sit * (1 - sl), t = c.t, ph = c.ph; T.push(); const y = lerp(.21, .115, sl) + abs(sin(ph)) * .012 * W; const br = 1 + sin(t * (sl > .5 ? 1.6 : 2.6)) * .025;
  T.push().t(0, y - st * .015, 0).rx(-st * .75); T.s(1 + sl * .12, br * (1 - sl * .06), 1); R.put(MESH.catBody, T.m, col, 1, 0, 0, 0, fl); T.pop();
  for (const s of [-1, 1]) for (const fr of [1, -1]) { const f = ph + (s * fr > 0 ? PI : 0), z = (fr > 0 ? .13 : -.17) * (1 - st * .35) - cos(f) * .06 * W, li = max(0, sin(f)) * .04 * W; const a = T.pt(s * .07, y - .03 + (fr > 0 ? st * .1 : 0), (fr > 0 ? .1 : -.16), _p[0]), b = T.pt(s * .08, y * .5 + .02, z + .015, _p[1]), e = T.pt(s * (.07 + sl * .04), .035 + li, z + sl * .06, _p[2]); R.limb(R.limbMesh, a, .042, b, .034, e, .034, col, packHex('#ffffff'), .78, 0, fl); }
  { const a = T.pt(0, y + .02 - st * .09, -.25, _p[0]), sw = sin(t * 1.7) * .12, b = T.pt(lerp(sw, .24, sl), lerp(y + .2, .06, sl), lerp(-.44, -.36, sl), _p[1]), e = T.pt(lerp(sw * 1.6, .22, sl), lerp(y + .3, .06, sl), lerp(-.32, .05, sl), _p[2]); R.limb(R.limbMesh, a, .032, b, .032, e, .026, col, packHex('#ffffff'), .82, 0, fl); }
  T.push().t(lerp(0, .06, sl), lerp(y + .115 + st * .11, .12, sl), lerp(.25 - st * .07, .2, sl)).ry(c.hy * (1 - sl) + sl * .5).rx(sl * .35 + sin(t * 2) * .02).rz(sl * .15); R.put(MESH.catHead, T.m, col, 1, 0, 0, 0, fl); R.put(MESH[sl > .5 || c.bl < 0 ? 'catBlink' : 'catFace'], T.m); T.pop(); T.pop();
}
function drawLintling(T, l, hi) {
  const fl = R.pen.f | (hi ? F.MASK : 0), h = abs(sin(l.ph)); T.push().t(0, .14 + h * .13, 0); const q = 1 + (h - .5) * .24; T.s(l.s / sqrt(q), l.s * q, l.s / sqrt(q)).rz(sin(l.ph) * .16); R.put(MESH.lintling, T.m, C(l.col), 1, 0, 0, 0, fl); R.put(MESH.lintFace, T.m); if (l.sock) { T.push().t(0, .2, -.02).rz(PI / 2).rx(.2).s(.17); R.put(MESH.sock, T.m, C(l.sock), 0); T.pop(); } T.pop();
  for (const s of [-1, 1]) { const f = l.ph + s, a = T.pt(s * .05 * l.s, .1 + h * .1, 0, _p[0]), b = T.pt(s * .07 * l.s, .05 + h * .06, .03, _p[1]), c = T.pt(s * .06 * l.s, .015 + max(0, sin(f)) * .04, .02 + cos(f) * .04, _p[2]); R.limb(R.limbMesh, a, .012, b, .012, c, .02, C('#2a2f3a'), 0, 2, 0, fl); }
}
