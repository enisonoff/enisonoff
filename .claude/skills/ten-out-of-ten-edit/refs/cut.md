# Step 4. The cut

Goal: only the best take of each line, no ums, no retakes, no dead air, no clipped words, audio and video in sync.

## 1. Transcribe with word timings
- Local (free): whisper.cpp or openai-whisper with word timestamps, for example
  `whisper raw/take.mp4 --model small.en --word_timestamps True --output_format json --output_dir cut/`
  (whisper.cpp: `whisper-cli -m MODEL -f audio.wav -ojf` after converting to 16 kHz mono WAV).
- ElevenLabs Scribe through the ElevenLabs MCP (speech to text) is usually more accurate on word boundaries; it is paid.
- Save words as `cut/words-raw.json`: `[{"w":"word","start":1.23,"end":1.41}, ...]`.
- Whisper timestamps can be 100-300 ms off and often fold a pause into a word. Treat them as a guide and check every
  cut point on the waveform (step 3 below). If precise cuts matter a lot, a forced aligner (for example Montreal Forced
  Aligner) gives word boundaries to ~20 ms.

## 2. Pick the takes
- Group the transcript into sentences. Where a sentence was said more than once, keep the **last complete, fluent** take
  unless an earlier one is clearly better (energy, no stumble). Say which you kept.
- Remove: um, uh, false starts, "wait let me redo that", repeated words, long breaths, and dead air.
- Keep: laughs and pauses that land a joke, and a natural breath between sentences (about 0.15-0.3 s).
- Tag every kept sentence CAMERA (looking at the lens) or VOICEOVER (reading, looking away, or the user wants it covered).
  Check the eye line on a frame from each sentence. Write `cut/lines.md`:
  `01 CAMERA 0.00-2.84 "Back in the day..."`.

## 3. Cut without clipping words
- Cut in silence, never inside a word. Leave ~40-80 ms before a word's start and ~80-120 ms after its end; fricatives
  ("s", "sh", "f") have quiet tails that whisper times miss, so look at the waveform energy before cutting.
- Find true silence with `ffmpeg -i in.wav -af silencedetect=noise=-38dB:d=0.12 -f null -` and snap each cut to the
  middle of the nearest silence.
- Add a 10-20 ms audio crossfade at every join so cuts don't click.

## 4. Render the cut in sync
- Trim video and audio together from the same in/out points (one `filter_complex` with `trim`/`atrim` and `concat`,
  or a list of segments), re-encoding. Never cut video and audio separately.
- Keep the original fps; set it explicitly. Output `cut/cut.mp4` and the voice `cut/voice-raw.wav`.
- Rebuild word timings for the cut timeline: re-run the transcriber on `cut/cut.mp4` (simplest and safest) and save
  `cut/words.json`. Everything after this uses that one clock.

## 5. Check
- Listen points for the user: every join, the first and last word.
- Make a 1 fps contact sheet of the cut and check no jump looks broken (head jumping mid-word).
- Report: raw length → cut length, takes kept, anything you weren't sure about.

Then go to step 2 (Adobe) with `cut/voice-raw.wav`.
