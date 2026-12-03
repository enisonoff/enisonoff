---
name: ten-out-of-ten-edit
description: Turn one raw talking-head take (phone or laptop) into a finished, professional-looking reel, Short or YouTube edit with Claude Code, from a 1/10 to a 10/10: setup check, filming tips, Adobe Podcast Enhance audio, optional Higgsfield Relight, a clean cut, the edit written as code (HyperFrames or Remotion) with real material on every mention, the user's own style built from creators and art styles they like (MY-STYLE.md), real sound effects (real-sfx + Earshot + ElevenLabs), an ElevenLabs music bed, a review loop with fresh reviewers, and optional Instagram trial-reel variations. Use when the user says "edit this video", "make this a 10/10", "turn my take into a reel", "build my editing style", "add sound effects / music to my edit", "review my edit", or "make variations for trial reels".
---

# Ten out of ten edit

One raw take in, one finished video out. Eight steps, each one a visible jump in quality, plus a setup check before and
a variations bonus after. Work through them in order the first time; later edits reuse the user's `MY-STYLE.md` and
go straight to step 4.

**Ground rules for the whole skill**
- **Never install, buy, spend credits, upload, post or send anything without the user's yes.** Show the command or the
  cost first, then ask.
- **Real material only.** Every product named gets its official logo or real product image, every number on screen is
  one the speaker actually says, every screenshot is a real capture. No invented screenshots, no AI-generated people.
- **Keep the voice and face on one clock.** Never re-time the voice or the face video once the cut is locked.
- **Work in one project folder** (for example `~/videos/my-reel/`), with `raw/`, `audio/`, `cut/`, `edit/`, `sfx/`,
  `music/`, `review/` and `final/` inside. Keep the raw files untouched.
- **You cannot hear and you cannot watch in real time.** Judge sound by measurement and by tools (Earshot), judge the
  picture by frames (claude-video-vision, contact sheets). Say plainly what you checked and what the user should check
  by ear.

## Step 0. Setup check
Run `bash scripts/check_setup.sh` from this skill's folder. It reports ffmpeg, Node, Python, HyperFrames, Remotion,
real-sfx, Earshot, claude-video-vision, the ElevenLabs MCP and the Higgsfield MCP. For anything missing, show the exact
install line and link from `refs/setup.md`, say what it is needed for and whether it's free, and ask before installing.
Only ffmpeg, Node and one of HyperFrames/Remotion are required; everything else unlocks a step.

## Step 1. Filming (no score, but it decides everything after)
Give the user the short checklist in `refs/filming.md`: any phone or laptop camera, light facing them, mic close,
eyes on the lens, one idea per sentence, retake the whole sentence when they stumble. Export the original file (no
in-app filters, no compression), and put it in `raw/`.

## Step 2. Audio: Adobe Podcast Enhance (free tier, manual web step)
Do the cut first (step 4's take selection), then: export only the kept takes as one WAV, tell the user exactly which
file to upload at https://podcast.adobe.com/enhance and where to save the result (`audio/enhanced.wav`). Wait for it.
Swap it in as the only voice; never blend it with the raw audio. Details: `refs/audio-enhance.md`.

## Step 3. Lighting: Higgsfield Relight (optional, paid)
Only if the user wants it and has the Higgsfield MCP connected. Relight takes clips of 0.5-30 s, so split the cut at
sentence boundaries, estimate the credits and **show the cost before spending**, relight each part, rejoin
frame-exact, check the last frames aren't dark, colour-match the seams. Full recipe: `refs/relight.md`.

## Step 4. The cut
Transcribe with word timings (local Whisper, or ElevenLabs Scribe if the user has it), pick the best take of each line,
remove ums, retakes and dead air, never clip a word's start or end, keep audio and video in sync. Write
`cut/lines.md` (one line per sentence, tagged CAMERA or VOICEOVER) and `cut/words.json`. Recipe: `refs/cut.md`.

## Step 5. The edit as code (HyperFrames or Remotion)
Claude writes the whole video as code and renders it. Before building:
1. **Gather the real material first** and list it in `edit/MATERIAL.md`: every product, person, place and number the
   speaker mentions, with the official source of each file.
2. **Write a shot list** (`edit/SHOTLIST.md`): one line per sentence saying what's on screen and which real file shows it.
   Show it to the user; it's a two-minute read and saves a rebuild.
3. Build, following `MY-STYLE.md` if it exists (step 6) and the edit rules in `refs/edit-as-code.md`:
   - the first 10 seconds work hardest: a big 2-line text hook from frame 0 to ~4 s, and a full frame that changes on the words;
   - something new on screen every 3-4 seconds, a change on the key words, one readable thing at a time;
   - face on the CAMERA lines (split or full), full graphics on the VOICEOVER lines;
   - everything at least 72 px inside the frame;
   - captions in the user's style.
4. Render, make a 1 fps contact sheet (`bash scripts/sheet.sh`), read it yourself, fix what's off before showing the user.

## Step 6. Design reference: the style builder
The step most people skip, and the reason so many AI edits look the same. Interview the user (a few questions, one
message), take 2-5 reference creators or reels they like and 1-3 art styles, study the references frame by frame and
for timing, then write the user's own `MY-STYLE.md` from `refs/MY-STYLE-template.md`. Every later edit follows it.
Take the feel, never copy another creator's assets or look one-to-one. Full process: `refs/style-builder.md`.
On a first edit you can run step 6 before step 5 so the first build is already in the user's style.

## Step 7. Sound effects
real-sfx finds every moment that needs a sound and places it on the exact frame (pop when something appears, whoosh
when something leaves or on a cut, riser into a big moment, click on UI). Earshot gives Claude ears: it listens to the
candidates and says which fits. ElevenLabs makes any sound the library is missing, from a prompt. Rules: real recorded
or ElevenLabs-generated sounds only (never code-synthesised beeps), at most one whoosh or hit per ~3 s, quiet clicks.
Details: `refs/sfx.md`.

## Step 8. Music
Write an ElevenLabs music prompt that matches the video's mood (instrumental, BPM, instruments, "sits under a
voiceover, no big drops"), generate 2-3 options, let the user pick. Never use songs the user has no rights to. Mix the
bed ~18-20 LU under the voice with a 1.5 s fade-out, master to -14 LUFS / -1 dBTP (`bash scripts/mix_music.sh`).
Details and prompt examples: `refs/music.md`.

## Step 9. Review loop (9 → 10)
Render, then review with **a fresh sub-agent each round** that sees only the video, the line list and the rules list
in `refs/review-loop.md` (never your intentions). It watches with the claude-video-vision plugin (frames + transcript)
and a 1 fps sheet, and lists defects. Fix them, re-render, run a new fresh reviewer. Stop when a round finds nothing
worth fixing. Keep `review/REVIEW-LOG.md` (each round: findings and fixes, one line each).
Then show the user. **Every note the user gives goes into `MY-STYLE.md`** (under "Notes from past edits") so the next
edit starts smarter.

## Bonus. Variations for Instagram trial reels
Only after the user approves the edit. Split it into versions (backing track, light/dark, camera top/bottom, a
different edit, a different hook), check they don't look too alike by picture (`python3 scripts/picture_similarity.py`),
and give the user a posting plan: trial reels spaced out, move the winner to the main feed, cross-post the winner to
YouTube Shorts and TikTok. Never post without the user's yes. Details: `refs/variations.md`.

## Deliver
`final/<name>.mp4` (and the 720p review copy), `final/sheet.jpg`, `review/REVIEW-LOG.md`, and a short report:
what's real material and where it came from, what was generated (sounds, music), anything left for the user to decide,
and a plain line that nobody listened by ear yet.
