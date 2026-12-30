'use strict';
/* ───────────────────────── The catalogue, the cast and the calendar ───────────────────────── */
const TINTS = ['#ffffff', '#f3e3c3', '#ffc531', '#ef7a2a', '#ef5a3c', '#c23a55', '#ef8fb0', '#8d6bc0', '#3f6fb8', '#58a9d5', '#2f8f8a', '#7cc4a4', '#7f9a4a', '#8a5a32', '#6b747c', '#262c3a'];

/* layer: floor (blocks walking) · rug · wall · hang. w×d in tiles. vibe feeds the mood of the room. day = first day it is sold. */
const ITEMS = {
  /* washers: time in seconds, wear per load, xl = takes duvets */
  washOld: { n: 'Old Faithful', c: 'wash', p: 40, kind: 'washer', time: 15, wear: .085, tint: '#d9a83f', vibe: 0, day: 1, t: 'Older than the building. Hums in the key of regret.' },
  washNew: { n: 'Bubbler', c: 'wash', p: 110, kind: 'washer', time: 12, wear: .05, tint: '#ef5a3c', vibe: 1, day: 2, t: 'Cheerful enamel, honest drum. The one on the poster.' },
  washPro: { n: 'Monsoon', c: 'wash', p: 260, kind: 'washer', time: 9, wear: .035, tint: '#2f7f9a', vibe: 2, day: 6, t: 'Professional grade. Has opinions about water.' },
  washBig: { n: 'The Whale', c: 'wash', p: 340, w: 2, kind: 'washer', time: 12, wear: .04, xl: 1, tint: '#1f4f70', vibe: 2, day: 11, t: 'Duvets, rugs, ship\u2019s sails. The only washer that takes XL loads.' },
  washNova: { n: 'Nova', c: 'wash', p: 780, kind: 'washer', time: 6.5, wear: .02, smart: 1, tint: '#f1f4f8', vibe: 4, day: 12, t: 'Reads the care label itself, then judges you.' },
  washCoin: { n: 'Quarter Queen', c: 'coin', p: 150, kind: 'washer', time: 13, wear: .05, coin: 1, tint: '#2f8f8a', vibe: 1, day: 7, t: 'Self-service. Customers do the work, you do the counting.' },
  dryOld: { n: 'Toasty', c: 'dry', p: 40, kind: 'dryer', time: 14, wear: .06, tint: '#8d9a5b', vibe: 0, day: 1, t: 'Warm on the inside. Warm on the outside. Please don\u2019t touch it.' },
  dryNew: { n: 'Puff', c: 'dry', p: 110, kind: 'dryer', time: 11, wear: .04, tint: '#ef5a3c', vibe: 1, day: 3, t: 'Leaves towels with ambitions of being clouds.' },
  dryStack: { n: 'Double Decker', c: 'dry', p: 240, kind: 'dryer', time: 11, wear: .035, tint: '#ffc531', vibe: 2, day: 8, t: 'Two dryers, one footprint, no waiting.' },
  dryPro: { n: 'Dragon', c: 'dry', p: 320, kind: 'dryer', time: 7, wear: .03, tint: '#c8332a', vibe: 3, day: 10, t: 'High output. Has horns. We don\u2019t ask why it has horns.' },
  dryCoin: { n: 'Tumble Twenty-Five', c: 'coin', p: 140, kind: 'dryer', time: 13, wear: .04, coin: 1, tint: '#2f8f8a', vibe: 1, day: 7, t: 'A quarter a spin. Pairs with a Quarter Queen.' },

  foldTable: { n: 'Folding table', c: 'work', p: 45, w: 2, kind: 'fold', tint: '#ffc531', vibe: 0, day: 1, acc: 'both', t: 'Where heaps become stacks.' },
  foldTablePro: { n: 'Fold-O-Matic', c: 'work', p: 230, w: 2, kind: 'fold', pro: 1, tint: '#ef5a3c', vibe: 2, day: 9, acc: 'both', t: 'Smooths as you go: every garment needs one fold fewer.' },
  sink: { n: 'Scrub sink', c: 'work', p: 60, kind: 'sink', vibe: 0, day: 3, t: 'For spaghetti, mostly.' },
  press: { n: 'Steam press', c: 'work', p: 130, kind: 'press', tint: '#2f86c9', vibe: 1, day: 9, t: 'Hssssssss. Crisp shirts for people with meetings.' },
  shelf: { n: 'Holding shelf', c: 'work', p: 50, w: 2, kind: 'shelf', cap: 4, tint: '#ffc531', vibe: 0, day: 2, t: 'Parks up to four baskets while your hands are busy.' },

  chairs: { n: 'Bucket seats', c: 'comfy', p: 22, w: 2, kind: 'seat', seats: 2, comfy: 1, tint: '#ff8a3c', vibe: 1, day: 1, t: 'Two seats. People wait longer when they can sit.' },
  bench: { n: 'Park bench', c: 'comfy', p: 45, w: 2, kind: 'seat', seats: 2, comfy: 1.15, tint: '#a8703e', vibe: 2, day: 3, t: 'Acquired from a park. The park knows.' },
  sofa: { n: 'The good sofa', c: 'comfy', p: 120, w: 2, kind: 'seat', seats: 2, comfy: 1.5, tint: '#c23a55', vibe: 5, day: 6, t: 'So soft that people forget why they came.' },
  vending: { n: 'Snack Cycle', c: 'comfy', p: 140, kind: 'amen', use: 'snack', pay: 2, joy: 14, tint: '#d6452f', vibe: 2, day: 4, t: 'Crisps, regret, a single banana. Earns $2 a visit.' },
  coffee: { n: 'Coffee corner', c: 'comfy', p: 110, kind: 'amen', use: 'coffee', pay: 2, joy: 18, tint: '#2f8f8a', vibe: 3, day: 5, t: 'Hot, brown, technically coffee. Earns $2 a cup.' },
  cooler: { n: 'Water cooler', c: 'comfy', p: 40, kind: 'amen', use: 'water', pay: 0, joy: 12, vibe: 1, day: 2, t: 'Free water and free gossip.' },
  mags: { n: 'Magazine rack', c: 'comfy', p: 25, kind: 'amen', use: 'read', pay: 0, joy: 11, tint: '#ffc531', vibe: 1, day: 2, t: 'Current issues, for a certain value of current.' },
  gumball: { n: 'Gumball machine', c: 'comfy', p: 35, kind: 'amen', use: 'gum', pay: 1, joy: 8, tint: '#d6452f', vibe: 2, day: 2, t: 'Now and then it gives you a sock. Nobody knows how.' },
  arcade: { n: 'Sock Invaders', c: 'comfy', p: 260, kind: 'amen', use: 'game', pay: 3, joy: 26, tint: '#5a2d9c', vibe: 5, day: 7, t: 'A real cabinet. Yes, you can play it.' },
  jukebox: { n: 'Jukebox', c: 'comfy', p: 230, kind: 'amen', use: 'tune', pay: 2, joy: 20, tint: '#ffffff', vibe: 6, day: 8, t: 'Tap it to change the record.' },
  fish: { n: 'Fish tank', c: 'comfy', p: 170, w: 2, kind: 'amen', use: 'fish', pay: 0, joy: 22, tint: '#2f86c9', vibe: 6, day: 8, t: 'Three goldfish: Wash, Dry and Fold.' },

  plantS: { n: 'Snake plant', c: 'decor', p: 12, kind: 'decor', tint: '#ef5a3c', vibe: 2, day: 1, t: 'Thrives on neglect and steam.' },
  plantB: { n: 'Big leafy one', c: 'decor', p: 30, kind: 'decor', tint: '#fbf7ec', vibe: 4, day: 2, t: 'Its name is Kevin.' },
  cactus: { n: 'Cactus', c: 'decor', p: 14, kind: 'decor', tint: '#58a9a5', vibe: 2, day: 2, t: 'Do not fold.' },
  trash: { n: 'Bin', c: 'decor', p: 8, kind: 'decor', vibe: 1, day: 1, t: 'Fewer puddles, fewer crumbs.' },
  lamp: { n: 'Reading lamp', c: 'decor', p: 24, kind: 'decor', tint: '#ffd98a', vibe: 3, day: 3, t: 'Warm light for cold rinses.' },
  lava: { n: 'Lava lamp', c: 'decor', p: 38, kind: 'decor', tint: '#ef4fa0', vibe: 4, day: 5, t: 'Hypnotic. Waiting feels shorter.' },
  catbed: { n: 'Cat bed', c: 'decor', p: 18, kind: 'decor', cat: 1, tint: '#8d6bc0', vibe: 2, day: 2, t: 'Lint will sleep next to it.' },
  cattree: { n: 'Cat tower', c: 'decor', p: 55, kind: 'decor', cat: 1, tint: '#d9b98a', vibe: 4, day: 6, t: 'Head office.' },
  rugRound: { n: 'Drum rug', c: 'decor', p: 28, w: 2, d: 2, kind: 'rug', layer: 'rug', vibe: 3, day: 2, t: 'Goes round and round if you stare.' },
  rugStripe: { n: 'Stripy runner', c: 'decor', p: 24, w: 2, kind: 'rug', layer: 'rug', vibe: 2, day: 3, t: 'Runs. Does not walk.' },
  rugSock: { n: 'Lucky rug', c: 'decor', p: 60, w: 3, d: 2, kind: 'rug', layer: 'rug', vibe: 5, day: 5, t: 'Dot hooked it herself over eleven winters.' },
  discoball: { n: 'Disco ball', c: 'decor', p: 110, kind: 'hang', layer: 'hang', vibe: 7, day: 8, t: 'Every wash is a good wash.' },

  poster0: { n: 'Poster: Suds Up!', c: 'wall', p: 10, kind: 'wall', layer: 'wall', vibe: 2, day: 1, t: 'Vintage enthusiasm.' }, poster1: { n: 'Poster: Know Your Label', c: 'wall', p: 10, kind: 'wall', layer: 'wall', vibe: 2, day: 2, t: 'Educational. Mostly.' },
  poster2: { n: 'Poster: Keep It Clean', c: 'wall', p: 10, kind: 'wall', layer: 'wall', vibe: 2, day: 2, t: 'There is a duck.' }, poster3: { n: 'Poster: Tumble', c: 'wall', p: 14, kind: 'wall', layer: 'wall', vibe: 3, day: 4, t: 'Live, one night only, on low heat.' },
  poster4: { n: 'Poster: Caution', c: 'wall', p: 10, kind: 'wall', layer: 'wall', vibe: 2, day: 3, t: 'Contents may be hot.' }, poster6: { n: 'Poster: Lint', c: 'wall', p: 16, kind: 'wall', layer: 'wall', vibe: 3, day: 5, t: 'Employee of every month.' }, poster7: { n: 'Poster: Seaside', c: 'wall', p: 14, kind: 'wall', layer: 'wall', vibe: 3, day: 6, t: 'Dot sent this one.' },
  clock: { n: 'Wall clock', c: 'wall', p: 18, kind: 'wall', layer: 'wall', vibe: 2, day: 2, t: 'Right twice a day, and also the rest of the time.' },
  mirrorW: { n: 'Round mirror', c: 'wall', p: 26, kind: 'wall', layer: 'wall', vibe: 3, day: 3, t: 'You look great. Tired, but great.' },
  soapShelf: { n: 'Soap shelf', c: 'wall', p: 28, w: 2, kind: 'wall', layer: 'wall', vibe: 4, day: 3, t: 'Sudzo, Brite-O and Foamy Joe.' },
  soapdisp: { n: 'Soap dispenser', c: 'wall', p: 30, kind: 'wall', layer: 'wall', tint: '#2f86c9', vibe: 2, day: 4, t: 'Coin-op customers tip a little more.' },
  bulbs: { n: 'Festoon lights', c: 'wall', p: 45, w: 4, kind: 'wall', layer: 'wall', high: 1, vibe: 5, day: 4, t: 'Every evening is a small party.' },
  tv: { n: 'Telly', c: 'wall', p: 130, kind: 'wall', layer: 'wall', vibe: 5, day: 7, t: 'Shows the sock market. All day.' },
  ns_sock: { n: 'Neon: Sock', c: 'wall', p: 75, kind: 'wall', layer: 'wall', neon: 'sock', vibe: 6, day: 4, t: 'The sock that started it all.' }, ns_bubbles: { n: 'Neon: Bubbles', c: 'wall', p: 75, kind: 'wall', layer: 'wall', neon: 'bubbles', vibe: 6, day: 5, t: 'Pop. Pop. Pop.' },
  ns_heart: { n: 'Neon: Heart', c: 'wall', p: 75, kind: 'wall', layer: 'wall', neon: 'heart', vibe: 6, day: 6, t: 'For the delicates.' }, ns_duck: { n: 'Neon: Duck', c: 'wall', p: 90, kind: 'wall', layer: 'wall', neon: 'duck', vibe: 7, day: 8, t: 'Quack, but glowing.' },
  ns_star: { n: 'Neon: Star', c: 'wall', p: 75, kind: 'wall', layer: 'wall', neon: 'star', vibe: 6, day: 9, t: 'You did it. Whatever it was.' }, ns_moon: { n: 'Neon: Moon', c: 'wall', p: 90, kind: 'wall', layer: 'wall', neon: 'moon', vibe: 7, day: 10, t: 'Open late.' },

  /* keepsakes: never sold, only given */
  tools: { n: 'Gus\u2019s tool board', c: 'gift', kind: 'wall', layer: 'wall', vibe: 5, perk: 'fix', t: 'Machines wear out a quarter slower.' }, comic: { n: 'Signed first issue', c: 'gift', kind: 'wall', layer: 'wall', vibe: 6, perk: 'rush', t: 'You walk 6% faster. Capes help.' },
  wheel: { n: 'Ship\u2019s wheel', c: 'gift', kind: 'wall', layer: 'wall', vibe: 6, perk: 'xl', t: 'XL loads pay 20% more, arr.' }, pans: { n: 'Copper pans', c: 'gift', w: 2, kind: 'wall', layer: 'wall', vibe: 5, perk: 'stain', t: 'Stains scrub off in half the time.' },
  sarco: { n: 'Spare sarcophagus', c: 'gift', kind: 'decor', vibe: 8, perk: 'patience', t: 'Everyone is 6% more patient near something 3,000 years old.' }, crystal: { n: 'Crystal ball', c: 'gift', kind: 'decor', tint: '#5b4bb0', vibe: 8, perk: 'toasty', t: 'Foresees the golden window: it lasts a second longer.' },
  moonlamp: { n: 'Moon lamp', c: 'gift', kind: 'decor', vibe: 8, perk: 'night', t: 'Evening customers tip 15% more.' }, ufo: { n: 'Souvenir saucer', c: 'gift', kind: 'hang', layer: 'hang', vibe: 9, perk: 'odd', t: 'Attracts unusual people.' },
  ice: { n: 'Everlasting ice', c: 'gift', kind: 'decor', vibe: 7, perk: 'cold', t: 'Cold washes finish 15% sooner.' }, robotToy: { n: 'Tin robot', c: 'gift', kind: 'decor', vibe: 6, perk: 'staff', t: 'Staff work 8% faster to impress it.' },
  armor: { n: 'Suit of armour', c: 'gift', kind: 'decor', vibe: 8, perk: 'jam', t: 'Machines fear it. Half as many jams.' }, throne: { n: 'Loaner throne', c: 'gift', kind: 'seat', seats: 1, comfy: 3, vibe: 10, perk: 'price', t: 'By appointment. All prices up 5%.' },
  scratch: { n: 'Spin deck', c: 'gift', kind: 'amen', use: 'tune', pay: 3, joy: 24, vibe: 9, perk: 'streak', t: 'Your streak forgives one mistake a day.' },
};
for (const k in ITEMS) { const i = ITEMS[k]; i.k = k; i.w ||= 1; i.d ||= 1; i.layer ||= 'floor'; i.vibe ??= 0; i.day ??= 99; }
const CATS = [['wash', 'Washers'], ['dry', 'Dryers'], ['work', 'Stations'], ['coin', 'Coin-op'], ['comfy', 'Comfort'], ['decor', 'Decor'], ['wall', 'Walls']];

const UPGRADES = {
  bag: { n: 'Big blue bag', lv: [['Carry two baskets at once.', 70, 2], ['Carry three. Bend your knees.', 260, 7]] },
  shoes: { n: 'Rubber soles', lv: [['Walk 12% faster.', 45, 1], ['Walk 24% faster. Squeaky.', 150, 5], ['Walk 36% faster. Hardly walking.', 380, 10]] },
  soap: { n: 'Nicer soap', lv: [['Smells of lemons. Prices up 12%.', 90, 3], ['Smells of holidays. Prices up 25%.', 280, 7], ['Smells of nothing at all, expensively. Prices up 40%.', 620, 11]] },
  flyer: { n: 'Flyers', lv: [['Taped to lampposts: about 15% more customers.', 60, 4], ['Professionally printed: 30% more.', 210, 8]] },
  bell: { n: 'A louder ding', lv: [['The golden window lasts 1.5 seconds longer.', 80, 4]] },
  label: { n: 'Reading glasses', lv: [['The right program glows on the panel.', 120, 5]] },
  filter: { n: 'Better lint filters', lv: [['Lint traps fill half as fast.', 85, 5]] },
  punch: { n: 'Punch cards', lv: [['Streak bonuses are half again as big.', 160, 8]] },
};
const STAFF = {
  rin: { n: 'RIN-5E', job: 'Loads washers and dryers', hire: 180, wage: 18, day: 6, look: 9, t: 'Reads every label. Has never once been wet.' },
  fern: { n: 'Fern', job: 'Folds and presses', hire: 180, wage: 18, day: 8, look: 11, t: 'Trained in silence for twenty years. Mostly on fitted sheets.' },
  rosa: { n: 'Rosa', job: 'Runs the counter', hire: 200, wage: 20, day: 9, look: 'rosa', t: 'Knows every customer, and what they did last summer.' },
  gus: { n: 'Gus', job: 'Repairs, lint, mopping, quarters', hire: 140, wage: 15, day: 6, look: 15, t: 'Hits things with a wrench until they behave.' },
  max: { n: 'Max Spindle', job: 'Keeps waiting customers happy', hire: 300, wage: 25, day: 16, look: 'max', needs: 'mega', t: 'Former chief executive. Learning people\u2019s names.' },
};

/* once the story is told there are bigger things to save up for */
const BIG = {
  deed: { n: 'Buy the building', p: 5000, t: 'Mr. Starch signs it over. No more rent, ever.', say: [['starch', 'The deed. Signed, stamped, and ironed. I ironed it myself.'], ['starch', 'I shall keep the pavement. And most of Thursday.'], ['dot', 'You OWN it, darling? The whole thing? Even the drip?']] },
  mega: { n: 'Buy MegaWash', p: 12000, t: 'Its regulars become yours, so every wash pays 15% more. Somebody over there needs a job, too.', say: [['max', 'Sixty machines, and I never once knew anybody\u2019s name.'], ['max', 'So\u2026 are you hiring?'], ['pell', 'Give the boy a chance, dear. Somebody should.']] },
  statue: { n: 'A statue of Aunt Dot', p: 18000, t: 'In bronze, on the pavement, holding a sock. Tips go up 10%.', say: [['dot', 'A STATUE? Darling. I\u2019m not dead. I\u2019m on a houseboat.'], ['dot', '\u2026Is that my good hat?'], ['lintking', 'pff. (She looks very warm.)']] },
};

const FLOORS = [
  { n: 'Checkerboard', id: 'CHECK', p: 0, r: .3, f: .38 }, { n: 'Boards', id: 'WOOD', p: 60, r: .5, f: .2 }, { n: 'Terrazzo', id: 'TERRAZZO', p: 80, r: .22, f: .42 }, { n: 'Penny rounds', id: 'PENNY', p: 90, r: .28, f: .36 }, { n: 'Hex and dot', id: 'HEX', p: 90, r: .28, f: .36 }, { n: 'Herringbone', id: 'HERRING', p: 120, r: .42, f: .25 }, { n: 'Zigzag', id: 'ZIG', p: 140, r: .3, f: .38 },
];
const FLOORC = [['#efe6d2', '#7fb0a8'], ['#fbf7ec', '#ef5a3c'], ['#f4f1ea', '#3b4252'], ['#fff3d6', '#ffc531'], ['#e9d3b0', '#a8703e'], ['#dfe8ef', '#4f86b8'], ['#f7dfe3', '#c9607f'], ['#d8e2c8', '#6f8f4a'], ['#c9b8e0', '#6a4fa0'], ['#5a4334', '#7a5a40']];
const WALLS = [
  { n: 'Plain paint', up: 'SQUARE', low: 'SUBWAY', p: 0 }, { n: 'Stripes', up: 'STRIPE', low: 'SUBWAY', p: 50 }, { n: 'Bubbles', up: 'BUBBLE', low: 'SUBWAY', p: 70 }, { n: 'Daisies', up: 'DAISY', low: 'SUBWAY', p: 80 }, { n: 'Subway top to toe', up: 'SUBWAY', low: 'SUBWAY', p: 60 }, { n: 'Brick', up: 'BRICK', low: 'WOOD', p: 90 }, { n: 'Zigzag', up: 'ZIG', low: 'SQUARE', p: 90 },
];
const WALLC = [['#dfe5cf', '#d2d9bf', '#8fbcae'], ['#f6e3d2', '#f0cdb5', '#ef7a5c'], ['#f7e6b8', '#f0d48e', '#2f8f8a'], ['#d9e9f0', '#bcd8e6', '#3f6fb8'], ['#f5d5de', '#eebccb', '#c23a55'], ['#e4daf0', '#cfc0e6', '#6a4fa0'], ['#f4f1ea', '#e2dccd', '#3b4252'], ['#cfe6d8', '#b2d6c2', '#ffc531'], ['#3a4560', '#46537a', '#262c3a'], ['#b8674a', '#9c5239', '#5a4334']];
const AWNC = ['#ef5a3c', '#2f8f8a', '#3f6fb8', '#ffc531', '#c23a55', '#6a4fa0', '#5f8a56', '#262c3a'];
const NEONC = ['#ff5a7d', '#5fe3ff', '#ffd23e', '#8aff9a', '#ff8a2a', '#c78aff', '#ffffff'];
const VIBES = [['Dingy', 0], ['Passable', 10], ['Pleasant', 26], ['Charming', 50], ['Groovy', 85], ['Legendary', 130]];

/* ── the cast ── */
const D0 = { skin: '#f6d3b5', legs: '#34466b', shoe: '#23283a', top: '#ffffff', top2: '#ffffff', sleeve: .95, acc: [] };
const LOOKS = [
  { special: 'ghost', skin: '#f4f6fb' },
  { skin: '#dfe6ea', eyes: EYE.vamp, mouth: MOUTH.fangs, hair: 'swoop', hairCol: '#16181f', body: 'coat', top: '#20222c', top2: '#8c1f3c', pat: 6, cape: '#8c1f3c', legs: '#20222c' },
  { skin: '#e8b48c', eyes: EYE.patch, mouth: MOUTH.grin, acc: [['pirate'], ['beard', '#6b3a1f']], body: 'coat', top: '#8c2f2a', top2: '#ffd23e', pat: 6, boots: 1, shoe: '#2b2320' },
  { skin: '#f6d3b5', acc: [['wizard', '#5b4bb0'], ['beard', '#e8ebf0']], body: 'dress', top: '#5b4bb0', eyes: EYE.open },
  { skin: '#c98d62', eyes: EYE.mask, hair: 'swoop', hairCol: '#2b1d16', top: '#2f6fe0', top2: '#d6243e', pat: 5, cape: '#d6243e', legs: '#2f6fe0', boots: 1, shoe: '#d6243e', mouth: MOUTH.grin, wide: 1.15 },
  { skin: '#f6d3b5', acc: [['helmet']], visor: 1, top: '#f4f6f8', top2: '#ef5a3c', pat: 5, legs: '#f4f6f8', boots: 1, shoe: '#c9d1d6', glove: '#c9d1d6', body: 'torso', wide: 1.15 },
  { skin: '#a6d86a', eyes: EYE.alien, mouth: MOUTH.oh, acc: [['alienAnt', '#a6d86a']], body: 'coat', top: '#b48d5a', head: 1.1 },
  { skin: '#8fc0e8', eyes: EYE.bead, mouth: MOUTH.grin, acc: [['yetiFur', '#f4f8fb'], ['horns']], body: 'yetiBody', top: '#f4f8fb', legs: '#f4f8fb', shoe: '#8fc0e8', wide: 1.1, scale: 1.18, neck: .66, armCol: '#f4f8fb' },
  { skin: '#efe6cf', eyes: EYE.glow, mouth: MOUTH.flat, acc: [['mummywrap']], top: '#efe6cf', top2: '#d8cba8', pat: 1, legs: '#efe6cf', legStripe: 60, shoe: '#efe6cf', blush: 0 },
  { headMesh: 'robotHead', skin: '#8fd0d8', eyes: EYE.led, mouth: MOUTH.grill, acc: [['antenna']], body: 'robotBody', top: '#8fd0d8', legs: '#8d959b', shoe: '#4a5058', blush: 0, armCol: '#8d959b', glove: '#4a5058', neck: .62 },
  { skin: '#e8b48c', acc: [['knight']], top: '#c9d1d6', top2: '#d6243e', pat: 6, legs: '#8f999f', boots: 1, shoe: '#8f999f' },
  { skin: '#e8b48c', acc: [['mask', '#23283a']], top: '#23283a', top2: '#d6243e', pat: 0, legs: '#23283a', shoe: '#23283a', eyes: EYE.bored },
  { skin: '#f6d3b5', acc: [['chef'], ['mustache', '#3b2a20']], top: '#ffffff', top2: '#d6452f', pat: 6, legs: '#3b3f4a' },
  { skin: '#f6d3b5', hair: 'bun', hairCol: '#d8dce2', acc: [['crown'], ['glasses', '#e0b050']], body: 'dress', top: '#7a3fa0', top2: '#ffd23e', pat: 3 },
  { skin: '#9a6240', hair: 'afro', hairCol: '#2b1d16', acc: [['phones', '#ffc531'], ['shades']], top: '#e23f8a', top2: '#ffc531', pat: 4, legs: '#2b3350' },
  { skin: '#e8b48c', acc: [['hardhat', '#ffc531'], ['mustache', '#5a3520']], top: '#ef7a2a', top2: '#fff27a', pat: 1, legs: '#34466b', boots: 1, shoe: '#8a5a2c', wide: 1.15 },
  { skin: '#f6d3b5', acc: [['rollers', '#e58fb0'], ['glasses', '#8d5ba6']], hair: 'crop', hairCol: '#c9ccd6', body: 'dress', top: '#8fc7c0', top2: '#ffffff', pat: 3 },
  { skin: '#6b4129', hair: 'long', hairCol: '#23202a', acc: [['sunhat', '#f1dfb0']], body: 'dress', top: '#ffc531', top2: '#ffffff', pat: 4, eyes: EYE.lash },
].map(l => ({ ...D0, ...l }));
Object.assign(LOOKS, {
  statue: { ...LOOKS[17], skin: '#74b3a0', hairCol: '#619f8c', acc: [['gilthat', '#7dbca8']], hair: 'bob', top: '#74b3a0', top2: '#74b3a0', pat: 0, legs: '#619f8c', shoe: '#558f7e', eyes: EYE.blink, mouth: MOUTH.smile, blush: 0 },
  dot: { ...LOOKS[17], hairCol: '#d8dce2', acc: [['sunhat', '#f1dfb0'], ['glasses', '#d6452f']], hair: 'bob', mouth: MOUTH.grin },
  starch: { ...D0, skin: '#f0c39c', hair: 'bald', hairCol: '#8d939c', acc: [['tophat', '#2b303c'], ['mustache', '#8d939c'], ['glasses', '#e0b050']], body: 'coat', top: '#4a5060', top2: '#f4f1ea', pat: 6, legs: '#2b303c', shoe: '#14171f', mouth: MOUTH.frown, eyes: EYE.bored },
  max: { ...D0, skin: '#f0c39c', hair: 'swoop', hairCol: '#e0b464', acc: [['shades']], body: 'coat', top: '#5a2d9c', top2: '#6ff2e0', pat: 6, legs: '#3a1d6c', shoe: '#ffffff', mouth: MOUTH.grin },
  inspector: { ...D0, skin: '#dfa678', hair: 'bun', hairCol: '#1c212c', acc: [['glasses', '#1d2433']], body: 'coat', top: '#b9a888', top2: '#5a4a34', pat: 0, legs: '#3b3f4a', mouth: MOUTH.flat, eyes: EYE.lash },
  viv: { ...D0, skin: '#c08457', hair: 'pony', hairCol: '#ef8fb0', acc: [['bow', '#ffc531']], body: 'dress', top: '#6ff2e0', top2: '#ffffff', pat: 2, eyes: EYE.lash, mouth: MOUTH.grin, shoe: '#ffffff' },
  rosa: { ...D0, skin: '#965f3c', hair: 'curly', hairCol: '#2a1c15', acc: [['bow', '#ef5a3c']], body: 'torso', top: '#2f8f8a', top2: '#ffffff', pat: 1, apron: '#ffc531', eyes: EYE.lash, mouth: MOUTH.grin },
  spinner: { ...D0, skin: '#e8ebf0', headMesh: 'robotHead', eyes: EYE.led, mouth: MOUTH.grill, body: 'robotBody', top: '#5a2d9c', legs: '#3a1d6c', shoe: '#23283a', armCol: '#8d959b', glove: '#5a2d9c', neck: .62, blush: 0 },
});
/* the player's wardrobe */
const YOU = { hair: ['crop', 'bob', 'long', 'bun', 'afro', 'pony', 'spiky', 'curly', 'pigs', 'swoop', 'mohawk', 'bald'], skins: SKINS, hairc: [...HAIRCOL, '#ee8fb4', '#f3ecdc'], tops: TOPS };

/* Regulars with stories. from = first day they may appear; gift = keepsake at two hearts. rule = how their laundry misbehaves. */
const CAST = {
  pell: { n: 'Mrs. Pell', look: 16, from: 1, col: '#e58fb0', hi: ['I don\u2019t gossip. I bring people up to date.', 'The usual, dear. And the unusual, at the bottom.'], ok: 'Folded like a love letter.', bad: 'Your aunt would have wept. Quietly, into a towel.' },
  chef: { n: 'Chef Basil', look: 12, from: 3, gift: 'pans', rule: 'mess', col: '#d6452f', hi: ['Is not blood. Is only marinara. Mostly.', 'The soup, she fights back.'], ok: 'Spotless! Now I ruin it again.', bad: 'I can still taste the stain.' },
  ghost: { n: 'Sheila', look: 0, from: 4, gift: 'moonlamp', rule: 'ghost', night: 1, col: '#9fb2e0', hi: ['I\u2019m not dropping anything off. I\u2019m the laundry.', 'Cold wash, please. I like to feel something.'], ok: 'Oh, I feel ALIVE. Figure of speech.', bad: 'I have been haunted by better.' },
  gus: { n: 'Gus', look: 15, from: 4, gift: 'tools', col: '#ef7a2a', hi: ['Got cement in my socks. Don\u2019t ask how. It was cement.', 'I fixed a bridge today. Now fix my trousers.'], ok: 'Solid work. And I know solid.', bad: 'I\u2019ve seen better finishing on a car park.' },
  vamp: { n: 'Count Vlad the Rinsed', look: 1, from: 5, gift: null, rule: 'mess', night: 1, pay: 1.6, col: '#8c1f3c', hi: ['It is ketchup. You will not ask further questions.', 'Good evening. Extra softener for the cape.'], ok: 'Exquisite. I have not seen myself in it, of course.', bad: 'Four hundred years, and still people shrink the cape.' },
  hero: { n: 'Captain Crease', look: 4, from: 6, gift: 'comic', rule: 'rush', pay: 1.5, col: '#2f6fe0', hi: ['Citizen! My cape. Quickly. The city is in peril and I am in shorts.', 'No one must know I use fabric softener.'], ok: 'The city thanks you. So do the shorts.', bad: 'Evil wins today. Evil and wrinkles.' },
  yeti: { n: 'Gary', look: 7, from: 7, gift: 'ice', rule: 'cold', col: '#6fb0dc', hi: ['COLD wash. Cold! Last place made me fluffy.', 'It is summer. I am suffering. Hello.'], ok: 'Crisp like a glacier. Gary happy.', bad: 'Gary is FLUFFY. Gary cannot go home like this.' },
  dj: { n: 'DJ Spin Cycle', look: 14, from: 7, gift: 'scratch', col: '#e23f8a', hi: ['Your washer\u2019s doing 128 BPM. Don\u2019t touch it.', 'Drop it cold. Then drop it.'], ok: 'That fold? That was a DROP.', bad: 'Off beat, my friend. Way off beat.' },
  ninja: { n: 'Nobody', look: 11, from: 8, gift: null, rule: 'sneak', pay: 1.4, col: '#4a5270', hi: ['You did not see me come in.', 'These are not black pyjamas.'], ok: 'I was never here. Neither was the tip.', bad: 'You will hear nothing from me. That is the threat.' },
  wizard: { n: 'Merle the Mild', look: 3, from: 9, gift: 'crystal', rule: 'flicker', col: '#6a4fd0', hi: ['Mind the label, it\u2019s enchanted. Changes its mind.', 'I tried a cleaning spell. We no longer have a cat.'], ok: 'By my beard, it\u2019s clean! My beard is also clean!', bad: 'I could have cursed it myself for free.' },
  astro: { n: 'Commander Pike', look: 5, from: 10, gift: null, rule: 'calm', pay: 1.35, col: '#ef5a3c', hi: ['Six months, one pair of socks. I am so sorry.', 'Take your time. I once waited nine weeks for a pizza.'], ok: 'Houston, we have softness.', bad: 'It\u2019s been to space and THIS is what broke it.' },
  pirate: { n: 'Captain Soapbeard', look: 2, from: 11, gift: 'wheel', rule: 'sail', pay: 1.3, col: '#8c2f2a', hi: ['Arr. One mainsail. Smells of whale. The whale agrees.', 'Swab it gentle, she\u2019s me favourite sail.'], ok: 'She\u2019ll catch the wind AND the eye!', bad: 'I\u2019ve keelhauled for less. Not lately.' },
  alien: { n: 'Greg (Definitely Human)', look: 6, from: 11, gift: 'ufo', rule: 'glyph', col: '#6fae3a', hi: ['Hello. I too have clothes. Here are clothes.', 'Please launder my human trousers for my two legs.'], ok: 'Adequate! I mean: "nice one, mate".', bad: 'Your planet has been given two stars.' },
  mummy: { n: 'Tutan-common', look: 8, from: 12, gift: 'sarco', rule: 'long', col: '#b59a5a', hi: ['One bandage. Four hundred metres. Take your time.', 'Mind the end. That\u2019s where I am.'], ok: 'I haven\u2019t felt this fresh since the pyramids.', bad: 'I shall curse you. Mildly. A stubbed toe.' },
  knight: { n: 'Sir Cumference', look: 10, from: 12, gift: 'armor', rule: 'heavy', pay: 1.3, col: '#8f999f', hi: ['Chain mail, good launderer. It may dent the machine.', 'I slew a dragon in this. It got on EVERYTHING.'], ok: 'It gleams! Knighthoods for the washers!', bad: 'It has RUSTED. On thy head be it.' },
  queen: { n: 'Her Discretion', look: 13, from: 13, gift: 'throne', rule: 'royal', pay: 2.2, col: '#7a3fa0', hi: ['One is not here. One was never here. One\u2019s towels, please.', 'Perfection, or nothing. One is easy to please.'], ok: 'One is amused.', bad: 'One is not paying for that.' },
};

/* ── the calendar ──
   n customers over len seconds. mix: chance that an order needs …
   ev: [when 0..1, what]. gives: things delivered to your stockroom that morning. */
const DAYS = [
  null,
  { t: 'Two washers and a cat', len: 120, n: 5, mix: {}, goal: { k: 'served', n: 4, t: 'Serve 4 customers' }, cast: ['pell'] },
  { t: 'Read the label', len: 145, n: 7, mix: { label: 1 }, goal: { k: 'perfect', n: 4, t: 'Pick the right program 4 times' }, cast: ['pell'] },
  { t: 'Spaghetti Wednesday', len: 155, n: 8, mix: { label: 1, stain: .35 }, goal: { k: 'scrub', n: 3, t: 'Scrub out 3 stained loads' }, cast: ['chef'], gives: ['sink'] },
  { t: 'Something borrowed, something boo', len: 165, n: 9, mix: { label: 1, stain: .25 }, goal: { k: 'served', n: 7, t: 'Serve 7 customers' }, cast: ['gus', 'ghost'], ev: [[.3, 'jam'], [.6, 'suds']] },
  { t: 'Rent day', len: 175, n: 11, mix: { label: 1, stain: .25 }, goal: { k: 'rent', n: 160, t: 'Have $160 for Mr. Starch by closing' }, cast: ['vamp'], ev: [[.45, 'bus']], rent: 160 },
  { t: 'Spin city', len: 175, n: 11, mix: { label: 1, stain: .25, heat: .5 }, goal: { k: 'stars', n: 4, t: 'Finish four orders with 5 stars' }, cast: ['hero', 'ghost'], mega: 1 },
  { t: 'Loose change', len: 180, n: 11, self: 5, mix: { label: 1, stain: .25, heat: .6 }, goal: { k: 'coins', n: 15, t: 'Collect $15 in quarters' }, cast: ['yeti', 'dj'], gives: ['washCoin', 'dryCoin'], ev: [[.55, 'jam']] },
  { t: 'The lint has eyes', len: 185, n: 12, self: 5, mix: { label: 1, stain: .25, heat: .6 }, goal: { k: 'lintlings', n: 5, t: 'Catch 5 sock thieves' }, cast: ['ninja', 'ghost'], ev: [[.2, 'lintlings'], [.45, 'lintlings'], [.72, 'lintlings']] },
  { t: 'Pressing matters', len: 190, n: 13, self: 5, mix: { label: 1, stain: .25, heat: .6, press: .4 }, goal: { k: 'press', n: 4, t: 'Press 4 loads to a crisp' }, cast: ['wizard', 'hero'], gives: ['press'], ev: [[.4, 'lintlings'], [.6, 'suds']] },
  { t: 'The inspector calls', len: 195, n: 14, self: 6, mix: { label: 1, stain: .25, heat: .6, press: .25 }, goal: { k: 'rent', n: 480, t: 'Have $480 for Mr. Starch by closing' }, cast: ['astro', 'vamp'], ev: [[.3, 'bus'], [.55, 'inspector']], rent: 480 },
  { t: 'Big softies', len: 200, n: 14, self: 6, mix: { label: 1, stain: .25, heat: .6, press: .2, xl: .25 }, goal: { k: 'xl', n: 3, t: 'Wash 3 XL loads' }, cast: ['pirate', 'alien'], gives: ['washBig'], ev: [[.35, 'lintlings'], [.65, 'jam']] },
  { t: 'Lights out', len: 200, n: 14, self: 6, mix: { label: 1, stain: .25, heat: .6, press: .2, xl: .15 }, goal: { k: 'served', n: 12, t: 'Serve 12 customers through the storm' }, cast: ['mummy', 'ghost', 'knight'], rain: 1, ev: [[.35, 'blackout'], [.75, 'blackout']] },
  { t: 'Where the socks go', len: 200, n: 15, self: 7, mix: { label: 1, stain: .25, heat: .6, press: .2, xl: .15 }, goal: { k: 'glow', n: 1, t: 'Find out what is glowing in the dryer' }, cast: ['queen', 'wizard'], ev: [[.3, 'lintlings'], [.5, 'lintlings'], [.62, 'glow']] },
  { t: 'Going viral', len: 205, n: 18, self: 7, mix: { label: 1, stain: .25, heat: .6, press: .25, xl: .15 }, goal: { k: 'stars', n: 9, t: 'Nine 5-star orders on camera' }, cast: ['dj', 'yeti', 'alien'], ev: [[.18, 'viv'], [.4, 'bus'], [.7, 'jam']] },
  { t: 'The great spin-off', len: 215, n: 22, self: 8, mix: { label: 1, stain: .25, heat: .6, press: .2, xl: .12 }, goal: { k: 'beat', n: 16, t: 'Serve more customers than MegaWash' }, cast: ['hero', 'pirate', 'queen', 'ghost'], ev: [[.25, 'lintlings'], [.45, 'sabotage'], [.7, 'bus']], final: 1, rent: 900 },
];
/* endless weeks draw one of these each morning */
const TWISTS = [
  { t: 'An ordinary day', d: 'Nothing strange is planned. Suspicious.' }, { t: 'Spaghetti festival', d: 'Twice the stains, bigger tips.', mix: { stain: .75 }, tip: 1.4 }, { t: 'Rainy day', d: 'Everyone is damp. Extra customers, extra puddles.', rain: 1, n: 1.15 }, { t: 'Full moon', d: 'Only the strange ones are out tonight.', odd: 1 },
  { t: 'Duvet day', d: 'XL loads all day long.', mix: { xl: .5 } }, { t: 'Job fair', d: 'Crisp shirts wanted. Many of them.', mix: { press: .65 } }, { t: 'Lint migration', d: 'Lintlings, everywhere, all at once.', ev: [[.15, 'lintlings'], [.35, 'lintlings'], [.55, 'lintlings'], [.75, 'lintlings']] }, { t: 'Coach party', d: 'Three buses. One of you.', ev: [[.15, 'bus'], [.45, 'bus'], [.75, 'bus']], n: .8 },
  { t: 'Dodgy wiring', d: 'The lights have opinions today. Remember where the fuse box is.', ev: [[.18, 'blackout'], [.46, 'blackout'], [.74, 'blackout']], tip: 1.15 }, { t: 'Foam party', d: 'Somebody doubled the soap order. Mind your step.', ev: [[.14, 'suds'], [.36, 'suds'], [.58, 'suds'], [.8, 'suds']] }, { t: 'Inspection day', d: 'Inspector Crisp is coming. Twice. Look tidy.', ev: [[.2, 'inspector'], [.42, 'jam'], [.68, 'inspector']] },
  { t: 'Gone viral', d: 'Viv posted about you last night. Everyone wants a look.', ev: [[.06, 'viv'], [.52, 'viv']], n: 1.15 }, { t: 'Express day', d: 'Everybody is in a hurry, and paying for it.', pay: 1.5, rush: 1.18 }, { t: 'Night shift', d: 'Open from dusk until late. The odd ones love it.', dark: 1, odd: 1, tip: 1.2 },
];

const DARES = [
  { k: 'toasty', t: 'Catch {n} golden windows', n: [2, 3, 5], pay: 14 }, { k: 'streak', t: 'Reach a streak of {n}', n: [3, 5, 8], pay: 16 }, { k: 'foldperfect', t: 'Fold {n} loads without a slip', n: [2, 4, 6], pay: 14 }, { k: 'pets', t: 'Pet Lint {n} times', n: [2, 3, 4], pay: 8 }, { k: 'tips', t: 'Earn ${n} in tips', n: [15, 40, 90], pay: 16 },
  { k: 'nograbs', t: 'Let nobody storm out', n: [1, 1, 1], pay: 20, inv: 1 }, { k: 'quick', t: 'Finish an order in under {n} seconds', n: [60, 50, 42], pay: 18, once: 1 }, { k: 'stars', t: 'Finish {n} five-star orders', n: [2, 5, 9], pay: 18 }, { k: 'lintclean', t: 'Empty {n} lint traps', n: [1, 2, 3], pay: 12, from: 3 }, { k: 'socks', t: 'Find {n} stray socks', n: [1, 2, 3], pay: 12, from: 2 }, { k: 'mops', t: 'Mop {n} puddles', n: [1, 2, 3], pay: 12, from: 4 },
];

/* ── things people say ── */
const CHAT = {
  max: ['Synergy! I mean\u2026 good morning.', 'Can I get you a water? It\u2019s free. I checked.', 'At MegaWash we called you \u201Cunits\u201D.', 'That is a GREAT sock.', 'Your name is\u2026 wait. Don\u2019t tell me.', 'Nearly done! I actually asked.', 'I had a helicopter. This is better.', 'You have a kind face and a clean shirt.'],
  wait: ['I\u2019ve named my towel.', 'Is it me, or is that washer humming a waltz?', 'I only came in to get warm.', 'I like to watch the spin bit.', 'My jumper went in there a stranger.', 'Is that cat staff?', 'I wore my swimsuit under this.', 'I\u2019m down to my wedding shirt.', 'Forty minutes on the bus for this smell. Worth it.', 'I lost a sock here in 1994.', 'This beats my cellar.', 'I\u2019m told the cat is the manager.', 'If I fits, I spins.', 'The dryer winked at me.', 'I\u2019ve read this magazine. In school.', 'Hot towels are a human right.', 'You smell that? That\u2019s Tuesday.', 'My mother folds like that.', 'I separate by mood.', 'There\u2019s a sock behind there. I won\u2019t say where.'],
  slow: ['Tick tock, tumble dry.', 'I could have knitted a new one.', 'Is it a long queue or a short room?', 'I\u2019m growing out of those trousers.', 'Hello? I\u2019m ageing.', 'Do I need to push something?'], mad: ['MegaWash it is!', 'I\u2019ll wash it in the river!', 'Unbelievable. Un-spin-lievable.', 'My tights had more patience than you!'],
  love: ['It\u2019s still WARM!', 'Smells like being hugged.', 'Look at that crease!', 'I might cry on it.', 'Best day this shirt ever had.', 'Folded by angels!', 'I\u2019m telling my sister.'], ok: ['Lovely, thanks.', 'That\u2019s the one.', 'Cheers!', 'Good as Tuesday.'], bad: ['It fits my hamster now.', 'That was white.', 'Is it\u2026 supposed to be pink?', 'Well. It\u2019s wet and it\u2019s mine.'],
  self: ['Got exact change. Feeling powerful.', 'Four quarters. The old religion.', 'Do I add soap or does it judge me?'],
};

/* ── story: who, what they say. [speaker, text, mood?] ── */
const STORY = {
  letter1: { by: 'dot', letter: 'Darling,\n\nI have run away to live on a houseboat. The Lucky Sock is yours now. Two washers, one dryer, one cat.\n\nThe cat is in charge.\n\nBe kind, fold neatly, and if a sock goes missing, don\u2019t go looking for it.\n\nAll my love,\nAunt Dot', ps: 'P.S. The rent is due on Fridays. Sorry about that.' },
  open1: [['pell', 'So you\u2019re the new one. You\u2019ve got Dot\u2019s ears. I\u2019m Mrs. Pell, and that is my basket.'], ['pell', 'Your aunt did it wash, dry, fold, chat. In that order. I\u2019ll supply the chat.']],
  d2: { by: 'dot', letter: 'Darling,\n\nEvery bundle has a little woven label with a washtub on it. One dot is cold, two is warm, three is hot.\n\nGuess wrong and you will own a very small cardigan.\n\nI once shrank a mayor.\n\nDot', ps: 'P.S. The dryer goes golden for a moment when it\u2019s done. Be there.' },
  d3: { by: 'dot', letter: 'Darling,\n\nIt is Wednesday, so there will be spaghetti.\n\nI\u2019ve sent you my old scrub sink. Stains go in the sink BEFORE the wash. After the wash they\u2019re family.\n\nDot', ps: 'P.S. Find the sink in your stockroom.' },
  d4: { by: 'dot', letter: 'Darling,\n\nThe machines are getting on, and so am I. If one jams, hit it. Firmly, and with love.\n\nAlso, you may get a customer around dusk who is a bit\u2026 see-through. She\u2019s lovely. Cold wash.\n\nDot' },
  d5: [['starch', 'Mr. Starch. Two R\u2019s if you count the one in \u201Crent\u201D. I own this building, the pavement, and most of Thursday.'], ['starch', 'One hundred and sixty dollars, at closing. I accept money.'], ['pell', 'Dot paid him in quarters once. Took him till Sunday to count it.']],
  rentok: [['starch', 'It is\u2026 all here. How unusual. I had a speech prepared.']], rentok2: [['starch', 'Correct to the cent. I felt something just then. I believe it was respect. It has passed.']],
  rentlow: [['starch', 'You are short. I shall add it to the book. The book has a clasp.'], ['dot', 'I\u2019ve wired him the difference, darling. Pay me back out of the till, a bit at a time.']],
  d6: [['max', 'Neighbour! Max Spindle, MegaWash. Sixty machines, zero cats. We open across the road\u2026 now, actually.'], ['max', 'You do everything by hand? That\u2019s ADORABLE. I\u2019ll buy the place when you\u2019re tired. No rush. Friday\u2019s good.'], ['pell', 'His tumble dryers don\u2019t even tumble, dear. They process.']],
  d6b: { by: 'dot', letter: 'Darling,\n\nSo there\u2019s a big one across the road. There\u2019s always a big one across the road.\n\nTheir socks come back in pairs because nobody there has ever lost anything they loved.\n\nSome loads want a gentle dry. One dot gentle, two dots high.\n\nDot' },
  d7: { by: 'dot', letter: 'Darling,\n\nI found these two in the shed: a coin-op washer and dryer. Put them out and people will do their own laundry AND pay you.\n\nI still don\u2019t know why they do it.\n\nDot', ps: 'P.S. Tap the coin box to empty it. Best sound in the world.' },
  d8: [['pell', 'I saw a sock walk out of your dryer this morning. On its own. In a hurry.'], ['pell', 'Your aunt called them lintlings. She said, \u201CThey only take the ones that are lonely.\u201D Then she charged me double.']],
  d9: { by: 'dot', letter: 'Darling,\n\nJob interviews this week, so everyone will want a crisp shirt. The steam press is yours.\n\nHold it down, wait for the hiss, let go in the green. I have no eyebrows because I did not let go in the green.\n\nDot' },
  d10: [['starch', 'Four hundred and eighty this time. I\u2019ve had the pavement revalued.'], ['starch', 'Also, the city is sending an inspector. She dislikes puddles, lint, and joy. In that order.']],
  d11: { by: 'dot', letter: 'Darling,\n\nYou\u2019re ready for The Whale. Duvets, rugs, sails: if it\u2019s bigger than a person, it goes in the Whale.\n\nDon\u2019t let anyone nap in it.\n\nDot', ps: 'P.S. The bakery wall is thinner than it looks. Ask about expanding.' },
  d12: [['pell', 'Storm\u2019s coming. My knee says so, and my knee was on the radio once.'], ['pell', 'If the lights go, the fuse box is on the wall. Watch the switches blink, then copy them. And if someone asks for a towel in the dark, check they have feet.']],
  d13: [['pell', 'Dear, your dryer\u2019s humming. Not the motor. The other one.'], ['dot', 'If it starts to glow, that means they trust you. Take a torch. Say hello from me.']],
  glow: [['lintking', 'pff. pff-pff. (Hello, warm one.)'], ['lintking', 'pff-pff-pff. (You came for the lost ones. Everyone\u2019s lost ones are here. Grab what you can. It spins.)']],
  after: [['lintking', 'pff. (We only keep the lonely ones until someone comes.)'], ['lintking', 'pff-pff. (You came. So now we work for you. We accept crumbs.)']],
  d14: [['viv', 'Hiii, I\u2019m Viv, nine million followers. I\u2019m doing \u201Cone day in a REAL laundromat\u201D. Is the cat verified?'], ['viv', 'Just be yourselves! But, like, five stars every time.']],
  d15: [['max', 'I\u2019ll be blunt. My machines are faster, my towels are identical, and nobody comes. They all come HERE.'], ['max', 'So. Spin-off. One day, both shops, most customers wins. I win, I get the Sock. You win\u2026 you won\u2019t.'], ['dot', 'Did somebody say spin-off? I paddled all night.'], ['starch', 'I shall referee. And collect the rent.']],
  sabotage: [['max', 'Who released my Spinbots into your shop? A mystery. A tragic, well-timed mystery.']],
  win: [['starch', 'By my count\u2026 and I count for a living\u2026 The Lucky Sock wins.'], ['max', 'But I had SIXTY machines. I had a LOGO.'], ['lintking', 'pff. (This one has been looking for you.)'], ['max', '\u2026That\u2019s my sock. The yellow one. I lost it here when I was six. I built sixty machines so I would never lose anything again.'], ['dot', 'We kept it warm for you, love.'], ['max', 'Do you\u2026 need anyone who can fold?'], ['pell', 'He can start with my smalls.']],
  lose: [['starch', 'By my count\u2026 MegaWash, by a sleeve.'], ['max', 'I won! I\u2026 why is everyone still over here?'], ['pell', 'Because we like it here, you great spoon.'], ['lintking', 'pff. (This one has been looking for you.)'], ['max', '\u2026My sock. The yellow one. I was six. I\u2019ve been so angry at this place.'], ['dot', 'Keep your sign, love. But come and do your own washing here on Sundays.']],
};
const WHO = { dot: ['Aunt Dot', 'dot', '#ffc531'], starch: ['Mr. Starch', 'starch', '#6b747c'], max: ['Max Spindle', 'max', '#6a3fb0'], pell: ['Mrs. Pell', 16, '#e58fb0'], viv: ['Viv', 'viv', '#3fc7b8'], inspector: ['Inspector Crisp', 'inspector', '#b08a50'], lintking: ['The Lint King', 'lintking', '#9b8fb5'] };
