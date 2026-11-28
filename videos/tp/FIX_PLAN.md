# Fix plan: bring "How Ancient Humans Survived Without Toilet Paper" up to the reference's level

Status: **plan only, nothing changed yet** (2026-11-28). This plan answers the 10-point diagnosis: weak animation,
nouns instead of jokes, too much text, inconsistent art, slow pacing, no star, thin SFX, no meme sounds,
music doing no comedic work, and my review process.

## What stays
- The approved script, voiceover (`audio/tp/voice_master.wav`) and word timings, so there is **no new voice cost**.
- Facts, sources, photos, the render pipeline, and Grug and the stickman as characters (redrawn and re-rigged).

## What gets rebuilt
Every shot's visuals, a new sound-effects layer, and the music.

## Targets (measured the same way as the diagnosis)

| | Reference | Ours now | Target |
|---|---|---|---|
| Time per cut | 2.6 s | 3.3–3.6 s | 2.4–2.8 s |
| Screen area changing in big moments (p90) | 15.4% | 5–6% | 12% or more |
| Pose changes per shot | many | ~1 | 2–3 or more |
| Text pop-ins | rare | ~1 per shot | at most 1 per 15 s |
| Hero subject size | big, centred | often small, off to the side | 45% or more of frame height |
| Sound hits | n/a | 11 in 8.4 min | every visual hit, plus a meme hit every 20–30 s |

## 1. Animation: from pop-ins to acting
- **Full-body poses:** a library of about 15 for Grug and the stickman (crouch, leap, recoil, run, strain, collapse, tiptoe, flail, faint, double-take, point-and-laugh, shiver, slump). Today only the arms and face swap.
- **`act()` helper:** every pose change goes anticipation, action, overshoot, settle, with squash and stretch on the body. It replaces the single back-ease pop used everywhere.
- **Secondary motion:** Grug's hair, beard and club lag behind him. Characters blink and breathe on idle, so nobody is ever frozen.
- **Fast moves and impacts:** fast moves get smears and speed lines. Impacts get a 2-frame squash, a camera shake and a hit flash.
- **Travel:** run and walk cycles, so characters cross the frame instead of popping in.
- **Camera:** a punch-in zoom on punchlines, whip-pans between beats, and shake on hits. This is what moves a large share of the screen.
- **Keep the choppy feel:** the reference's "pose swap" style holds poses and changes at most about 4 times per second. The aim is more and bigger poses, not smooth tweening.

## 2. Stage jokes, not nouns
Before drawing anything, every sentence gets a gag line: what happens, who suffers, who reacts, and how long the punchline holds. "You" (the stickman) is the victim in every era, with 2–3 consequence gags per era.

**Running gags for continuity:**
- A fly follows "you" through every era and finally faints at the bidet.
- Grug's "Grug remembers" sepia flashbacks.
- The BUTT-O-METER becomes a video-game health bar that drains.

**Pilot-section examples (0:00–1:21):**

| Line | New gag |
|---|---|
| "the roll is empty" | The cardboard tube spins faster and faster, flies off the holder and bonks him. His pupils shrink. Record scratch. |
| "300,000 years … about 135" | The camera pans along a queue of cavemen waiting for one toilet. It never ends. At the very end stands one modern guy holding a roll. |
| "Into the time hole you go!" | Grug flushes him. He spirals down the toilet and gets spat out face-first into the snow. |
| "No paper. No plumbing. No doors." | Three quick cuts: he pats a bare rock wall; he pulls a chain and it's a snake; he walks through a lone door frame standing in the snow. |
| "Leaves. Grass. Moss. Stones. Stream. Snow." | Six one-second cuts, each with a reaction: OK, itchy, squish, cold clink, a plunge into icy water, frozen in an ice block. |
| the menu board | Grug works as a fast-food cashier taking the stickman's order. |
| "grab a stinging nettle…" | The music cuts out for one beat of silence. He launches into the sky like a rocket and lands in the stream with a steam hiss. |
| "Grug still remembers." | A sepia flashback of young Grug holding a nettle, with a sad violin and one huge tear. |

## 3. Text diet
- **Budget:** at most one text pop-in per ~15 s.
- **When text is allowed:** only when the word itself is the joke, for example BUTT-O-METER, "720,000 SHEETS" or "SPLINTER-FREE".
- **Show instead of label:** drop leader-line labels such as "hole", "PUBLIC TOILET" and "+19 STRANGERS". For example, show 19 strangers slowly turning to stare.
- **Title cards:** the era cards stay.

## 4. Art direction: one style bible, approved first
- **Line and colour:** outline width stays constant on screen (~11 px at 1080p, however much an object is scaled). One master palette, with one accent colour per era. Every body part gets a highlight shape, and every character gets a flat cast shadow.
- **Backgrounds, two modes only:**
  - (a) One rich, layered environment per era: sky, far, mid and foreground layers, with the far layers paler and slightly blurred, plus texture strokes and scattered props. Reused from different framings.
  - (b) Plain white or one flat colour for reaction and gag shots, like the reference's dog-on-white shots.
- **Framing:** the hero subject fills at least 45% of the frame height and sits near the centre. No small characters in busy rooms.
- **People:** retire the clip-art Person rig.
  - Crowds become stickmen in era costumes, matching "you".
  - Named figures get one caricature each: Henry VIII, the Groom of the Stool, Joseph Gayetty and Seth Wheeler.
- **Props:** redrawn to the same outline and highlight rules, so nothing looks like an icon.

## 5. Pacing
- **Cut rate:** about 2.4–2.8 s per cut, roughly 190 cuts versus 149 now. Many are quick re-framings of the same set.
- **Long shots:** any shot longer than ~4 s needs a camera move or a pose change inside it.
- **Punchlines:** hold on a reaction for 0.6–1.0 s after every punchline.

## 6. Sound design (your points 2 and 3)
- **Synced automatically:** every `pop`, `punch`, `stamp`, `shake` and `splash` writes an event to a cue list at build time. The mixer then places the matching sound on that exact frame.
- **Two tiers:**
  - Quiet texture sounds on every visual hit: pops, whooshes, thuds and squishes, sitting about 20 dB under the voice.
  - Meme-style hits on punchlines, about one every 20–30 s: deep reverb boom, record scratch, sad trombone, airhorn, cartoon boing, crickets, error buzzer, angelic "aaah", metal clang, slide whistle, echo fart.
- **Ambience per set:** cave fire and wind; latrine echo and drips; palace gong; castle wind and crows; farm crickets.
- **Source:** original sounds made with ElevenLabs Sound Effects v3 through WaveSpeed.
  - Cost is about $0.002 per second, so roughly $1 for about 150 clips.
  - Each sound is submitted once and cached. They're saved as a reusable library in `assets/sfx/` for future videos.
  - They're not made with Python.
  - Because they're original, there's no existing recording for Content ID to match. The famous meme clips (vine boom, bruh and so on) are other people's recordings and risky on a monetised channel, so we make sound-alikes that hit the same beat.
- **Baked-in effects:** the 11 tag effects in the voice track stay, because removing them would mean re-recording the voice. Weak ones get doubled with a better sound.

## 7. Music (your point 4)
- **Cue sheet:** written together with the gag sheet, instead of one bed per era.
- **Drop-outs:** the music cuts 0.3–0.5 s before big punchlines and returns on the stinger.
- **Genre switches for gags:**
  - Sad violin for "Grug remembers".
  - Holy choir for the sponge.
  - Epic drums for "splinter-free".
  - Elevator music while the Groom of the Stool waits.
  - Western twang for "cowboy toilet paper".
- **Era flavour:** lyre for Greece, guzheng for China, lute for medieval, banjo for the farm.
  - Sourced royalty-free: Kevin MacLeod (CC BY) and the YouTube Audio Library.
  - Short stingers are generated with the SFX model.
- **Level:** the bed comes up about 4–6 dB in pauses and is still ducked under speech.

## 8. Review process (fixes my process)
- **Gate A:** a style sheet plus a 10 s motion test with sound, showing Grug and the stickman doing one gag.
- **Gate B:** the pilot (0:00–1:21) finished at 1080p with full sound, plus a side-by-side video against a reference clip of the same length.
- **Gate C:** the remaining sections as 540p animatics with final sound, two sections per review.
- **Gate D:** the final 1080p render.
- **Review format:** every review is a video with sound, never a still sheet. Each review also reports the measurements against the targets table.
- **Self-check on every shot before you see it:** Is there a joke? Does something happen? Is the subject big? Is the text needed? Is there a sound?

## Phases
- **Phase 0:** style bible, acting rig, and the SFX and mix tools. Ends at Gate A.
- **Phase 1:** the pilot, 0:00–1:21. Ends at Gate B.
- **Phase 2:** three rounds, each ending at Gate C:
  - Greece and Rome
  - China and Medieval
  - Farm, the 1850s, the twist and the ending
- **Phase 3:**
  - Final render and remix.
  - New Short and new-style thumbnails.
  - Description credits updated for the SFX and music.
  - Ends at Gate D.

All work happens on a new branch `tp-v2`, so the current version stays untouched.

## Cost
- **Voice:** $0.
- **SFX and stingers:** about $1–2, with each sound submitted once.
- **Renders:** free on GitHub Actions.
- **Music:** free and credited.

## Engine checklist
- **`doggo/core.py`:**
  - Screen-constant outline width.
  - `act()` (anticipation, action, overshoot, settle).
  - Squash-and-stretch keys.
  - Smear and speed-line helper.
  - Camera punch-in and whip-pan.
  - `sfx(t, name, gain)` event registry, written out per build.
- **Characters:**
  - Full-body pose library.
  - Blink and breath idle.
  - Secondary motion (hair, beard, club).
  - Costumed-stickman extras.
  - Four caricature guests.
- **Sets:** one layered hero environment per era: cave and snow, Greek street, Roman latrine and street, Chinese palace, castle, farm, 1850s city, and a modern bathroom for the twist.
- **Tools:**
  - `tools/sfx_gen.py`: WaveSpeed SFX v3, single submit, logs the id, supports resume.
  - `tools/mix_final.py`: voice, music cue sheet with dips and stingers, SFX events and ambience, mastered to −14 LUFS.
  - `tools/measure.py`: cut rate, motion area and text count against the reference.

## Defaults assumed unless you say otherwise
1. **Keep the voice, script and facts.** No new voice cost.
2. **SFX source:** generated originals via ElevenLabs SFX v3 on WaveSpeed, about $1–2.
3. **SFX density:** goes up from your earlier "light, punchlines only" to soft texture on every hit, plus a meme hit every 20–30 s.
4. **Crowds:** the generic Person rig is retired in favour of costumed stickmen and four caricature guests.
5. **Pilot section:** 0:00–1:21, the cold open and the Stone Age, because the hook decides whether people stay.
6. **Optional extra voices:** a few one-line extra voices (a Roman, a monk) cost cents each. I'll leave them out unless you want them.
