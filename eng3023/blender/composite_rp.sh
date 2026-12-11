#!/bin/bash
# Composite video 55: Blender frames (white background) under the transparent Manim overlay.
#   $1 Blender frame folder (0000.png ...), $2 overlay .mov, $3 output .mp4
set -e
FR=${1:-/tmp/bl/rp}; OV=${2:-media/videos/l6_overlays/1080p30/RadiationPatternOverlay.mov}; OUT=${3:-RadiationPattern3D.mp4}
FADE_START=$(python3 -c "import sys; sys.path.insert(0, '$(dirname "$0")'); import timeline_rp as T; print(T.FADE_OUT[0])")
ffmpeg -v error -y -framerate 30 -i "$FR/%04d.png" -i "$OV" -filter_complex \
  "[0:v]format=rgb24,fade=t=out:st=${FADE_START}:d=1.2:color=white[b];[b][1:v]overlay=format=auto:shortest=1,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -crf 18 -preset slow -movflags +faststart "$OUT"
