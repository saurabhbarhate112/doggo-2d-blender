# Doggo explainer style guide

What the reference video (*What It's Like To Fight The Crustiest Crustaceans*) does, measured from the
first 3 minutes at 4 frames per second, and how each rule maps onto this repo's Blender engine.
Everything here is drawn programmatically in Blender (curves + flat emission shaders). No AI image or video
models are used anywhere.

## 1. Pacing and editing

| Measure | Reference | Engine rule |
|---|---|---|
| Shots in 3:00 | ~58 | one `def s_xxx()` per shot in `videos/<name>/shots.py` |
| Average shot | 3.1 s (range 0.4 – 9.6 s) | cut on the narration beat; never hold a frame over ~10 s |
| Transitions | hard cuts, almost always | `SHOTS = [(start, end, fn)]`; no cross-fades |
| Motion | mostly **holds with pose swaps** (choppy, ~4 changes per second at most) plus a few eased moves | `Switch` / `char.set(t, eyes=..., arms=...)`, `ease="const"` keys, `wobble()` |
| Camera | static; occasional slow push-in, fast pull-out reveal, shake on impacts | `cam()`, `shake()` |

The rhythm alternates between **story shots** (characters acting out the fact) and **reaction shots**
(the dog standing on plain white, saying the line), with a **photo insert** every 20 – 40 s.

## 2. Look

* **Outlines:** solid near-black `#111111`, round caps and joins. On characters about 13 px at the
  standard dog size (scales with the character). Creatures use 8 – 12 px.
* **Fills:** flat, saturated, with one lighter highlight shape per body part. No shading gradients on characters.
* **Glow rim:** the mantis shrimp's plates get a hot-pink rim (`#ff2b6e`) outside the black outline
  (`creatures.rimmed()`).
* **Backgrounds:** simple gradients (water: `#6fb3f6` to `#1d84ef`), cream sandstone ruins (`#f5e3c8`,
  lines `#d9bf9c`), sand `#e8d2b4`, kelp in 4 – 5 teal greens. Plain white `#ffffff` for the dog's
  reaction shots and for diagrams.
* **Depth tricks:** background blur behind sharp foreground (`blur_below()` + `with layer('fg')`),
  translucent "ghost" overlays (`set_alpha`).

## 3. Cast

* **Dog** (`chars.Dog`): white, floppy ears (left behind the head, right one overlapping the face), red
  collar, two-line legs with little feet, paws curled on the chest, crescent tail. Standard placement on
  white is `x=1360, y=805, s=0.5` (about 470 px tall), to the right of centre so text can sit on the left.
  Swappable slots: `eyes`, `brows`, `mouth`, `arms`, `legs`.
  A gray variant (`GRAY_DOG`) is used in the dark "mantis vision" scenes.
* **Stickman** (`chars.Stickman`): "you" in the second person. Big round head, short boxy torso with a
  shirt squiggle, line limbs. Often carries the sword and shield (`props.sword`, `props.shield`).
* **Creatures:** cute but specific. Each has a recognisable silhouette, eyes with a white glint, and
  bold colour. See `creatures.py` (mantis shrimp in front, side, top, eye close-up and face close-up views;
  club arm) and `sealife.py` (crabs, lobster, shrimp, isopod, larva, egg, fish, manta, silhouettes).

## 4. Typography

| Use | Font | Treatment |
|---|---|---|
| Challenger / chapter titles | Bubblegum Sans | white fill, black outline (8.5% of size) |
| Stage titles ("1) EGG STAGE") | Patrick Hand | black, ~150 px |
| Captions over scenes | Open Sans Bold | white, 85 – 95% opacity, bottom centre, ~64 px |
| Photo names | Open Sans Bold | black, ~64 px, under the photo |
| Scientific names | Open Sans SemiBold italic | light gray `#c8c8c8` |
| Diagram labels | Open Sans SemiBold | 30 px with a short leader line |
| Lore cards | Fredoka SemiBold | brown `#a57a52` on a sand texture |

## 5. Recurring shot types (copy these)

1. **Dog on white:** the reaction or explanation beat (`std_dog()` plus `d.set(...)`).
2. **Photo card:** a real photo, a big black name, and the gray italic Latin name (`ui.photo_card`), with a slow 3% push-in.
3. **Challenger reveal:** the creature hoisted in a net out of the sea, with the title popping in on two beats.
4. **Arena:** the underwater ruins with the stickman versus the creature.
5. **POV / vision:** a blurred base layer, white corner brackets, then a green "TARGET LOCKED" box, captioned.
6. **Impact:** speed lines, an extreme close-up, camera shake, a starburst explosion, an impact ring, cracks.
7. **Diagram build:** the subject appears part by part, with labels popping in on the narration words.
8. **Prop gag:** the dog's arm swaps for a creature limb (claw, club, hook, feather, cannon).
9. **Life-cycle row:** four circles of blurred photos, swapped one by one for the cartoon version, plus a stage title.

## 6. Making a new video

```
python tools/transcribe.py narration.mp3 ref/words.json      # Groq whisper word timestamps
python tools/fetch_photos.py key "search terms" ...           # PD / CC0 / CC BY photos only
# write videos/<name>/shots.py  (SHOTS = [(start, end, fn), ...])
python tools/contact.py <name> 0.25                           # one frame per shot -> out/contact_<name>.jpg
git push; gh workflow run render.yml -f video=<name> -f seconds=<len> -f audio=<path>
```
