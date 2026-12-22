#!/bin/bash
# Composite a Blender 3D layer (white background) under its transparent LaTeX overlay.
#   composite.sh FRAMES_DIR OVERLAY.mov OUT.mp4 FADE_START [FADE_LEN]
# Env RENDER_FPS: frame rate of the 3D layer if it is not 30 (24 is 20% quicker); the video then has this rate.
# Frames rendered below 1080p (RES=75) are enlarged; the LaTeX overlay is always sharp at 1080p.
# The 3D layer fades to white from FADE_START (the overlay fades itself).
set -e
FR=$1; OV=$2; OUT=$3; FS=$4; FL=${5:-1.2}
ffmpeg -v error -y -framerate ${RENDER_FPS:-30} -i "$FR/%04d.png" -i "$OV" -filter_complex \
  "[0:v]format=rgb24,scale=1920:1080:flags=lanczos,fade=t=out:st=${FS}:d=${FL}:color=white[b];[1:v]format=rgba,unpremultiply=inplace=1[o];[b][o]overlay=format=auto:shortest=1,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -crf 18 -preset slow -movflags +faststart "$OUT"
