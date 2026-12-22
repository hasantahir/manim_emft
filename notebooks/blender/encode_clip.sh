#!/bin/sh
# Encode a folder of WebP frames (f000.webp ...) into a looping slide clip and its poster.
#   sh encode_clip.sh FRAMES_DIR OUT.mp4 [FPS]
# The poster (first frame) is written next to the clip as OUT.webp (used by <Loop3D>) and as
# posters/NAME.jpg (used by the video layout), for the PDF export.
set -e
DIR=$1; OUT=$2; FPS=${3:-24}
mkdir -p "$(dirname "$OUT")"
ffmpeg -y -loglevel error -framerate "$FPS" -pattern_type glob -i "$DIR/f*.webp" \
  -vf "pad=ceil(iw/2)*2:ceil(ih/2)*2:color=white,format=yuv420p" -c:v libx264 -crf 20 -preset slow \
  -movflags +faststart -an "$OUT"
cp "$DIR/f000.webp" "${OUT%.mp4}.webp"
mkdir -p "$(dirname "$OUT")/posters"
ffmpeg -y -loglevel error -i "$DIR/f000.webp" -q:v 3 "$(dirname "$OUT")/posters/$(basename "${OUT%.mp4}").jpg"
echo "wrote $OUT ($(du -h "$OUT" | cut -f1))"
