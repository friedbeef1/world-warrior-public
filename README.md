# World Warrior Championship (v45)

An original 2D arcade fighting game inspired by classic 90s arcade fighters,
with zero copied names, art, music or sounds. Painted fighters, best-of-three
rounds, a world-map ladder, bonus stages and a CRT power-on intro. Built with
Muse. Credit: friedbeef1.

Play it, read the code, or rebuild it from the included prompt set. Everything
needed is in this repo, no external downloads required.

## Roster (12)

R-yu Kidding, Ken-Not, F Toyota, Won Ton, Blanket, Hair Force One, Beef Cake,
Dhalicious, Boxer Shorts, Claw And Order, Tiger Balm, Buffalo Wings.

## Controls

The game detects phone versus desktop by device, not window size, and each
platform gets its own hands automatically.

Touch (phone landscape):

- Left hand: movement dpad.
- Right hand: LP MP HP punches, LK MK HK kicks, SP1 SP2 SP3 specials.
- SP1 to SP3 always work and are medium strength.
- Portrait shows TURN YOUR PHONE SIDEWAYS.

Keyboard (desktop / laptop, attacks left, movement right):

- Arrow keys move (right hand).
- Q W E: light, medium, heavy punches.
- A S D: light, medium, heavy kicks.
- 7 8 9: SP1 SP2 SP3 medium specials.
- F: fullscreen toggle. H: hide the control strip.

Gamepad: standard gamepad and arcade stick supported; pause shows the
connected pad mapping.

Motion inputs: quarter-circle forward plus punch throws the fireball (a
single down-forward diagonal plus punch also works), forward-down-forward
plus punch is the Dragon Punch, quarter-circle back plus kick is the
helicopter kick. One generous rolling input buffer accepts diagonals, rolls
and sloppy inputs. Special strength comes from the finishing button.

## Combat rules

- Light, medium and heavy strikes are visibly different, with different
  damage (stand punch 46/78/118, kick 52/86/128). Heavy strikes get a warm
  golden shade and a short flame trail.
- Rising attacks hit only on the way up, never on descent. The Dragon Punch
  has a brief invulnerable startup, so a fireball can pass through it early.
- Blocking is a painted guard animation for all 12 fighters, standing and
  crouching.
- F Toyota has Hundred Palms, Won Ton has Lightning Legs, faster on heavier
  buttons.
- Throws: close MP or HP beats blocking, CPU throws too. F Toyota, Beef Cake
  and Won Ton throw easily from about 1.5 body widths; everyone else must be
  almost touching. F Toyota and Beef Cake throw 30 percent harder and
  20 percent further.
- CPU is aggressive and arcade-tuned: blocks, avoids, anti-airs, throws under
  the same range rules.

## Bonus stages and intro

Bonus stages after fights 1, 3, 5, 7, 9 and 11: car, statue, barrels, wall,
drums, vending machine, progressively destroyable. Car unlocked by default,
others unlock through the ladder, replayable from BONUS LEVELS.

Start gate first: SOUND AND MUSIC yes or no, fullscreen on or off, CONTINUE.
Nothing plays until CONTINUE. Then a CRT TV power-on into a street-punch
scene and camera sweep up to the painted title, skippable.

Music is original Google Flow tracks created for this game. Sound effects are
generic CC0 fighting grunts mapped per move, plus announcer calls.

## Run it locally

Assets are stored base64-encoded in `assets-b64/` and `samples-b64/` so the
repo stays text-only. Restore them first:

```bash
python3 restore_assets.py
```

This decodes 111 files (84 game assets into `game/assets/`, 27 samples into
`samples/`) and verifies every SHA-256 against `assets-manifest.json`.
Then serve the game folder with any static server:

```bash
cd game && python3 -m http.server 8000
```

Open http://localhost:8000 in a browser.

## Deploy your own copy

Zip the contents of `game/` after restoring assets (index.html plus the
assets folder), then upload the zip to any static host. For Cloudflare
Pages: create a Pages project, choose Direct Upload, upload the zip, and
attach your own domain if you want one. Each file is well under the 25 MiB
Pages limit.

## What is in this repo

- `game/index.html`: the v45 game code, referencing `assets/`.
- `assets-b64/`: all 84 game assets (WebP images, WAV and MP3 audio),
  base64-encoded.
- `samples-b64/`: 27 extra shout/defeat MP3 samples auditioned during the
  build, not used in the game.
- `assets-manifest.json`: every binary file with size and SHA-256.
- `restore_assets.py`: decodes the assets back to binary, verifying hashes.
- `rebuild-prompts.md`: master prompt plus 13 stage prompts to rebuild the
  whole game from scratch with an AI coding agent.
- `tools/package_warrior.py`: packaging script that turns a single-file
  export (assets embedded as data URIs) into index.html plus assets and a
  deploy zip. Usage: `python3 tools/package_warrior.py v45 path/to/export.html`
