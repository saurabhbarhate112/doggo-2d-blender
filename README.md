# doggo-2d-blender

Programmatic 2D cartoon explainer videos in the "dog narrator + stickman vs. creature" style, drawn and
animated entirely in **Blender** from Python code. It uses no AI image or video generation. Rendering is split
across parallel **GitHub Actions** jobs.

* `videos/ref/`: a shot-for-shot recreation of the reference video, 0:00 – 3:00 (58 shots)
* `videos/style/`: the same narration with original compositions in the same style (53 shots)
* `docs/STYLE_GUIDE.md`: the measured style rules (pacing, palette, cast, typography, recurring shot types)

## Layout

| Path | What |
|---|---|
| `doggo/core.py` | engine: SVG-like paths → Blender curves (fill + bevel stroke), gradients, clipping, text, photos, keyframes, expression switches, camera, background-blur layers |
| `doggo/chars.py` | `Dog` and `Stickman` with swappable eyes / brows / mouth / arms / legs |
| `doggo/creatures.py` | mantis shrimp (front, side, top, eye close-up, face close-up, club arm) |
| `doggo/sealife.py` | crabs, lobster, shrimp, isopod, lobster anatomy diagram, larva, egg, fish, manta, silhouettes |
| `doggo/bgs.py` | underwater ruins arena, burrow, sea surface, decks, beach, shoreline, sand, deep blue |
| `doggo/props.py`, `fx.py`, `ui.py` | weapons, boat, aquarium, limbs; speed lines, explosions, bubble, brackets; titles, captions, photo cards, labels |
| `render.py` | renders a frame range; skips re-rendering frames identical to the previous one |
| `tools/` | `transcribe.py` (Groq word timestamps), `fetch_photos.py` (PD / CC0 / CC BY Commons photos), `contact.py` (one frame per shot), `compare.py` |
| `.github/workflows/render.yml` | matrix render → H.264 segments → concat + audio |

## Render

Local preview (one frame per shot):

```
python tools/contact.py ref 0.25
```

For the local preview, Blender's Python needs Pillow. Install it with:
`python -m pip install --target out/pylib --python-version 3.11 --only-binary=:all: --platform win_amd64 pillow`

Full video in the cloud:

```
gh workflow run render.yml -f video=ref -f seconds=180 -f chunks=30 -f audio=audio/ref_0_180.m4a
gh run download <run-id> -n final-ref
```

## Photo credits

Photos come from Wikimedia Commons under Public Domain, CC0 or CC BY licences. See `assets/photos/credits.json`.
The author's name is printed in each photo's corner.
