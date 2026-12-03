#!/usr/bin/env bash
# 1 fps contact sheet with timestamps, for reviewing an edit or a reference video.
# usage: bash scripts/sheet.sh VIDEO.mp4 OUT.jpg [fps=1] [cols=6]
set -euo pipefail
in="$1"; out="$2"; fps="${3:-1}"; cols="${4:-6}"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
n=$(awk -v d="$dur" -v f="$fps" 'BEGIN{printf "%d", d*f+0.999}')
rows=$(( (n + cols - 1) / cols ))
# drawtext needs an ffmpeg built with freetype; fall back to no labels if it's missing
label="drawtext=text='%{pts\:hms}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6,"
if ! ffmpeg -hide_banner -filters 2>/dev/null | grep -q drawtext; then label=""; fi
ffmpeg -v error -y -i "$in" -vf "fps=$fps,scale=240:-2,${label}tile=${cols}x${rows}:padding=4:color=gray" -frames:v 1 -q:v 3 "$out"
echo "$out  ($n frames, ${cols}x${rows})"
