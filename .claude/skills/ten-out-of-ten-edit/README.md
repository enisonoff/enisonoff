# Ten out of ten edit: a Claude Code skill

One raw talking-head take from your phone or laptop in, a finished reel, Short or YouTube edit out. It's everything from
the video "This One Claude Skill Makes My Edits a 10/10" in one skill, and it builds **your own** editing style from a
few creators and art styles you like.

## The 8 steps (plus setup and a bonus)
0. **Setup check**: sees what you have installed and tells you exactly what's missing (it never installs anything without asking).
1. **Filming**: any camera; light facing you, mic close, eyes on the lens.
2. **Audio**: Adobe Podcast Enhance makes a cheap mic sound like a studio one (you upload only the kept takes).
3. **Lighting** (optional): Higgsfield Relight makes your face look studio-lit; Claude shows the credit cost first.
4. **Editing skill**: Claude cuts the take, then writes the whole edit as code in HyperFrames or Remotion, with real logos, real images and your real numbers landing on the words.
5. **Design reference**: a short interview plus 2-5 creators and 1-3 art styles you like become your own `MY-STYLE.md`, which every edit follows.
6. **Sound effects**: real-sfx finds every moment that needs a sound, Earshot "listens" and picks the one that fits, ElevenLabs makes any missing sound.
7. **Music**: Claude writes an ElevenLabs music prompt for your video's mood and sits it well under your voice.
8. **Review loop**: Claude watches the render with fresh reviewers each round and fixes what it finds until nothing's left; your notes go into your style file.
- **Bonus: variations** for Instagram trial reels (different layouts, light/dark, hooks, music) with a picture check so they don't look like duplicates. You post; Claude never does.

## Install
1. Unzip and copy the `ten-out-of-ten-edit` folder to `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`).
2. Restart Claude Code.
3. Make a folder for your video, e.g. `~/videos/my-reel/`, put your raw take in it, open Claude Code there and say:
   **"Use the ten-out-of-ten-edit skill on my take."** The first thing it does is the setup check.

## Free vs paid
| Free | Paid (optional) |
|---|---|
| Claude Code skill itself, ffmpeg, Node, HyperFrames, Remotion (free for individuals and small teams; check its licence for companies), Whisper, real-sfx, Earshot, claude-video-vision, the Lemo-Opuscar style library, cstack | Claude Code needs a Claude plan · Higgsfield Relight (credits per clip) · ElevenLabs music and commercial use of sounds (paid plan) · Adobe Podcast Enhance beyond the free tier's limits |

## Credits
real-sfx by Alexander Korbanov / Clipwing (MIT) · Earshot (MIT) · claude-video-vision by jordanrendric (MIT) ·
HyperFrames by HeyGen (Apache-2.0) · Remotion · Lemo-Opuscar by Lemomo / LemoLab · cstack by Charles Zheng.
All links are in `refs/setup.md`.
