'use strict';
/* ───────────────────────── Sticker icons, claim tags and the sock drawer ───────────────────────── */
const ICON = {};
function buildIcons() {
  const N = 128, c = TEX.cvs(1024), x = c.getContext('2d'), { DISP, UIF, INK, txt, heart, star } = TEX, A = TEX.art; let n = 0;
  const put = (k, f) => { const X = n % 8 * N, Y = (n >> 3) * N; n++; x.save(); x.beginPath(); x.rect(X, Y, N, N); x.clip(); x.translate(X + 64, Y + 64); x.lineJoin = x.lineCap = 'round'; f(x); x.restore(); ICON[k] = [(X + 1) / 1024, (Y + 1) / 1024, (X + N - 1) / 1024, (Y + N - 1) / 1024]; ICON[k].px = [X, Y]; };
  const disc = (f, r = 54) => { A.circ(x, 0, 0, r, f, '#fffaf0', 8); };
  const shape = (p, f, s = INK, w = 7) => { x.beginPath(); p(x); if (f) { x.fillStyle = f; x.fill(); } if (s) { x.lineWidth = w; x.strokeStyle = s; x.stroke(); } };
  const sticker = (p, f) => { shape(p, null, '#fffaf0', 24); shape(p, f, INK, 9); };
  ['#3a8fd0', '#efa81f', '#dc4a34'].forEach((h, i) => put('tub' + (i + 1), () => { disc(h); A.tub(x, 0, -2, 1.85, i + 1, '#fff'); }));
  const dryer = (d, h) => { disc(h); x.strokeStyle = '#fff'; x.lineWidth = 7; x.strokeRect(-29, -29, 58, 58); x.beginPath(); x.arc(0, 0, 22, 0, TAU); x.stroke(); x.fillStyle = '#fff'; for (let i = 0; i < d; i++) { x.beginPath(); x.arc((i - (d - 1) / 2) * 15, 0, 6, 0, TAU); x.fill(); } };
  put('dry1', () => dryer(1, '#4aa796')); put('dry2', () => dryer(2, '#d6632f')); put('dry0', () => dryer(0, '#8a94a0'));
  const tee = c => { c.moveTo(-14, -30); c.quadraticCurveTo(0, -18, 14, -30); c.lineTo(38, -18); c.lineTo(30, 2); c.lineTo(20, -3); c.lineTo(20, 32); c.lineTo(-20, 32); c.lineTo(-20, -3); c.lineTo(-30, 2); c.lineTo(-38, -18); c.closePath(); };
  put('fold', () => { disc('#8a6fc0'); shape(tee, '#fff', null); });
  put('iron', () => { disc('#5a7f9c'); shape(c => { c.moveTo(-34, 22); c.quadraticCurveTo(-30, -8, 8, -8); c.lineTo(32, -8); c.lineTo(36, 22); c.closePath(); }, '#fff', null); shape(c => { c.moveTo(-10, -12); c.quadraticCurveTo(-8, -28, 10, -28); c.lineTo(30, -28); c.lineTo(32, -10); }, null, '#fff', 8); });
  const splat = c => { for (let i = 0; i <= 14; i++) { const a = TAU * i / 14, r = i % 2 ? 20 : [38, 30, 41, 33, 37, 29, 40][i / 2 % 7]; c.lineTo(cos(a) * r, sin(a) * r); } c.closePath(); };
  put('stain', () => { disc('#fff2d8'); x.lineWidth = 12; shape(splat, '#a5482e', '#a5482e', 12); });
  put('scrubbed', () => { disc('#58b7c4'); for (const [a, b, r] of [[-14, 8, 21], [16, -10, 16], [14, 20, 10], [-14, -24, 9]]) A.circ(x, a, b, r, 'rgba(255,255,255,.4)', '#fff', 5); });
  const drop = (X, Y, s) => c => { c.moveTo(X, Y - 26 * s); c.quadraticCurveTo(X + 24 * s, Y + 4 * s, X + 16 * s, Y + 16 * s); c.quadraticCurveTo(X, Y + 32 * s, X - 16 * s, Y + 16 * s); c.quadraticCurveTo(X - 24 * s, Y + 4 * s, X, Y - 26 * s); };
  put('wet', () => { disc('#3a8fd0'); shape(drop(-10, 0, 1.15), '#fff', null); shape(drop(24, 12, .6), '#d8efff', null); });
  put('toasty', () => { disc('#ffc531'); shape(c => { c.moveTo(0, -40); c.quadraticCurveTo(34, -8, 24, 20); c.quadraticCurveTo(14, 40, 0, 38); c.quadraticCurveTo(-24, 38, -26, 14); c.quadraticCurveTo(-26, -2, -12, -12); c.quadraticCurveTo(-8, -26, 0, -40); }, '#e2542c', null); shape(c => { c.moveTo(2, -8); c.quadraticCurveTo(16, 8, 10, 24); c.quadraticCurveTo(0, 36, -10, 24); c.quadraticCurveTo(-14, 8, 2, -8); }, '#fff3c8', null); });
  put('done', () => { disc('#3c9a78'); shape(c => { c.moveTo(-24, 2); c.lineTo(-7, 20); c.lineTo(26, -18); }, null, '#fff', 14); });
  put('heart', () => { const h = c => { c.moveTo(0, 34); c.bezierCurveTo(-58, -6, -26, -50, 0, -18); c.bezierCurveTo(26, -50, 58, -6, 0, 34); }; sticker(h, '#ef4e6b'); });
  put('happy', () => { A.circ(x, 0, 0, 48, '#ffd23e', INK, 8); shape(c => { c.arc(0, 2, 26, .15 * PI, .85 * PI); }, null, INK, 8); for (const s of [-1, 1]) shape(c => { c.ellipse(s * 17, -10, 5, 8, 0, 0, TAU); }, INK, null); });
  put('meh', () => { A.circ(x, 0, 0, 48, '#ffb23e', INK, 8); shape(c => { c.moveTo(-18, 20); c.lineTo(18, 20); }, null, INK, 8); for (const s of [-1, 1]) shape(c => { c.ellipse(s * 17, -8, 5, 7, 0, 0, TAU); }, INK, null); });
  put('mad', () => { A.circ(x, 0, 0, 48, '#ef5a3c', INK, 8); shape(c => { c.arc(0, 34, 22, 1.2 * PI, 1.8 * PI); }, null, INK, 8); for (const s of [-1, 1]) { shape(c => { c.ellipse(s * 17, -2, 5, 7, 0, 0, TAU); }, INK, null); shape(c => { c.moveTo(s * 28, -24); c.lineTo(s * 9, -15); }, null, INK, 7); } });
  put('coin', () => { A.circ(x, 0, 0, 46, '#ffc531', INK, 8); A.circ(x, 0, 0, 33, '#ffdf7a', '#c98a14', 4); txt(x, '$', 0, 4, `48px ${DISP}`, '#9a640c'); });
  put('quarter', () => { A.circ(x, 0, 0, 46, '#cfd6da', INK, 8); A.circ(x, 0, 0, 33, '#eef2f4', '#8f9aa1', 4); txt(x, '25', 0, 4, `34px ${DISP}`, '#5f6a72'); });
  put('note', () => { sticker(c => { c.moveTo(-6, 22); c.lineTo(-6, -36); c.lineTo(30, -44); c.lineTo(30, 12); }, null); shape(c => { c.ellipse(-18, 24, 15, 11, -.3, 0, TAU); }, '#ef5a7d', INK, 8); shape(c => { c.ellipse(18, 14, 15, 11, -.3, 0, TAU); }, '#ef5a7d', INK, 8); });
  put('wrench', () => { disc('#ef7a2a'); x.rotate(-.8); shape(c => { c.moveTo(-8, 40); c.lineTo(8, 40); c.lineTo(8, -6); c.arc(0, -20, 19, .36 * PI, -.32 * PI); c.lineTo(8, -22); c.lineTo(-8, -22); c.lineTo(-9, -37); c.arc(0, -20, 19, 1.32 * PI, .64 * PI, true); c.closePath(); }, '#fff', null); });
  put('lint', () => { disc('#9b8fb5'); x.fillStyle = '#efeaf6'; for (let i = 0; i < 11; i++) { const a = i * 2.4, r = i ? 21 : 0; x.beginPath(); x.arc(cos(a) * r, sin(a) * r, 14, 0, TAU); x.fill(); } for (const s of [-1, 1]) A.circ(x, s * 10, -2, 5, INK); });
  put('mop', () => { disc('#4aa7c0'); x.rotate(.6); shape(c => { c.moveTo(0, -42); c.lineTo(0, 8); }, null, '#fff', 8); x.fillStyle = '#fff'; for (let i = -3; i <= 3; i++) { x.beginPath(); x.ellipse(i * 8, 24, 6, 18, -i * .12, 0, TAU); x.fill(); } });
  put('bolt', () => { disc('#23283a'); shape(c => { c.moveTo(8, -42); c.lineTo(-24, 8); c.lineTo(-4, 8); c.lineTo(-10, 42); c.lineTo(24, -10); c.lineTo(4, -10); c.closePath(); }, '#ffd23e', null); });
  put('bang', () => { disc('#dc4a34'); x.fillStyle = '#fff'; x.beginPath(); x.roundRect(-9, -36, 18, 44, 7); x.fill(); A.circ(x, 0, 25, 11, '#fff'); });
  put('what', () => { disc('#3a8fd0'); txt(x, '?', 0, 5, `76px ${DISP}`, '#fff'); });
  put('zzz', () => { for (const [a, b, s] of [[-22, 22, 32], [4, -2, 44], [32, -34, 30]]) { x.lineWidth = 14; x.strokeStyle = '#fffaf0'; x.font = `${s}px ${DISP}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.strokeText('Z', a, b); txt(x, 'Z', a, b, `${s}px ${DISP}`, '#6f7fd0'); } });
  put('star', () => { const s = c => { for (let i = 0; i < 10; i++) { const a = -PI / 2 + PI * i / 5, r = i % 2 ? 22 : 48; c.lineTo(cos(a) * r, sin(a) * r + 3); } c.closePath(); }; sticker(s, '#ffc531'); });
  put('basket', () => { disc('#fffaf0'); shape(c => { c.moveTo(-34, -10); c.lineTo(34, -10); c.lineTo(26, 28); c.lineTo(-26, 28); c.closePath(); }, '#ef5a3c', INK, 7); x.fillStyle = '#7fc4d8'; x.beginPath(); x.ellipse(-10, -14, 18, 12, 0, 0, TAU); x.fill(); x.fillStyle = '#ffd23e'; x.beginPath(); x.ellipse(14, -16, 14, 11, 0, 0, TAU); x.fill(); shape(c => { c.moveTo(-38, -9); c.lineTo(38, -9); }, null, INK, 9); });
  put('sock', () => { A.sock(x, -5, 0, 1.12, '#ef5a3c', '#ffc531', INK, .1); });
  put('arrow', () => { sticker(c => { c.moveTo(0, 46); c.lineTo(36, 6); c.lineTo(14, 6); c.lineTo(14, -40); c.lineTo(-14, -40); c.lineTo(-14, 6); c.lineTo(-36, 6); c.closePath(); }, '#ffc531'); });
  put('bubble', () => { shape(c => { c.moveTo(-10, 44); c.lineTo(0, 60); c.lineTo(10, 44); c.arc(0, 0, 45, .43 * PI, .57 * PI, true); c.closePath(); }, '#fff', INK, 7); });
  put('flat', () => { A.circ(x, 0, 0, 56, '#fff'); });
  put('paw', () => { disc('#ef9ab0'); x.fillStyle = '#fff'; x.beginPath(); x.ellipse(0, 14, 21, 17, 0, 0, TAU); x.fill(); for (const [a, b] of [[-26, -6], [-10, -24], [10, -24], [26, -6]]) { x.beginPath(); x.ellipse(a, b, 9, 12, a * .012, 0, TAU); x.fill(); } });
  while (n < 40) n++;
  for (let i = 1; i <= 24; i++) put('tag' + i, () => { A.circ(x, 0, 0, 52, '#fff', INK, 9); txt(x, i, 0, 4, `bold ${i > 9 ? 66 : 80}px ${UIF}`, INK); });
  ICON.canvas = c; R.setIcons(c);
  ICON.url = k => { const u = ICON[k]; if (u.u) return u.u; const q = TEX.cvs(N); q.getContext('2d').drawImage(c, u.px[0], u.px[1], N, N, 0, 0, N, N); return u.u = q.toDataURL(); };
}

/* ── the sock drawer: twenty-four strays, each with a name and a pattern ── */
const SOCKS = [
  ['Lemon Toe', '#fbf3dc', '#ffc531', 'toe'], ['The Banker', '#33405f', '#c9a24a', 'argyle'], ['Picnic', '#fff7ea', '#d6452f', 'check'], ['Night Bus', '#1d2a52', '#ffd23e', 'dash'], ['Tuesday', '#9aa3ad', '#7c8590', 'plain'], ['Bee Side', '#ffc531', '#1d2433', 'stripe'],
  ['Mint Condition', '#a8e0c8', '#ffffff', 'dots'], ['Grandpa\u2019s Secret', '#7a4b32', '#e8c27a', 'argyle'], ['Left One', '#58a9a5', '#ef5a3c', 'half'], ['Checkmate', '#ffffff', '#1d2433', 'check'], ['Sailor Beware', '#ffffff', '#2f6fb0', 'stripe'], ['Love Letter', '#ffd6de', '#d6243e', 'hearts'],
  ['Toe Jam', '#c23a6b', '#5a1238', 'toe'], ['Static', '#2b2f3a', '#6ff2e0', 'zig'], ['Mermaid', '#3fb6a8', '#8a6fd0', 'scale'], ['Moss', '#6f8f4a', '#46602e', 'dots'], ['Disco Heel', '#d9d9e6', '#ef4fa0', 'spark'], ['Traffic Cone', '#ff7a2a', '#ffffff', 'stripe'],
  ['Holiday Regret', '#b3202e', '#ffffff', 'snow'], ['Tiger Tiger', '#f0902a', '#2a1c15', 'tiger'], ['Low Tide', '#8fd0e8', '#f3e2b8', 'wave'], ['Ghost Sock', '#f4f6fb', '#c9d2e6', 'ghost'], ['Milky Way', '#1c1440', '#fff3b0', 'spark'], ['The Lucky Sock', '#ef4f3c', '#ffc531', 'lucky'],
].map(([name, a, b, p], i) => ({ i, name, a, b, p }));
function drawSock(x, s, S = 96, shadow = false) {
  const { a, b, p, i } = s, k = S / 96; x.save(); x.scale(k, k); x.translate(40, 46); x.lineJoin = 'round';
  const path = () => { x.beginPath(); x.moveTo(-17, -40); x.lineTo(17, -40); x.lineTo(17, 0); x.quadraticCurveTo(18, 9, 28, 15); x.quadraticCurveTo(48, 27, 36, 40); x.quadraticCurveTo(26, 47, 10, 40); x.lineTo(-10, 29); x.quadraticCurveTo(-18, 22, -17, 9); x.closePath(); };
  if (shadow) { path(); x.fillStyle = '#d9d2c0'; x.fill(); x.restore(); return; }
  path(); x.fillStyle = a; x.fill(); x.save(); path(); x.clip(); x.fillStyle = b; x.strokeStyle = b; const r = RNG(i + 9);
  const heel = c => { x.fillStyle = c; x.beginPath(); x.arc(42, 38, 19, 0, TAU); x.fill(); x.beginPath(); x.arc(-19, 24, 15, 0, TAU); x.fill(); };
  if (p === 'stripe' || p === 'lucky') for (let y = -26; y < 50; y += 13) x.fillRect(-24, y, 80, 6); else if (p === 'dots') for (let j = 0; j < 8; j++) for (let q = 0; q < 6; q++) { x.beginPath(); x.arc(-16 + q * 13 + (j % 2) * 6, -26 + j * 10, 2.8, 0, TAU); x.fill(); }
  else if (p === 'check') { for (let j = 0; j < 9; j++) for (let q = 0; q < 8; q++) if ((j + q) % 2) x.fillRect(-18 + q * 9, -30 + j * 9, 9, 9); } else if (p === 'argyle') { for (let j = 0; j < 4; j++) for (let q = 0; q < 3; q++) { const X = -9 + q * 20, Y = -18 + j * 20; x.beginPath(); x.moveTo(X, Y - 10); x.lineTo(X + 8, Y); x.lineTo(X, Y + 10); x.lineTo(X - 8, Y); x.fill(); } x.lineWidth = 1; x.globalAlpha = .7; for (let q = -6; q < 8; q++) { x.beginPath(); x.moveTo(-20 + q * 16, -40); x.lineTo(30 + q * 16, 60); x.moveTo(30 + q * 16, -40); x.lineTo(-20 + q * 16, 60); x.stroke(); } x.globalAlpha = 1; }
  else if (p === 'zig') { x.lineWidth = 4; for (let y = -26; y < 60; y += 14) { x.beginPath(); for (let q = 0; q < 14; q++) x.lineTo(-20 + q * 6, y + (q % 2 ? 6 : 0)); x.stroke(); } } else if (p === 'dash') { for (let j = 0; j < 7; j++) for (let q = 0; q < 4; q++) x.fillRect(-14 + q * 18 + (j % 2) * 8, -26 + j * 11, 9, 4); }
  else if (p === 'hearts') { for (let j = 0; j < 6; j++) for (let q = 0; q < 4; q++) TEX.heart(x, -9 + q * 17 + (j % 2) * 8, -22 + j * 13, 4.4); } else if (p === 'scale') { x.lineWidth = 2; for (let j = 0; j < 10; j++) for (let q = 0; q < 7; q++) { x.beginPath(); x.arc(-16 + q * 12 + (j % 2) * 6, -30 + j * 8, 6, 0, PI); x.stroke(); } }
  else if (p === 'spark') { for (let j = 0; j < 26; j++) TEX.star(x, r.range(-16, 44), r.range(-28, 44), r.range(2, 5), 1, 4); } else if (p === 'snow') { x.fillRect(-20, -14, 60, 3); x.fillRect(-20, 6, 60, 3); for (let q = 0; q < 6; q++) TEX.star(x, -10 + q * 11, -4 + (q > 2 ? 24 : 0), 5, 2, 6); } else if (p === 'tiger') { for (let j = 0; j < 7; j++) { const y = -24 + j * 10; x.beginPath(); x.moveTo(-18, y); x.lineTo(-2, y + 4); x.lineTo(-18, y + 5); x.fill(); x.beginPath(); x.moveTo(18 + j * 3, y + 5); x.lineTo(4, y + 8); x.lineTo(18 + j * 3, y + 10); x.fill(); } }
  else if (p === 'wave') { x.beginPath(); x.moveTo(-30, 60); for (let q = 0; q < 16; q++) x.lineTo(-24 + q * 6, 2 + sin(q * 1.3) * 5 + q * .8); x.lineTo(70, 60); x.fill(); x.fillStyle = '#fff'; for (let q = 0; q < 16; q++) { x.beginPath(); x.arc(-24 + q * 6, 1 + sin(q * 1.3) * 5 + q * .8, 2.4, 0, TAU); x.fill(); } } else if (p === 'half') x.fillRect(-20, -6, 80, 60); else if (p === 'ghost') { x.fillStyle = '#1d2433'; for (const q of [-5, 7]) { x.beginPath(); x.ellipse(q, -10, 3, 5, 0, 0, TAU); x.fill(); } x.beginPath(); x.ellipse(1, 3, 3, 4, 0, 0, TAU); x.fill(); }
  if (p === 'toe' || p === 'plain' || p === 'half' || p === 'dash') heel(b); else if (p === 'lucky') heel(b); x.fillStyle = i === 5 || i === 9 ? '#fff' : mixHex(a, '#ffffff', .55); x.fillRect(-24, -44, 50, 11); x.strokeStyle = 'rgba(29,36,51,.18)'; x.lineWidth = 1.2; for (let q = -16; q < 18; q += 4) { x.beginPath(); x.moveTo(q, -42); x.lineTo(q, -34); x.stroke(); } x.restore(); path(); x.strokeStyle = TEX.INK; x.lineWidth = 4; x.stroke(); x.restore();
}
const sockURL = (() => { const m = {}; return (i, off) => m[i + (off ? 'x' : '')] ||= (() => { const c = TEX.cvs(192); drawSock(c.getContext('2d'), SOCKS[i], 192, off); return c.toDataURL(); })(); })();
