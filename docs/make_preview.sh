#!/usr/bin/env bash
# Turn a rendered scene into the README preview: a sped-up GIF.
#   docs/make_preview.sh <video.mp4> <name> [speed]
# Writes docs/media/<name>.gif.
# Render the scene with -ql first (480p is plenty for a preview).
set -euo pipefail
src="$1"; name="$2"; speed="${3:-2}"
out="$(cd "$(dirname "$0")" && pwd)/media"
mkdir -p "$out"
filters="setpts=PTS/${speed},fps=10,scale=480:-1:flags=lanczos"
ffmpeg -loglevel error -y -i "$src" \
  -vf "${filters},split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" \
  "$out/$name.gif"
echo "$out/$name.gif ($(du -h "$out/$name.gif" | cut -f1))"
