# Step 3. Higgsfield Relight (optional, paid)

Relight is a Higgsfield tool that takes raw footage and makes the face look lit in a proper studio. It needs the
Higgsfield MCP (see `refs/setup.md`) and costs credits. **Always show the estimate and ask before spending.**

Do this on the locked cut (`cut/cut.mp4`), so you only relight what's in the video.

## 1. Find the tool and its limits
List the Higgsfield MCP tools and pick the relight one (its name contains "relight"). Read its parameters: input
video, resolution, a lighting preset or prompt. Clips must be **0.5-30 s**. Use 720p for reels unless the user wants more.

## 2. Estimate the cost and ask
- As a guide, a 22.7 s clip at 720p cost about 165 credits (roughly 7 credits a second). Ask the tool or the user's
  account for the real price if the MCP exposes it.
- Credit prices vary by plan and top-up pack; say the estimate in credits, and in money only as a range the user can check
  on their Higgsfield billing page.
- Message: "Relight: N parts, about X s in total, about Y credits at 720p. Go ahead?" Wait for yes.

## 3. Split at sentence boundaries
- Use `cut/words.json`: cut in a pause between sentences, each part 5-30 s. Never split inside a word.
- Split frame-exact (re-encode, don't stream-copy, or the cut lands on the nearest keyframe):
  ```
  ffmpeg -i cut/cut.mp4 -ss START -to END -an -c:v libx264 -crf 14 -preset fast relight/partA.mp4
  ```
- Note each part's exact frame count: `ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 relight/partA.mp4`.

## 4. Relight each part
Upload and run each part through the relight tool with the same settings and the same lighting choice. Download the results
to `relight/relitA.mp4`, `relitB.mp4`, ...

## 5. Check before joining
- **Frame counts and fps**: the result can come back at a different fps or a frame short or long. Conform it to the
  part's original fps and frame count (`select='lt(n,COUNT)'`, `fps=`), never stretch.
- **Dark tail**: Relight can fade the last frames to black. Measure the brightness of the last second:
  ```
  ffmpeg -sseof -1 -i relight/relitA.mp4 -vf signalstats,metadata=print:key=lavfi.signalstats.YAVG -f null - 2>&1 | grep -o 'YAVG=[0-9.]*'
  ```
  If the last values drop well below the rest, re-run just a **short padded tail** (the last ~3 s of the part plus a
  second of extra footage after it), then use only the frames you need from it. It costs a few credits; ask first.
- **Mouth sync**: relit frames must line up with the original; spot-check 3 frames side by side with the original part.

## 6. Join frame-exact and colour-match the seams
```
ffmpeg -i relitA.mp4 -i relitB.mp4 -filter_complex \
 "[0:v]select='lt(n,COUNT_A)',setpts=N/FPS/TB[a];[1:v]select='lt(n,COUNT_B)',setpts=N/FPS/TB[b];[a][b]concat=n=2:v=1:a=0[v]" \
 -map "[v]" -c:v libx264 -crf 16 relight/relit-full.mp4
```
- The total frame count must equal `cut/cut.mp4`'s. Put the enhanced voice back on it (step 2); never the relit file's own audio.
- Seams: compare the last frame of one part to the first of the next (a still of each). If the colour or brightness
  jumps, match the later part to the earlier one with an `eq`/`colorbalance` tweak (or `colorchannelmixer`) on the
  whole later part, not a fade.
- Make a before/after still (raw left, relit right) for the user: `ffmpeg -i cut.mp4 -i relit-full.mp4 -filter_complex hstack -frames:v 1 relight/compare.jpg` at a chosen time.

If anything looks uncanny (skin plastic, eyes changed, flicker), tell the user and offer to keep the original face. The
edit works without this step.
