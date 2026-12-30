'use strict';
/* ───────────────────────── World: light through the day, the camera, and everything outside the door ───────────────────────── */
const DAYLIGHT = [
  /* hour, azimuth°, elevation°, key outside, key inside, sky out, ground out, sky in, ground in, night, horizon, zenith, exposure */
  [7, 74, 34, [1.35, .98, .72], [1.15, .92, .74], [.30, .34, .46], [.17, .15, .15], [.34, .36, .44], [.23, .19, .17], .15, [1.0, .72, .55], [.30, .46, .72], .95],
  [9.5, 52, 47, [1.85, 1.62, 1.3], [1.62, 1.44, 1.2], [.33, .41, .55], [.2, .18, .17], [.35, .4, .5], [.25, .21, .19], 0, [.72, .82, .92], [.22, .46, .80], .93],
  [13, 14, 58, [1.95, 1.78, 1.5], [1.72, 1.58, 1.34], [.35, .43, .56], [.21, .2, .18], [.35, .41, .5], [.25, .22, .2], 0, [.70, .84, .95], [.18, .44, .82], .92],
  [16.5, -46, 46, [1.95, 1.5, 1.02], [1.7, 1.36, .98], [.35, .39, .5], [.21, .18, .16], [.36, .38, .45], [.26, .21, .18], 0, [.92, .80, .68], [.26, .45, .74], .93],
  [18.4, -66, 37, [1.75, .92, .45], [1.4, .82, .48], [.30, .27, .40], [.17, .12, .12], [.36, .30, .36], [.24, .17, .15], .25, [1.15, .52, .32], [.30, .26, .52], .98],
  [19.3, -66, 37, [.18, .12, .16], [.14, .1, .1], [.15, .14, .26], [.08, .06, .09], [.36, .29, .34], [.22, .16, .16], .8, [.62, .26, .36], [.10, .10, .27], 1.04],
  [19.4, 20, 74, [.05, .06, .1], [.14, .12, .1], [.13, .13, .25], [.07, .06, .09], [.36, .29, .34], [.22, .16, .16], .85, [.52, .23, .36], [.09, .09, .25], 1.05],
  [20.4, 20, 74, [.12, .15, .28], [.78, .66, .52], [.08, .09, .2], [.05, .045, .07], [.33, .27, .33], [.2, .15, .15], 1, [.17, .12, .28], [.025, .035, .11], 1.08],
  [26, 20, 74, [.12, .15, .28], [.78, .66, .52], [.07, .08, .18], [.045, .04, .06], [.33, .27, .33], [.2, .15, .15], 1, [.13, .10, .25], [.02, .03, .10], 1.08],
];
function daylight(h, rain = 0) {
  let i = 0; while (i < DAYLIGHT.length - 2 && h > DAYLIGHT[i + 1][0]) i++; const a = DAYLIGHT[i], b = DAYLIGHT[i + 1], t = inv(a[0], b[0], h), v = (k) => a[k].map((x, j) => lerp(x, b[k][j], t)), s = k => lerp(a[k], b[k], t);
  const az = s(1) * PI / 180, el = s(2) * PI / 180, L = { sun: [cos(el) * sin(az), sin(el), cos(el) * cos(az)], keyO: v(3), keyI: v(4), skyO: v(5), gndO: v(6), skyI: v(7), gndI: v(8), night: s(9), lo: v(10), hi: v(11), exp: s(12) };
  if (rain) { const g = (c, k, m) => { const l = (c[0] + c[1] + c[2]) / 3; return c.map((x, j) => lerp(x, l * [.86, .98, 1.16][j] * m, k * rain)); }; L.keyO = g(L.keyO, .85, .34); L.keyI = g(L.keyI, .6, .62); L.skyO = g(L.skyO, .8, .82); L.lo = g(L.lo, .85, .5); L.hi = g(L.hi, .85, .55); }
  return L;
}

const World = {
  hour: 9, rain: 0, wet: 0, lift: 0, name: 'LUCKY SOCK', nameCol: '#ff5a7d', subCol: '#5fe3ff', power: 1, t: 0, cars: [], walkers: [], birds: [], carT: 2, walkT: 0, floor: { style: ID.CHECK, a: '#efe6d2', b: '#7fb0a8', rough: .3, refl: .38 }, wall: { up: ID.NONE, a: '#dfe5cf', b: '#d2d9bf', c: '#8fbcae', low: ID.SUBWAY }, awn: '#ef5a3c', trimCol: '#ef5a3c', dirt: .8, L: null, flick: [], lights: [], bolt: 0,
  cam: { mode: 'title', x: 5, z: -3.4, dist: 20, yaw: 0, pitch: .78, fov: .49, zoom: 1, panX: 0, panZ: 0, k: 1, shake: 0, eye: [0, 0, 0], at: [0, 0, 0] },

  statueAt() { return [ROOM.W - 3.2, .82]; },
  light(x, y, z, r, c, k = 1, pri = 1) { this.lights.push({ x, y, z, r, c: [c[0] * k, c[1] * k, c[2] * k], pri }); },
  begin(dt) { this.t += dt; this.lights.length = 0; this.bolt = max(0, this.bolt - dt * 2.4); this.wet = damp(this.wet, this.rain > .1 ? 1 : 0, .5, dt); },

  setup(L0) {
    const W = ROOM.W, D = ROOM.D, D0 = daylight(this.hour, this.rain), pw = this.power, f = this.floor, w = this.wall, title = this.lift < .5;
    const dark = (c, k) => c.map(v => v * k); const nk = D0.night; const keyI = D0.keyI.map((v, i) => v * lerp(1, pw < .5 ? .16 : 1, nk) + this.bolt * [1.5, 1.7, 2.2][i]), skyI = D0.skyI.map((v, i) => v * lerp(1, pw < .5 ? .38 : 1, nk)), gndI = dark(D0.gndI, lerp(1, pw < .5 ? .3 : 1, nk));
    this.lights.sort((a, b) => b.pri - a.pri);
    const lin = h => C(h), fogC = D0.lo.map((v, i) => lerp(v, D0.skyO[i], .72) * .82);
    return this.L = { time: this.t, sun: D0.sun, keyO: D0.keyO.map((v, i) => v + this.bolt * [1.2, 1.5, 2][i]), keyI: title ? keyI.map((v, i) => lerp(v * .55, v, nk)) : keyI, skyO: D0.skyO, gndO: D0.gndO, skyI, gndI, room: [0, -D, W, 0], shC: [W / 2, 0, title ? 0 : -D / 2 + 1.6], shR: title ? W * .5 + 8 : W * .5 + 4.6, pl: this.lights.slice(0, 14), envC: [W / 2, 1.25, -D / 2 + .5], envK: 1,
      floor: { a: [...lin(f.a), 1], b: [...lin(f.b), 1], p: [f.style, f.rough, f.refl, this.dirt] }, wall: { a: [...lin(w.a), 1], b: [...lin(w.b), 1], c: [...lin(w.c), 1], p: [1.1, max(1, w.up || ID.SQUARE), w.low || ID.SUBWAY, this.dirt] },
      fog: title ? [W / 2, 0, 30, 90] : [W / 2, -D / 2, 13 + W * .35, 27 + W * .4], fogC, skyLo: D0.lo, skyHi: D0.hi, skyC: D0.skyO.map((v, i) => v * 1.25 + keyI[i] * .1), night: nk, wet: this.wet, mirror: this.lift > .25, grade: { bloom: lerp(.034, .06, nk), exp: D0.exp * .98, vig: lerp(.34, .55, nk), sat: 1.13, warm: lerp(.32, .12, nk) } };
  },

  /* neon name, letter by letter, so single tubes can flicker */
  neon(T, str, h, col, k, id, maxW, both = true) {
    const l = NEON.layout(str), s = min(h, maxW / l.w), c = C(col); T.push().s(s).t(-l.w / 2, -.5, 0); l.items.forEach((g, i) => { const key = id + i; let f = this.flick[key]; if (!f) f = this.flick[key] = { t: rnd.range(2, 30), on: 1 }; T.push().t(g.x, 0, 0); R.put(g.mesh, T.m, c, k * f.on * this.power); T.pop(); if (this.night > .3 && k > .1) { T.push().t(g.x + g.w / 2, .5, -.03).s(1.9, 2.3, 1); R.put(MESH.halo, T.m, c, .20 * k * f.on * this.power, 0, 0, 0, F.TRANS); T.pop(); } }); T.pop(); return [l.w * s, s];
  },
  tick(dt) {
    for (const k in this.flick) { const f = this.flick[k]; f.t -= dt; if (f.t < 0) { if (f.b > 0) { f.on = f.on > .5 ? .12 : 1; f.b--; f.t = rnd.range(.04, .14); } else { f.on = 1; f.t = rnd.range(8, 60) * (this.dirt > .4 ? 1 : 4); f.b = rnd.int(2, 6) * 2; } } }
    /* traffic */
    const W = ROOM.W; this.carT -= dt; if (this.carT < 0) { this.carT = rnd.range(3.2, 9); const dir = rnd.chance(.6) ? 1 : -1, k = rnd.weighted(['car', 'car', 'taxi', 'van', 'mega'], k => k === 'mega' ? (this.mega ? 1.2 : 0) : k === 'car' ? 2 : .8); this.cars.push({ k, dir, x: dir > 0 ? -20 : W + 20, z: dir > 0 ? 5.1 : 9.2, v: rnd.range(4.6, 7), col: k === 'taxi' ? '#ffc531' : k === 'mega' ? '#5a2d9c' : rnd.pick(['#3f7fb8', '#d6452f', '#e9e4d6', '#3c8f7d', '#e58f5a', '#8a93a0', '#f2b8c4']) }); }
    for (const c of this.cars) { const tgt = c.stop !== undefined && abs(c.x - c.stop) < 5 && c.wait > 0 ? clamp((c.stop - c.x) * c.dir * 1.6, 0, c.v) : c.v; c.s = damp(c.s ?? c.v, tgt, 3, dt); c.x += c.s * c.dir * dt; if (c.wait > 0 && c.stop !== undefined && abs(c.x - c.stop) < .3) { c.wait -= dt; if (!c.arr) { c.arr = 1; c.onStop && c.onStop(); } } } this.cars = this.cars.filter(c => c.x > -26 && c.x < W + 26);
    this.walkT -= dt; if (this.walkT < 0) { this.walkT = rnd.range(3, 8); if (this.walkers.length < 5) { const d = rnd.chance(.5) ? 1 : -1; this.walkers.push({ x: d > 0 ? -15 : W + 15, z: rnd.range(1.5, 2.25), d, v: rnd.range(1.05, 1.55), look: randomLook(rnd), p: new Pose() }); } }
    for (const w of this.walkers) { w.x += w.v * w.d * dt; w.p.g.hy = abs(w.x - W / 2) < W / 2 ? -w.d * .9 : 0; w.p.step(dt, w.v); } this.walkers = this.walkers.filter(w => w.x > -17 && w.x < W + 17);
    if (!this.birds.length) for (let i = 0; i < 6; i++) this.birds.push({ x: rnd.range(-6, W + 6), z: rnd.range(1.1, 2.6), a: rnd() * TAU, t: rnd() * 3, fly: 0, y: 0 });
    for (const b of this.birds) { b.t -= dt; if (b.fly > 0) { b.fly += dt; b.y += dt * 3; b.x += cos(b.a) * dt * 3; b.z += dt * 1.5; if (b.fly > 5) { b.fly = 0; b.y = 0; b.x = rnd.range(-6, W + 6); b.z = rnd.range(1.1, 2.6); } } else { if (b.t < 0) { b.t = rnd.range(.6, 3); b.a += rnd.range(-1.4, 1.4); b.hop = .25; } if (b.hop > 0) { b.hop -= dt; b.x += sin(b.a) * dt * .8; b.z = clamp(b.z + cos(b.a) * dt * .8, 1, 2.7); } } }
  },
  scare(x, z, r = 1.1) { for (const b of this.birds) if (!b.fly && dist2(b.x, b.z, x, z) < r) { b.fly = .01; b.a = rnd() * TAU; } },

  /* draw everything that isn't a shop object. lift 0 = roof on, 1 = open */
  draw(T, dt) {
    const W = ROOM.W, D = ROOM.D, H = ROOM.H, N = this.night = daylight(this.hour, this.rain).night, lift = this.lift, OUT = F.MAIN | F.SHADOW, t = this.t, pen = R.pen; T.reset(); pen.z = 0; const id = T.m;
    pen.f = F.MAIN | F.ENV; R.put(MESH.floor, id); pen.f = F.STD; R.put(MESH.walls, id); R.put(MESH.trim, id); pen.f = OUT; R.put(MESH.sill, id, C(this.trimCol)); R.put(MESH.mat, id, COLS.white, 1, 0, 0, 0, F.MAIN); R.put(MESH.street, id, COLS.white, 1, 0, 0, 0, F.MAIN | F.SHADOW);
    pen.f = F.ENV; const kb = lerp(2.6, 1.9 * this.power + .1, N); for (let i = 0; i < 3; i++) { T.push().t(W * (.18 + i * .32), H + .1, -D * .45).s(.5, 1, D * .8); R.put(MESH.softbox, T.m, C(N > .5 ? '#ffe9c8' : '#f4f8ff'), kb); T.pop(); }
    pen.f = F.MAIN; if (lift < .98) R.put(MESH.sky, id);
    pen.f = OUT; const put = (k, x, y, z, ry = 0, s = 1, c, e = 1, x0, w) => { T.push().t(x, y, z); if (ry) T.ry(ry); if (s !== 1) T.s(s); R.put(MESH[k], T.m, c ? C(c) : COLS.white, e, x0 || 0, 0, w || 0); T.pop(); };
    put('blockA', -7.85, 0, .16); put('blockB', W + .25, 0, .16); put('blockC', -15.1, 0, .16); put('blockD', W + 8.7, 0, .16);
    /* the skyline behind; low in play so it never crowds the shop */
    const cols = ['#c9a08a', '#a9a2b8', '#b88a72', '#9aa8ad', '#c4ad8f', '#a98f9e'], r = RNG(21), low = lerp(0, -4.6, smooth(.2, .9, lift)); for (let i = 0; i < 9; i++) { const x = W / 2 - 20 + i * 5, z = -D - 4.6 - r() * 2.4, v = r.int(0, 2); put('tower' + v, x, low - .4 * r(), z, 0, 1, cols[i % 6]); } if (lift < .6) for (let i = 0; i < 11; i++) { const x = W / 2 - 36 + i * 7.2, z = -D - 17 - r() * 8; put('tower' + r.int(0, 2), x, -.5, z, 0, 1.5 + r() * .5, cols[(i * 2) % 6]); }
    /* the middle lamp would stand in front of the name, so it only rises once the roof is off */ const lamps = [[-1.7, 2.55, 1], [W + 1.6, 2.55, 1]], up = W > 13 && this.cam.mode !== 'close' ? smooth(.25, .9, lift) : 0; if (up > .02) lamps.push([W / 2 + 1.6, 2.55, up]); for (const [x, z, k] of lamps) { put('lamppost', x, 0, z, 0, k, null, N * 1.1 * this.power + .04); if (N > .3) { this.light(x, 2.6 * k, z + .5, 5.2, [1.0, .72, .36], 1.5 * N * k * this.power, 3); T.push().t(x, 2.85 * k, z + .62 * k).s(1.5 * k); R.put(MESH.halo, T.m, C('#ffcf8a'), .34 * N, 0, 0, 0, F.TRANS); T.pop(); } }
    put('hydrant', -.7, 0, 2.5); put('mailbox', W + 1.05, 0, 2.4); put('tree', W + 4.3, 0, 2.3, 2, 1.1, '#a5cf5e', 1, 0, .01); put('tree', -4.6, 0, 2.35, 1, 1.06, '#8fce6a', 1, 0, .01); put('cityBench', W - 1.7, 0, 1.35); put('board', ROOM.DOOR - 1.35, 0, 1.25, .25); put('bike', -3, 0, .75, .12, 1, '#3caf9a'); put('meter', 1.1, 0, 2.62); put('meter', ROOM.DOOR + 5.2, 0, 2.62); put('busstop', W + .2, 0, 2.6); put('planter', ROOM.DOOR + 2.0, 0, .62); put('planter', W - .4, 0, .62);
    if (Save.big.statue) { const [x, z] = this.statueAt(), p = this.statue ||= Object.assign(new Pose(), { t: 3, bl: 9, up: 1, wave: 1, tx: 0, ph: 0 }); put('plinth', x, 0, z); T.push().t(x, .42, z).s(.94); drawPerson(T, LOOKS.statue, p); T.push().t(.37, 1.29, .07).ry(.95).rz(-.05).s(.4); R.put(MESH.goldSock, T.m); T.pop(); T.t(-.04, 1.175 + max(0, sin(t * 3.1)) * max(0, sin(t * .43)) * .03, -.04).ry(.7 + sin(t * .31) * .5); R.put(MESH.pigeon, T.m); T.pop(); }
    for (const b of this.birds) { T.push().t(b.x, b.y, b.z).ry(b.a); if (b.hop > 0) T.t(0, sin(b.hop / .25 * PI) * .06, 0); R.put(MESH.pigeon, T.m); T.pop(); }
    for (const c of this.cars) { const k = c.k === 'taxi' ? 'car' : c.k === 'mega' ? 'van' : c.k; T.push().t(c.x, -.14 + abs(sin(c.x * 2.2)) * .01, c.z).ry(c.dir > 0 ? 0 : PI); R.put(MESH[k], T.m, C(c.col)); if (c.k === 'taxi') R.put(MESH.taxiSign, T.m); T.pop(); if (N > .4) this.light(c.x + c.dir * 2.3, .5, c.z, 3.4, [1, .9, .65], .9 * N, .6); }
    for (const w of this.walkers) { T.push().t(w.x, 0, w.z).ry(w.d > 0 ? PI / 2 : -PI / 2); drawPerson(T, w.look, w.p); T.pop(); }
    if (this.blimp) { const b = this.blimp; b.x += dt * .5; put('blimp', b.x, b.y + sin(t * .4) * .2, b.z, b.ry || 0, b.s || 1); }

    /* neon on the back wall */
    pen.f = F.STD; T.push().t(W / 2, 2.5, -D + .1); const [nw] = this.neon(T, this.name, .4, this.nameCol, 1, 'i', W * .5); T.pop(); if (this.power > .5) { const k = .5 + .5 * N; for (const s of nw > 2.4 ? [-1, 1] : [0]) this.light(W / 2 + s * nw * .28, 2.4, -D + .75, 5.2, C(this.nameCol), 1.05 * k * lerp(1, .8, N), 4); }

    /* the lid */
    if (lift < .995) {
      const y = Ease.inCubic(clamp(lift)) * 9, z = clamp((lift - .35) / .6); pen.f = OUT; pen.z = z; T.push().t(0, y, 0); R.put(MESH.lid, T.m, C(this.awn)); R.put(MESH.roof, T.m, COLS.white, 1, 0, 0, 0, F.MAIN); R.put(MESH.lidGlass, T.m, COLS.white, 1 - z, 0, 0, 0, F.TRANS);
      T.push().t(W / 2, 2.87, .24); const [fw] = this.neon(T, this.name, .56, this.nameCol, 1.1, 'o', W * .72); T.pop(); T.push().t(W / 2, 2.42, .24); this.neon(T, 'WASH   DRY   FOLD', .19, this.subCol, 1, 's', W * .6); T.pop();
      const n = round(W * 2.4); for (let i = 0; i < n; i++) { const on = (i + floor(t * 4)) % 3 !== 0; T.push().t(-.12 + (W + .24) * i / (n - 1), 3.2, .27).s(.8); R.put(MESH.bulb, T.m, C('#ffe0a0'), on ? 1 : .12); T.pop(); }
      /* rooftop star and sock */
      T.push().t(W * .78, 3.5, -.9); R.put(MESH.burst, T.m); T.t(0, 1.85, 0); T.push().ry(t * .35); R.put(MESH.burstRays, T.m, COLS.white, .5 + .5 * sin(t * 3)); T.pop(); T.push().t(0, .12, .2).ry(1.25 + sin(t * .7) * .5).rz(.06).s(1.02); R.put(MESH.sock, T.m, C(this.goldSock ? '#ffc531' : '#ef4f3c'), .35 + N * .3); T.pop(); T.pop();
      T.pop(); pen.z = 0; if (lift < .5) { const k = lerp(.25, 1.25, N) * this.power; this.light(W / 2 - fw * .28, 2.7, 1.15, 5, C(this.nameCol), k, 6); this.light(W / 2 + fw * .28, 2.7, 1.15, 5, C(this.nameCol), k, 6); this.light(W * .3, 1.7, -1.4, 6.5, [1, .82, .58], 1.5 * N + .3, 6); this.light(W * .72, 1.7, -1.4, 6.5, [1, .82, .58], 1.5 * N + .3, 6); this.light(W * .62, .7, 1.1, 3.4, [1, .8, .55], .8 * N, 5); }
    } else if (N > .3) { this.light(W * .3, 1.2, .5, 4, [1, .8, .55], .8 * N * this.power, 2); this.light(W * .78, 1.2, .5, 4, [1, .8, .55], .8 * N * this.power, 2); }
    /* rain */
    if (this.rain > .02) { const c = this.cam.at, n = round(this.rain * 420); for (let i = 0; i < n; i++) { const s = _h3(i, 3, 7), q = _h3(i, 9, 1), x = c[0] - 13 + s * 26, z = c[2] - 9 + q * 17; if (lift > .5 && x > -.2 && x < W + .2 && z < .1 && z > -D - .2) continue; const y = 7 - ((t * 9 + _h3(i, 5, 5) * 7) % 7); R.part(6, x, y, z, .3, [.62, .74, .9], .4, 0, .05); } }
    pen.f = F.STD;
  },

  /* ── camera ── */
  fit() {
    const a = R.W / R.H, W = ROOM.W, D = ROOM.D, f = this.cam.fov; const ht = 2 * Math.tan(f / 2), wide = (W + 2.2) / (ht * a), tall = 10.4 / ht; const portrait = a < .85; return portrait ? { dist: max(min(8.8, W + 1.2) / (ht * a), tall * .9), pitch: .86, z: -D * .5 + .3 } : { dist: max(tall, min(wide, tall * 1.45)), pitch: .76, z: -D * .5 + .55 };
  },
  camStep(dt, follow) {
    const c = this.cam, W = ROOM.W, D = ROOM.D, a = R.W / R.H; let g; const F0 = this.fit();
    if (c.mode === 'title') { const s = sin(this.t * .11), narrow = a < 1; const d = max(14.6, (W * .84) / (2 * Math.tan(.28) * a)); g = narrow ? { x: W * .5, y: 3.1, z: 0, dist: max(14.6, (W * .8) / (2 * Math.tan(.31) * a)), yaw: .06 + s * .05, pitch: .05, fov: .62 } : { x: W * .5 + .35 + s * .5, y: 2.72, z: 0, dist: d, yaw: .17 + s * .07, pitch: .04, fov: .56 }; }
    else if (c.mode === 'close') g = c.goal; else if (c.mode === 'build') { const p = c.pad || { l: 0, b: 0 }, ht = 2 * Math.tan(.245), d = max((W + 1.9) / (ht * (R.W - p.l) / R.H), (D * .86 + 2.7) / (ht * (R.H - p.b) / R.H)) * c.zoom, u = ht * d / R.H; g = { x: W / 2 - p.l / 2 * u + c.panX, y: .35, z: -D / 2 + .15 + p.b / 2 * u / sin(1.02) + c.panZ, dist: d, yaw: 0, pitch: 1.02, fov: .49 }; }
    else { const all = Game.phase === 'prep' && a < .85, z = c.zoom, d = (all ? max(F0.dist, (W + 1.4) / (2 * Math.tan(.245) * a)) : F0.dist) * z, hw = d * Math.tan(c.fov / 2) * a, hv = d * Math.tan(c.fov / 2) / sin(F0.pitch); const cx = hw * 2 < W + 2.6 ? clamp((follow ? View.point && Game.tut ? (follow.x + View.point[0] * 1.4) / 2.4 : follow.x : W / 2) + c.panX, hw - 1.3, W - hw + 1.3) : W / 2, zc = F0.z, sl = max(0, D * .5 + 1.4 - hv * .82); const cz = clamp(zc + clamp((follow ? follow.z : zc) - zc, -sl, sl) + c.panZ, zc - max(sl, .01), zc + max(sl, .01)); g = { x: cx, y: .35, z: cz, dist: d, yaw: c.mode === 'build' ? 0 : clamp((cx - W / 2) * -.012, -.1, .1), pitch: c.mode === 'build' ? 1.02 : F0.pitch + (z - 1) * .25, fov: .49 }; }
    if (!c.cur) c.cur = { ...g }; const k = c.speed || 5, q = c.cur; for (const n of ['x', 'y', 'z', 'yaw', 'pitch', 'fov']) q[n] = damp(q[n], g[n], k, dt); q.dist = exp(damp(Math.log(q.dist), Math.log(g.dist), k, dt));
    c.shake = max(0, c.shake - dt * 1.6); const sh = c.shake * c.shake * .12, sx = sin(this.t * 71) * sh, sy = sin(this.t * 83 + 1) * sh; const cp = cos(q.pitch), at = [q.x + sx, q.y + sy, q.z], eye = [q.x + sin(q.yaw) * cp * q.dist + sx, q.y + sin(q.pitch) * q.dist + sy, q.z + cos(q.yaw) * cp * q.dist]; c.eye = eye; c.at = at; R.setCam({ eye, at, fov: q.fov, near: max(.3, q.dist * .08), far: 170 });
  },
  camSnap() { this.cam.cur = null; },
};

/* everyday people */
const SKINS = ['#f8d9bd', '#f0c39c', '#dfa678', '#c08457', '#965f3c', '#6d432a'], HAIRCOL = ['#2a1c15', '#4a2d1c', '#7a4a28', '#b06f35', '#e0b464', '#1c212c', '#b5442c', '#c9ced6', '#8a5a9c', '#3f8f9c'];
const TOPS = ['#ef5a3c', '#2f86c9', '#ffc531', '#f7f1e3', '#e98aa9', '#3c9a78', '#4a4f8a', '#9a62ad', '#e8833a', '#57b8b0', '#c23a55', '#8fb7dd'];
function randomLook(r = rnd) {
  const fem = r.chance(.5), hs = Object.keys(HAIRS), body = r.weighted(['torso', 'dress', 'coat'], b => b === 'torso' ? 5 : b === 'dress' ? 2 : 1.5), top = r.pick(TOPS); let top2 = r.pick(TOPS); if (top2 === top) top2 = '#fbf7ec'; const hat = r.chance(.2), hairCol = r.weighted(HAIRCOL, c => c[1] === '8' || c[1] === '3' ? .4 : c === '#c9ced6' ? 1.4 : 2);
  const L = { skin: r.pick(SKINS), hair: hat ? r.pick(['bob', 'long', 'crop']) : r.weighted(hs, h => h === 'mohawk' ? .3 : h === 'bald' ? .6 : 1), hairCol, eyes: fem ? EYE.lash : EYE.open, mouth: r.pick([MOUTH.smile, MOUTH.smile, MOUTH.cat, MOUTH.smirk, MOUTH.flat]), body, top, top2: r.chance(.5) ? '#fbf7ec' : top2, pat: r.weighted([0, 1, 2, 3, 4, 5], p => p ? 1 : 3), legs: r.pick(['#34466b', '#3b3f4a', '#8a7a5c', '#5a4a6a', '#40605a', '#2b3350']), shoe: r.pick(['#d6452f', '#ffffff', '#23283a', '#8a5a2c', '#ffc531']), sleeve: r.pick([.42, .5, .96, .96]), shorts: r.chance(.14) ? .52 : 0, scale: r.range(.94, 1.07), acc: [] };
  if (body !== 'torso') L.sleeve = body === 'coat' ? .96 : L.sleeve; if (hat) L.acc.push(r.pick([['cap', r.pick(TOPS)], ['beanie', r.pick(TOPS)]])); if (r.chance(.24)) L.acc.push(['glasses', r.pick(['#1d2433', '#8a3f2a', '#e0b050', '#c23a55'])]); if (r.chance(.12) && !hat) L.acc.push(['bow', r.pick(TOPS)]); if (r.chance(.12)) L.acc.push(['mustache', hairCol]); else if (r.chance(.1)) L.acc.push(['beard', hairCol]); if (r.chance(.08)) L.acc.push(['phones', r.pick(TOPS)]);
  if (L.acc.some(a => a[0] === 'mustache' || a[0] === 'beard')) L.eyes = EYE.open; return L;
}
