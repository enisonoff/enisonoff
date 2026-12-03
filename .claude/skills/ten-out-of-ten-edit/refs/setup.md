# Setup: what each tool is and how to get it

Run `bash scripts/check_setup.sh` first. For anything missing, show the user the line below and **ask before running it**.

| Tool | What it is | Needed for | Cost | Get it |
|---|---|---|---|---|
| **ffmpeg** | The command-line video and audio tool everything else uses | everything | free | macOS: `brew install ffmpeg` · Windows: `winget install Gyan.FFmpeg` · https://ffmpeg.org/download.html |
| **Node.js** (18+) | Runs HyperFrames and Remotion | step 5 | free | https://nodejs.org |
| **Python 3.10+** | Runs real-sfx, Earshot and the small scripts here | steps 4, 7, bonus | free | https://www.python.org/downloads/ (macOS: `brew install python`) |
| **HyperFrames** (by HeyGen) | Write the video as HTML, render it to MP4 | step 5 (pick this or Remotion) | free, Apache-2.0 | `npx skills add heygen-com/hyperframes` · https://github.com/heygen-com/hyperframes |
| **Remotion** | Write the video in React, render it to MP4 | step 5 (or HyperFrames) | free for individuals and small teams; companies above the size limit need a licence: https://www.remotion.dev/docs/license | skills: `npx skills add remotion-dev/skills` · https://www.remotion.dev |
| **Whisper** (whisper.cpp or openai-whisper) | Speech to text with word timings, runs locally | step 4, step 9 | free | `brew install whisper-cpp` · https://github.com/ggml-org/whisper.cpp · or `pip install openai-whisper` (https://github.com/openai/whisper) |
| **real-sfx** (by Alexander Korbanov / Clipwing, MIT) | A Claude skill that finds every moment needing a sound and places real recorded sounds on the exact frame | step 7 | free | https://github.com/Clipwing/skills (copy `skills/real-sfx` to `~/.claude/skills/`) · https://clipwing.pro/skills/real-sfx/ |
| **Earshot** (MIT) | Gives Claude "ears": describes a sound in words, scores how well it fits a description, ranks candidates | step 7 | free (listening models ~1.1 GB download) | `pip install "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot"` then `claude mcp add earshot --scope user -- earshot mcp` · https://github.com/Leonxlnx/earshot |
| **claude-video-vision** (MIT) | A Claude Code plugin that lets Claude see a video's frames and read its audio as a transcript | step 9 | free with local Whisper | in Claude Code: `/plugin marketplace add https://github.com/jordanrendric/claude-video-vision` then `/plugin install claude-video-vision` · https://github.com/jordanrendric/claude-video-vision |
| **ElevenLabs MCP** | Official ElevenLabs server: sound effects and music from a prompt, Scribe transcription | steps 4 (optional), 7, 8 | paid plan for music and commercial use; free tier to try | https://github.com/elevenlabs/elevenlabs-mcp (needs `uvx` and an API key from https://elevenlabs.io) |
| **Higgsfield MCP** | Higgsfield's hosted server; gives Claude its tools, including Relight | step 3 (optional) | paid, credits per clip | https://higgsfield.ai/mcp · Claude Code setup: https://higgsfield.ai/cli?tab=claude-code (commonly: `claude mcp add --transport http --scope user higgsfield https://mcp.higgsfield.ai/mcp`, then sign in in the browser) |
| **Adobe Podcast Enhance** | Web tool that makes a cheap recording sound like a studio mic | step 2 | free tier (length limits); paid for more | https://podcast.adobe.com/enhance (no install, manual upload) |
| **ffmpeg-normalize** (optional) | One-line loudness mastering | step 8 | free | `pip install ffmpeg-normalize` · https://github.com/slhck/ffmpeg-normalize (`scripts/mix_music.sh` falls back to two-pass loudnorm without it) |

Style sources for step 6 (nothing to install; read them):
- **Lemo-Opuscar** (free library of 99 film styles made in code): https://github.com/lemomo-ai/lemo-opuscar. Read a style's
  `styles/<name>/STYLE.md` plus the root `DIRECTOR.md` and `TECHNIQUE.md`. Check its `LICENSE` before reusing any demo
  assets; third-party fonts, music and footage keep their own terms.
- **cstack** by Charles Zheng (free skills, including `animated-video` for 2D/3D explainers in Remotion and `video-edit`):
  https://github.com/goodnight000/cstack. Use it instead of this skill when the user wants an animated explainer with no face.

MCP servers and plugins load in a **new** Claude Code session; tell the user to restart after adding one.
