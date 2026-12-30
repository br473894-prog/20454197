'use strict';
/* ───────────────────────── The game itself: orders, machines, and what your hands are doing ───────────────────────── */
const TAGC = ['#ef5a3c', '#2f86c9', '#ffc531', '#3c9a78', '#ef8fb0', '#8d6bc0', '#ef8a2a', '#58b7c4'];
const CLOTH = ['#ef5a3c', '#2f86c9', '#ffc531', '#f7f1e3', '#e98aa9', '#3c9a78', '#4a4f8a', '#9a62ad', '#e8833a', '#57b8b0', '#c23a55', '#8fb7dd', '#ffffff', '#f3d9a8'];
const TEMPW = ['#a8d4ea', '#9fd2ee', '#bfe0c8', '#f2c9b0'];
const newSave = () => ({
  v: 1, name: 'LUCKY SOCK', you: { hair: 'curly', hairc: '#7a4a28', skin: '#f0c39c', top: '#2f86c9', apron: '#ffc531', glasses: 0 }, day: 1, cash: 40, rep: 3, W: 10, items: FIRST_SHOP.map(o => ({ rot: 0, ...o })), stock: {}, up: {}, staff: {}, socks: Array(24).fill(0), hearts: {}, gifts: {},
  big: {}, floor: [0, 0], wall: [0, 0], own: { f: [0], w: [0] }, awn: 0, neon: 0, dirt: .85, debt: 0, friends: false, done: false, seen: {}, tot: { served: 0, earned: 0, stars5: 0, socks: 0, lost: 0, perfect: 0, lintlings: 0, pets: 0, days: 0 }, best: {}, hist: [],
});
let Save = newSave();

const Game = {
  phase: 'title', time: 0, len: 120, slow: 1, slowTo: 1, power: 1, people: [], queue: [], orders: [], loads: [], staff: [], puddles: [], foam: [], lings: [], bots: [], cat: null, player: null, d: null, day: null, tut: null, tick: 0, hour: 9, streak: 0, busy: null, mega: 0, tagN: 0, gold: 0, coffee: 0, joy: 0, trade: 1,

  up(k) { return Save.up[k] || 0; }, perk(k) { return Shop.items.some(i => ITEMS[i.k].perk === k); },
  cap() { return 1 + this.up('bag'); },
  sockLv(k) { const p = SOCKP.find(q => q[1] === k); let n = 0; for (const v of Save.socks) if (v) n++; return p && n >= p[0]; },
  goldT() { return 3.6 + (this.sockLv('gold') ? .5 : 0) + this.up('bell') * 1.5 + (this.perk('toasty') ? 1 : 0); },
  priceK() { return [1, 1.12, 1.25, 1.4][this.up('soap')] * (this.perk('price') ? 1.05 : 1) * (this.sockLv('luck') ? 1.1 : 1) * (.9 + Save.rep * .035) * (1 + (Save.day - 1) * .022) * (Save.big.mega ? 1.15 : 1); },
  streakK() { return 1 + min(this.streak, 10) * .1 * (this.up('punch') ? 1.5 : 1); },
  patienceK() { return 1 + Shop.vibeF * .11 + (this.perk('patience') ? .06 : 0) + (this.sockLv('calm') ? .05 : 0); },

  /* ── bookkeeping ── */
  inc(k, n = 1) { if (!this.d) return; this.d[k] = (this.d[k] || 0) + n; Bus.emit('stat', k, this.d[k]); },
  earn(n, x, y, z, why = 'wash') { n = round(n); if (!n) return; let pay = n; if (Save.debt > 0 && n > 2) { const c = min(Save.debt, ceil(n * .3)); Save.debt -= c; pay -= c; this.inc('repaid', c); } Save.cash += pay; Save.tot.earned += n; this.inc('earned', n); this.inc('from_' + why, n); Bus.emit('earn', pay, x, y, z, why); },
  spend(n) { if (Save.cash < n) return false; Save.cash -= n; Bus.emit('spend', n); return true; },

  /* ── orders and loads ── */
  makeOrder(p, o = {}) {
    let tag = 0; for (let i = 0; i < 24; i++) { const t = (this.tagN + i) % 24 + 1; if (!this.orders.some(q => q.tag === t)) { tag = t; this.tagN = t; break; } } const n = o.xl ? 3 : rnd.int(5, 7), cl = o.cloth || rnd.shuffle(CLOTH).slice(0, n);
    const O = { id: _uid++, tag, col: TAGC[(tag - 1) % 8], p, cast: p.cast || null, temp: 0, heat: 0, stain: 0, press: 0, xl: 0, rule: null, state: 'queue', got: { temp: null, heat: null, toasty: 0, fold: null, stain: 0, sock: 0 }, cloth: cl, born: this.time, ...o };
    O.price = (O.xl ? 17 : 10) + (O.press ? 4 : 0) + (O.stain ? 3 : 0) + (O.heat ? 1 : 0); this.orders.push(O); return O;
  },
  makeLoad(o) { const l = { id: _uid++, o, stage: 'dirty', scrubbed: 0, at: null, from: null, ft: 1, res: null, shrunk: 0, pink: 0 }; this.loads.push(l); o.load = l; return l; },
  /* where a load lives now, as a point: hands, shelf, tray, machine door */
  anchor(l) {
    const a = l.at; if (!a) return [0, -5, 0, 0]; if (a.w) { const w = a.w, i = max(0, w.carry.indexOf(l)), c = cos(w.a), s = sin(w.a), f = .34 + (w.scale - 1) * .1, y = (l.stage === 'folded' ? .46 : .42) + i * .235; return [w.x + w.ox + s * f, y, w.z + w.oz + c * f, w.a]; }
    if (a.it) { const it = a.it, k = it.I.kind; if (k === 'shelf') { const i = it.slots.indexOf(l), [x, z] = Shop.local(it, i % 2 ? .45 : -.45, 0); return [x, i < 2 ? .815 : .155, z, it.rot * PI / 2]; } if (k === 'counter') { const i = a.i, [x, z] = Shop.local(it, .72 + (i % 2) * .42, -.04); return [x, .94 + (i >> 1) * .16, z, it.rot * PI / 2 + (i % 3 - 1) * .08]; } if (k === 'fold') { const [x, z] = Shop.local(it, a.i || 0, 0); return [x, .86, z, it.rot * PI / 2]; }
      const M = MK[it.k]; if (M) { const q = M.doors[a.d || 0], [x, z] = Shop.local(it, q.x, M.d / 2 + .1); return [x, q.y - .2, z, it.rot * PI / 2]; } const [x, , z, r] = Shop.pos(it); return [x, .85, z, r]; } return [a.x, a.y || 0, a.z, a.a || 0];
  },
  move(l, at, d = .3) { const p = l.at ? (l.ft < 1 && l.now || this.anchor(l)) : null; this.detach(l); l.at = at; if (at.w) { at.w.carry.push(l); } if (p) { l.from = p; l.ft = 0; l.fd = d; } else l.ft = 1; },
  detach(l) { const a = l.at; if (!a) return; if (a.w) { const i = a.w.carry.indexOf(l); if (i >= 0) a.w.carry.splice(i, 1); } if (a.it) { if (a.it.slots) { const i = a.it.slots.indexOf(l); if (i >= 0) a.it.slots[i] = null; } if (a.it.s) { const d = a.it.s.d[a.d || 0]; if (d.load === l) d.load = null; } if (a.it.tray) a.it.tray = a.it.tray.filter(q => q !== l); } l.at = null; },
  dropLoad(l) { this.detach(l); const i = this.loads.indexOf(l); if (i >= 0) this.loads.splice(i, 1); },

  /* ── machines ── */
  fill(d, l, dry) { d.drum.clear(); const n = l.o.rule === 'ghost' ? 0 : l.o.xl ? 5 : l.o.cloth.length; for (let i = 0; i < n; i++) d.drum.add(C(l.pink ? mixHex(l.o.cloth[i % l.o.cloth.length], '#ff8fb8', .7) : l.o.cloth[i % l.o.cloth.length]), rnd.pick(LUMPS), d.drum.R * rnd.range(.27, .36) * (l.shrunk && dry ? .8 : 1) * (l.o.xl ? 1.15 : 1)); },
  start(it, i, l, prog) {
    const I = it.I, d = it.s.d[i], dry = I.kind === 'dryer', o = l.o; this.detach(l); d.load = l; l.at = { it, d: i }; d.st = 'run'; d.t = 0; d.prog = prog; d.gold = 0; this.fill(d, l, dry); it.wear += I.wear * (o.rule === 'heavy' ? 3 : 1) * (this.perk('fix') ? .75 : 1);
    d.dur = I.time * (dry && o.xl ? 1.25 : 1) * (dry && prog === 1 ? 1.1 : 1); if (dry && it.lint >= 1) d.dur *= 1.6; if (!dry && prog === 1 && this.perk('cold')) d.dur *= .85; if (!dry) d.water = C(TEMPW[prog] || TEMPW[0]);
    d.fail = this.jams() && rnd() < pow(clamp(it.wear), 2) * .55 * (this.perk('jam') ? .5 : 1) ? rnd.range(.25, .8) : 9; Bus.emit('start', it, d);
  },
  jams() { return Save.day >= 4; },
  jamIt(it) { if (it.jam) return; it.jam = 4; it.wear = max(it.wear, .5); Bus.emit('jam', it); },
  /* the wash decides what becomes of the clothes */
  washed(it, d) {
    const l = d.load, o = l.o; l.stage = 'wet'; if (o.xl) this.inc('xl'); if (o.temp) { const t = o.rule === 'flicker' ? d.want : o.temp, ok = d.prog === t; o.got.temp = ok; if (ok) { this.inc('perfect'); Save.tot.perfect++; } else { if (d.prog > t) { l.shrunk = 1; if (d.prog === 3) l.pink = 1; } this.fill(d, l, false); } } if (o.stain && !l.scrubbed) o.got.stain = 1;
  },
  stepMachine(it, dt) {
    const s = it.s, I = it.I, dry = I.kind === 'dryer', on = this.power && !it.jam; s.t += dt; let shake = 0; it.hot = max(0, it.hot - dt);
    for (const d of s.d) {
      let w = 0; d.run = 0; if (d.st === 'run') {
        const p = d.t / d.dur; if (on) { d.t += dt; d.run = 1; if (dry) { w = 5.2; } else { const spin = p > .7; w = spin ? 23 * smooth(.7, .8, p) : p < .06 ? 0 : 4.7 * (sin(d.t * .9) > -.55 ? 1 : -1); shake = max(shake, spin ? smooth(.72, .85, p) * (1.35 - I.time * -.045 * (it.k === 'washOld' ? 1 : 0)) : .16); if (d.load.o.rule === 'heavy') shake = max(shake, 1.8); } if (p > d.fail && p < .9) { d.fail = 9; this.jamIt(it); } }
        d.level = dry ? 0 : damp(d.level, p < .66 ? smooth(0, .14, p) * .56 : 0, 4, dt); d.suds = dry ? 0 : damp(d.suds, p > .1 && p < .62 ? 1 : p < .1 ? .2 : 0, 3, dt); d.slosh = damp(d.slosh, on && !dry ? 1 : .1, 3, dt); d.glow = damp(d.glow, on ? 1 : .15, 5, dt);
        if (d.t >= d.dur) { d.st = 'done'; d.since = 0; if (!dry) this.washed(it, d); else this.dried(it, d); it.hot = 1; Bus.emit('ding', it, d); }
      } else { d.level = damp(d.level, 0, 5, dt); d.suds = damp(d.suds, 0, 5, dt); d.glow = damp(d.glow, d.st === 'done' ? 1 : .3, 5, dt); if (d.st === 'done') { d.since += dt; if (d.gold > 0) d.gold -= dt; } }
      d.open = damp(d.open, it.jam ? .05 : d.st === 'run' ? 0 : d.st === 'done' ? .24 : I.coin ? .06 : .5, d.st === 'run' ? 11 : 7, dt); d.tw = w; const mv = abs(d.drum.w) > .02 || w; if (mv && d.drum.it.length) d.drum.step(dt, w * (this.power ? 1 : 0), dry ? 0 : d.level); else if (mv) { d.drum.w += (w - d.drum.w) * (1 - exp(-2.6 * dt)); d.drum.a += d.drum.w * dt; } else if (d.drum.it.length && d.settle > 0) { d.settle -= dt; d.drum.step(dt, 0, 0); } if (mv) d.settle = 1.2;
    }
    if (it.jam) shake = max(shake, .25 + .25 * sin(s.t * 3)); if (it.kick > 0) { it.kick -= dt; shake = 3 * it.kick / .3; } s.shake = damp(s.shake, shake, 9, dt); const lead = s.d.reduce((a, b) => b.st === 'run' && (!a || b.dur - b.t < a.dur - a.t) ? b : a, null); s.led = !this.power ? -1 : it.jam ? -2 : lead ? ceil(lead.dur - lead.t) : s.d.some(d => d.st === 'done') ? 0 : -1;
  },
  dried(it, d) { const l = d.load, o = l.o; l.stage = 'dry'; d.gold = this.goldT() * (it.k === 'dryPro' ? .85 : 1); if (o.heat) o.got.heat = d.prog === o.heat; else if (o.rule === 'cold') o.got.heat = true; if (o.heat && d.prog > o.heat) { l.shrunk = 1; } it.lint = min(1, it.lint + (Save.day < 3 ? 0 : .17 * (this.up('filter') ? .5 : 1))); if (rnd.chance(Save.day < 2 ? 0 : .11) && this.phase !== 'title') this.sockAt(it); if (o.p && o.p.self) return; },
  sockAt(it) { const [x, z] = Shop.local(it, rnd.range(-.3, .3), .75); this.findSock(x, .7, z); },
  findSock(x, y, z) { const miss = SOCKS.filter(s => !Save.socks[s.i] && s.i < 22); let i = miss.length && rnd.chance(.62) ? rnd.pick(miss).i : rnd.int(0, 21); Save.socks[i]++; Save.tot.socks++; this.inc('socks'); Bus.emit('sock', i, x, y, z, Save.socks[i] === 1); return i; },
  clearDoor(d) { d.load = null; d.st = 'idle'; d.gold = 0; d.drum.clear(); },
  /* take a finished load out of door i */
  unload(it, i, w) {
    const d = it.s.d[i], l = d.load, o = l.o; if (it.I.kind === 'dryer' && d.gold > 0) { o.got.toasty = 1; if (w === this.player) this.inc('toasty'); Bus.emit('toasty', it, d); } const gold = d.gold > 0; d.load = null; l.at = { it, d: i }; const p = this.anchor(l); this.clearDoor(d); l.at = { x: p[0], y: p[1], z: p[2], a: p[3] }; if (o.rule === 'ghost' && l.stage === 'dry') { this.ghostBack(l, p); return l; } this.move(l, { w }, .28); Bus.emit('grab', l, gold); return l;
  },
  ghostBack(l, p) { const o = l.o, c = o.p; o.got.fold = 1; this.dropLoad(l); if (!c) return; c.hidden = false; c.x = p[0] + sin(p[3]) * .3; c.z = p[2] + cos(p[3]) * .3; Bus.emit('puff', p[0], .8, p[2], '#dfe8ff'); Bus.emit('ghost', c); this.ready(o); },

  /* ── handing over ── */
  counter() { return Shop.items.find(i => i.k === 'counter'); },
  handIn(l, w) { const c = this.counter(); c.tray ||= []; let i = 0; while (c.tray.some(q => q.at && q.at.i === i)) i++; this.move(l, { it: c, i }, .3); c.tray.push(l); this.ready(l.o, w); },
  ready(o) { if (o.state !== 'active') return; o.state = 'ready'; o.readyAt = this.time; if (o.p) o.p.call = true; Bus.emit('ready', o); },
  /* what the customer makes of it: 1 to 5 stars, with reasons */
  judge(o) {
    const g = o.got, p = o.p, why = []; let s = o.temp ? 2.5 : 3.25; const add = (n, t) => { s += n; why.push([n, t]); }; if (o.temp) g.temp ? add(1, 'Right program') : add(-2, 'Wrong program'); if (o.heat && g.heat === false) add(-1, 'Wrong heat'); if (o.stain) g.stain ? add(-2, 'Stain set') : add(.5, 'Stain gone'); if (g.toasty) add(.75, 'Still warm');
    if (g.fold !== null) g.fold > .85 ? add(1, o.press ? 'Crisp' : 'Folded beautifully') : g.fold > .5 ? add(.5, 'Neat') : add(-.5, 'Crumpled'); if (g.sock) add(-1, 'Missing a sock'); const pa = p ? p.pat : 1; if (pa < .2) add(-1, 'Took an age'); else if (pa > .72) add(.5, 'Quick'); if (g.hand) add(.25, 'Personal touch'); s = clamp(floor(s + .45), 1, 5); return { s, why };
  },
  settle(o, p) {
    const { s, why } = this.judge(o), K = p.cast ? CAST[p.cast] : null; o.stars = s; o.state = 'paid'; let pay = o.price * this.priceK() * (K && K.pay || 1) * (o.xl && this.perk('xl') ? 1.2 : 1) * (this.day.pay || 1); if (s <= 1) pay *= .5; if (o.rule === 'royal' && s < 5) pay = 0;
    let tip = s >= 3 ? o.price * this.priceK() * [0, 0, 0, .08, .22, .42][s] * (.55 + p.pat * .6) * (1 + Shop.vibeF * .07) * (this.day.tip || 1) * (this.viv ? 1.4 : 1) * (this.hour > 17.5 && this.perk('night') ? 1.15 : 1) * (this.sockLv('tips') ? 1.05 : 1) * (Save.big.statue ? 1.1 : 1) : 0; const good = s >= 4; if (good) { this.streak++; } else if (s < 3) this.miss(); tip *= this.streakK(); pay = round(pay); tip = round(tip);
    if (this.d.streak === undefined || this.streak > this.d.streak) { this.d.streak = this.streak; Bus.emit('stat', 'streak', this.streak); } this.inc('served'); Save.tot.served++; if (s === 5) { this.inc('stars'); Save.tot.stars5++; } if (p.took && this.time - p.took < (this.d.quickN || 0) && !this.d.quick) { this.inc('quick'); } Save.rep = clamp(Save.rep + (s - Save.rep) * .055 * (this.viv ? 1.6 : 1), 1, 5); this.d.sum = (this.d.sum || 0) + s; this.earn(pay, p.x, 1.3, p.z, 'wash'); if (tip) { this.inc('tips', tip); this.earn(tip, p.x, 1.5, p.z, 'tips'); }
    if (K) { const h = Save.hearts[p.cast] || 0; if (s >= 4 && h < 2) { Save.hearts[p.cast] = h + 1; if (h + 1 === 2 && K.gift && !Save.gifts[p.cast]) { Save.gifts[p.cast] = 1; Save.stock[K.gift] = (Save.stock[K.gift] || 0) + 1; this.d.gifts = [...(this.d.gifts || []), K.gift]; Bus.emit('gift', p.cast, K.gift, p); } else Bus.emit('heart', p); } }
    Bus.emit('paid', o, p, pay, tip, s, why); this.drop(o); return s;
  },
  miss() { if (this.streak < 2) { this.streak = 0; return; } if (this.perk('streak') && !this.d.forgave) { this.d.forgave = 1; Bus.emit('forgive'); return; } this.streak = 0; Bus.emit('streaklost'); },
  drop(o) { const i = this.orders.indexOf(o); if (i >= 0) this.orders.splice(i, 1); if (o.load) this.dropLoad(o.load); },
  lose(o) { if (!o || o.state === 'paid' || o.state === 'lost') return; o.state = 'lost'; const l = o.load; if (l) { const p = this.anchor(l), a = l.at; if (a && a.it && a.it.s) { const d = a.it.s.d[a.d || 0]; this.clearDoor(d); d.level = 0; } Bus.emit('puff', p[0], p[1] + .15, p[2], '#ffffff'); if (Mini.on && Mini.l === l) Mini.close(); } this.drop(o); },

  /* ── what can be done with a thing right now? { t: label, f: do it, no: reason it can't, hold: seconds of work } ── */
  intent(T) {
    const P = this.player, cap = this.cap(), full = P.carry.length >= cap, has = f => P.carry.find(f); if (!T) return null;
    if (T.type === 'puddle') return { t: 'Mop it up', ic: 'mop', hold: .8, f: () => this.mop(T.ref, P) }; if (T.type === 'ling') return { t: Save.friends ? 'Say hello' : 'Catch the lintling!', ic: 'lint', f: () => this.catchLing(T.ref) }; if (T.type === 'bot') return { t: 'Whack the Spinbot', ic: 'bolt', f: () => this.whackBot(T.ref) };
    if (T.type === 'cat') return { t: this.cat.purr > 0 ? 'Purring' : 'Pet Lint', ic: 'paw', hold: .7, no: this.cat.purr > 0 ? 'Lint is busy purring' : '', f: () => this.pet() };
    if (T.type === 'cust') { const p = T.ref; if (p.hidden || p.gone) return null; const l = has(l => l.o.p === p && l.stage === 'folded'); if (l) return { t: `Hand over number ${l.o.tag}`, ic: 'done', f: () => { l.o.got.hand = 1; const o = l.o; this.move(l, { w: p }, .25); this.ready(o); p.direct = true; } }; if (p.st === 'queue') return this.intent({ type: 'item', ref: this.counter() }); if (p.st === 'wait' && !p.chatted && p.pat < .9) return { t: `Chat with ${p.name}`, ic: 'happy', hold: 1, f: () => { p.chatted = 1; p.pat = min(1, p.pat + .16); p.p.talk = 1; Bus.emit('chat', p); } }; return null; }
    const it = T.ref, I = it.I, tag = l => 'number ' + l.o.tag;
    if (it.k === 'fuse') return this.power ? null : { t: 'Open the fuse box', ic: 'bolt', f: () => Mini.open('fuse') };
    if (it.jam) return { t: 'Give it a whack', ic: 'wrench', f: () => this.whack(it), stay: it.jam > 1 };
    if (this.foamer === it) return { t: 'Shut off the soap', ic: 'bang', hold: .5, f: () => { this.foamer = null; Bus.emit('foamoff', it); } };
    if (I.coin) return it.coins > 0 ? { t: `Empty the coin box: ${it.coins} quarters`, ic: 'quarter', hold: .35, f: () => this.collect(it) } : null;
    if (I.kind === 'washer' || I.kind === 'dryer') {
      const dry = I.kind === 'dryer', want = dry ? 'wet' : 'dirty', D = it.s.d, idle = D.findIndex(d => d.st === 'idle'), done = D.findIndex(d => d.st === 'done'), fits = l => l.stage === want && (dry || !l.o.xl || I.xl), l = has(fits); if (it.glow) return { t: 'Look inside', ic: 'what', f: () => Bus.emit('glowdoor', it) };
      if (l && idle >= 0) return { t: `${dry ? 'Dry' : 'Wash'} ${tag(l)}`, ic: dry ? 'dry1' : 'wet', f: () => this.loadUp(it, idle, l) };
      if (done >= 0) { const q = D[done].load; if (l) return { t: `Swap in ${tag(l)}`, ic: dry ? 'dry1' : 'wet', f: () => { const out = q; if (P.carry.length >= cap) { P.carry.splice(P.carry.indexOf(l), 1); this.unload(it, done, P); P.carry.push(l); } else this.unload(it, done, P); this.loadUp(it, done, l); } }; if (!full) return { t: `Take out ${tag(q)}`, ic: dry ? 'toasty' : 'wet', f: () => this.unload(it, done, P) }; return { t: 'Hands full', no: 'Your hands are full' }; }
      if (dry && it.lint >= .8 && !D.some(d => d.st === 'run' && d.dur - d.t < 2)) return { t: 'Clear the lint trap', ic: 'lint', hold: .9, f: () => this.clean(it, P) }; if (!dry && has(l => l.stage === 'dirty' && l.o.xl && !I.xl)) return { t: 'Too big for this one', no: 'XL loads only fit The Whale' }; const run = D.find(d => d.st === 'run'); if (run) return { t: `${ceil(run.dur - run.t)} seconds left`, quiet: 1, no: l || !P.carry.length ? 'Still going' : '' }; if (P.carry.length) return { t: I.n, quiet: 1, no: dry ? 'Only wet loads go in the dryer' : 'That\u2019s already washed' }; return { t: I.n, quiet: 1 };
    }
    if (I.kind === 'sink') { const l = has(l => l.stage === 'dirty' && l.o.stain && !l.scrubbed); return l ? { t: `Scrub ${tag(l)}`, ic: 'scrubbed', f: () => Mini.open('scrub', l, it) } : { t: I.n, quiet: 1, no: P.carry.length ? 'No stains on that' : '' }; }
    if (I.kind === 'fold') { const l = has(l => l.stage === 'dry' && !l.o.press); if (l) return { t: `Fold ${tag(l)}`, ic: 'fold', f: () => Mini.open('fold', l, it) }; return { t: I.n, quiet: 1, no: has(l => l.stage === 'dry') ? 'That one wants the steam press' : has(l => l.stage === 'wet') ? 'Still wet' : has(l => l.stage === 'dirty') ? 'Wash it first' : '' }; }
    if (I.kind === 'press') { const l = has(l => l.stage === 'dry' && l.o.press); if (l) return { t: `Press ${tag(l)}`, ic: 'iron', f: () => Mini.open('press', l, it) }; return { t: I.n, quiet: 1, no: P.carry.length ? 'Nothing here to press' : '' }; }
    if (I.kind === 'shelf') { const free = it.slots.indexOf(null), any = it.slots.filter(Boolean); if (P.carry.length && free >= 0) { const l = P.carry[P.carry.length - 1]; return { t: `Park ${tag(l)}`, ic: 'basket', f: () => this.shelve(l, it) }; } if (any.length && !full) { const l = any.sort((a, b) => a.o.born - b.o.born)[0]; return { t: `Pick up ${tag(l)}`, ic: 'basket', f: () => { this.move(l, { w: P }); Bus.emit('grab', l); } }; } return { t: I.n, quiet: 1, no: P.carry.length ? 'The shelf is full' : '' }; }
    if (I.kind === 'counter') { const f = P.carry.filter(l => l.stage === 'folded'); if (f.length) return { t: f.length > 1 ? 'Hand in the bundles' : `Hand in ${tag(f[0])}`, ic: 'done', f: () => f.forEach(l => this.handIn(l, P)) }; const c = this.front(); if (c) return full ? { t: 'Hands full', no: 'Your hands are full' } : { t: `Take ${c.name}\u2019s washing`, ic: 'basket', f: () => this.take(P) }; return { t: I.n, quiet: 1, no: P.carry.length ? 'Not finished yet' : '' }; }
    if (I.kind === 'amen') { if (it.k === 'gumball') return { t: 'Buy a gumball ($5)', ic: 'coin', no: Save.cash < 5 ? 'You need $5' : '', f: () => { if (this.spend(5)) { const [x, z] = Shop.local(it, 0, .5); Bus.emit('gum', it); if (rnd.chance(.8)) this.findSock(x, .5, z); else Bus.emit('say', P, 'Just a gumball. Lemon.'); } } }; if (it.k === 'coffee') return { t: this.coffee > 0 ? 'Still buzzing' : 'Drink a coffee', ic: 'bolt', hold: .6, no: this.coffee > 0 ? 'One is plenty' : '', f: () => { this.coffee = 14; Bus.emit('coffee', it); } }; if (I.use === 'tune') return { t: 'Change the record', ic: 'note', f: () => Bus.emit('jukebox', it) }; if (I.use === 'game') return { t: 'Play Sock Invaders', ic: 'star', f: () => Bus.emit('arcade', it) }; if (I.use === 'fish') return { t: 'Feed the fish', ic: 'happy', f: () => Bus.emit('feed', it) }; if (I.use === 'read') return { t: 'Read a headline', ic: 'what', f: () => Bus.emit('headline', it) }; return { t: I.n, quiet: 1 }; }
    return { t: I.n, quiet: 1, f: () => { it.kick = .3; Bus.emit('poke', it); } };
  },
  front() { const c = this.queue[0]; return c && c.st === 'queue' && c.ready ? c : null; },
  take(w) { const c = this.front(); if (!c) return null; const o = c.o, l = c.o.load; this.queue.shift(); o.state = 'active'; o.taken = this.time; c.took = this.time; c.st = 'wait'; c.pat = min(1, c.pat + .22); if (o.rule === 'ghost') { c.hidden = true; Bus.emit('puff', c.x, .8, c.z, '#dfe8ff'); } this.move(l, { w }, .28); Bus.emit('taken', o, c, w); return l; },
  shelve(l, it) { const i = it.slots.indexOf(null); if (i < 0) return false; this.move(l, { it }, .28); it.slots[i] = l; Bus.emit('put', l); return true; },
  loadUp(it, i, l) {
    const o = l.o, dry = it.I.kind === 'dryer', go = prog => { const d = it.s.d[i]; if (d.st !== 'idle' || !P.carry.includes(l)) return; if (!dry && o.rule === 'flicker') d.want = this.wanted(o); this.start(it, i, l, prog); }, P = this.player; if (it.I.smart) return go(this.wanted(o)); if (dry ? o.heat : o.temp) Mini.open('prog', l, it, i, go); else go(dry ? 2 : 2);
  },
  /* enchanted labels change their mind every couple of seconds */
  wanted(o) { return o.rule === 'flicker' ? [1, 3, 2, 1, 2, 3][floor(this.tick / 2.4 + o.id) % 6] : o.temp; },
  whack(it) { it.jam--; it.kick = .3; Bus.emit('whack', it); if (it.jam <= 0) { it.jam = 0; it.wear = min(it.wear, .2); this.inc('fixed'); if (rnd.chance(.5)) this.spill(it); Bus.emit('fixed', it); } },
  spill(it) { const [x, z] = Shop.local(it, rnd.range(-.2, .2), .95); if (Shop.free(x, z, .1)) this.puddles.push({ x, z, r: rnd.range(.36, .5), a: rnd() * 6, t: 0, seed: rnd() }); },
  mop(q, w) { const i = this.puddles.indexOf(q); if (i >= 0) { this.puddles.splice(i, 1); if (w === this.player) this.inc('mops'); Bus.emit('mop', q.x, q.z); } },
  clean(it, w) { it.lint = 0; if (w === this.player) { this.inc('lintclean'); if (rnd.chance(.34)) this.sockAt(it); } Bus.emit('lint', it); },
  collect(it) { const n = it.coins; if (!n) return; it.coins = 0; this.inc('coins', n); const [x, z] = Shop.local(it, 0, .5); this.earn(n, x, 1.2, z, 'coins'); Bus.emit('coins', it, n); },
  pet() { const c = this.cat; c.purr = 16; this.inc('pets'); Save.tot.pets++; let n = 0; for (const p of this.people) if (p.st === 'wait' && !p.hidden && dist2(p.x, p.z, c.x, c.z) < 4) { p.pat = min(1, p.pat + .1); n++; Bus.emit('love', p); } Bus.emit('pet', c, n); },

  /* ── you ── */
  look() { const y = Save.you, acc = []; if (y.glasses) acc.push(['glasses', '#1d2433']); return { ...D0, skin: y.skin, hair: y.hair, hairCol: y.hairc, top: y.top, top2: '#fbf7ec', pat: 0, apron: y.apron, legs: '#34466b', shoe: '#d6452f', sleeve: .46, acc, eyes: EYE.open, mouth: MOUTH.smile }; },
  spawnPlayer() { const p = new Walker(this.look(), 6.5, -2.5, 0); p.carry = []; p.q = []; p.isYou = true; p.scale = 1; this.player = p; return p; },
  speed() { return 3.35 * (1 + this.up('shoes') * .12) * (this.perk('rush') ? 1.06 : 1) * (this.sockLv('walk') ? 1.05 : 1) * (this.coffee > 0 ? 1.35 : 1); },
  /* tap: go there and do it. Taps queue up. */
  tap(T, again) { const P = this.player; if (!P || Mini.on) return; const last = P.q[P.q.length - 1]; if (last && last.T.ref === T.ref && T.type !== 'floor') { if (T.ref && T.ref.jam && P.q.length === 1 && last.here) { last.again = 1; } return; } if (T.type === 'floor') { P.q.length = 0; this.cancelWork(); } else if (P.q.length > 5) return; P.keys = 0; P.q.push({ T, t: 0 }); Bus.emit('tap', T); },
  cancelWork() { const P = this.player; P.work = null; P.p.g.work = 0; },
  goal(T) { const P = this.player; if (T.type === 'floor') return { p: [T.x, T.z, null], q: Shop.path(P.x, P.z, T.x, T.z) }; if (T.type === 'item') return Shop.nearest(T.ref, P.x, P.z); const r = T.ref; if (r.on) return Shop.nearest(r.on, P.x, P.z); const d = dist2(P.x, P.z, r.x, r.z), nx = d > .01 ? (P.x - r.x) / d : 0, nz = d > .01 ? (P.z - r.z) / d : 1, k = T.type === 'puddle' ? .34 : T.type === 'cat' ? .42 : .5; if (T.type === 'cust' && r.st === 'queue') return Shop.nearest(this.counter(), P.x, P.z); const x = r.x + nx * k, z = r.z + nz * k; return { p: [x, z, atan2(r.x - x, r.z - z)], q: Shop.path(P.x, P.z, x, z) }; },
  moving(T) { return T.type === 'ling' || T.type === 'bot' || T.type === 'cat' || T.type === 'cust'; },
  stepPlayer(dt) {
    const P = this.player; if (!P) return; if (P.say && (P.say.t -= dt) < 0) P.say = null; P.v = this.speed(); const mv = Input.move, m = hypot(mv.x, mv.z); if (this.coffee > 0) this.coffee -= dt; let drag = 1; for (const f of this.foam) if (dist2(P.x, P.z, f.x, f.z) < .5) { drag = .6; f.hp -= dt * 5; }
    P.p.g.carry = P.carry.length ? 1 : 0;
    if (Mini.on && !Mini.free) { P.stop(); P.step(dt); return; }
    if (m > .1) { /* keys or stick */
      if (P.q.length && !P.q[0].k) { P.q.length = 0; P.path = null; } this.cancelWork(); P.keys = 1; const v = P.v * drag * min(1, m), dx = mv.x / m * v * dt, dz = mv.z / m * v * dt; if (Shop.free(P.x + dx, P.z, .21)) P.x += dx; if (Shop.free(P.x, P.z + dz, .21)) P.z += dz; P.path = null; P.a = dampAng(P.a, atan2(mv.x, mv.z), 16, dt); P.sp = damp(P.sp, v, 16, dt); P.p.step(dt, P.sp); return;
    }
    const j = P.q[0]; if (P.work) { const w = P.work; w.t += dt; P.p.g.work = 1; if (w.t >= w.d) { P.p.g.work = 0; P.work = null; w.f(); P.q.shift(); } P.step(dt, drag); return; }
    if (j) {
      const T = j.T, r = T.ref; if (T.type !== 'floor' && T.type !== 'item' && (r.gone || T.type === 'puddle' && !this.puddles.includes(r) || T.type === 'ling' && !this.lings.includes(r) || T.type === 'bot' && !this.bots.includes(r))) { P.q.shift(); P.stop(); }
      else if (!j.go || this.moving(T) && (j.t += dt) > .25 && !j.here) { j.go = 1; j.t = 0; const g = this.goal(T); if (!g || !g.q) { P.q.shift(); if (T.type !== 'floor') Bus.emit('noway'); } else { P.route(g.q, g.p[2]); if (T.type === 'item' && !j.go2) { const I = this.intent(T); j.go2 = 1; if (I && I.quiet && I.no && !P.q[1]) j.hint = I.no; } } }
      else if (!P.path || (T.type === 'ling' || T.type === 'bot') && dist2(P.x, P.z, r.x, r.z) < .62) {
        j.here = 1; if (T.type === 'floor') P.q.shift(); else if (this.moving(T) && T.type !== 'cust' && dist2(P.x, P.z, r.x, r.z) > (r.on ? 1.7 : .9)) { j.here = 0; j.go = 0; } else if (T.type === 'item' && abs(wrapPi(P.a - (P.face ?? P.a))) > .7) { /* finish turning */ } else { P.stop(); if (j.wait > 0) j.wait -= dt; else if (!this.act(T, j)) P.q.shift(); }
      }
    }
    P.step(dt, drag);
  },
  /* do it. returns true while the job should stay at the head of the queue */
  act(T, j) {
    const P = this.player, I = this.intent(T); if (!I) return false; if (I.no) { Bus.emit('no', I.no, P); return false; } if (!I.f) return false;
    if (I.hold) { P.work = { t: 0, d: I.hold, f: I.f, T }; return true; } P.p.hop = 0; I.f(); if (T.ref && T.ref.jam && T.type === 'item') { j.wait = .32; return true; } return false;
  },
  /* the closest useful thing, for the action key */
  near() {
    const P = this.player; let best = null, bd = 1.35; const fx = sin(P.a), fz = cos(P.a), test = (T, x, z, bias = 0) => { const dx = x - P.x, dz = z - P.z, d = hypot(dx, dz), k = d - .28 * (d > .01 ? (dx * fx + dz * fz) / d : 0) - bias; if (k < bd) { const I = this.intent(T); if (I && (I.f && !I.quiet || I.no)) { const q = k + (I.no ? .5 : 0) + (I.quiet ? .6 : 0); if (q < bd) { bd = q; best = T; } } } };
    for (const l of this.lings) test({ type: 'ling', ref: l }, l.x, l.z, .5); for (const l of this.bots) test({ type: 'bot', ref: l }, l.x, l.z, .5); for (const q of this.puddles) test({ type: 'puddle', ref: q }, q.x, q.z); if (this.cat && this.cat.y < 1.3) test({ type: 'cat', ref: this.cat }, this.cat.x, this.cat.z, -.25); for (const p of this.people) if (p.st === 'wait' && !p.hidden) test({ type: 'cust', ref: p }, p.x, p.z, -.1);
    for (const it of [...Shop.items, this.fuse]) { if (!it) continue; const I = ITEMS[it.k] || it.I; if (I.layer === 'rug' || I.layer === 'hang' || I.layer === 'wall' && it.k !== 'fuse') continue; for (const a of Shop.access(it)) { const d = dist2(P.x, P.z, a[0], a[1]); if (d < .85) test({ type: 'item', ref: it }, P.x + (sin(a[2])) * (.45 + d * .55), P.z + cos(a[2]) * (.45 + d * .55)); } } return best;
  },
  useNear() { const P = this.player; if (!P || Mini.on || P.work) return; const T = this.near(); if (!T) return; P.q.length = 0; P.path = null; P.keys = 1; const r = T.ref, [x, , z] = T.type === 'item' ? (T.ref.k === 'fuse' ? [0, 0, -2.5] : Shop.pos(r)) : [r.x, 0, r.z]; P.face = atan2(x - P.x, z - P.z); const j = { T, k: 1, go: 1, here: 1 }; P.q.push(j); if (!this.act(T, j)) P.q.shift(); },
};
ITEMS.fuse = { k: 'fuse', n: 'Fuse box', kind: 'fuse', layer: 'wall', fixed: 1, w: 1, d: 1, day: 99, vibe: 0 };
