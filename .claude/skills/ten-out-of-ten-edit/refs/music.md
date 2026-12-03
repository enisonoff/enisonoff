# Step 8. Music

Songs you don't have the rights to get videos muted or taken down. ElevenLabs can make a backing track in any style
from a prompt, and Claude writes the prompt. (Platforms' in-app licensed music is the other safe route: add it in the
app at posting time.)

## 1. Write the prompt
Read the script and `MY-STYLE.md`, then write one prompt with: genre, mood, 2-4 instruments, BPM, and the job
("instrumental bed that sits under a voiceover, no big drops", "no vocals"). Make the length the video's length
plus 2 s. Offer 2-3 directions. Examples:
- Upbeat: "Upbeat energetic pop-electronic instrumental, bright synths, driving four-on-the-floor beat, 120 BPM, fun and confident, background bed for a tech video"
- Calm: "Calm ambient piano and soft pads, slow and spacious, gentle and focused, 70 BPM, instrumental background bed"
- Emotional: "Emotional cinematic strings and piano, slow build, heartfelt and hopeful, 80 BPM, instrumental background bed"
- Retro: "Miami night synthwave, warm retro 80s analog pads, gated snare, smooth bass, steady 100 BPM groove, instrumental bed that sits under a voiceover, no big drops"
- Lo-fi: "Laid-back lo-fi hip hop beat, mellow Rhodes chords, soft kick and brushed snare, light vinyl crackle, 88 BPM, calm and focused, instrumental bed for a tech tutorial voiceover"

Never name a real artist or song in the prompt ("in the style of <artist>"). Describe the sound instead.

## 2. Generate and pick
Generate with the ElevenLabs MCP (music, instrumental) into `music/`. Music generation is a paid ElevenLabs feature;
say so and ask before generating. Let the user pick by ear; you can't hear. Use Earshot `describe` to sanity-check
that a track matches the prompt (tempo, mood) before offering it.

## 3. Mix and master
`bash scripts/mix_music.sh sfx/picture-sfx.mp4 music/bed.mp3 final/edit.mp4 19`
- Puts the bed **~18-20 LU under the voice** (the last argument; 19 by default), loops or trims it to length,
  fades it out over the last 1.5 s, and masters the whole mix to **-14 LUFS integrated, -1 dBTP** (ffmpeg-normalize if
  installed, otherwise two-pass loudnorm).
- If the voice still feels fought (busy music in the speech band), go 2 LU quieter or pick a simpler track; don't EQ the voice.
- It prints the measured loudness of the result. Check: integrated about -14, true peak at or below -1.

## 4. Check
- The voice is always clearly on top; the music is felt more than heard.
- No music ending abruptly; the fade lands on the last frame.
- Tell the user to listen on a phone speaker and on headphones.
