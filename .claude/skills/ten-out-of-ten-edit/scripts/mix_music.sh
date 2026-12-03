#!/usr/bin/env bash
# Put a music bed under an edit and master it.
# The bed sits LU_UNDER (default 19) LU below the edit's own audio (voice + SFX), loops/trims to length,
# fades out over the last 1.5 s; the mix is mastered to -14 LUFS integrated, at or under -1 dBTP
# (aims at -1.5 so AAC encoding overshoot still lands under -1).
# usage: bash scripts/mix_music.sh EDIT.mp4 BED.(mp3|wav) OUT.mp4 [LU_UNDER=19]
set -euo pipefail
edit="$1"; bed="$2"; out="$3"; under="${4:-19}"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT

lufs() { ffmpeg -hide_banner -i "$1" -af ebur128 -f null - 2>&1 | awk '/Integrated loudness/{f=1} f&&/I:/{print $2; exit}'; }

dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$edit")
v=$(lufs "$edit"); b=$(lufs "$bed")
gain=$(awk -v v="$v" -v b="$b" -v u="$under" 'BEGIN{printf "%.2f", (v-u)-b}')
fade_st=$(awk -v d="$dur" 'BEGIN{printf "%.3f", d-1.5}')
echo "edit audio ${v} LUFS, bed ${b} LUFS -> bed gain ${gain} dB (${under} LU under)"

ffmpeg -v error -y -i "$edit" -stream_loop -1 -i "$bed" -filter_complex \
 "[1:a]atrim=0:${dur},asetpts=N/SR/TB,volume=${gain}dB,afade=t=out:st=${fade_st}:d=1.5[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a pcm_s16le -ar 48000 "$tmp/mix.mov"

if command -v ffmpeg-normalize >/dev/null 2>&1; then
  ffmpeg-normalize "$tmp/mix.mov" -nt ebu -t -14 -tp -1.5 -lrt 11 -c:a aac -b:a 256k -ar 48000 -o "$tmp/master.mp4" -f
else
  # two-pass loudnorm
  m=$(ffmpeg -hide_banner -i "$tmp/mix.mov" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
  get() { echo "$m" | awk -F'"' -v k="$1" '$2==k{print $4}'; }
  ffmpeg -v error -y -i "$tmp/mix.mov" -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(get input_i):measured_TP=$(get input_tp):measured_LRA=$(get input_lra):measured_thresh=$(get input_thresh):offset=$(get target_offset):linear=true,aresample=48000" \
   -c:v copy -c:a aac -b:a 256k "$tmp/master.mp4"
fi
ffmpeg -v error -y -i "$tmp/master.mp4" -c copy -movflags +faststart "$out"
ffmpeg -hide_banner -i "$out" -af ebur128=peak=true -f null - 2>&1 | awk '/Summary/{f=1} f' | grep -E "I:|Peak:" | sed 's/^ */  /'
echo "$out"
