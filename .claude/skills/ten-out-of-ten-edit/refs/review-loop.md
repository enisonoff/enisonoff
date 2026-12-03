# Step 9. The review loop

Once the video is done, Claude watches it and decides what to change, over and over until a round finds nothing.
The trick is a **fresh reviewer every round**: a new sub-agent that sees only the video, the line list and the rules,
never your plans or excuses. It catches what you've gone blind to.

## Tools
- **claude-video-vision** plugin (https://github.com/jordanrendric/claude-video-vision): lets Claude see frames and read the
  audio as a timestamped transcript (`/watch-video`, or its MCP tools). Use local Whisper to keep it free.
- A 1 fps contact sheet: `bash scripts/sheet.sh final/edit.mp4 review/sheet-rN.jpg`.
- A close look at the first 10 s: `ffmpeg -i final/edit.mp4 -t 10 -vf fps=2,scale=270:-1,tile=5x4 review/open-rN.jpg`.
- Loudness: `ffmpeg -i final/edit.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12`.

## Each round
1. Render (or take the current `final/edit.mp4`). Save the first one as `review/first.mp4` so the user can compare.
2. Spawn a **new** sub-agent with this brief (fill in the paths; nothing about what you intended):
   > Review this video as a strict professional editor. Video: `<path>`. Line list with CAMERA/VOICEOVER tags: `<cut/lines.md>`.
   > Style rules: `<MY-STYLE.md>`. Watch it with the claude-video-vision tools at 2-4 fps plus the transcript, and read the
   > 1 fps sheet `<sheet>` and the opening sheet `<open>`. List every defect against the checklist below with its time
   > (mm:ss.s), what's wrong, and a one-line fix. Rank by how much it hurts the video. Don't praise. If nothing is worth
   > fixing, say exactly "NOTHING TO FIX".
   >
   > Checklist:
   > - Anything off-centre, clipped, cut off, or overlapping something else.
   > - Anything within 72 px of the frame edge, or important text in the platform's button/caption zones.
   > - More than one readable thing on screen at once (caption + a sentence in the graphic, two cards of text).
   > - Any number on screen the speaker doesn't say, or a product/logo that's wrong or not the official one.
   > - Lip sync: mouth and voice line up on the face shots; no frozen or jumping face.
   > - Captions: match the words, readable size, not covering the mouth.
   > - The first 3 seconds: a big text hook and a full frame? Does something change on the words? Would you keep watching?
   > - Long stretches (over ~4 s) where nothing changes; or so much happening it's hard to follow.
   > - SFX: stacked (two whooshes/hits inside ~3 s), out of sync, too loud, missing on a clear event, or covering a word.
   > - Music: fighting the voice, too loud, ending abruptly.
   > - Anything that looks AI-generated or sloppy: plastic faces, invented UI, garbled text, heavy glow/neon, random particles.
   > - Anything that breaks the style rules.
3. Read the list. Fix what's real (you may reject a finding, but write why). Re-render.
4. Log it in `review/REVIEW-LOG.md`, one line per finding: `R2 00:04.2 caption overlaps logo → moved logo up 120 px (fixed)`.
5. Next round with a **new** reviewer. Stop when a round returns "NOTHING TO FIX" or only nitpicks you've already
   rejected. Usually 3-5 rounds. If the same issue comes back twice, fix the cause, not the symptom.

## After the loop: the user's notes
- Show the user `review/first.mp4` and the final side by side (or the final alone) with a short list of what changed.
- Edit only what they note, plus anything the rules catch.
- **Write every note into `MY-STYLE.md`** under "Notes from past edits", and update the rule it changes. That's how the
  next video starts at an 8 instead of a 6.
