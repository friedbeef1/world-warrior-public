# World Warrior Championship: rebuild prompt set (v45)

A complete set of prompts to rebuild this game from scratch with an AI coding
agent. Use the master prompt for a one-shot build, or run the stage prompts in
order for a controlled build. Every prompt is self-contained.

## Rules that apply to every prompt

1. Original IP only. This is an original-inspired 2D arcade fighter. Never use
   Capcom names, sprites, art, music, logos or sound recordings, even for
   private play. Fighter names are the parody names listed below, chosen for this game.
2. Music comes only from the creator's own Google Flow tracks. No synth chiptune,
   no fan covers, no ripped game music.
3. Fight sound effects are generic CC0 fighting grunts, properly mapped to
   each move. No shouted move names.
4. One self-contained HTML file for the Muse version, assets embedded as
   data URIs. A packaging script later extracts them into an index.html plus
   an assets folder for Cloudflare Pages.
5. A real phone play test is the verdict, not probe tests. Build, show, let them test, then fix.
6. Never animate only part of a slide or screen where a whole-screen
   transition is specified.

## Roster (12 fighters, parody names)

R-yu Kidding, Ken-Not, F Toyota, Won Ton, Blanket, Hair Force One, Beef Cake,
Dhalicious, Boxer Shorts, Claw And Order, Tiger Balm, Buffalo Wings.

Archetypes: two karate rivals with fireball, Dragon Punch and helicopter kick;
a sumo with Hundred Palms; a fast kick fighter with Lightning Legs; a green
beast with electricity and a rolling attack; a soldier with a somersault kick;
a wrestler grappler; a stretchy yoga fighter with fire; a boxer; a claw
fighter; a Muay Thai fighter with tiger shots and knee; a heavy brawler with
a dashing headbutt.

---

## Master prompt (rebuild the whole game in one go)

Build me "World Warrior Championship", an original 2D arcade fighting game in
one self-contained HTML file, inspired by classic 90s arcade fighters but with
zero copied names, art, music or sounds. Painted, detailed fighter sprites,
not pixel art and not stick figures.

Roster of 12, with these exact names: R-yu Kidding, Ken-Not, F Toyota, Won
Ton, Blanket, Hair Force One, Beef Cake, Dhalicious, Boxer Shorts, Claw And
Order, Tiger Balm, Buffalo Wings. Character select screen, a world-map style
ladder, best-of-three rounds, 99-second timer, announcer voice and flashing
text for ROUND ONE/TWO/THREE, YOU WIN, YOU LOSE, and a 10-second continue
countdown that waits and rematches the same ladder rung.

Combat: light, medium and heavy punches and kicks that are visibly different
animations standing, crouching and jumping, with different damage (stand
punch about 46/78/118, kick about 52/86/128). Heavy strikes get a warm golden
shade and a short flame trail. Special moves by motion input (quarter-circle
forward plus punch for the fireball, forward-down-forward plus punch for the
Dragon Punch, quarter-circle back plus kick for the helicopter kick, and an
equivalent set per fighter), scaled by the light, medium or heavy button that
finishes the motion. One generous rolling input buffer that accepts diagonals,
rolls, sloppy and early-button inputs on keyboard, touch and gamepad; a single
down-forward diagonal plus punch must throw the fireball; plain direction plus
button stays a normal move. Rising attacks hit only on the way up, never on
descent, and the attacker is punishable while descending. The fireball release
frame shows exactly two stacked hands in one cup, top hand fingers curling
upwards, bottom hand fingers curling downwards. The Dragon Punch final frame
has a clearly bent elbow with forearm and fist pointing upwards. Always call
it Dragon Punch, never rising knee, with one round of twist. The helicopter
kick must look 3D.

Blocking: a real painted guard animation for every fighter, standing and
crouching, chin tucked behind both forearms. Holding away shows the proximity
guard when an attack can reach you, and impact braces the fighter back through
blockstun.

Rapid moves: F Toyota gets Hundred Palms and Won Ton gets Lightning Legs,
four painted loop frames each with fans of their own limbs, cycled faster for
heavier buttons.

Throws: close medium or heavy punch, toward or away, beats blocking, and the
CPU throws too. Style is a cheated pick-up-and-hurl: grab, dip, hoist
overhead, one beat, hurl across the screen with speed lines and smear ghosts,
spin, land flat on the back, never on the feet, lie briefly, get up. F Toyota,
Beef Cake and Won Ton throw easily from about one and a half body widths;
everyone else must be almost touching, point blank, otherwise medium and heavy
punch stay normal strikes. F Toyota and Beef Cake throw harder: 30 percent
more damage and 20 percent further (medium 182 damage / 480px, heavy 234 /
600px, against standard 140 / 400px and 180 / 500px).

CPU: smarter, aggressive, arcade-tuned. It blocks and avoids properly, uses
specials and throws under the same range rules as the player, and gets harder
up the ladder.

Bonus stages after fights 1, 3, 5, 7, 9 and 11: car, statue, barrels, wall,
drums, vending machine, progressively destroyable. The result shows as a slim
bottom strip so the destroyed target stays fully visible. Car is unlocked by
default, the others unlock one at a time through the ladder, unlocked stages
are replayable in the same game from a BONUS LEVELS button on the main screen
only, a new game resets to car only, and there is no save across sessions.

Intro: a start gate first on load with SOUND AND MUSIC yes or no, a
fullscreen on or off choice, and CONTINUE. Nothing plays and the intro does
not start until CONTINUE is pressed. Then a CRT TV power-on: black, bright
dot, thin line, bloom open, into a street-punch scene where R-yu Kidding and
Ken-Not square off, a punch lands, and the camera sweeps up a painted art deco
tower past neon signs to the painted title logo, about 5.7 seconds, load only,
skippable, START goes straight to character select. The title logo is an
original painted arcade image, chunky beveled letters, not a web font. CRT
effect is always on, no toggle.

Controls. Detect phone versus desktop by device, not window size; each
platform gets its own hands automatically. Touch: movement dpad under the
LEFT hand, attacks and specials under the RIGHT hand (LP MP HP, LK MK HK,
SP1 SP2 SP3). SP1 to SP3 always work and are medium strength. Keyboard
(desktop): attacks on the left, movement on the right; arrow keys move,
Q W E are light, medium and
heavy punches, A S D are light, medium and heavy kicks, 7 8 9 are SP1 SP2 SP3
medium specials, F toggles fullscreen, H hides the control strip, pause shows
the mapping. A computer and keyboard control strip is superimposed at the
bottom of the game screen, visible in fullscreen; touch keeps the labelled
deck with no strip. Physical standard gamepad and arcade stick work through
the same input buffer, and pause shows the connected pad mapping. Fullscreen
controls only appear where fullscreen genuinely works; in a webview or blocked
browser, hide them completely.

Mobile layout: portrait shows TURN YOUR PHONE SIDEWAYS. Landscape puts the
dpad left and attacks right, clear of the navigation bar, nothing clipped, no
black screen. Support a Galaxy Z Fold folded and unfolded, with sideways
auto-detection and a big pulsing gold I AM SIDEWAYS, PLAY NOW fallback button.
The window size is the truth; ignore viewport offsets. Load assets in a staged
preload queue, intro art first, and CONTINUE holds until ready.

Sound: all music from the creator's own Google Flow tracks, title music starting from
the start gate choice. Generic CC0 fighting grunts mapped to each move. No
synth chiptune, no shouted move names, no ripped samples.

Deploy: package the single file by extracting embedded assets to literal
assets/ paths (never dynamic-prefix URLs), zip index.html plus assets, and
upload to a Cloudflare Pages project, served at
your own domain. Verify the live site at phone sizes: gate, intro,
select, fight, throw, no black screen, nothing clipped.

---

## Stage prompts (run in order)

### Stage 1: core engine and fight loop

Build the core of an original 2D arcade fighter in one HTML file: canvas
arena, two fighters with health bars, 99-second timer, best-of-three rounds,
round announcements with flashing text, win and lose banners, a 10-second
continue countdown that waits and rematches the same opponent, character
select, and a world-map ladder of 12 opponents. Painted detailed sprites, no
copied art or names. Fighters walk, crouch, jump, and face each other
automatically. No specials yet.

### Stage 2: roster and art style

Create the 12-fighter roster with these exact parody names: R-yu Kidding,
Ken-Not, F Toyota, Won Ton, Blanket, Hair Force One, Beef Cake, Dhalicious,
Boxer Shorts, Claw And Order, Tiger Balm, Buffalo Wings. Each gets a painted
portrait for select, idle, walk, crouch, jump, hurt and win poses, in one
consistent painted arcade style. Sprite atlases must be packed so no
neighbouring-pose limbs leak into kick or hurt frames. The title logo is an
original painted image, chunky beveled WORLD WARRIOR letters with
CHAMPIONSHIP on a banner, never a web font.

### Stage 3: controls, touch, keyboard, gamepad

Add controls. Detect phone versus desktop by device, not window size. Touch
deck: movement dpad under the left hand, punches, kicks and SP1 SP2 SP3 under
the right hand, labelled buttons, clear of the phone navigation bar.
Keyboard (desktop, attacks left, movement right): arrows move, Q W E punches
light medium heavy,
A S D kicks light medium heavy, 7 8 9 specials, F fullscreen, H hides the
on-screen control strip that sits superimposed at the bottom of the game
screen and stays visible in fullscreen. Standard gamepad and arcade stick
support, with the pad mapping shown on pause. Fullscreen buttons only where
fullscreen genuinely works; hide them in webviews. Portrait phones get a TURN
YOUR PHONE SIDEWAYS screen. Galaxy Z Fold folded and unfolded layouts both
work, with sideways auto-detection and a big pulsing gold I AM SIDEWAYS, PLAY
NOW fallback.

### Stage 4: normals, specials and motion inputs

Add light, medium and heavy punches and kicks as visibly different animations
standing, crouching and jumping, damage about 46/78/118 for stand punch and
52/86/128 for kick, heavy strikes with a warm golden shade and short flame
trail. Add specials per fighter by motion input: fireball quarter-circle
forward plus punch, Dragon Punch forward-down-forward plus punch, helicopter
kick quarter-circle back plus kick, plus equivalents for the rest of the
roster. One generous rolling input buffer for keyboard, touch and gamepad:
diagonals, rolls, sloppy and early-button inputs accepted, a single
down-forward diagonal plus punch throws the fireball, plain direction plus
button stays a normal. Special strength comes from the finishing button;
SP1 to SP3 and keys 7 8 9 are always medium. Rising attacks hit only on the
way up, never descending, attacker punishable on the way down. Fireball
release: exactly two stacked hands in one cup, top fingers curl up, bottom
fingers curl down. Dragon Punch end frame: bent elbow, forearm and fist
pointing up, one round of twist, always named Dragon Punch. Helicopter kick
looks 3D.

### Stage 5: blocking animation

Add a real painted blocking animation for all 12 fighters: standing and
crouching guards, chin tucked behind both forearms. Holding away from the
opponent shows the proximity guard only when an incoming attack can actually
reach; on impact the fighter braces back through blockstun with chip damage.
No guard pose when there is no threat or no hold.

### Stage 6: rapid hands and rapid legs

Give F Toyota Hundred Palms and Won Ton Lightning Legs: four painted loop
frames each, fans of their own limbs, cycled faster on heavier buttons,
sustained while the button is tapped or held per the move design, with proper
hit sparks and pushback. Verify both moves landing into a standing block and
a crouching block.

### Stage 7: throws and throw ranges

Add throws: close medium or heavy punch, toward or away, beats blocking, CPU
throws too. Animation is a cheated pick-up-and-hurl: grab, dip, hoist
overhead, one beat, hurl across the screen with speed lines and smear ghosts,
spin, land flat on the back, never on the feet, lie briefly, get up. Ranges:
F Toyota, Beef Cake and Won Ton throw easily from about one and a half body
widths; everyone else must be almost touching, point blank, and further out
medium and heavy punch remain normal strikes. F Toyota and Beef Cake do 30
percent more throw damage and throw 20 percent further: medium 182 / 480px,
heavy 234 / 600px, standard 140 / 400px and 180 / 500px. CPU obeys the same
ranges.

### Stage 8: CPU AI

Make the CPU smarter and aggressive, arcade-tuned: it blocks and avoids
properly, anti-airs, uses specials with sensible spacing, throws when in its
throw range, and scales in difficulty up the ladder. It must feel like an
arcade opponent, not a training dummy and not input-reading perfect.

### Stage 9: bonus stages

Add bonus rounds after fights 1, 3, 5, 7, 9 and 11: car, statue, barrels,
wall, drums, vending machine, each progressively destroyable with visible
damage stages. The result appears as a slim bottom strip so the destroyed
target stays fully visible. Car unlocked by default; statue, barrels, wall,
drums and vending unlock after fights 3, 5, 7, 9 and 11. A BONUS LEVELS button
on the main screen only replays unlocked stages within the same game; starting
a new game resets to car only; no save across sessions; the bonus menu locks
mid-run so it cannot break the ladder.

### Stage 10: start gate, intro and title

On load show a start gate first: SOUND AND MUSIC yes or no, fullscreen on or
off, CONTINUE. Nothing plays and the intro does not start until CONTINUE.
Yes unlocks title music and intro sound on that press; no starts muted with a
SOUND control to bring it back; chosen fullscreen is requested on the same
press and a refusal simply continues windowed. Keyboard and gamepad operate
the gate. Then the intro: CRT TV power-on, black to bright dot to thin line
to bloom open, into a street-punch homage where R-yu Kidding and Ken-Not
square off, a punch lands, camera sweeps up a painted art deco tower past neon
signs to the painted title, about 5.7 seconds, load only, skippable, START
goes straight to select. CRT effect always on, no toggle, no TAP FOR SOUND
pill. Staged preload queue with intro art first; CONTINUE holds until ready.

### Stage 11: sound and music

Wire sound: all music from the creator's Google Flow tracks only, no synth
chiptune, no fan covers, no ripped samples. Announcer voice for ROUND ONE,
TWO, THREE, YOU WIN, YOU LOSE with flashing text. Generic CC0 fighting grunts
mapped to each move, hits, blocks and throws. No shouted move names. Music
ducks under big moments and stops cleanly when leaving the game.

### Stage 12: mobile and Fold hardening

Harden mobile: portrait TURN YOUR PHONE SIDEWAYS, landscape dpad left and
attacks right, SP3, HP and HK clear of the navigation bar, layout shifted high
enough that nothing clips. Galaxy Z Fold folded, unfolded and turned-in-glass
fallback all playable, sideways auto-detection with a huge pulsing gold I AM
SIDEWAYS, PLAY NOW fallback, window size as truth, viewport offsets ignored,
no black screen in landscape. Test at folded 772x301 and unfolded sizes, then
hand to a human tester for a real phone play test, which is the final verdict.

### Stage 13: packaging and deployment

Package for the public site: extract every embedded asset from the single
HTML file into literal assets/ paths with hashed filenames, rewrite the HTML
to reference them literally (dynamic-prefix URLs break the exporter and make
fights fall back to code-drawn graphics), convert PNGs to WebP, zip
index.html plus assets, and upload to a Cloudflare Pages project at your own domain. Each file under the
25 MiB Pages limit. Verify live at phone sizes: gate, intro, select, fight,
throw, blocking, rapid moves, no black screen, nothing clipped, version stamp
correct.
