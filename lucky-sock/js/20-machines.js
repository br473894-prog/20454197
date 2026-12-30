'use strict';
/* ───────────────────────── Washers and dryers ─────────────────────────
   Studied from real front-loaders: ring about two thirds of the body width, hinge left and latch right, a bowl of glass,
   a perforated drum with three paddles round a hub, soap drawer / knob / display band along the top, kick plate below. */
const MESH = {};           // every mesh by name
const MK = {};             // machine kinds: where the doors, displays and drums are

function machineBody(g, o) {
  const { w, h, d, r } = o, fz = d / 2;
  /* shell without its front face, then a front plate with a hole for each door */
  g.push().t(0, h / 2, 0).m(o.shell || 'enamel', o.hex || '#ffffff', o.tint ?? 1).box(w, h, d, r, 3, '+Z').pop();
  const n = o.doors.length;
  o.doors.forEach((dr, i) => { const y0 = n === 1 ? r : i === 0 ? r : h / 2, y1 = n === 1 ? h - r : i === 0 ? h / 2 : h - r; g.m(o.shell || 'enamel', o.hex || '#ffffff', o.tint ?? 1); g.push().t(0, (y0 + y1) / 2, fz).holed(w - r * 2, y1 - y0, dr.x || 0, dr.y - (y0 + y1) / 2, dr.R, 48).pop(); });
  /* feet and kick plate */
  g.m('rubber'); for (const sx of [-1, 1]) for (const sz of [-1, 1]) g.cy(sx * (w / 2 - .1), -.03, sz * (d / 2 - .1), .045, .05, 10);
  g.m('plastic', o.kick || '#d9dedb', o.kick ? 0 : 1); g.bx(0, .035, fz - .005, w - r * 2.2, .1, .03, .012); g.m('plastic', '#aab2b0'); g.bx(w * .28, .055, fz + .008, .16, .06, .012, .006);
  /* rubber gasket and recess behind each door */
  for (const dr of o.doors) { g.push().t(dr.x || 0, dr.y, fz); g.m('rubber', '#23272d'); g.ring(dr.R - .012, .028, 44, 8); g.m('steel', '#aeb6ba'); g.push().rx(PI / 2).lathe([[dr.R, .0], [dr.R, -.05]], 44).pop(); g.pop(); }
}
/* The spinning inside. Local origin = door centre, +z towards you. */
function drumGeo(R, dep, o = {}) {
  const g = new Geo(), e = .5; g.push().rx(PI / 2);
  g.m('steel', o.hex || '#b9c1c6', 1, { id: ID.PERF, r: .4, m: .55, e }); g.lathe([[R, .02], [R, -dep + .05], [R - .05, -dep]].map(p => [p[0], p[1]]), 40); g.lathe([[R - .05, -dep], [0, -dep + .015]], 40, 0, TAU, -1); g.pop();
  g.m('steel', '#dfe5e8', 1, { r: .25, m: .7, e }); for (let i = 0; i < 6; i++) g.push().rz(TAU * i / 6 + .3).t(R * .52, 0, -dep + .03).box(R * .62, .035, .02, .012, 2).pop(); g.push().t(0, 0, -dep + .02).rx(PI / 2).cyl(R * .2, .05, 18, .015).pop();
  g.m('steel', '#cfd6da', 1, { r: .3, m: .5, e }); for (let i = 0; i < 3; i++) { g.push().rz(TAU * i / 3); const n0 = g.nv; g.push().t(R - .03, 0, -dep / 2).box(.12, .1, dep * .78, .04, 3).pop(); g.deform(n0, (x, y, z) => [x, y, z]); g.pop(); }
  return g;
}
/* Door: chrome ring, coloured trim, latch and hinge. Local origin = hinge pin on the left edge. */
function doorGeo(R, o = {}) {
  const g = new Geo(), O = R + .055; g.t(O + .015, 0, 0);
  const prof = [[R - .035, -.005], [R - .05, .02], [R - .03, .045], [R + .005, .055], [O - .015, .042], [O, .02], [O, -.005]];
  g.push().rx(PI / 2); g.m(o.ring || 'chrome', o.ringHex, o.ringTint || 0, o.ringOver); g.lathe(prof.map(p => [p[0], p[1]]).reverse().map(p => [p[0], p[1]]), 56, 0, TAU, .5); g.pop();
  g.m(o.trim || 'enamel', o.trimHex || '#ffffff', o.trimTint ?? 1, o.trimOver); g.push().t(0, 0, .046).ring(R + .012, .011, 56, 8).pop();
  g.m(o.latch || 'chrome', o.latchHex); g.push().t(O - .03, 0, .045).box(.075, .17, .045, .018, 3).pop(); g.m('rubber', '#30353c'); g.push().t(O - .03, 0, .07).box(.03, .11, .012, .006, 1).pop();
  g.m('steel'); for (const s of [-1, 1]) g.push().t(-O - .005, s * .09, .012).rx(PI / 2).t(0, -.025, 0).cyl(.02, .05, 10).pop();
  return g;
}
function glassGeo(R) { const g = new Geo(), pr = [], O = R + .055, r = R - .03; g.t(O + .015, 0, 0); g.k = [255, 255, 255, 0]; g.q = [10, 0, 0, 1]; for (let i = 0; i <= 9; i++) { const a = PI / 2 * i / 9; pr.push([r * cos(a), .03 + r * .34 * sin(a)]); } g.push().rx(PI / 2).lathe(pr, 40, 0, TAU, -1).pop(); return g; }
function waterGeo(R) { const g = new Geo(); g.q = [40, 0, 0, 2]; g.plane(R * 2, R * 2, 0, 0, 0); return g; }

function buildMachines() {
  const add = (k, g, o) => MESH[k] = new R.Mesh(g, o), led = (g, w, h, x, y, z) => { g.q = [30, 0, 0, ID.LED]; g.plane(w, h, x, y, z); };
  /* shared moving parts by door radius */
  for (const [k, r, dep] of [['', .285, .5], ['B', .415, .62]]) { add('drum' + k, drumGeo(r, dep)); add('glass' + k, glassGeo(r), { order: 20 }); add('water' + k, waterGeo(r), { order: 10 }); }
  add('doorChrome', doorGeo(.285)); add('doorOld', doorGeo(.285, { ring: 'steel', ringHex: '#a8a79c', trimHex: '#8d8a7a', trimTint: 0, latchHex: '#8f8d82' })); add('doorSteel', doorGeo(.285, { ring: 'brushed', trim: 'rubber', trimHex: '#2b3036', trimTint: 0 }));
  add('doorTint', doorGeo(.285, { ring: 'enamel', ringTint: 1, trim: 'chrome', trimTint: 0 })); add('doorGlow', doorGeo(.285, { ring: 'gloss', ringHex: '#141821', trim: 'glow', trimHex: '#ffffff', trimTint: 1, trimOver: { e: 3 }, latch: 'gloss', latchHex: '#20252f' })); add('doorDragon', doorGeo(.285, { ring: 'iron', trim: 'glow', trimHex: '#ff8a2a', trimTint: 0, trimOver: { e: 1.6 }, latch: 'brass' }));
  add('doorBig', doorGeo(.415, { ring: 'brushed', trim: 'brass', trimTint: 0 }));

  const one = (y, Ra = .285, x = 0) => [{ x, y, R: Ra }];
  const panel = (g, w, h, d, y, hh, uv, o = {}) => { g.decal(o.dw || w * .86, hh, UV[uv], 0, y, d / 2 + (o.z || .012), .35); };
  const knob = (g, x, y, z, r, hex = '#ffffff') => { g.push().t(x, y, z).rx(PI / 2); g.m('chrome').cyl(r * 1.22, .012, 22, .004); g.m('plastic', hex).cyl(r, .045, 22, .012); g.pop(); g.m('matte', '#d6452f'); g.push().t(x, y + r * .55, z + .046).box(r * .22, r * .7, .006, .002, 1).pop(); };

  { /* W1 · Old Faithful */
    const o = { w: .92, h: 1.12, d: .84, r: .11, doors: one(.51), kick: '#8b8a80' }, g = new Geo(); machineBody(g, o);
    g.m('chrome', '#cfcabb', 0, { r: .3 }).push().t(0, .92, .425).box(.84, .018, .02, .008, 1).pop(); panel(g, .92, 1, .84, .985, .155, 'panelOld'); knob(g, -.035, .985, .435, .052, '#f1ead6');
    g.decal(.2, .2, UV.rust, -.33, .16, .4245, .9).decal(.16, .16, UV.rust, .36, .86, .4245, .9); g.push().ry(PI / 2).decal(.3, .3, UV.rust, -.18, .3, .4615, .9).pop(); g.push().t(.34, .74, .427).rz(.5).decal(.2, .062, UV.tape, 0, 0, 0, .8).pop();
    g.m('wood', '#b98a58').bx(.36, -.035, .33, .13, .035, .13, .006, 1); led(g, .13, .062, .1, .985, .4365);
    g.m('copper').tube([[-.3, .9, -.42], [-.3, 1.15, -.46], [-.3, 1.5, -.46]], .02, 8); add('washOld', g); MK.washOld = { ...o, door: 'doorOld', drum: '', led: 1 };
  }
  { /* W2 · Bubbler, the friendly enamel one. The header band takes the colour you pick. */
    const o = { w: .92, h: 1.16, d: .84, r: .055, doors: one(.53), tint: 0, hex: '#f4f6f2' }, g = new Geo(); machineBody(g, o);
    g.m('enamel', '#ffffff', 1).push().t(0, 1.075, .008).box(.925, .19, .845, .055, 3).pop(); panel(g, .92, 1, .84, 1.075, .142, 'panelNew', { z: .0125, dw: .8 }); knob(g, -.03, 1.075, .434, .046); led(g, .135, .066, .108, 1.075, .4335);
    g.m('chrome').push().t(0, .975, .424).box(.92, .012, .012, .004, 1).pop(); add('washNew', g); MK.washNew = { ...o, door: 'doorTint', drum: '', led: 1 };
  }
  { /* W3 · Monsoon, laundromat steel */
    const o = { w: .94, h: 1.24, d: .88, r: .03, doors: one(.55), shell: 'brushed', hex: '#d6dbdd', tint: 0, kick: '#40464d' }, g = new Geo(); machineBody(g, o);
    g.m('enamel', '#ffffff', 1).push().t(0, 1.165, .0).box(.95, .17, .9, .025, 2).pop(); panel(g, .94, 1, .9, 1.165, .15, 'panelPro', { dw: .6, z: .008 }); g.m('iron').push().t(.375, 1.0, .455).box(.16, .3, .1, .015, 2).pop(); g.decal(.14, .27, UV.coin, .375, 1.0, .507, .3); led(g, .15, .07, -.385, 1.165, .4605);
    g.m('steel', '#8d959b'); for (const sx of [-1, 1]) for (const y of [.12, .93]) g.push().t(sx * .42, y, .441).rx(PI / 2).cyl(.016, .01, 6, .003).pop(); add('washPro', g); MK.washPro = { ...o, door: 'doorSteel', drum: '', led: 1 };
  }
  { /* W4 · The Whale: two tiles wide, swallows duvets */
    const o = { w: 1.5, h: 1.46, d: .94, r: .08, doors: one(.66, .415), shell: 'enamel', hex: '#ffffff', tint: 1, kick: '#24303c' }, g = new Geo(); machineBody(g, o);
    g.m('brushed').push().t(0, 1.34, .0).box(1.51, .2, .955, .06, 3).pop(); panel(g, 1.5, 1, .955, 1.34, .158, 'panelWhale', { dw: 1.01, z: .005 }); led(g, .2, .09, .63, 1.34, .4835); g.m('steel', '#9aa3a8'); for (const sx of [-1, 1]) for (let i = 0; i < 4; i++) g.push().t(sx * .67, .22 + i * .29, .472).rx(PI / 2).cyl(.022, .014, 6, .004).pop();
    g.m('steel').tube([[-.62, 1.4, -.42], [-.62, 1.62, -.46], [-.62, 2.1, -.46]], .045, 10); g.m('gloss', '#10151d'); for (const sx of [-1, 1]) { g.sp(sx * .56, 1.14, .468, .035, .045, .02, 12); } add('washBig', g); MK.washBig = { ...o, door: 'doorBig', drum: 'B', led: 1 };
  }
  { /* W5 · Nebula */
    const o = { w: .94, h: 1.2, d: .86, r: .13, doors: one(.55), shell: 'gloss', hex: '#1b2130', tint: 0, kick: '#0d1017' }, g = new Geo(); machineBody(g, o);
    g.m('glow', '#ffffff', 1, { e: 2.4 }); g.push().t(0, 1.0, .432).box(.62, .012, .008, .003, 1).pop(); for (const s of [-1, 1]) g.push().t(s * .473, .6, 0).box(.006, .02, .62, .002, 1).pop(); led(g, .3, .12, 0, 1.085, .434); add('washNova', g); MK.washNova = { ...o, door: 'doorGlow', drum: '', led: 1 };
  }
  { /* self-service washer with a coin box on top */
    const o = { w: .92, h: 1.06, d: .84, r: .045, doors: one(.51), tint: 0, hex: '#eef1ee' }, g = new Geo(); machineBody(g, o);
    g.m('enamel', '#ffffff', 1).push().t(0, .985, .006).box(.925, .16, .85, .04, 3).pop(); led(g, .15, .07, .25, .985, .4335); g.m('iron', '#2a303a').push().t(-.27, 1.17, .18).box(.27, .3, .3, .02, 2).pop(); g.decal(.2, .275, UV.coin, -.27, 1.17, .332, .3); g.decal(.17, .1275, UV.noDye, -.05, .985, .4335, .5); add('washCoin', g); MK.washCoin = { ...o, door: 'doorChrome', drum: '', led: 1, coin: [-.27, 1.34, .18] };
  }
  const vents = (g, x, y, z, w, n) => { g.m('iron', '#59616a'); for (let i = 0; i < n; i++) g.push().t(x, y + i * .028, z).box(w, .012, .01, .004, 1).pop(); };
  { /* D1 · Toasty, avocado and proud */
    const o = { w: .92, h: 1.12, d: .84, r: .11, doors: one(.51), kick: '#7c8068' }, g = new Geo(); machineBody(g, o); g.m('chrome', '#cfcabb', 0, { r: .3 }).push().t(0, .92, .425).box(.84, .018, .02, .008, 1).pop(); panel(g, .92, 1, .84, .985, .155, 'panelDry'); knob(g, .02, .985, .435, .05, '#f1ead6'); led(g, .12, .058, .16, .985, .4365);
    g.decal(.2, .2, UV.rust, .34, .17, .4245, .9); g.m('steel', '#b9bfc2', 0, { r: .45 }).tube([[.2, .95, -.4], [.2, 1.2, -.5], [.2, 1.7, -.48], [.2, 2.2, -.48]], .075, 12); add('dryOld', g); MK.dryOld = { ...o, door: 'doorOld', drum: '', dry: 1 };
  }
  { /* D2 · Breeze */
    const o = { w: .92, h: 1.16, d: .84, r: .055, doors: one(.53), tint: 0, hex: '#f4f6f2' }, g = new Geo(); machineBody(g, o); g.m('enamel', '#ffffff', 1).push().t(0, 1.075, .008).box(.925, .19, .845, .055, 3).pop(); panel(g, .92, 1, .84, 1.075, .142, 'panelDry2', { z: .0125, dw: .8 }); knob(g, -.03, 1.075, .434, .046); led(g, .135, .066, .108, 1.075, .4335); vents(g, 0, .16, .423, .5, 3); add('dryNew', g); MK.dryNew = { ...o, door: 'doorTint', drum: '', dry: 1 };
  }
  { /* D3 · Double Breeze, the classic stacked pair */
    const o = { w: .94, h: 2.1, d: .84, r: .045, doors: [{ x: 0, y: .56, R: .285 }, { x: 0, y: 1.5, R: .285 }], tint: 0, hex: '#eef1ee' }, g = new Geo(); machineBody(g, o); g.m('enamel', '#ffffff', 1); for (const y of [.985, 1.985]) g.push().t(0, y, .004).box(.945, .12, .85, .03, 2).pop(); for (const y of [.985, 1.985]) { led(g, .13, .06, .27, y, .4305); g.m('plastic', '#ef5a3c').push().t(.08, y, .43).rx(PI / 2).cyl(.026, .02, 16, .006).pop(); g.m('plastic', '#ffc531').push().t(-.01, y, .43).rx(PI / 2).cyl(.026, .02, 16, .006).pop(); }
    add('dryStack', g); MK.dryStack = { ...o, door: 'doorTint', drum: '', dry: 1 };
  }
  { /* D4 · Dragon */
    const o = { w: .94, h: 1.24, d: .88, r: .05, doors: one(.55), hex: '#ffffff', tint: 1, kick: '#2a0d10' }, g = new Geo(); machineBody(g, o); g.m('gloss', '#2a0d10').push().t(0, 1.15, .004).box(.95, .18, .885, .04, 2).pop(); g.push().t(.07, 0, 0); panel(g, .94, 1, .89, 1.15, .148, 'panelDragon', { dw: .64, z: .004 }); g.pop(); led(g, .15, .07, -.37, 1.15, .4495); g.m('brass'); for (const s of [-1, 1]) { const hp = []; for (let i = 0; i <= 10; i++) { const u = i / 10; hp.push([s * (.2 + .13 * sin(u * 2.2)), 1.22 + u * .27, -.05 * sin(u * PI) + u * u * .1]); } g.tube(hp, .045, 10, false, .006); } vents(g, 0, .15, .443, .5, 3); add('dryPro', g); MK.dryPro = { ...o, door: 'doorDragon', drum: '', dry: 1 };
  }
  { const o = { w: .92, h: 1.06, d: .84, r: .045, doors: one(.51), tint: 0, hex: '#eef1ee' }, g = new Geo(); machineBody(g, o); g.m('enamel', '#ffffff', 1).push().t(0, .985, .006).box(.925, .16, .85, .04, 3).pop(); led(g, .15, .07, .25, .985, .4335); g.m('iron', '#2a303a').push().t(-.27, 1.17, .18).box(.27, .3, .3, .02, 2).pop(); g.decal(.2, .275, UV.coin, -.27, 1.17, .332, .3); vents(g, 0, .16, .423, .5, 3); add('dryCoin', g); MK.dryCoin = { ...o, door: 'doorChrome', drum: '', dry: 1, coin: [-.27, 1.34, .18] }; }
}

/* Cloth: rumpled lumps, a sock, baskets and folded stacks */
function buildCloth() {
  const add = (k, g, o) => MESH[k] = new R.Mesh(g, o);
  for (let v = 0; v < 4; v++) { const g = new Geo(), q = v * 7.3; g.m('fabric', '#ffffff', 1, { e: 1 }); const sq = [[1, .82, 1], [1.1, .74, .9], [.92, .95, .95], [1.15, .7, 1]][v]; g.sdf((x, y, z) => { x /= sq[0]; y /= sq[1]; z /= sq[2]; const l = hypot(x, y, z), n = noise3(x * 1.7 + q, y * 1.7 + q, z * 1.7), m = noise3(x * 3.4 + 9 + q, y * 3.4, z * 3.4 + q); return (l - (.62 + .34 * (1 - abs(2 * n - 1)) + .12 * (1 - abs(2 * m - 1)))) * .6; }, [-1.35, -1.2, -1.35], [1.35, 1.2, 1.35], 20); add('lump' + v, g, { tiny: 1 }); }
  { const g = new Geo(); g.m('fabric', '#ffffff', 1, { e: 1 }); const f = (x, y, z) => { const leg = S.pill(x, y, z, [0, .9, 0], [0, -.05, 0], .3, .29), foot = S.pill(x, y, z, [0, -.12, .04], [0, -.28, .62], .31, .26); return S.u(leg, foot, .25); }; g.sdf(f, [-.45, -.75, -.5], [.45, 1.3, 1.1], 26, (x, y, z) => y > .98 ? { c: '#ffffff', t: 0 } : z > .62 || (z < -.1 && y < -.05) ? { c: '#ffffff', t: .35 } : (y > .1 && (floor(y * 5.2) & 1)) ? { c: '#ffffff', t: .45 } : { c: '#ffffff', t: 1 }); add('sock', g); const h = new Geo(); h.m('gloss', '#f2b632', 0, { r: .22, e: .5 }); h.sdf(f, [-.45, -.75, -.5], [.45, 1.3, 1.1], 22, (x, y, z) => ({ c: y > .98 || z > .62 || (z < -.1 && y < -.05) || (y > .1 && (floor(y * 5.2) & 1)) ? '#ffe08a' : '#eda823', t: 0 })); add('goldSock', h); }
  { /* laundry basket */
    const g = new Geo(), W = .3, D = .205, H = .27, se = (a, k = 3.6) => { const c = cos(a), s = sin(a), q = pow(pow(abs(c), k) + pow(abs(s), k), -1 / k); return [c * q, s * q]; };
    g.m('plastic', '#ffffff', 1, { id: ID.BASKET }); g.surf(56, 6, (u, v) => { const [c, s] = se(-u * TAU), k = lerp(.86, 1, v); return [c * W * k, v * H, s * D * k]; }, .014);
    g.m('plastic', '#ffffff', 1); const rim = []; for (let i = 0; i < 48; i++) { const [c, s] = se(TAU * i / 48); rim.push([c * W, H + sin(TAU * i / 48 * 2 + PI / 2) * .012, s * D]); } g.tube(rim, .017, 8, true); g.push().t(0, .012, 0).surf(20, 3, (u, v) => { const [c, s] = se(-u * TAU); return [c * W * .86 * v, 0, s * D * .86 * v]; }, .012).pop();
    for (const s of [-1, 1]) g.tube([[s * W * .98, H, -.07], [s * (W + .035), H + .035, -.05], [s * (W + .035), H + .035, .05], [s * W * .98, H, .07]], .014, 7); add('basket', g);
  }
  { const g = new Geo(); g.m('fabric', '#ffffff', 1); const n0 = g.nv; g.box(.36, .052, .27, .024, 3); g.deform(n0, (x, y, z) => [x + sin(z * 19) * .003, y + sin(x * 17 + z * 9) * .003 - x * x * .06, z]); g.m('fabric', '#ffffff', .8).push().t(0, .0, .134).box(.35, .012, .012, .005, 1).pop(); add('fold', g); }
  { const g = new Geo(); g.m('fabric', '#ffffff', 1); const h = .3; g.bx(0, 0, 0, .05, h, .288, .004, 1); g.bx(0, h - .003, 0, .05, .008, .288, .003, 1); g.bx(0, 0, 0, .375, h, .05, .004, 1); for (const s of [-1, 1]) g.push().t(s * .045, h + .03, 0).rz(s * .6).ring(.032, .013, 16, 6).pop(); g.sp(0, h + .015, 0, .02); add('ribbon', g); }
}
