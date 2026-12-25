# The Forgotten Oath

A homemade, simplified D&D game for four friends, played around the house. Players use their phones, and the Dungeon Master runs the story from a laptop.

Play it at https://the-forgotten-oath-burt.netlify.app

> **Players, stop here.** The files in `source` hold every answer and every ending.

## Chapters

1. **The Forgotten Oath**: `source/dm-base.html`
2. **The Last Ember**: `source/chapter2.js`. Holly narrates, and Navi, Georgie and Jamie play

## What is where

| Path | What it is |
|---|---|
| `site/` | The finished website. This folder is what gets published |
| `source/portal.html` | The character picker and the players' screens |
| `source/dm-base.html` | The Dungeon Master's app and chapter one |
| `source/chapter2.js` | Chapter two: story, puzzles, fights and endings |
| `source/shop.js` | The shop. Prices must match `schema.sql` |
| `source/schema.sql` | The database. It has already been applied to the live game |
| `source/gen_theme.py` | Writes `theme.css`, the look of the app |
| `source/hero3d.src.js`, `source/figures/` | The 3D heroes, sculpted from the CC0 MakeHuman base mesh (not included) |
| `source/art/` | The 3D scenes behind chapter two's pictures |
| `source/build.py` | Puts it all together into `site/` |

## The key

`source/dm-key.txt` locks the Dungeon Master's app and is never saved here. The live copy is the `dm_key` value in the `oath_game` table. Put it back in that file before building for the live site. Without it, the build makes a new key and the Dungeon Master can't get in.

## Test on your own computer

Use a separate copy of this folder, so that the test key and address never reach the live site.

```bash
cd source
pip3 install cryptography playwright pillow numpy
npm install
python3 build.py http://localhost:8099 test
node local-server.mjs
```

Then open http://localhost:8099, or run a test in a second terminal. Restart the server before each one:

```bash
python3 test_fight.py http://localhost:8099/
```

Holly has the narrator role, set in `oath_members`. `test_ch2.py` needs the server started with `LEGACY=1`, which loads a finished chapter one first.

## Publish

Build with the live database address and its publishable key. Both are already in `site/index.html`, as `URL_` and `KEY`.

```bash
python3 build.py <URL_> <KEY>
```

Then publish the `site` folder to the Netlify project `the-forgotten-oath-burt`.
