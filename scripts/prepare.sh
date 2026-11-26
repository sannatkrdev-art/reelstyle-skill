#!/usr/bin/env bash
# Cut the working clip and unpack it.  Usage: prepare.sh <source video> <start seconds> <length seconds> <project dir>
set -eu; SRC="$1"; SS="$2"; LEN="$3"; P="$4"; mkdir -p "$P/bj" "$P/mask/in" "$P/mask/out"
ffmpeg -v error -y -ss "$SS" -t "$LEN" -i "$SRC" -vf "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:v libx264 -crf 14 -preset fast -an "$P/base.mp4"
ffmpeg -v error -y -ss "$SS" -t "$LEN" -i "$SRC" -vn -ac 1 -ar 48000 "$P/voice.wav"; ffmpeg -v error -y -i "$P/voice.wav" -ac 1 -ar 16000 "$P/voice_16k.wav"
ffmpeg -v error -y -i "$P/base.mp4" -q:v 2 -start_number 0 "$P/bj/f%05d.jpg"; ffmpeg -v error -y -i "$P/base.mp4" -start_number 0 "$P/mask/in/f%05d.png"
echo "frames: $(ls "$P/bj" | wc -l | tr -d ' ')"
