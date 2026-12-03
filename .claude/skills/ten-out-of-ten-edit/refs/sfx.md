# Step 7. Sound effects

Two jobs: know exactly **where** a sound goes, and pick the **right** sound for that moment.

| Tool | Job |
|---|---|
| **real-sfx** (Alexander Korbanov / Clipwing, MIT) | Finds every moment that needs a sound and places real recorded sounds on the exact frame; keeps voice and music; returns a new MP4 and a separate SFX track. https://github.com/Clipwing/skills |
| **Earshot** (MIT) | Claude can't hear; Earshot listens to candidate files and says what each sounds like and how well it fits a description. Use its **listening** tools only (`describe`, `match`, `rank`, `realness`). https://github.com/Leonxlnx/earshot |
| **ElevenLabs** (MCP, text to sound effects) | Makes a missing sound from a prompt. https://github.com/elevenlabs/elevenlabs-mcp |

## Rules
- **Real recorded or ElevenLabs-generated sounds only.** Never code-synthesised beeps or tones (that includes
  Earshot's `make`/`forge`/`kit` sound makers and real-sfx's synthesised UI pack: run real-sfx with `--ui library`).
- **At most one whoosh or hit per ~3 s.** Clicks and pops can be denser but **quiet** (they sit under the voice).
- A sound goes on a real event in the picture. No event, no sound.
- Never cover a word: SFX duck under the voice (real-sfx `--voice-safe`), and big hits go in pauses where possible.
- Rotate between 2-4 variants of each kind so it doesn't sound like a loop.

## The moment → sound map
| Moment in the picture | Sound |
|---|---|
| Something appears (card, logo, number, sticker) | soft pop |
| Something leaves or moves fast; a scene change | whoosh (short, matching the move's length) |
| A big number or payoff lands | deep hit (one, not every number) |
| Building into a big moment | riser (at most one per video, subtle, ending on the moment) |
| Cursor, button, typing, notification in a UI | click / keyboard / soft chime, quiet |
| Photo or "snapshot" moment | camera shutter, sparingly |

## 1. A sound library
real-sfx ships without sounds (except 78 CC0 UI cues). The user needs a folder of real sounds:
- their own pack, or free real recordings: Freesound (filter CC0) https://freesound.org, Sonniss GDC bundles
  https://sonniss.com/gameaudiogdc, Mixkit https://mixkit.co/free-sound-effects/, Pixabay https://pixabay.com/sound-effects/.
  Read each licence; keep a `licenses.csv`.
- A small kit is enough: 4-6 whooshes, 2 deep hits, 3-4 pops, 1-2 clicks, 1 shutter, 1-2 risers.
- Point real-sfx at it: `python scripts/setup.py init --library main="~/sfx" --index` (from the real-sfx folder), then
  `python scripts/setup.py check`.

## 2. Fill gaps with ElevenLabs
When the library lacks a sound, write a short concrete prompt and generate 2-3 takes with the ElevenLabs MCP
(text to sound effects, set the duration). Examples that work:
- "Fast cinematic whoosh, swooshing past the camera, clean and punchy" (1.5 s)
- "Deep cinematic impact hit with a low boom, for a big number landing on screen" (2 s)
- "Rising tension riser that builds for three seconds and stops sharply" (3 s)
- "Single crisp computer mouse click, close up, clean" (0.5 s)
- "Old film camera shutter click and wind, vintage and mechanical" (1 s)
Save to the library folder with a clear name, re-index, and note "generated with ElevenLabs" in `licenses.csv`.

## 3. Find the moments and place the sounds (real-sfx)
Run real-sfx on `edit/picture.mp4`. The best source of moments is the edit's own timeline:
- HyperFrames: `from_hyperframes.py PROJECT --out work/moments.json`.
- Remotion, or any project: write an event list from your scene code (`[{"t":0.80,"type":"pop"},{"t":5.53,"type":"whoosh"}]`)
  and pass it to `from_cues.py - --video edit/picture.mp4 --out work/cues.json --ui library`.
- No list: `find_moments.py` on the video, then check the frames yourself.
Then `mix.py work/cues.json --out sfx/picture-sfx.mp4 --plan` (look at the plan), then without `--plan`, with `--voice-safe`.
Follow real-sfx's own SKILL.md for the details; it has a critique and levels pass.

## 4. Let Earshot pick between candidates
For each important moment (the hook, big number landings, the payoff), take the 3-5 candidate files real-sfx or the
library offers and rank them:
```
earshot match candidate.wav "a short soft pop for a card appearing, not harsh" --alts "a click" "a thud"
earshot describe candidate.wav      # what it sounds like, in words
earshot rank ...                     # several candidates against one description
earshot realness new-file.wav        # bin anything that reads as synthetic
```
(Check the exact arguments with `earshot rank --help` etc., or use the Earshot MCP tools, which take the same inputs.) Earshot is evidence, not the final judge; the user's ears are.

## 5. Check
- Count: no two whooshes/hits closer than ~3 s (`sheet.py show` or the resolved cue list).
- Sync: each cue within one frame of its event (look at 4-6 frames around each hit).
- Level: SFX never louder than the voice; clicks clearly quieter.
- Output: `sfx/picture-sfx.mp4` and `sfx/sfx-track.wav`. Tell the user which 3 moments to listen to first.
