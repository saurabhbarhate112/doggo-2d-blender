# Fix plan 2: first-minute pilot (after review of pilot v1)

User feedback: chapter cards ugly, some props look bad and not detailed, some character movement looks botched and unreal.
Analysis found the reference gets its quality from strong drawn poses that HOLD, big detailed subjects, bold effects
and clean cuts, while pilot v1 faked acting by stretching and jiggling whole drawings.

## 1. Animation rules (doggo/acting.py)
- **No shape-warping.** Characters are never scaled non-uniformly (no squash/stretch of heads and faces).
- **Pose-to-pose with holds.** Acting is pose swaps plus position/rotation "pops" of a few pixels. Every punchline gets a 0.5-1.0 s hold.
- **On twos.** Character travel and jumps are keyed every 2 frames with constant interpolation, which gives a hand-drawn feel and no floaty easing.
- **Jumps** follow a real arc: crouch pose (3-4 frames) -> airborne pose on an arc -> landing crouch (3 frames) -> stand.
- **No skating.** Grug never slides across the ground. He enters by cut, or zips in from off-screen with motion lines.
- **Shivering** = the character holds still while cartoon shake-lines blink beside them, plus a rhythmic 2 px tremble. No random jitter.
- **No constant motion:** no slow camera drifts, no rotating backgrounds, no idle wiggles. The camera moves only on impacts (instant snap zoom) or for a story move (pan, vortex).

## 2. Effects
- Dust, snow and water puffs are soft filled clouds with no black outline, fading out.
- Impacts use a bright filled starburst, as in the reference.
- Effects never use the characters' heavy ink outline.

## 3. Props: detail standard
Every hero prop has a base colour, a shadow shape, a highlight, and texture or detail marks. When the line is about a prop, it fills at least 25% of the frame.
Redrawn: moth, bat, squirrel, snake-vine, door + frame, rock niche, leaf, grass, moss, pebble, snowball, news desk, dig site, wall hole.
The wiping items (leaf, grass, moss, stone) are shown BIG next to the stickman in the menu shots.

## 4. Cards
- **LEVEL card:** a full-bleed cave-wall texture card (layered rock tones, speckle grain, red-ochre cave paintings), with big rounded letters painted in ochre with an embossed highlight. Modelled on the reference's "CRUSTACEAN LORE" card. Words pop in on two beats; nothing else moves.
- **Title question:** big white bubble letters with a thick black outline, like the reference's "CHALLENGER 1", over a clean scene with one hero object: the empty roll.
- No grey slabs and no dimming overlays.

## 5. Check before render
Frame strips (every frame) of every jump, fall and entrance, plus a 2-per-shot contact sheet. Measure still frames: the target is about 40-55%, versus 12% in pilot v1 and 54% in the reference.
