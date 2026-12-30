'use strict';
/* ───────────────────────── Everyone else: customers, helpers, the cat, and the things in the lint trap ─────────────────────────
   Each of them is a little script (a generator) that runs one tick at a time. */
const NAMES = ['Ada', 'Bruno', 'Cleo', 'Dev', 'Edie', 'Faye', 'Gil', 'Hana', 'Ike', 'June', 'Kofi', 'Lou', 'Mina', 'Ned', 'Opal', 'Pim', 'Quinn', 'Ruth', 'Sol', 'Tess', 'Uma', 'Vic', 'Wren', 'Xavi', 'Yara', 'Zed', 'Bea', 'Cato', 'Dot Jr.', 'Enzo', 'Flo', 'Gus-Gus', 'Hugo', 'Ivy', 'Jo', 'Kit', 'Lars', 'Maude', 'Nico', 'Otis', 'Pearl', 'Roo', 'Stan', 'Tilly', 'Walt', 'Zora'];
const DOORZ = -.45, QX = [-.9, -1.55, -2.2, -2.85, -5.05, -5.7];

Object.assign(Game, {
  person(o) { const side = o.side ?? (rnd.chance(.5) ? 1 : -1), p = new Walker(o.look || randomLook(rnd), side > 0 ? Shop.W / 2 + 12 + rnd() * 3 : Shop.W / 2 - 12 - rnd() * 3, rnd.range(1.4, 2.2), side > 0 ? -PI / 2 : PI / 2); Object.assign(p, { v: rnd.range(1.75, 2.15), pat: 1, st: 'in', carry: [], name: rnd.pick(NAMES), side, itch: rnd.range(5, 12), n: _uid++, tol: 1 }, o); if (o.x !== undefined) p.x = o.x; if (o.z !== undefined) p.z = o.z; this.people.push(p); return p; },
  qpos(i) { const [cx, , cz] = Shop.pos(this.counter()); return [cx + (QX[i] ?? -6), cz + .95, i ? PI / 2 : PI]; },
  pickPos(i) { const [cx, , cz] = Shop.pos(this.counter()); return [cx + .8 + i * .62, cz + .95, PI]; },

  /* a customer with something to wash */
  arrive(o = {}) {
    const D = this.day, mix = D.mix || {}, K = o.cast ? CAST[o.cast] : null, p = this.person(K ? { look: LOOKS[K.look], name: K.n, cast: o.cast, pick: K, ...o } : o), r = K ? K.rule : null, gk = { scrub: 'stain', press: 'press', xl: 'xl' }[D.goal.k], left = 1 + this.sched.filter(e => e.k === 'c').length, yes = k => { const give = k === gk ? (D.goal.n + 2 - (this.d.given || 0)) / left : 0, y = rnd.chance(max(mix[k] || 0, give)); if (y && k === gk) this.d.given = (this.d.given || 0) + 1; return y; }, q = {};
    if (mix.label) q.temp = rnd.int(1, 3); if (yes('stain')) q.stain = 1; if (yes('heat')) q.heat = rnd.int(1, 2); if (yes('xl') && Shop.items.some(i => i.I.xl)) q.xl = 1; else if (yes('press') && Shop.has('press')) q.press = 1; q.rule = r;
    if (r === 'mess') q.stain = Shop.has('sink') ? 1 : 0; if (r === 'ghost') Object.assign(q, { temp: 1, heat: 0, stain: 0, press: 0, xl: 0, cloth: ['#f4f6fb'] }); if (r === 'cold') Object.assign(q, { temp: 1, heat: mix.heat ? 1 : 0 }); if (r === 'sail') { q.xl = 1; q.press = 0; q.stain = 0; q.cloth = ['#f3ead7', '#e9dcc0', '#fbf7ec']; } if (r === 'flicker') q.temp = 1; if (r === 'long') Object.assign(q, { press: 0, xl: 0, cloth: ['#efe6cf', '#e6dab8'] }); if (r === 'rush') p.tol = .62; if (r === 'royal') p.tol = .85; if (r === 'calm') p.tol = 1.9; if (r === 'heavy') Object.assign(q, { press: 0, xl: 0, cloth: ['#aab4bb', '#c9d1d6', '#8f999f'] }); if (p.cast) p.cloth = q.cloth;
    p.o = this.makeOrder(p, q); const l = this.makeLoad(p.o); if (r !== 'ghost') { l.at = { w: p }; p.carry.push(l); } else { p.noload = 1; l.at = { w: p }; p.carry.push(l); } if (r === 'sneak') { p.x = ROOM.DOOR + 1; p.z = -.55; p.sneak = 1; } p.co = customer(p); return p;
  },
  arriveSelf() { const p = this.person({ self: 1 }); p.o = { id: _uid++, tag: 0, col: rnd.pick(TAGC), cloth: rnd.shuffle(CLOTH).slice(0, 5), got: {}, p, rule: null, born: this.time, temp: 0, heat: 0 }; const l = this.makeLoad(p.o); l.at = { w: p }; p.carry.push(l); p.co = selfServe(p); return p; },

  stepPeople(dt) {
    const hard = lerp(.66, 1.58, clamp((Save.day - 1) / 13)) * (this.day.rush || 1) / this.patienceK(), closing = this.phase === 'closing' ? .6 : 1, rosa = this.staff.some(s => s.key === 'rosa');
    for (const p of this.people) {
      if (p.st === 'queue' || p.st === 'wait') { const c = p.seat ? 1 / (ITEMS[p.seat.it.k].comfy || 1) * .82 : 1.12; const rate = p.st === 'queue' ? .0125 * (rosa ? .55 : 1) : .0066 * c; if (!this.tut) p.pat -= rate * hard * closing / p.tol * dt; if (p.pat <= 0 && !p.gone) { p.pat = 0; storm(p); } }
      const g = p.p; g.g.carry = p.carry.length && !p.noload || p.bundle ? 1 : 0; const m = p.pat; if (!p.fixed) { g.eyesNow = p.st === 'mad' ? EYE.angry : p.glad ? EYE.happy : m < .28 && (p.st === 'wait' || p.st === 'queue') ? EYE.angry : m < .5 && !p.cast ? EYE.bored : undefined; g.mouthNow = p.st === 'mad' ? MOUTH.shout : p.glad ? MOUTH.grin : m < .28 && p.st !== 'out' ? MOUTH.grit : m < .5 && !p.cast ? MOUTH.flat : undefined; }
      if (p.co) { const r = p.co.next(dt); if (r.done) p.co = null; } p.step(dt, this.slowFoam(p)); if (p.say) { p.say.t -= dt; if (p.say.t < 0) p.say = null; }
    }
    /* keep people from standing inside each other */
    const all = [...this.people, ...this.staff]; for (const p of all) { let ox = 0, oz = 0; if (!p.seat || p.path) for (const q of [...all, this.player]) { if (q === p || !q || q.hidden) continue; const dx = p.x - q.x, dz = p.z - q.z, d = hypot(dx, dz); if (d < .46 && d > .001) { const k = (.46 - d) / d * .6; ox += dx * k; oz += dz * k; } else if (d <= .001) ox += (p.n % 2 ? .1 : -.1); } const l = hypot(ox, oz); if (l > .24) { ox *= .24 / l; oz *= .24 / l; } if (p.z < .1 && !Shop.free(p.x + ox, p.z + oz, .08)) ox = oz = 0; p.ox = damp(p.ox, ox, 7, dt); p.oz = damp(p.oz, oz, 7, dt); }
    this.people = this.people.filter(p => !p.gone);
  },
  slowFoam(p) { for (const f of this.foam) if (dist2(p.x, p.z, f.x, f.z) < .45) return .55; return 1; },
  speak(p, t, d = 3) { if (!p || p.hidden) return; p.say = { s: t, t: d }; p.p.talk = min(1.2, t.length * .04); },

  /* seats, spots and things to do while waiting */
  seatFor(p) { let best = null, bd = 1e9; for (const it of Shop.items) if (it.sit) it.sit.forEach((q, i) => { if (q) return; const [x, z] = this.seatPos(it, i), d = dist2(p.x, p.z, x, z) - (ITEMS[it.k].comfy || 1) * 2 + rnd(); if (d < bd) { bd = d; best = { it, i }; } }); return best; },
  seatPos(it, i) { const n = ITEMS[it.k].seats; return Shop.local(it, n > 1 ? (i ? .46 : -.46) * (it.k === 'sofa' ? .78 : 1) : 0, it.k === 'throne' ? .06 : .02); },
  amenFor() { const l = Shop.items.filter(i => i.I.kind === 'amen' && !i.user); return l.length ? rnd.pick(l) : null; },
  spotFor(p) { for (let i = 0; i < 30; i++) { const x = rnd.range(.6, Shop.W - .6), z = -rnd.range(1.4, 4.4); if (Shop.free(x, z, .3) && !this.people.some(q => q !== p && dist2(q.x, q.z, x, z) < .8) && Shop.path(p.x, p.z, x, z)) return [x, z]; } return [ROOM.DOOR - 1.2, -.6]; },
  unseat(p) { if (p.seat) { const s = p.seat; if (s.it.sit[s.i] === p) s.it.sit[s.i] = null; const [x, z] = Shop.local(s.it, 0, 0); p.p.g.sit = 0; const a = s.it.rot * PI / 2, q = this.seatPos(s.it, s.i); p.x = q[0] + sin(a) * .62; p.z = q[1] + cos(a) * .62; p.seat = null; } if (p.amen) { p.amen.user = null; p.amen = null; } p.p.g.phone = p.p.g.cross = p.p.g.work = 0; p.p.g.hp = 0; p.p.g.hy = 0; },
});

function* arrive(p) { const D = ROOM.DOOR; if (!p.sneak) { p.route([[D + rnd.range(-.2, .2), 1.0], [D, .3], [D, DOORZ]], null); while (p.path) { yield; if (p.z < .35 && !p.rang) { p.rang = 1; Bus.emit('bell', p); World.scare(p.x, p.z + 1, 2); } } } else { Bus.emit('puff', p.x, .7, p.z, '#4a5270'); } }
function* leave(p) { p.st = 'out'; Game.unseat(p); const D = ROOM.DOOR; if (p.sneak) { yield* pause(.5); Bus.emit('puff', p.x, .7, p.z, '#4a5270'); p.gone = true; return; } yield* walk(p, D + rnd.range(-.15, .15), DOORZ); p.route([[D, .5], [D + p.side * -1.5, 1.4 + rnd() * .6], [p.side > 0 ? -14 : Shop.W + 14, 1.5 + rnd() * .6]], null); while (p.path) yield; p.gone = true; }
/* walk, but drop everything if they're called to the counter */
function* amble(p, x, z, face, direct) { if (!p.go(x, z, face, direct)) return; while (p.path) { yield; if (p.call) { p.stop(); return; } } }

function* customer(p) {
  yield* arrive(p); const G = Game; if (G.queue.length >= QX.length || G.phase !== 'open') { G.speak(p, 'Bit full. I\u2019ll come back.'); G.inc('turned'); G.lose(p.o); yield* leave(p); return; }
  G.queue.push(p); p.st = 'queue'; let slot = -1; Bus.emit('queue', p);
  while (p.st === 'queue') {
    const i = G.queue.indexOf(p); if (i !== slot) { slot = i; const [x, z, a] = G.qpos(i); p.go(x, z, a); p.ready = 0; } if (!p.path && slot === 0 && !p.ready) { p.ready = 1; Bus.emit('front', p); if (p.cast && !p.hiDone) { p.hiDone = 1; G.speak(p, rnd.pick(CAST[p.cast].hi), 5); } }
    if (!p.path && slot > 0 && rnd.chance(.0006)) G.speak(p, rnd.pick(p.pat < .4 ? CHAT.slow : CHAT.wait)); if (p.pat < .4) p.p.g.cross = 1; yield;
  }
  p.p.g.cross = 0; let idle = 0; yield* pause(.25); while (p.hidden) yield;
  while (!p.call) {
    if (!p.seat && !p.stood) { const s = G.seatFor(p); if (s) { s.it.sit[s.i] = p; p.seat = s; const a = s.it.rot * PI / 2, [x, z] = G.seatPos(s.it, s.i), fx = x + sin(a) * .74, fz = z + cos(a) * .74; yield* amble(p, fx, fz, a); if (p.call) break; if (dist2(p.x, p.z, fx, fz) > .5) { s.it.sit[s.i] = null; p.seat = null; p.stood = 1; continue; } p.p.g.sit = 1; yield* amble(p, x, z, a, true); p.face = a; if (rnd.chance(.4)) p.p.g.phone = 1; } else { const [x, z] = G.spotFor(p); p.stood = 1; yield* amble(p, x, z, rnd.range(-1, 1)); if (rnd.chance(.5)) p.p.g.phone = 1; } }
    idle += yield; p.p.g.hp = p.p.g.phone ? .35 : 0; if (p.pat < .35) { p.p.g.phone = 0; if (!p.seat) p.p.g.cross = 1; }
    if (idle > p.itch && !p.call) {
      idle = 0; p.itch = rnd.range(9, 19); const a = rnd.chance(.62) ? G.amenFor() : null, near = a && Shop.nearest(a, p.x, p.z); if (a && near) { G.unseat(p); a.user = p; p.amen = a; p.stood = 0; const [x, z, f] = near.p; yield* amble(p, x, z, f); if (!p.call) { p.p.g.work = a.I.use === 'game' || a.I.use === 'tune' ? .7 : 0; p.p.g.phone = a.I.use === 'read' ? 1 : 0; let t = rnd.range(3.5, 6); Bus.emit('amen', a, p); while (t > 0 && !p.call) t -= yield; if (!p.call) { p.pat = min(1, p.pat + a.I.joy / 100 * .9); if (a.I.pay) { G.inc('amen', a.I.pay); G.earn(a.I.pay, p.x, 1.3, p.z, 'amen'); } if (rnd.chance(.04) && Shop.free(p.x, p.z + .5, .1) && a.I.use !== 'game' && !Shop.has('trash')) G.puddles.push({ x: p.x, z: p.z + .4, r: .34, a: 0, t: 0, seed: rnd() }); } } G.unseat(p); }
      else if (rnd.chance(.5)) G.speak(p, rnd.pick(p.pat < .4 ? CHAT.slow : CHAT.wait), 3.4);
    }
  }
  /* called to the counter */
  G.unseat(p); p.st = 'call'; if (!p.direct && p.o.rule !== 'ghost') { const s = G.people.filter(q => q !== p && q.st === 'call' && !q.direct).length % 3, [x, z, a] = G.pickPos(s); yield* walk(p, x, z, a); while (p.o.load && p.o.load.ft < 1) yield; } else if (p.o.rule !== 'ghost') { p.face = atan2(G.player.x - p.x, G.player.z - p.z); yield* pause(.3); } yield* pause(.15);
  const o = p.o, l = o.load; if (o.rule !== 'ghost') { p.bundle = { col: o.col, a: o.cloth[0], b: o.cloth[1] || o.cloth[0], c: o.cloth[2] || o.cloth[0], k: l && l.shrunk ? .55 : o.xl ? 1.25 : 1, pink: l && l.pink }; } const s = G.settle(o, p); p.glad = s >= 4; if (s >= 4) p.p.hop = .7; yield* pause(s >= 4 ? 1 : .8); G.speak(p, p.cast ? (s >= 4 ? CAST[p.cast].ok : CAST[p.cast].bad) : rnd.pick(s >= 5 ? CHAT.love : s >= 3 ? CHAT.ok : CHAT.bad), p.cast ? 4 : 2.6); yield* leave(p);
}
/* that's it, they're going to MegaWash */
function storm(p) { const G = Game, i = G.queue.indexOf(p); if (i >= 0) G.queue.splice(i, 1); G.unseat(p); p.hidden = false; p.st = 'mad'; p.carry.length = 0; if (p.self) { if (p.at) p.at.user = null; } else G.lose(p.o); G.inc('lost'); Save.tot.lost++; Save.rep = clamp(Save.rep - .12, 1, 5); G.miss(); Bus.emit('storm', p); G.speak(p, p.cast ? CAST[p.cast].bad : rnd.pick(CHAT.mad), 3); p.co = (function* () { p.p.shock = .4; yield* pause(.5); p.v = 2.7; yield* leave(p); })(); }

function* selfServe(p) {
  const G = Game; yield* arrive(p); let t = 0; const find = k => Shop.items.find(i => i.I.coin && i.I.kind === k && !i.user && !i.jam && i.s.d[0].st === 'idle');
  for (const k of ['washer', 'dryer']) {
    let it = null; t = 0; while (!(it = find(k))) { t += yield; if (!p.stood) { p.stood = 1; const [x, z] = G.spotFor(p); yield* walk(p, x, z, 0); } if (t > 26 || (k === 'washer' && G.phase !== 'open')) { G.speak(p, k === 'washer' ? 'All the coin ones are taken.' : 'I\u2019ll hang it up at home.'); if (p.o.load) G.dropLoad(p.o.load); yield* leave(p); return; } }
    G.unseat(p); it.user = p; p.at = it; p.stood = 0; const q = Shop.nearest(it, p.x, p.z); if (!q) { it.user = null; G.dropLoad(p.o.load); yield* leave(p); return; } yield* walk(p, ...q.p); if (rnd.chance(.3)) G.speak(p, rnd.pick(CHAT.self), 2.6); p.p.g.work = 1; yield* pause(1.1); p.p.g.work = 0; const l = p.o.load, d = it.s.d[0]; G.start(it, 0, l, 2); it.coins += (k === 'washer' ? 3 : 2) + (k === 'washer' && Shop.has('soapdisp') ? 1 : 0); Bus.emit('quarters', it);
    const s = G.seatFor(p); if (s && rnd.chance(.8)) { s.it.sit[s.i] = p; p.seat = s; const a = s.it.rot * PI / 2, [x, z] = G.seatPos(s.it, s.i); yield* walk(p, x + sin(a) * .74, z + cos(a) * .74, a); p.p.g.sit = 1; yield* walk(p, x, z, a, true); p.p.g.phone = 1; } else { p.p.g.phone = rnd.chance(.6) ? 1 : 0; } while (d.st !== 'done') yield; yield* pause(rnd.range(.5, 2)); G.unseat(p); yield* walk(p, ...q.p); if (d.load) { G.unload(it, 0, p); } it.user = null; p.at = null; yield* pause(.3);
  }
  const o = p.o; if (o.load) G.dropLoad(o.load); p.bundle = { col: o.col, a: o.cloth[0], b: o.cloth[1], c: o.cloth[2], k: 1 }; p.glad = 1; G.inc('self'); Save.rep = clamp(Save.rep + (4.2 - Save.rep) * .02, 1, 5); yield* leave(p);
}

/* ── staff ── */
const free = (k, l) => Shop.items.find(i => i.I.kind === k && !i.I.coin && !i.jam && !i.glow && (!i.res || i.res === l.w) && (!l.xl || i.I.xl || k !== 'washer') && i.s.d.some(d => d.st === 'idle'));
const doneIn = k => { for (const i of Shop.items) if (i.I.kind === k && !i.I.coin && !i.res && !i.glow) { const n = i.s.d.findIndex(d => d.st === 'done' && !(k === 'dryer' && d.load.o.p && d.load.o.p.self)); if (n >= 0) return { it: i, n }; } return null; };
const shelved = (st, f = () => true) => { let best = null; for (const it of Shop.items) if (it.slots) for (const l of it.slots) if (l && l.stage === st && !l.res && f(l) && (!best || l.o.born < best.l.o.born)) best = { it, l }; return best; };
const shelfFree = () => Shop.items.find(i => i.slots && i.slots.includes(null));
function* to(w, it) { const n = Shop.nearest(it, w.x, w.z); if (!n) { yield* pause(.5); return false; } w.route(n.q, n.p[2]); while (w.path) yield; yield* pause(.12); return true; }
function* doing(w, t) { w.p.g.work = 1; yield* pause(t / (Game.perk('staff') ? 1.08 : 1)); w.p.g.work = 0; }
function* idle(w, x, z, a = 0) { if (dist2(w.x, w.z, x, z) > .7 && Shop.free(x, z, .15)) { w.go(x, z, a); let t = 0; while (w.path && t < 1.2) t += yield; w.face = a; } else yield* pause(.4); }

const JOBS = {
  *rin(w) {
    const G = Game; for (;;) {
      const l = w.carry[0]; if (l) {
        const k = l.stage === 'dirty' ? 'washer' : l.stage === 'wet' ? 'dryer' : null; if (k === 'washer' && l.o.stain && !l.scrubbed) { const s = Shop.items.find(i => i.k === 'sink'); if (s) { yield* to(w, s); yield* doing(w, 2.4); if (w.carry[0] === l) { l.scrubbed = 1; } continue; } }
        const it = k && free(k, { w, xl: l.o.xl }); if (it) { it.res = w; if (yield* to(w, it)) { const i = it.s.d.findIndex(d => d.st === 'idle'); if (i >= 0 && w.carry[0] === l) { yield* doing(w, .5); if (it.s.d[i].st === 'idle' && w.carry[0] === l) { if (k === 'washer' && l.o.rule === 'flicker') it.s.d[i].want = 2; G.start(it, i, l, k === 'washer' ? (l.o.rule === 'flicker' ? 2 : l.o.temp || 2) : l.o.heat || 2); } } } it.res = null; continue; }
        const s = shelfFree(); if (s && k !== 'dryer') { yield* to(w, s); if (w.carry[0] === l) G.shelve(l, s); } else yield* pause(.5); continue;
      }
      const a = doneIn('washer'); if (a && free('dryer', { w })) { a.it.res = w; if (yield* to(w, a.it)) { const d = a.it.s.d[a.n]; if (d.st === 'done') G.unload(a.it, a.n, w); } a.it.res = null; continue; }
      const s = shelved('dirty', l => free('washer', { w, xl: l.o.xl })) || shelved('wet', () => free('dryer', { w })); if (s) { s.l.res = w; yield* to(w, s.it); s.l.res = null; if (s.it.slots.includes(s.l)) { G.move(s.l, { w }); } continue; }
      if (!Save.staff.rosa && G.front() && free('washer', { w, xl: G.front().o.xl })) { yield* to(w, G.counter()); if (G.front()) G.take(w); continue; } yield* idle(w, 3.4, -5.4, 0);
    }
  },
  *fern(w) {
    const G = Game; for (;;) {
      const l = w.carry[0]; if (l) {
        if (l.stage === 'folded') { yield* to(w, G.counter()); if (w.carry[0] === l) G.handIn(l, w); continue; } const k = l.o.press ? 'press' : 'fold', it = Shop.items.find(i => i.I.kind === k && (!i.res || i.res === w)); if (!it) { yield* pause(.5); continue; } it.res = w; if (yield* to(w, it)) { yield* doing(w, l.o.xl ? 5 : 3.6); if (w.carry[0] === l) { l.stage = 'folded'; l.o.got.fold = .9; Bus.emit('folded', l, .9, it); } } it.res = null; continue;
      }
      const a = doneIn('dryer'); if (a) { a.it.res = w; if (yield* to(w, a.it)) { if (a.it.s.d[a.n].st === 'done') { const l = G.unload(a.it, a.n, w); } } a.it.res = null; continue; } const s = shelved('dry') || shelved('folded'); if (s) { s.l.res = w; yield* to(w, s.it); s.l.res = null; if (s.it.slots.includes(s.l)) G.move(s.l, { w }); continue; } yield* idle(w, 6.4, -5.4, 0);
    }
  },
  *rosa(w) {
    const G = Game; for (;;) {
      const l = w.carry[0]; if (l) { const s = shelfFree(); if (s) { yield* to(w, s); if (w.carry[0] === l) G.shelve(l, s); } else { yield* pause(.6); } continue; }
      if (G.front()) { const n = G.counter(); yield* to(w, n); yield* doing(w, .5); if (G.front()) { G.take(w); } continue; } const [cx, , cz] = Shop.pos(G.counter()); yield* idle(w, cx - .9, cz - .86, 0);
    }
  },
  /* Max does the one thing his sixty machines never could: he talks to people */
  *max(w) {
    const G = Game, met = new Map(); for (;;) {
      const c = G.people.filter(p => p.o && !p.self && !p.hidden && !p.call && !p.gone && (p.st === 'wait' || p.st === 'queue') && p.pat < .78 && (met.get(p) || 0) < 2).sort((a, b) => a.pat - b.pat)[0]; if (!c) { yield* idle(w, Shop.W * .5 - 2.6, -1.3, 0); continue; }
      let at = null; for (const [dx, dz] of [[.75, .1], [-.75, .1], [.55, .6], [-.55, .6], [0, .8], [.6, -.55], [-.6, -.55]]) if (Shop.free(c.x + dx, c.z + dz, .16)) { at = [c.x + dx, c.z + dz]; break; } if (!at) { met.set(c, 2); continue; } w.go(at[0], at[1], atan2(c.x - at[0], c.z - at[1])); while (w.path) yield;
      if (c.gone || c.call || dist2(w.x, w.z, c.x, c.z) > 2.2) { yield* pause(.4); met.set(c, (met.get(c) || 0) + 1); continue; } w.face = atan2(c.x - w.x, c.z - w.z); G.speak(w, rnd.pick(CHAT.max), 2.6); w.p.talk = 1.4; yield* pause(1.7); if (!c.gone && !c.call) { c.pat = min(1, c.pat + .2); Bus.emit('love', c); } met.set(c, (met.get(c) || 0) + 1); yield* pause(.8);
    }
  },
  *gus(w) {
    const G = Game; for (;;) {
      if (!G.power) { yield* to(w, G.fuse); yield* doing(w, 4.5); if (!G.power) G.lightsOn(); continue; } if (G.foamer) { const f = G.foamer; yield* to(w, f); yield* doing(w, .8); if (G.foamer === f) { G.foamer = null; Bus.emit('foamoff', f); } continue; }
      const j = Shop.items.find(i => i.jam); if (j) { yield* to(w, j); while (j.jam) { w.p.g.work = 1; yield* pause(.55); if (j.jam) G.whack(j); } w.p.g.work = 0; continue; } const q = G.puddles[0]; if (q) { w.go(q.x, q.z + .3); while (w.path) yield; yield* doing(w, 1.3); G.mop(q, w); continue; } const c = Shop.items.find(i => i.I.kind === 'dryer' && i.lint >= .8 && !i.s.d.some(d => d.st === 'done')); if (c) { yield* to(w, c); yield* doing(w, 1.3); G.clean(c, w); continue; }
      const m = Shop.items.find(i => i.coins >= 8); if (m) { yield* to(w, m); yield* doing(w, .5); G.collect(m); continue; } yield* idle(w, 8.4, -5.2, 0);
    }
  },
};
Object.assign(Game, {
  spawnStaff() { this.staff = []; let i = 0; for (const k in STAFF) if (Save.staff[k]) { const s = STAFF[k], w = new Walker(typeof s.look === 'string' ? LOOKS[s.look] : { ...LOOKS[s.look], apron: k === 'rin' || k === 'gus' ? undefined : '#ffc531' }, 3.5 + i * 1.6, -2.6, 0); w.key = k; w.name = s.n; w.v = 2.25 * (this.perk('staff') ? 1.08 : 1); w.carry = []; w.n = 9000 + i++; w.pat = 1; this.staff.push(w); } },
  startStaff() { for (const w of this.staff) w.co = JOBS[w.key](w); },
  stepStaff(dt) { for (const w of this.staff) { w.p.g.carry = w.carry.length ? 1 : 0; if (w.co) w.co.next(dt); w.step(dt, this.slowFoam(w)); if (w.say) { w.say.t -= dt; if (w.say.t < 0) w.say = null; } } },
});

/* ── Lint, the cat ── */
function* catLife(c) {
  const G = Game; for (;;) {
    const opt = []; for (const it of Shop.items) { const I = it.I; if (I.kind === 'dryer' && it.k !== 'dryStack') opt.push({ it, y: MK[it.k].h, w: it.s.d.some(d => d.run) || it.hot > 0 ? 7 : 1 }); if (it.k === 'catbed') opt.push({ it, y: .07, w: 3 }); if (it.k === 'cattree') opt.push({ it, y: 1.25, lx: -.18, lz: -.05, w: 4 }); if (it.k === 'sofa' && !it.sit[0]) opt.push({ it, y: .48, lx: -.3, w: 2, seat: 0 }); if (I.kind === 'counter') opt.push({ it, y: .94, lx: .15, w: 1.2, back: 1 }); }
    const o = rnd.chance(.72) && opt.length ? rnd.weighted(opt, o => o.w) : null; c.sit = 0; c.sleep = 0;
    if (o) {
      const n = Shop.nearest(o.it, c.x, c.z); if (!n) { yield* pause(1); continue; } yield* catWalk(c, n.q); const [x, z] = Shop.local(o.it, o.lx || 0, o.lz || 0), a = rnd.range(-1.2, 1.2); c.a = atan2(x - c.x, z - c.z); yield* pause(.35); yield* catJump(c, x, o.y, z); c.on = o.it; c.a = o.it.rot * PI / 2 + a; let t = rnd.range(9, 26); c.sleep = 1; while (t > 0 && Shop.items.includes(o.it) && !(o.seat !== undefined && o.it.sit[o.seat])) { t -= yield; if (c.purr > 0) t = max(t, 3); if (o.it.jam) break; }
      c.sleep = 0; yield* pause(.5); const m = Shop.nearest(o.it, c.x, c.z) || n; yield* catJump(c, n.p[0], 0, n.p[1]); c.on = null;
    } else { let x = 0, z = 0; for (let i = 0; i < 12; i++) { x = rnd.range(.6, Shop.W - .6); z = -rnd.range(.6, Shop.D - 1.4); if (Shop.free(x, z, .25)) break; } const q = Shop.path(c.x, c.z, x, z); if (q) yield* catWalk(c, q); c.sit = 1; let t = rnd.range(3, 9); while (t > 0) { t -= yield; if (c.purr > 0) t = max(t, 2); } }
  }
}
function* catWalk(c, pts) { c.sit = c.sleep = 0; for (const [x, z] of pts) { for (;;) { const dt = yield; if (c.purr > 13) { c.wk = 0; continue; } const dx = x - c.x, dz = z - c.z, d = hypot(dx, dz); if (d < .05) break; c.a = dampAng(c.a, atan2(dx, dz), 9, dt); const s = min(d, 1.05 * dt); c.x += dx / d * s; c.z += dz / d * s; c.wk = damp(c.wk, 1, 8, dt); c.ph += dt * 9; } } c.wk = 0; }
function* catJump(c, x, y, z) { const a = c.x, b = c.y, e = c.z, h = abs(y - b) * .35 + .22; let t = 0; Bus.emit('catjump', c); while (t < 1) { t = min(1, t + (yield) / .42); c.x = lerp(a, x, t); c.z = lerp(e, z, t); c.y = lerp(b, y, t) + sin(t * PI) * h; } c.y = y; }
Object.assign(Game, {
  spawnCat() { const c = { type: 'cat', x: ROOM.DOOR - .9, z: -2.2, y: 0, a: .4, wk: 0, sleep: 0, sit: 1, sl: 0, st: 1, t: 0, ph: 0, hy: 0, bl: 2, purr: 0 }; c.co = catLife(c); this.cat = c; },
  stepCat(dt) { const c = this.cat; if (!c) return; c.t += dt; c.purr = max(0, c.purr - dt); c.bl -= dt; if (c.bl < -.13) c.bl = rnd.range(2, 6); c.co.next(dt); c.sl = damp(c.sl, c.sleep, 5, dt); c.st = damp(c.st, c.sit, 5, dt); const P = this.player; if (P && c.sleep < .5) c.hy = damp(c.hy, clamp(wrapPi(atan2(P.x - c.x, P.z - c.z) - c.a), -.9, .9), 4, dt); },

  /* ── lintlings: fast, fluffy, sticky-fingered ── */
  raid(n = 3) { const dr = Shop.items.filter(i => i.I.kind === 'dryer'); if (!dr.length) return; for (let i = 0; i < n; i++) { const it = rnd.pick(dr), d = it.I.kind && MK[it.k].doors[0], [x, z] = Shop.local(it, 0, .55), act = this.orders.filter(o => o.state === 'active' && !o.got.sock && o.rule !== 'ghost' && o.load), o = !Save.friends && act.length ? rnd.pick(act) : null; if (o) o.got.sock = 1; this.lings.push({ x, z, y: d.y, vy: 1.6, a: 0, ph: rnd() * 9, s: rnd.range(.85, 1.15), col: rnd.pick(['#b9b3c9', '#c9bfae', '#a9b8c4', '#d6b8c4']), sock: o ? o.cloth[0] : rnd.pick(CLOTH), o, t: i * -.5, life: rnd.range(13, 18), path: null, pi: 0, home: it, n: _uid++ }); } Bus.emit('raid', n); },
  stepLings(dt) {
    const P = this.player; for (const l of this.lings) {
      l.t += dt; if (l.t < 0) continue; l.ph += dt * 11; if (l.y > 0 || l.vy > 0) { l.vy -= 7 * dt; l.y = max(0, l.y + l.vy * dt); if (!l.y) l.vy = 0; } const flee = P && dist2(l.x, l.z, P.x, P.z) < 1.5 && !Save.friends;
      if (l.t > l.life && !l.diving) { l.diving = 1; const n = Shop.nearest(l.home, l.x, l.z); l.path = n ? n.q : null; l.pi = 0; if (!n) { l.gone = 1; continue; } } if (!l.path && l.diving) { l.gone = 1; Bus.emit('dive', l); continue; }
      if (!l.path || flee && !l.diving && (l.re = (l.re || 0) - dt) < 0) { l.re = .5; let b = null, bs = -1e9; for (let i = 0; i < 9; i++) { const x = rnd.range(.4, Shop.W - .4), z = -rnd.range(.4, Shop.D - .5); if (!Shop.free(x, z, .15)) continue; const s = (P ? min(4, dist2(x, z, P.x, P.z)) : 0) - dist2(x, z, l.x, l.z) * .35 + rnd(); if (s > bs) { bs = s; b = [x, z]; } } l.path = b && Shop.path(l.x, l.z, b[0], b[1]); l.pi = 0; }
      if (l.path) { const [x, z] = l.path[l.pi], dx = x - l.x, dz = z - l.z, d = hypot(dx, dz), v = (flee ? 2.75 : 2.1) * dt * (.5 + abs(sin(l.ph)) * .9); l.a = dampAng(l.a, atan2(dx, dz), 12, dt); if (d <= v) { l.x = x; l.z = z; if (++l.pi >= l.path.length) l.path = null; } else { l.x += dx / d * v; l.z += dz / d * v; } }
      if (Save.friends) for (const q of this.puddles) if (dist2(l.x, l.z, q.x, q.z) < .5) { this.mop(q, l); break; }
    } this.lings = this.lings.filter(l => !l.gone);
  },
  catchLing(l) { if (l.gone) return; l.gone = 1; if (l.o) l.o.got.sock = 0; this.inc('lintlings'); Save.tot.lintlings++; Bus.emit('caught', l); if (!l.o && rnd.chance(.45) || Save.friends && rnd.chance(.5)) this.findSock(l.x, .4, l.z); else this.earn(2, l.x, .5, l.z, 'finds'); },

  /* ── Max's Spinbots: they look for plugs ── */
  sabotage(n = 3) { for (let i = 0; i < n; i++) { const w = new Walker(LOOKS.spinner, ROOM.DOOR, 1.2 + i * .7, PI); w.scale = .62; w.v = 1.5; w.carry = []; w.n = 8000 + i; w.wait = i * .8; w.co = (function* () { yield* pause(w.wait); w.route([[ROOM.DOOR, DOORZ]]); while (w.path) yield; for (;;) { const m = rnd.pick(Shop.items.filter(i => i.s && !i.jam)); if (!m) { yield* pause(1); continue; } yield* to(w, m); w.p.g.work = 1; yield* pause(2.6); w.p.g.work = 0; if (!m.jam) Game.jamIt(m); yield* pause(1); } })(); this.bots.push(w); } Bus.emit('bots'); },
  stepBots(dt) { for (const b of this.bots) { if (b.fly) { b.fly += dt; b.y = b.fly * 5 - b.fly * b.fly * 4; b.z += dt * 5; b.a += dt * 16; if (b.fly > 1.6) b.gone = 1; continue; } b.co.next(dt); b.step(dt); } this.bots = this.bots.filter(b => !b.gone); },
  whackBot(b) { if (b.fly) return; b.fly = .01; b.co = null; this.inc('bots'); Bus.emit('botdown', b); },
});
