#!/usr/bin/env bash
# Small looping clips from the WHOLE source, for looks that show many videos at once (depth3d's card fan).
# Usage: clips.sh <source video> <project dir> [count=11] [seconds=5]
# Writes <project>/clips/c00/f00000.jpg ... (360x640, 30 fps). Starts are spread evenly over the source.
set -eu; SRC="$1"; P="$2"; N="${3:-11}"; LEN="${4:-5}"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC")
for ((k=0; k<N; k++)); do
  SS=$(awk -v d="$DUR" -v l="$LEN" -v k="$k" -v n="$N" 'BEGIN{ s=(d-l-0.5)*k/(n>1?n-1:1); if(s<0)s=0; printf "%.2f", s }')
  D=$(printf "%s/clips/c%02d" "$P" "$k"); mkdir -p "$D"
  ffmpeg -v error -y -threads 4 -ss "$SS" -t "$LEN" -i "$SRC" -vf "fps=30,scale=360:640:force_original_aspect_ratio=increase,crop=360:640" -q:v 4 -start_number 0 "$D/f%05d.jpg"
  echo "clip $k from ${SS}s: $(ls "$D" | wc -l | tr -d ' ') frames"
done
