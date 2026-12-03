# Step 2. Adobe Podcast Enhance

Adobe Podcast Enhance (https://podcast.adobe.com/enhance) is a free web tool (with length limits on the free tier) that
makes a phone or laptop recording sound like a studio mic. There is no API, so this is a manual step for the user.

## Order: cut first, then enhance
Send only what will be in the video. Uploading a 20-minute raw take with every retake wastes the free limit and the
user's time.

1. Do the take selection from `refs/cut.md` first (transcript, best takes, retakes and dead air out).
2. Export just the kept audio, joined, as one file:
   ```
   ffmpeg -i cut/voice-raw.wav -ac 1 -ar 48000 -c:a pcm_s16le audio/for-adobe.wav
   ```
3. Tell the user exactly:
   - "Open https://podcast.adobe.com/enhance, sign in with a free Adobe account."
   - "Upload `~/videos/my-reel/audio/for-adobe.wav`."
   - "Leave the strength around 70-90 % if there's a slider (100 % can sound robotic); download the WAV."
   - "Save it as `~/videos/my-reel/audio/enhanced.wav` and tell me when it's there."
4. Wait. Don't continue the sound steps until the file is there.

## Swap it in
- Check the length matches the cut to within one frame:
  `ffprobe -v error -show_entries format=duration -of csv=p=0 audio/enhanced.wav` vs `cut/cut.mp4`.
  If Adobe padded or trimmed, line it up by cross-correlating the first 10 s with the original (or trim/pad by the
  measured offset). Never stretch it.
- Use it as the **only** voice. Never mix it with the raw audio (two voices slightly out of phase sound like an echo).
- Level it before the edit: `ffmpeg -i audio/enhanced.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 audio/voice.wav`
  (the final master in step 8 sets the real target).
- Listen points for the user: the first and last word (Adobe sometimes softens an "s" at a cut), and any laugh.

If the user can't use Adobe, a fallback is a local noise reducer (for example DeepFilterNet, https://github.com/Rikorose/DeepFilterNet),
but say plainly it's a fallback and usually not as good on cheap mics.
