'use strict';
/* ───────────────────────── A day at the laundromat: opening, trouble, closing, counting the till ───────────────────────── */
Object.assign(Game, {
  /* the twists come off a shuffled deck, so all of them turn up before any comes round again */
  twistOf(n) { const L = TWISTS.length, i = n - DAYS.length, b = floor(i / L), deck = b => RNG(b * 131 + 17).shuffle([...TWISTS]), d = deck(b); if (b && d[0] === deck(b - 1)[L - 1]) [d[0], d[1]] = [d[1], d[0]]; return d[i % L]; },
  /* today's plan. After the story ends, every morning draws a new twist. */
  plan(n = Save.day) {
    if (n < DAYS.length) return DAYS[n]; const r = RNG(n * 97 + 5), tw = this.twistOf(n), wk = n - 15, slow = floor(wk / 3), friday = n % 5 === 0, all = Object.keys(CAST), g = r.pick([{ k: 'served', n: 14 + min(slow, 8), t: 'Serve {n} customers' }, { k: 'stars', n: 9 + min(slow, 9), t: 'Finish {n} orders with 5 stars' }, { k: 'earned', n: 900 + min(wk, 80) * 30, t: 'Take ${n} at the till' }, { k: 'tips', n: 260 + min(wk, 80) * 9, t: 'Earn ${n} in tips' }, { k: 'toasty', n: 9 + min(slow, 7), t: 'Catch {n} golden windows' }]);
    return { t: tw.t, twist: tw, len: 210, n: round((20 + min(wk * .6, 14)) * (tw.n || 1)), self: 8, mix: { label: 1, stain: .25, heat: .6, press: .22, xl: .14, ...tw.mix }, tip: tw.tip, pay: (1 + min(wk, 40) * .012) * (tw.pay || 1), rush: tw.rush, dark: tw.dark, goal: { ...g, t: g.t.replace('{n}', g.n) }, cast: tw.odd ? r.shuffle(all).slice(0, 8) : r.shuffle(all).slice(0, 3), odd: tw.odd, rain: tw.rain, ev: tw.ev || r.shuffle([[.4, 'glow'], [.2, 'lintlings'], [.38, 'jam'], [.5, 'bus'], [.62, 'suds'], [.72, 'inspector'], [.8, 'blackout'], [.3, 'viv']]).slice(0, 3).sort((a, b) => a[0] - b[0]), rent: friday && !Save.big.deed ? 900 + wk * 45 : 0, mega: !Save.big.mega, endless: 1 };
  },
  dares() { const n = Save.day, r = RNG(n * 31 + 7), tier = n < 5 ? 0 : n < 11 ? 1 : 2; return r.shuffle(DARES.filter(d => (d.from || 1) <= n && !(n === 1 && d.k === 'toasty'))).slice(0, 2).map(d => ({ k: d.k, n: d.n[tier], t: d.t.replace('{n}', d.n[tier]), pay: d.pay * (tier + 1), inv: d.inv, done: false })); },

  /* put the shop together from the save */
  build() {
    if (ROOM.W !== Save.W || !MESH.floor) { buildRoom(Save.W, 8); if (R.envReset) R.envReset(); } this.fuse = { k: 'fuse', x: 2, r: 0, rot: 0, wall: 'l', I: ITEMS.fuse }; World.dirt = Save.dirt; World.goldSock = this.sockLv('luck'); World.name = Save.name; World.awn = AWNC[Save.awn] || AWNC[0]; World.trimCol = World.awn; World.nameCol = NEONC[Save.neon] || NEONC[0]; World.subCol = NEONC[(Save.neon + 1) % NEONC.length]; this.style(); Shop.load(Save.items, Save.W);
  },
  style() { const f = FLOORS[Save.floor[0]], fc = FLOORC[Save.floor[1]], w = WALLS[Save.wall[0]], wc = WALLC[Save.wall[1]]; World.floor = { style: ID[f.id], a: fc[0], b: fc[1], rough: f.r, refl: f.f }; World.wall = { up: ID[w.up], low: ID[w.low], a: wc[0], b: wc[1], c: wc[2] }; },
  keepShop() { Save.items = Shop.items.map(i => Shop.data(i)); },
  reset() { this.people = []; this.queue = []; this.orders = []; this.loads = []; this.puddles = []; this.foam = []; this.lings = []; this.bots = []; this.foamer = null; this.viv = null; this.power = 1; World.power = 1; this.streak = 0; this.coffee = 0; this.tut = null; this.mega = 0; this.slow = this.slowTo = 1; this.time = 0; for (const it of Shop.items) { it.user = it.res = null; it.tray = null; it.glow = 0; if (it.slots) it.slots.fill(null); if (it.sit) it.sit.fill(null); } },

  prep() {
    this.build(); this.reset(); this.phase = 'prep'; this.day = this.plan(); this.d = { dares: this.dares(), quickN: 0, streak: 0, cash0: Save.cash }; for (const q of this.d.dares) if (q.k === 'quick') this.d.quickN = q.n; if (this.day.gives && !Save.seen['g' + Save.day]) { Save.seen['g' + Save.day] = 1; for (const k of this.day.gives) Save.stock[k] = (Save.stock[k] || 0) + 1; } this.spawnPlayer(); this.spawnCat(); this.spawnStaff(); this.hour = this.day.dark ? 18.1 : 8.4; World.rain = this.day.rain ? .5 : 0; World.mega = (!!this.day.mega || Save.day > 6) && !Save.big.mega; Bus.emit('prep');
  },
  open() {
    if (this.phase !== 'prep') return; const D = this.day, n1 = Save.day === 1, n = n1 ? D.n : round(D.n * (.79 + .07 * Save.rep) * [1, 1.15, 1.3][this.up('flyer')]); this.phase = 'open'; this.time = 0; this.d.cash0 = Save.cash; const L = D.len, S = [], night = [], early = []; for (const k of D.cast || []) (CAST[k].night ? night : early).push(k);
    const back = Object.keys(CAST).filter(k => CAST[k].from < Save.day && !(D.cast || []).includes(k) && (Save.hearts[k] || 0) < 2); for (const k of rnd.shuffle(back).slice(0, Save.day > 4 ? (this.perk('odd') ? 2 : 1) : 0)) (CAST[k].night ? night : early).push(k); if (!n1 && Save.day < 16 && !early.includes('pell') && rnd.chance(.6)) early.push('pell');
    for (let i = 0; i < n; i++) S.push({ t: n1 ? [0, 20, 46, 66, 84][i] : 1.5 + (L - 24) * (i + (i ? rnd.range(-.35, .35) : 0)) / n, k: 'c' }); early.forEach((k, i) => { const a = floor(S.length * ((i + .6) / (early.length + .5)) * .8); if (S[a]) S[a].cast = k; }); night.forEach((k, i) => { const l = S.filter(s => !s.cast && s.t > L * .7); const s = l[floor(l.length * (i + .3) / night.length)] || S[S.length - 1 - i]; if (s) s.cast = k; }); if (n1) S[0].cast = 'pell';
    for (let i = 0; i < (D.self || 0); i++) S.push({ t: 6 + (L - 50) * (i + rnd()) / D.self, k: 's' }); for (const [f, e] of D.ev || []) S.push({ t: f * L, k: e }); this.sched = S.sort((a, b) => a.t - b.t); this.startStaff(); if (n1 && !Save.seen.tut) this.tut = { i: 0 }; Bus.emit('open');
  },

  event(k) {
    if (k === 'jam') { const m = Shop.items.filter(i => i.s && !i.jam && i.s.d.some(d => d.st === 'run')); if (m.length) this.jamIt(rnd.pick(m)); else this.sched.unshift({ t: this.time + 4, k }); }
    else if (k === 'suds') { const m = Shop.items.filter(i => i.I.kind === 'washer' && i.s.d.some(d => d.st === 'run' && d.t / d.dur < .5)); if (m.length) { this.foamer = rnd.pick(m); this.foamT = 0; Bus.emit('foam', this.foamer); } else if (this.phase === 'open') { this.sched.push({ t: this.time + 3, k }); this.sched.sort((a, b) => a.t - b.t); } }
    else if (k === 'bus') { World.cars.push({ k: 'bus', dir: 1, x: -24, z: 4.35, v: 7.5, col: '#ffffff', stop: Shop.W - 1.4, wait: 3.6, onStop: () => { for (let i = 0; i < 5; i++) { const p = this.arrive({ x: Shop.W - .2 - i * .15, z: 2.7 }); const co = p.co; p.co = (function* () { p.hidden = true; yield* pause(i * .5); p.hidden = false; yield* co; })(); } } }); Bus.emit('bus'); }
    else if (k === 'lintlings') this.raid(Save.day < 8 ? 2 : 3); else if (k === 'blackout') this.lightsOff(); else if (k === 'inspector') this.inspect(); else if (k === 'viv') this.stream(); else if (k === 'sabotage') { Bus.emit('talk', 'sabotage'); this.sabotage(3); } else if (k === 'glow') { const m = Shop.items.filter(i => i.I.kind === 'dryer' && !i.I.coin); const it = m.find(i => i.s.d.every(d => d.st === 'idle')); if (it) { it.glow = 1; it.res = 'glow'; Bus.emit('glow', it); } else this.sched.unshift({ t: this.time + 1.5, k }); }
  },
  lightsOff() { if (!this.power) return; this.power = 0; World.power = 0; Bus.emit('dark'); }, lightsOn() { if (this.power) return; this.power = 1; World.power = 1; Bus.emit('light'); },

  /* Inspector Crisp walks the floor and writes things down */
  inspect() { const G = this, p = this.person({ look: LOOKS.inspector, name: 'Inspector Crisp', fixed: 1 }); p.v = 1.5; p.inspector = 1; p.co = (function* () { yield* arrive(p); p.st = 'visit'; Bus.emit('inspector', p); let bad = 0; const no = (n, t) => { bad += n; G.speak(p, t, 2.4); }; const ms = rnd.shuffle(Shop.items.filter(i => i.s || i.I.kind === 'fold')).slice(0, 5); for (const it of ms) { const n = Shop.nearest(it, p.x, p.z); if (!n) continue; yield* walk(p, ...n.p); p.p.g.phone = 1; p.p.g.hp = .3; yield* pause(1); if (it.jam) no(16, 'Out of order. Noted.'); else if (it.lint >= .8) no(9, 'Lint. So much lint.'); else if (G.puddles.length) no(12, 'A puddle. On a FLOOR.'); else if (G.foam.length > 3) no(18, 'Is this foam load-bearing?'); else if (G.lings.length) no(8, 'Something just ran past me.'); else G.speak(p, rnd.pick(['Acceptable.', 'Hm. Tidy.', 'I see my face in that.']), 1.8); yield* pause(.8); p.p.g.phone = 0; } const s = clamp(100 - bad + Shop.vibeLv * 5 - 8 - Save.dirt * 14, 0, 100), g = s >= 92 ? 'A' : s >= 78 ? 'B' : s >= 60 ? 'C' : 'D'; G.d.grade = g; const pay = { A: 70, B: 40, C: 10, D: 0 }[g]; if (pay) G.earn(pay, p.x, 1.4, p.z, 'grant'); Save.rep = clamp(Save.rep + { A: .25, B: .1, C: 0, D: -.25 }[g], 1, 5); p.glad = g < 'C'; Bus.emit('grade', g, p); yield* pause(2); yield* leave(p); })(); },
  /* Viv films everything; five-star orders on camera pay in fame */
  stream() { const G = this, p = this.person({ look: LOOKS.viv, name: 'Viv', fixed: 1 }); p.v = 2; p.co = (function* () { yield* arrive(p); p.st = 'visit'; const [x, z] = G.spotFor(p); yield* walk(p, x, z, 0); G.viv = p; Bus.emit('viv', p); if (Save.day === 14 && !Save.seen.viv) { Save.seen.viv = 1; Bus.emit('talk', 'd14'); } p.p.g.phone = 1; let t = 75; while (t > 0 && G.phase === 'open') { t -= yield; const P = G.player; p.face = atan2(P.x - p.x, P.z - p.z); if (rnd.chance(.02)) Bus.emit('love', p); } G.viv = null; p.p.g.phone = 0; G.speak(p, 'Obsessed. Bye!', 2); yield* pause(1); yield* leave(p); })(); },

  goalNow() { const g = this.day && this.day.goal; if (!g) return null; const k = g.k, v = k === 'rent' ? Save.cash : k === 'beat' ? this.d.served || 0 : k === 'earned' ? this.d.earned || 0 : this.d[k] || 0, n = k === 'beat' ? max(g.n, this.mega + 1) : g.n; return { v, n, t: g.t, ok: v >= n, k }; },
  dareNow(q) { const v = q.inv ? (this.d.lost ? 0 : 1) : q.k === 'quick' ? this.d.quick || 0 : this.d[q.k] || 0; return { v, n: q.k === 'quick' ? 1 : q.n, ok: q.inv ? this.phase === 'sum' && !this.d.lost : v >= (q.k === 'quick' ? 1 : q.n), lost: q.inv && this.d.lost > 0 }; },

  /* one tick of the world */
  step(dt) {
    this.slow = damp(this.slow, this.slowTo, 14, dt); const open = this.phase === 'open' || this.phase === 'closing', wdt = dt * this.slow; this.tick += wdt;
    if (open) {
      if (!this.tut) this.time += wdt; const u = clamp(this.time / this.day.len); this.hour = this.phase === 'open' ? (this.day.dark ? lerp(18.2, 23.2, u) : lerp(8.6, 20.3, u)) : min(this.day.dark ? 23.6 : 21, this.hour + wdt * .01);
      if (this.phase === 'open') { while (this.sched.length && this.sched[0].t <= this.time) { const e = this.sched.shift(); if (e.k === 'c') this.arrive(e.cast ? { cast: e.cast } : {}); else if (e.k === 's') { if (Shop.items.some(i => i.I.coin && i.I.kind === 'washer')) this.arriveSelf(); } else this.event(e.k); } if (this.day.final) this.mega = floor(15.4 * pow(u, 1.12)); if (this.time >= this.day.len) { this.phase = 'closing'; this.shut = 0; Bus.emit('closing'); } }
      else { this.shut += wdt; if (!this.people.some(p => p.o || p.st === 'visit') || this.shut > 95) this.finish(); }
      this.stepPeople(wdt); this.stepStaff(wdt);
      if (this.foamer) { this.foamT += wdt; if (this.foamT > .3 && this.foam.length < 34) { this.foamT = 0; const f = this.foamer, [x, z] = Shop.local(f, 0, .7), a = rnd() * PI - PI / 2 + f.rot * PI / 2, r = pow(rnd(), .6) * (.5 + this.foam.length * .07), X = x + sin(a) * r, Z = z + cos(a) * r; if (Shop.free(X, Z, .05)) this.foam.push({ x: X, z: Z, s: 0, k: rnd.range(.6, 1.1), a: rnd() * 6, hp: 1 }); } } for (const f of this.foam) { f.s = damp(f.s, f.k * clamp(f.hp), 4, wdt); if (!this.foamer) f.hp -= wdt * .05; if (f.hp <= 0 && !f.pop) { f.pop = 1; Bus.emit('pop', f); this.inc('foam'); } } this.foam = this.foam.filter(f => !f.pop);
      for (const q of this.puddles) q.t += wdt; for (const w of [this.player, ...this.people]) { if (!w || w.sp < 1 || w.slipT > 0) { if (w && w.slipT > 0) w.slipT -= wdt; continue; } for (const q of this.puddles) if (dist2(w.x, w.z, q.x, q.z) < q.r * .7) { w.slipT = 3; w.p.shock = .7; w.p.hop = .35; if (w.pat !== undefined && w !== this.player) w.pat -= .07; Bus.emit('slip', w); } }
    } else if (this.phase === 'prep') { for (const w of this.staff) w.step(wdt); }
    for (const it of Shop.items) if (it.s) this.stepMachine(it, wdt); for (const l of this.loads) if (l.ft < 1) l.ft = min(1, l.ft + wdt / l.fd); this.stepPlayer(wdt); this.stepCat(wdt); this.stepLings(wdt); this.stepBots(wdt);
  },

  /* sums, wages, rent */
  finish() {
    if (this.phase === 'sum') return; this.phase = 'sum'; const d = this.d, D = this.day; for (const p of this.people) if (p.o && !p.self) this.lose(p.o); this.people = []; this.loads = []; this.orders = []; Mini.close();
    let coins = 0; for (const it of Shop.items) if (it.coins) { coins += it.coins; it.coins = 0; } if (coins) { this.inc('coins', coins); this.earn(coins, 0, 0, 0, 'coins'); } const g = this.goalNow(), out = { day: Save.day, title: D.t, served: d.served || 0, lost: d.lost || 0, earned: d.earned || 0, tips: d.tips || 0, coins: d.from_coins || 0, amen: d.from_amen || 0, avg: d.served ? d.sum / d.served : 0, grade: d.grade, repaid: d.repaid || 0 };
    out.goal = { t: g.t, ok: g.ok, pay: g.ok ? 15 + min(Save.day, 20) * 5 : 0, v: g.v, n: g.n }; if (g.ok) Save.cash += out.goal.pay; out.dares = d.dares.map(q => { const r = this.dareNow(q); if (r.ok) Save.cash += q.pay; return { t: q.t, ok: r.ok, pay: q.pay }; });
    out.wages = 0; for (const k in STAFF) if (Save.staff[k]) out.wages += STAFF[k].wage; const w = min(Save.cash, out.wages); Save.cash -= w; Save.debt += out.wages - w; if (D.rent) { out.rent = D.rent; const r = min(Save.cash, D.rent); Save.cash -= r; Save.debt += D.rent - r; out.short = D.rent - r; } out.cash = Save.cash; out.debt = Save.debt; out.final = D.final; out.won = D.final && g.ok; out.mega = this.mega;
    Save.tot.days++; const b = Save.best; if (!b.earned || out.earned > b.earned) { b.earned = out.earned; out.best = 1; } if ((d.streak || 0) > (b.streak || 0)) b.streak = d.streak; Save.hist.push([Save.day, out.earned, out.served]); if (Save.hist.length > 60) Save.hist.shift(); this.out = out; Bus.emit('sum', out);
  },
  next() { Save.day++; this.keepShop(); Store.save(); this.prep(); },
});

/* ── saving ── */
/* a second copy of the save, in the browser's own database, for the day the first goes missing */
const Spare = {
  open() { return this.db ||= new Promise(ok => { try { const r = indexedDB.open('lucky-sock', 1); r.onupgradeneeded = () => r.result.createObjectStore('shop'); r.onsuccess = () => ok(r.result); r.onerror = () => ok(null); } catch (e) { ok(null); } }); },
  async put(s) { const db = await this.open(); try { if (db) db.transaction('shop', 'readwrite').objectStore('shop').put(s, 'save'); } catch (e) { } },
  async get() { const db = await this.open(); return db ? new Promise(ok => { try { const q = db.transaction('shop').objectStore('shop').get('save'); q.onsuccess = () => ok(q.result); q.onerror = () => ok(null); } catch (e) { ok(null); } }) : null; },
};
const Store = {
  K: 'lucky-sock-v1', mem: null,
  read() { try { const s = localStorage.getItem(this.K); return s ? JSON.parse(s) : this.mem; } catch (e) { return this.mem; } },
  save() { Save.at = Date.now(); const o = JSON.parse(JSON.stringify(Save)); Cloud.push(o); return this.put(o); },
  put(o) { this.mem = o; const s = JSON.stringify(o); Spare.put(s); try { localStorage.setItem(this.K, s); return true; } catch (e) { return false; } },
  /* nothing saved here? look for the spare before showing the title */
  async mend() { if (this.read()) return; const s = await Promise.race([Spare.get(), wait(900)]); try { const o = s && JSON.parse(s); if (o && o.v && o.items) this.put(o); } catch (e) { } },
  load(o) { const b = newSave(); Save = { ...b, ...o, you: { ...b.you, ...o.you }, tot: { ...b.tot, ...o.tot }, own: { ...b.own, ...o.own } }; Save.items = (o.items || b.items).filter(i => ITEMS[i.k]); return Save; },
  code() { return btoa(unescape(encodeURIComponent(JSON.stringify(Save)))); },
  uncode(s) { try { const o = JSON.parse(decodeURIComponent(escape(atob(s.trim())))); return o && o.v && o.items ? o : null; } catch (e) { return null; } },
};
