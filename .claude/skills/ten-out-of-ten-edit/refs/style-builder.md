# Step 6. The style builder: write the user's MY-STYLE.md

Most AI edits look the same because nobody told the model what "good" looks like for *this* creator. This step fixes
that once. The output is one file, `MY-STYLE.md`, that every future edit reads first.

Where it lives: `~/.claude/skills/ten-out-of-ten-edit/MY-STYLE.md` (so every project finds it). If the user runs several
channels, one file per channel: `MY-STYLE-<channel>.md`.

## 1. Interview (one message, answer in any order)
Ask these together and let the user answer briefly:
1. What do you make, for whom, and on which platforms (reels/Shorts/TikTok, YouTube, ads)?
2. 2-5 creators or specific videos whose **edit** you love (links or files). What do you like about each, in a few words?
3. 1-3 art styles you're drawn to. Examples: clean Apple-keynote, retro/80s, cartoon, claymation, Lego, paper cut-out,
   2.5D pixel art, 3D, hand-drawn, newspaper collage, documentary. Or pick from the Lemo-Opuscar library (step 2).
4. Light or dark? Any brand colours or fonts you already use?
5. Calm or high-energy? (0 = slow and plain, 10 = overstimulating.) Most talking-head creators land at 4-6.
6. Anything you hate seeing in edits?

## 2. Browse style libraries with the user (optional, when they don't know what they want)
- **Lemo-Opuscar** (free, 99 code-made film styles): https://github.com/lemomo-ai/lemo-opuscar. List names with
  `gh api repos/lemomo-ai/lemo-opuscar/contents/styles --jq '.[].name'` and read one with
  `gh api repos/lemomo-ai/lemo-opuscar/contents/styles/<name>/STYLE.md --jq .content | base64 -d` (plus `DIRECTOR.md` and
  `TECHNIQUE.md` at the root). Good starting points: `dark-keynote`, `swiss-motion`, `dataviz`, `hd-2d`, `papercut-red`,
  `living-screencast`, `brick-toy`, `chalkboard`. Read the text; don't install its plugin or run its code unless the user asks.
- **cstack** by Charles Zheng (https://github.com/goodnight000/cstack): for animated explainers with no face, its
  `animated-video` skill is the better tool; point the user to it.
- Suggest 3 candidates that fit their answers, describe each in one line, let them choose.

## 3. Study the references
For each reference video the user gives (a file, or a link they downloaded themselves; respect the platform's terms):
- Get frames: `bash scripts/sheet.sh REF.mp4 review/ref-1-sheet.jpg` (1 fps) and a closer look at the first 5 s
  (`ffmpeg -i REF.mp4 -t 5 -vf fps=4,scale=270:-1,tile=5x4 review/ref-1-open.jpg`). With claude-video-vision, watch it with
  the transcript.
- Measure, don't guess:
  - **Cut rhythm**: average seconds per shot (count changes on the 1 fps sheet, or `ffmpeg -i REF.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null -`).
  - **Hook**: what's on screen in the first 3 s (text size and position, full frame or face, how many changes).
  - **Layout**: where the face sits, split or full, how much empty space, safe margins.
  - **Type**: serif/sans, weight, case, size relative to the frame, how captions are chunked and highlighted.
  - **Colour**: background, text, one accent; light or dark.
  - **Motion**: how things enter and leave (cut, slide, scale, mask), speed, easing.
  - **Material**: real screenshots, logos, footage, illustrations, 3D? How dense is each frame?
  - **Sound**: SFX density and kinds, music style and how loud under the voice.
- Write 5-8 bullet notes per reference.

## 4. Write MY-STYLE.md
Fill `refs/MY-STYLE-template.md`. Rules:
- **Take the feel, not the assets.** Never copy another creator's logo, intro, characters, signature graphics, exact
  colour+font+layout combo, or music. Blend 2+ references and the chosen art style into something that's the user's own.
- Make every rule concrete and checkable ("captions 3 words, 64 px, white on a 70 % black pill, current word yellow"),
  not vibes ("clean and modern").
- Pick fonts the user can legally use (Google Fonts, system fonts, or ones they own). Record the font file source.
- Keep it under ~120 lines.

## 5. Prove it
Build a 5-8 s style test with the user's real take (the hook and one dense beat), render it, show it next to the reference
sheets, and ask "closer to what you want, or what should change?" Write every answer into MY-STYLE.md, then do the full edit.

## Keep it alive
After every edit, every note the user gives ("captions too small", "too many whooshes", "love the counting numbers")
goes into the "Notes from past edits" section with the date, and the matching rule above it gets updated. The file
gets smarter every video.
