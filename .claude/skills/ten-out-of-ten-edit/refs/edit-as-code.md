# Step 5. The edit as code

Claude is very good at writing code, and HyperFrames and Remotion turn code into video. So Claude writes the whole
edit as a web page (HyperFrames) or a React project (Remotion), and renders it to MP4. That's how you get motion
graphics, captions and real material landing on the exact word.

## Pick the engine
- **HyperFrames** (HTML + CSS + JS, GSAP timelines): fastest to start, easy to tweak by hand. Use its skills
  (`/hyperframes`, `/hyperframes-cli`): `npx hyperframes init edit`, `npx hyperframes preview`, `npx hyperframes render`.
- **Remotion** (React): best for big projects with reusable components and data-driven scenes. Use the Remotion agent
  skills (`npx skills add remotion-dev/skills`): `npx create-video@latest`, `npx remotion studio`, `npx remotion render`.
- Either way: the voice (`audio/voice.wav`) is the master clock; scenes are timed from `cut/words.json`, never by guesswork.
  The face video is the cut (or relit) footage on the same clock, offset 0.

## 1. Gather the real material first (`edit/MATERIAL.md`)
For every product, brand, person, place, game, website and number the speaker mentions:
- **Logos**: the official logo from the company's press/brand page or its website (SVG if offered). Wikimedia Commons is
  fine for well-known marks. Record the URL.
- **Products, games, places**: official press images, store pages, official trailers (keep trailer footage to a few
  short shots and credit it), or the user's own photos and screen recordings. Ask the user for their own proof
  (their app, their result, their router) when it's their story.
- **Numbers**: only the numbers the speaker says, written as they say them (units can be shown the standard way, e.g.
  "50 megabytes" on a speed graphic as 50 Mbps, while captions keep their words).
- **Never**: invented screenshots or UI, fake results or DMs, AI-generated people or faces, stock photos pretending to be
  the real thing. If there's no real picture, use a clean motion graphic of the idea (a number counting, a chart, a
  simple object) instead.
- Save files in `edit/assets/` with the source in `MATERIAL.md`.

## 2. Shot list (`edit/SHOTLIST.md`)
One line per sentence: line number, CAMERA/VOICEOVER, what's on screen, which file shows it, the word it lands on.
End with 2-3 **set pieces**: one big object that fills the frame and changes over several lines (a speed gauge that keeps
climbing, a wall of logos, a timeline). Show the list to the user before building.

## 3. Build rules
**The first 10 seconds work hardest**
- A huge 2-line text hook from frame 0 to about 4 s, in the top third, stating the payoff in plain words.
- A full frame from frame 0: one big real object or number, never small cards in empty space.
- Something changes on each spoken key word, every 0.5-1 s, in the first 10 s.
- Check a 1 fps strip of the first 10 s before rendering the rest.

**Rhythm**
- A new shot or a clear change every 3-4 s for the rest of the video; something moving on the key words.
- **One readable thing at a time.** If there's a caption, the graphic has no competing sentence.
- Numbers count up and land on the word. A change of state happens to the object already on screen, not a new card.

**Face**
- CAMERA lines: the face is on screen (full frame, or split: scene on top, face below, caption over the seam).
- VOICEOVER lines: full-frame graphics.
- Never crop the face so the mouth or eyes are cut; never re-time it.

**Layout**
- Everything at least **72 px inside the frame** (on 1080 x 1920). On vertical, also keep the bottom ~350 px and the
  right ~150 px free of important text: that's where the platform's buttons and caption sit.
- Big, readable type: at least ~56 px for captions and ~90 px for hook text on 1080 wide.
- Sentence case, no em dashes in on-screen text unless the user's style says otherwise.

**Captions**
- Follow `MY-STYLE.md`. If there's no style yet: 2-4 words at a time, timed to `words.json`, the current word highlighted,
  sentence case, centred, above the face's chin line or over the seam.

**Motion**
- Ease every move (no linear slides); hard cuts between scenes unless the style says otherwise.
- Avoid the AI-slop tells: heavy glows and neon on everything, random particles, spinning 3D logos, gradient blobs,
  stock "tech" backgrounds, emoji confetti, everything bouncing.

## 4. Render and self-check
- Render at the final size (1080 x 1920 vertical, 1920 x 1080 horizontal), 30 fps (or the source fps), with the voice only.
- `bash scripts/sheet.sh edit/out.mp4 review/sheet.jpg` and read the sheet: anything off-centre, clipped, overlapping,
  within 72 px of the edge, two readable things at once, a number the speaker doesn't say. Fix, re-render.
- Save as `edit/picture.mp4` (picture + voice, no SFX, no music). Steps 7 and 8 add sound on top.

Render tip: renders are heavy. Run one at a time, and on a laptop add `nice -n 19` so the machine stays usable.
