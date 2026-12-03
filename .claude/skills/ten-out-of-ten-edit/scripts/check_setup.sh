#!/usr/bin/env bash
# Step 0: report what's installed for the ten-out-of-ten-edit skill. Installs nothing.
# usage: bash scripts/check_setup.sh

ok()   { printf "  [ok]      %-22s %s\n" "$1" "$2"; }
miss() { printf "  [missing] %-22s %s\n" "$1" "$2"; }
have() { command -v "$1" >/dev/null 2>&1; }

SKILLS="$HOME/.claude/skills"
CLAUDE_JSON="$HOME/.claude.json"
PLUGINS="$HOME/.claude/plugins/installed_plugins.json"

echo "Required"
if have ffmpeg && have ffprobe; then ok ffmpeg "$(ffmpeg -version | head -1 | cut -d' ' -f3)"; else miss ffmpeg "brew install ffmpeg | winget install Gyan.FFmpeg"; fi
if have node; then
  v=$(node -v); maj=${v#v}; maj=${maj%%.*}
  if [ "$maj" -ge 18 ] 2>/dev/null; then ok node "$v"; else miss node "$v found, need 18+ (https://nodejs.org)"; fi
else miss node "https://nodejs.org"; fi
hf=no; rm_=no
[ -d "$SKILLS/hyperframes" ] && hf=yes
{ [ -d "$SKILLS/remotion-best-practices" ] || [ -d "$SKILLS/remotion" ]; } && rm_=yes
if [ "$hf" = yes ]; then ok "HyperFrames skill" "$SKILLS/hyperframes"; else miss "HyperFrames skill" "npx skills add heygen-com/hyperframes"; fi
if [ "$rm_" = yes ]; then ok "Remotion skills" "found"; else miss "Remotion skills" "npx skills add remotion-dev/skills"; fi
[ "$hf" = no ] && [ "$rm_" = no ] && echo "  -> need at least one of HyperFrames or Remotion for step 5"

echo "Optional (each unlocks a step)"
if have python3; then ok python3 "$(python3 --version 2>&1)"; else miss python3 "https://www.python.org/downloads/"; fi
if have whisper-cli || have whisper || have whisper-cpp; then ok "Whisper" "found (step 4)"; else miss "Whisper" "brew install whisper-cpp | pip install openai-whisper (step 4)"; fi
if [ -d "$SKILLS/real-sfx" ]; then ok real-sfx "$SKILLS/real-sfx (step 7)"; else miss real-sfx "https://github.com/Clipwing/skills -> copy skills/real-sfx to ~/.claude/skills/ (step 7)"; fi
if have earshot; then ok Earshot "found (step 7)"; else miss Earshot "pip install \"earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot\" (step 7)"; fi
if [ -f "$PLUGINS" ] && grep -q "claude-video-vision" "$PLUGINS"; then ok claude-video-vision "plugin installed (step 9)"
else miss claude-video-vision "/plugin marketplace add https://github.com/jordanrendric/claude-video-vision ; /plugin install claude-video-vision (step 9)"; fi
mcp_has() { [ -f "$CLAUDE_JSON" ] && grep -qi "$1" "$CLAUDE_JSON"; }
if have claude && claude mcp list 2>/dev/null | grep -qi elevenlabs || mcp_has elevenlabs; then ok "ElevenLabs MCP" "configured (steps 7-8)"
else miss "ElevenLabs MCP" "https://github.com/elevenlabs/elevenlabs-mcp (steps 7-8, needs an API key)"; fi
if have claude && claude mcp list 2>/dev/null | grep -qi higgsfield || mcp_has higgsfield; then ok "Higgsfield MCP" "configured (step 3, paid)"
else miss "Higgsfield MCP" "https://higgsfield.ai/cli?tab=claude-code (step 3, optional, paid)"; fi
if have ffmpeg-normalize; then ok ffmpeg-normalize "found (step 8)"; else miss ffmpeg-normalize "pip install ffmpeg-normalize (optional; mix_music.sh falls back to loudnorm)"; fi
if have gh; then ok "GitHub CLI" "found (reads style libraries)"; else miss "GitHub CLI" "https://cli.github.com (optional, step 6)"; fi

echo "Adobe Podcast Enhance is a web tool: https://podcast.adobe.com/enhance (no install)."
echo "New MCP servers and plugins load after restarting Claude Code."
