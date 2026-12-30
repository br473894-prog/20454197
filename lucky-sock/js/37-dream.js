'use strict';
/* ───────────────────────── Where the socks go ─────────────────────────
   Behind the lint trap there is a tunnel, and the tunnel is the inside of one endless sock.
   You run along its wall: left and right take you all the way around, jump clears the low stuff. */
const Dream = {
  on: false, R0: 3.1, T: new Stack(), RL: .9, NR: 44, TIME: 44,

  build() {
    if (MESH.dKnitA) return; const add = (k, g, o) => MESH[k] = new R.Mesh(g, o), R0 = this.R0, N = 22;
    for (const odd of [0, 1]) { const g = new Geo(); if (!odd) { g.m('fabric', '#5a5560', 1); g.lathe([[R0 + .34, .93], [R0 + .34, 0]], N, 0, TAU, .5); } g.m('fabric', '#ffffff', 1, { r: .9 }); for (let i = odd; i < N; i += 2) for (const s of [-1, 1]) g.push().ry(TAU * i / N).t(s * .215, .45, R0 + .13).rz(-s * .4).sph(.235, .66, .19, 8).pop(); add(odd ? 'dKnitB' : 'dKnitA', g); }
    { const g = new Geo(); for (let i = -9; i <= 9; i++) { g.push().rz(i * .068).t(0, -R0 + .1, 0); g.m('fabric', '#ffffff', 1).bx(0, 0, 0, .25, .34, .1, .03, 1); g.m('brass').bx(0, .27, i % 2 ? .05 : -.05, .15, .24, .17, .04, 2); g.pop(); } g.push().rz(.1).t(0, -R0 + .1, 0); g.m('brass').bx(0, .3, 0, .36, .34, .3, .08, 3); g.bx(0, .1, .2, .13, .34, .05, .02, 2).pop(); add('dZip', g); }
    { const g = new Geo(); for (const s of [-1, 1]) { g.m('wood', s > 0 ? '#e9bf86' : '#d9a86a'); g.push().t(s * .13, .95, 0).rz(-s * .035).box(.19, 1.9, .24, .05, 2); g.pop(); } g.m('steel').push().t(0, .95, 0).ring(.17, .035, 20, 6).pop(); g.push().t(0, .95, .06).ring(.17, .035, 20, 6).pop(); g.push().t(0, .95, -.06).ring(.17, .035, 20, 6).pop(); add('dPeg', g); }
    { const g = new Geo(); g.m('gloss', '#ffffff', 1).push().rx(PI / 2).t(0, -.1, 0).lathe([[0, 0], [.46, 0], [.6, .02], [.64, .1], [.6, .18], [.5, .2], [.45, .15], [0, .15]], 34, 0, TAU, .6).pop(); g.m('matte', '#241b4a'); for (const [a, b] of [[-.15, -.15], [.15, -.15], [-.15, .15], [.15, .15]]) g.push().rx(PI / 2).t(a, -.115, b).cyl(.075, .175, 12, .005).pop(); add('dBtn', g); }
  },

  /* s metres ahead, the tunnel has bent this far */
  bend(s) { const q = s * s * .0021; return [this.bx * q, this.by * q]; },

  enter(it) { this.on = true; this.it = it; this.build(); this.reset(); this.keep = { fx: Fx.p, c: Fx.coins }; Fx.p = []; Fx.coins = []; Bus.emit('dream', 1); },
  leave() { this.on = false; Fx.p = this.keep.fx; Fx.coins = this.keep.c; R.envReset(); World.camSnap(); const it = this.it; if (it) { it.glow = 0; it.res = null; } Bus.emit('dream', 0); },
  reset() {
    Object.assign(this, { mode: 'wait', fin: 0, t: 0, dist: 0, v: 0, a: 0, va: 0, cam: 0, h: 0, vh: 0, stun: 0, inv: 0, coins: 0, got: [], obj: [], next: 16, bx: 0, by: 0, king: 5.4, kv: 0, spin: 0, jb: 0, fall: 0, shake: 0, flash: 0, len: 0, k: {}, hits: 0, P: new Pose(), look: Game.look(), rg: RNG(Save.day * 131 + Save.tot.socks), hue: 0 }); this.P.bl = 2;
    const miss = rnd.shuffle(SOCKS.filter(s => !Save.socks[s.i] && s.i < 23)); if (!Save.socks[22]) { miss.sort((a, b) => (b.i === 22) - (a.i === 22)); } this.bag = miss.slice(0, 5).map(s => s.i); while (this.bag.length < 12) this.bag.push(rnd.int(0, 22)); this.bag = [...rnd.shuffle(this.bag.slice(0, 8)), ...this.bag.slice(8)];
  },
  go() { this.mode = 'run'; this.t = 0; this.kv = 7; Snd.sfx('whoosh'); },

  /* lay down the next bit of trouble */
  lay() {
    const r = this.rg, add = (k, d, a, o) => this.obj.push({ k, d, a: wrapPi(a), h: 0, r: r(), ...o }); while (this.next < this.dist + 46) {
      const d = this.next, lv = clamp(this.t / this.TIME), a0 = r() * TAU, sock = (x, a, h = .75) => { if (this.bag.length) add('sock', x, a, { h, i: this.bag.shift() }); }; const kind = d < 30 ? 'line' : r.weighted(['line', 'lint', 'zip', 'pegs', 'btn', 'ling', 'wall'], k => ({ line: 2.2, lint: 2, zip: 2, pegs: 1.3 + lv, btn: lv > .15 ? 1.4 : 0, ling: 1, wall: lv > .3 ? 1.1 : 0 })[k]); let len = 13;
      if (kind === 'line') { const w = r.range(.12, .34) * (r.chance(.5) ? 1 : -1); for (let i = 0; i < 8; i++) add('coin', d + i * 1.5, a0 + sin(i * .5) * w * 3, { h: .55 }); sock(d + 13, a0 + sin(4) * w * 3); len = 17; }
      if (kind === 'lint') { const n = 3 + floor(lv * 3); for (let i = 0; i < n; i++) add('lint', d + r.range(0, 7), a0 + i * TAU / n + r.range(-.25, .25), { hop: lv > .25 && r.chance(.4) ? 1 : 0 }); for (let i = 0; i < 4; i++) add('coin', d + 1 + i * 1.4, a0 + PI / n, { h: .55 }); if (r.chance(.65)) sock(d + 8.5, a0 + PI / n); }
      if (kind === 'zip') { const n = 1 + floor(lv * 2.4); for (let i = 0; i < n; i++) { add('zip', d + 3 + i * 7.5, a0 + i * .5, { col: r.pick(['#ef5a3c', '#2f86c9', '#3c9a78', '#8d6bc0']) }); for (let j = -2; j <= 2; j++) add('coin', d + 3 + i * 7.5 + j * 1.35, a0 + i * .5, { h: 1.5 - j * j * .19 }); } if (r.chance(.5)) sock(d + 3 + (n - 1) * 7.5, a0 + (n - 1) * .5, 1.75); len = 7 + n * 7.5; }
      if (kind === 'pegs') { const n = 9, gap = r.int(0, n - 1); for (let i = 0; i < n; i++) if (i !== gap && i !== (gap + 1) % n) add('peg', d + 3, a0 + i * TAU / n); const g = a0 + (gap + .5) * TAU / n; sock(d + 3, g); for (let i = 1; i < 5; i++) add('coin', d + 3 - i * 1.5, g, { h: .55 }); len = 14; }
      if (kind === 'btn') { for (let i = 0; i < 2 + floor(lv * 2); i++) add('btn', d + 3 + i * 3.4, a0 + i * 2.1, { va: (i % 2 ? 1 : -1) * r.range(.9, 1.5), col: r.pick(['#ffc531', '#ef8fb0', '#58b7c4', '#ef5a3c']) }); if (r.chance(.5)) sock(d + 13, a0); len = 17; }
      if (kind === 'ling') { add('ling', d, a0, { v: .52, i: r.chance(.5) && this.bag.length ? this.bag.shift() : null }); len = 9; }
      if (kind === 'wall') { for (let i = 0; i < 5; i++) add('zip', d + 4, a0 + i * TAU / 5, { col: '#c23a55' }); for (let i = 0; i < 4; i++) for (let j = -1; j <= 1; j++) add('coin', d + 4 + j * 1.35, a0 + i * TAU / 4, { h: 1.5 - j * j * .2 }); len = 15; }
      this.next += len + lerp(5, 2.5, lv);
    }
  },
  jump() { this.jb = .16; },
  hit(o) { if (this.inv > 0) return; this.stun = .55; this.inv = 1.5; this.v *= .35; this.shake = .5; this.flash = .25; this.hits++; this.P.shock = .7; const n = min(this.coins, 4); this.coins -= n; for (let i = 0; i < n * 2 + 4; i++) Fx.sparks(0, -this.R0 + .8 + this.h, 0, 2, C('#ffd23e'), 3); Snd.sfx('hurt'); if (o.k === 'lint') Fx.puff(0, -this.R0 + .7, -.4, [.8, .78, .88], 18, .28, 2.4); },

  step(dt) {
    this.t += dt; this.P.g.wk = 0; const run = this.mode === 'run'; this.shake = max(0, this.shake - dt); this.flash = max(0, this.flash - dt); this.inv = max(0, this.inv - dt); this.stun = max(0, this.stun - dt); this.jb = max(0, this.jb - dt);
    if (run && this.t >= this.TIME) { this.mode = 'end'; this.t = 0; Snd.sfx('goal'); } const top = run ? lerp(9, 14.5, clamp(this.t / this.TIME)) : this.mode === 'end' ? 15 : 0; this.v = damp(this.v, this.stun ? 2.5 : top, this.stun ? 4 : 1.7, dt); this.dist += this.v * dt;
    const w = this.t * .23; if (run) { this.bx = damp(this.bx, sin(w) + sin(w * 2.7) * .6, .8, dt); this.by = damp(this.by, cos(w * 1.3) * .8 - .1, .8, dt); this.spin = damp(this.spin, sin(this.t * .34) * lerp(.08, .42, clamp(this.t / this.TIME)), 1, dt); }
    const mv = Input.move.x + (this.k.r ? 1 : 0) - (this.k.l ? 1 : 0), m = run ? clamp(mv, -1, 1) : 0; this.va = damp(this.va, m * 2.35 * (this.stun ? .3 : 1), 11, dt); this.a = wrapPi(this.a + (this.va + (run ? this.spin : 0)) * dt + (this.drag || 0)); this.drag = 0; this.cam += wrapPi(this.a - this.cam) * (1 - exp(-9 * dt));
    if (this.jb > 0 && this.h <= .02 && !this.stun && run) { this.vh = 5.7; this.jb = 0; Snd.sfx('jump'); } this.vh -= (this.vh > 0 && !this.k.j ? 17 : 13.5) * dt; this.h = max(0, this.h + this.vh * dt); if (this.h <= 0) this.vh = max(0, this.vh); this.P.step(dt, this.v * .42 * (this.h > .05 ? .25 : 1)); if (this.h > .1) this.P.up = damp(this.P.up, .8, 9, dt); this.P.lean = damp(this.P.lean, .12, 5, dt);
    if (run) this.lay(); if (this.king !== null) { this.king += this.kv * dt * (run ? 1 : 0); if (this.king > 40) this.king = null; }
    for (const o of this.obj) {
      if (o.v) { o.d += this.v * o.v * dt; o.a = wrapPi(o.a + sin(this.t * 2.2 + o.r * 9) * 1.1 * dt); } if (o.va) o.a = wrapPi(o.a + o.va * dt); if (o.hop) o.h = abs(sin(this.t * 3.4 + o.r * 6)) * .75; const s = o.d - this.dist; if (s < -7) { o.dead = 1; continue; } if (abs(s) > .8 || o.off) continue; const da = abs(wrapPi(o.a - this.a)) * this.R0;
      if (o.k === 'coin') { if (da < .62 && abs(o.h - this.h - .55) < .8) { o.dead = 1; this.coins++; this.ting = (this.tt && this.t - this.tt < .6 ? (this.ting || 0) + 1 : 0); this.tt = this.t; Snd.on && Snd.bell(1318 * pow(2, min(this.ting, 12) / 12), { g: .06, d: .25 }); Fx.sparks(0, -this.R0 + .7 + this.h, -.2, 3, C('#ffd23e'), 1.4); } }
      else if (o.k === 'sock') { if (da < .85 && abs(o.h - this.h - .6) < 1) { o.dead = 1; this.take(o.i); } } else if (o.k === 'ling') { if (da < .8 && abs(s) < .7) { o.dead = 1; this.coins += 5; if (o.i !== null) this.take(o.i); Snd.sfx('squeak'); Fx.hearts(0, -this.R0 + 1.2, -.4, 3); } }
      else if (run && abs(s) < .42) { const [w, h] = { lint: [.78, .8], zip: [2.05, .5], peg: [.48, 1.8], btn: [.8, 1.15] }[o.k]; if (da < w && this.h < h + o.h && this.h + 1.1 > o.h) { o.off = 1; this.hit(o); } }
    } this.obj = this.obj.filter(o => !o.dead); Fx.step(dt); for (const p of Fx.p) p.z += this.v * dt * .5; if (this.mode === 'end' && this.t > 1.5 && !this.fin) { this.fin = 1; Bus.emit('dreamend'); }
  },
  take(i) { this.got.push(i); const first = !Save.socks[i]; Save.socks[i]++; Save.tot.socks++; Game.inc('socks'); Snd.sfx('sock'); Fx.confetti(0, -this.R0 + 1.3 + this.h, -.3, 10); Fx.sparks(0, -this.R0 + 1.2 + this.h, -.3, 14, C('#fff0b0'), 2.6); Bus.emit('dreamsock', i, first); },

  /* every stretch of tunnel wears the colours of a lost sock */
  zone(d) { const n = floor(max(0, d) / 27), s = SOCKS[(n * 7 + 5) % 23]; return s; },
  pick(ring, half) { const s = this.zone(ring * this.RL), i = ring, k = (i % 30 + 30) % 30; const m = { stripe: [k % 6 < 3, k % 6 < 3], check: [(k >> 1) % 2, !((k >> 1) % 2)], dots: [k % 4 === 0, k % 4 === 2], argyle: [k % 8 < 4, k % 8 > 3], plain: [k % 15 === 0, k % 15 === 0], toe: [k % 15 < 2, k % 15 < 2], dash: [k % 5 === 0, 0], zig: [k % 4 < 2, k % 4 > 1], half: [k > 14, k > 14] }[s.p] || [k % 5 === 1, k % 5 === 3]; return m[half] ? s.b : s.a; },

  draw(dt) {
    const T = this.T, R0 = this.R0, B = this.dist, tun = F.MAIN, solid = F.MAIN | F.SHADOW; T.reset(); R.pen.f = solid; R.pen.z = 0; const t = this.t; let base = floor(B / this.RL) - 6;
    for (let i = 0; i < this.NR; i++) { const n = base + i, s = n * this.RL - B, [x, y] = this.bend(max(0, s)), [x2, y2] = this.bend(max(0, s + 1)); T.push().t(x, y, -s).ry(-(x2 - x)).rx((y2 - y)).rz(-this.cam).rx(-PI / 2); for (const h of [0, 1]) { const c = C(this.pick(n, h)); R.put(MESH[h ? 'dKnitB' : 'dKnitA'], T.m, [max(.03, c[0]), max(.03, c[1]), max(.03, c[2])], 1, 0, 0, 0, tun); } T.pop(); }
    const at = (d, a, h) => { const s = d - B, [x, y] = this.bend(max(0, s)); return T.push().t(x, y, -s).rz(a - this.cam).t(0, -R0 + h, 0); };
    for (const o of this.obj) {
      const s = o.d - B; if (s > 40 || s < -6) continue; const far = s > 24;
      if (o.k === 'coin') { at(o.d, o.a, o.h).ry(t * 4 + o.d).s(2.5); R.put(MESH.coin, T.m, C('#ffcf4a'), 1); T.pop(); } else if (o.k === 'sock') { const q = SOCKS[o.i]; at(o.d, o.a, o.h + sin(t * 3 + o.d) * .08).ry(t * 2.4).s(.44); R.put(MESH.sock, T.m, C(q.a), .55); T.pop(); at(o.d, o.a, o.h).s(2.2 + .3 * sin(t * 6)); R.put(MESH.halo, T.m, C(q.b), .55, 0, 0, 0, F.TRANS); T.pop(); }
      else if (o.k === 'lint') { at(o.d, o.a, .5 + o.h).rz(o.off ? t * 9 : sin(t * 2 + o.r * 9) * .2).s(3.7); R.put(MESH.lintling, T.m, C(['#b9b3c9', '#c9bfae', '#a9b8c4'][floor(o.r * 3)])); if (!far) R.put(MESH.lintFace, T.m); T.pop(); } else if (o.k === 'zip') { at(o.d, o.a, R0); R.put(MESH.dZip, T.m, C(o.col)); T.pop(); } else if (o.k === 'peg') { at(o.d, o.a, .02).ry(o.r * 6).rz((o.r - .5) * .16); R.put(MESH.dPeg, T.m); T.pop(); }
      else if (o.k === 'btn') { at(o.d, o.a, .66).rz(-o.a * R0 / .64); R.put(MESH.dBtn, T.m, C(o.col)); T.pop(); } else if (o.k === 'ling') { at(o.d, o.a, 0).ry(PI + sin(t * 2.2) * .4).s(2.1); drawLintling(T, { ph: t * 13, s: 1, col: '#d6b8c4', sock: o.i !== null ? SOCKS[o.i].a : null }); T.pop(); }
    }
    if (this.king !== null) { const s = this.king; T.push().t(this.bend(s)[0], -R0 + .15 + sin(t * 2) * .06 + (this.kv ? s * .06 - .3 : 0), -s).ry(sin(t * .8) * .15).s(4.2); drawLintling(T, { ph: this.kv ? t * 12 : t * 2, s: 1, col: '#c9bfd9', sock: null }); T.push().t(.012, .205 + abs(sin(this.kv ? t * 12 : t * 2)) * .13, 0).rz(-.12).s(.55); R.put(MESH.crown, T.m); T.pop(); T.pop(); }
    if (!(this.inv > 0 && floor(this.inv * 14) % 2)) { T.push().rz(this.a - this.cam).t(0, -R0 + this.h, 0).ry(this.mode === 'wait' ? PI + .5 : PI + clamp(this.va, -2, 2) * -.32); drawPerson(T, this.look, this.P); T.pop(); }
    if (rnd.chance(dt * 26)) { const a = rnd() * TAU, r = rnd.range(1.2, 2.7); Fx.add({ k: 2, x: cos(a) * r, y: sin(a) * r, z: -rnd.range(8, 26), s: .06, s1: .02, col: C(rnd.pick(['#fff0b0', '#ffd0e4', '#c8f0ff'])), life: 1.6, vr: 2 }); } Fx.draw(T); const e = this.bend(38); R.part(5, e[0], e[1], -36, 7 + sin(t * 2) * .3 + (this.mode === 'end' ? this.t * 12 : 0), [1, .88, .72], .85);
  },
  setup() {
    const z = this.zone(this.dist + 14), hue = C(mixHex(mixHex(z.a, z.b, .5), '#ffe2ec', .62)); this.fc = this.fc ? this.fc.map((v, i) => lerp(v, hue[i], .03)) : hue.slice(0, 3); const f = this.fc.map(v => v * .95), a = R.W / R.H, sh = this.shake * this.shake * .3, sx = sin(this.t * 70) * sh, sy = sin(this.t * 83) * sh, R0 = this.R0, wait = this.mode === 'wait', up = this.h * .35; const e = this.bend(6);
    this.cz = damp(this.cz ?? 3.4, wait ? 3.6 : a < 1 ? 5.4 : 4.7, 2.2, .016); R.setCam({ eye: [sx, -R0 + (wait ? 1.5 : 2.3) + up + sy, this.cz], at: [sx + e[0] * .7, -R0 + (wait ? 1.0 : 1.25) + up * .8 + sy + e[1] * .5, -5], fov: a < 1 ? 1.12 : .9, near: .12, far: 70 });
    return { time: this.t, sun: [.28, .84, .46], keyO: [1.5, 1.35, 1.2], keyI: [1.25, 1.12, 1.02], skyO: [.5, .45, .55], gndO: [.4, .32, .4], skyI: f.map(v => .22 + v * .42), gndI: f.map(v => .16 + v * .3), room: [-99, -99, 99, 99], shC: [0, -R0 + 1, -7], shR: 12, envC: [0, 0, 0], envK: .7, pl: [{ x: -2, y: 0, z: -5, r: 9, c: [1.6, .5, 1.1] }, { x: 2, y: .4, z: -12, r: 10, c: [.4, 1.2, 1.7] }, { x: 0, y: -1, z: 1.5, r: 5, c: [.9, .75, .5] }], floor: { a: [1, 1, 1, 1], b: [1, 1, 1, 1], p: [1, .5, 0, 0] }, wall: { a: [1, 1, 1, 1], b: [1, 1, 1, 1], c: [1, 1, 1, 1], p: [1, 1, 1, 0] }, fog: [0, 4, 15, 44], fogC: f, skyC: f, skyLo: f, skyHi: f, night: 0, wet: 0, mirror: false, grade: { bloom: .07, exp: .98, vig: .5, sat: 1.16, warm: .2 } };
  },
  /* fingers and keys */
  key(k, d) { const m = { ArrowLeft: 'l', a: 'l', ArrowRight: 'r', d: 'r', ' ': 'j', ArrowUp: 'j', w: 'j', e: 'j', Enter: 'j' }[k]; if (!m) return false; if (m === 'j' && d && !this.k.j) this.jump(); this.k[m] = d; return true; },
  /* so the testing robot can play it too */
  auto() { const L = this.obj.filter(o => o.d - this.dist > .2 && o.d - this.dist < 9), bad = L.filter(o => /lint|zip|peg|btn/.test(o.k)), near = (a, b) => abs(wrapPi(a - b)) * this.R0; let best = this.a, bs = -1e9; for (let i = -10; i <= 10; i++) { const a = this.a + i * .16; let s = -abs(i) * .05; for (const o of L) { const d = near(o.a, a), n = o.d - this.dist; if (/coin|sock|ling/.test(o.k) && d < .6) s += (o.k === 'coin' ? .6 : 2.5) / (1 + n * .2); if (/lint|peg|btn/.test(o.k) && d < 1.1) s -= 9 / (1 + n * .3); if (o.k === 'zip' && d < 2.3) s -= 1 / (1 + n * .3); } if (s > bs) { bs = s; best = a; } } const e = wrapPi(best - this.a); this.k.l = e < -.06; this.k.r = e > .06; if (bad.some(o => { const n = o.d - this.dist; return n < this.v * .3 + .4 && n > .5 && near(o.a, this.a) < (o.k === 'zip' ? 2.1 : .9) && o.k !== 'peg'; })) { this.jump(); this.k.j = 1; } else this.k.j = 0; },
};
