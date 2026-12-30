# Lucky Sock

A 3D laundromat game that runs in a browser tab. Aunt Dot has moved to a houseboat and left you her laundry on Bobbin Street, along with a cat called Lint, two elderly washers and a rent bill. Fifteen days to turn it around before MegaWash finishes the job, and as many more as you like after that.

Nothing is downloaded and no libraries are used. The washers, the people, the street, the posters and the music are all built by code when the page loads.

## Play

Double-click **`lucky-sock.html`**. That one file is the whole game and works offline. (`index.html` is the same game in separate files, for editing.)

Any recent Chrome, Edge, Firefox or Safari will do, on a computer, tablet or phone.

| | Computer | Phone or tablet |
|---|---|---|
| Use something | Click it. Clicks queue up, so you can plan ahead | Tap it. Taps queue up too |
| Walk by hand | Arrow keys or WASD, then `E` | |
| Look around | Drag, wheel to zoom | Drag, pinch to zoom |
| Pick a wash program | Click, or `1` `2` `3` | Tap |
| Catalogue, menu, mute | `B`, `Esc`, `M` | Buttons on screen |

The game saves in your browser every night, and keeps a spare copy in case the first goes missing. The menu has a save code for moving a shop to another device.

## The job

1. Take the basket at the counter and read the ticket.
2. Scrub it at the sink if it's stained, then pick the right wash.
3. Dry it, and catch it while the dryer glows gold for a tip.
4. Fold it neatly, or press it if they asked for that.
5. Hand it in before they lose patience.

Good work in a row builds a streak, and a streak multiplies tips. Money goes on better machines, a sofa, a jukebox, a fish tank, a bigger shop, and people to help you run it. Regulars leave keepsakes with small powers if you look after them. Stray socks fill a drawer of 24 designs. Some dryers glow, and it's worth finding out why.

When the fifteen days are over the shop stays open. Each morning deals one of 14 twists from a shuffled deck, such as a night shift, a foam party or three coach parties at once, and there are three big things to save up for: the building, MegaWash itself, and a statue of Aunt Dot.

## What's in here

| | |
|---|---|
| `lucky-sock.html` | The whole game in one file, made by `build.mjs` |
| `index.html`, `css/` | The page and its styles |
| `js/00`–`15` | The engine: maths, shaders, geometry, renderer, textures, posters, icons |
| `js/20`–`27` | Models: machines, people, neon, furniture, the street, the room |
| `js/30`–`38` | The game: items, customers, story, the shop, the day, mini-games, the arcade cabinet, the sock dimension, saves |
| `js/40`–`60` | Drawing it, sound, interface, catalogue, input, start-up |
| `dev/bot.js` | A robot that plays the game, used for balancing. Not loaded by the page |

The scripts are plain files that share one scope and load in order, so there is nothing to install. After changing something, run `node build.mjs` to refresh the single file.

Good places to start tinkering: `js/30-data.js` has every item, price, customer, line of dialogue and the plan for each day.

## Credits

Lettering, all under the SIL Open Font License (licences are in `fonts/`):

- Erica One by LatinoType
- National Park by The National Park Project Authors
- Nothing You Could Do by Kimberly Geswein
- Red Hat Mono by The Red Hat Project Authors

The washers take their proportions from real coin-laundry front loaders. Everything else was made for this game.
