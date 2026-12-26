#!/bin/bash
# Build one Blender-layer video end to end.
#   build.sh SCRIPT.py OVERLAY_FILE.py OVERLAY_SCENE FADE_START OUT.mp4
# Env: BPY (python with bpy, default /tmp/bvenv/bin/python), WORK (scratch, default /tmp/bl), SAMPLES,
#      RES (3D layer resolution in percent of 1080p, default 100), RENDER_FPS (default 30), RESUME=1 (keep frames already rendered).
set -e
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd)
BPY=${BPY:-/tmp/bvenv/bin/python}; WORK=${WORK:-/tmp/bl}
NAME=$(basename "$1" .py)
mkdir -p "$WORK/$NAME"
"$BPY" "$HERE/$1" -- --project "$WORK/${NAME}_labels.json" > "$WORK/$NAME.log" 2>&1
(cd "$REPO" && LABELS="$WORK" uv run manim -qh --transparent --frame_rate 30 --media_dir "$WORK/media_$NAME" \
   "eng3023/$2" "$3" >> "$WORK/$NAME.log" 2>&1)
"$BPY" "$HERE/$1" -- --render "$WORK/$NAME" ${SAMPLES:+--samples $SAMPLES} >> "$WORK/$NAME.log" 2>&1
OV=$(ls "$WORK"/media_$NAME/videos/*/1080p30/"$3".mov)
"$HERE/composite.sh" "$WORK/$NAME" "$OV" "$5" "$4"
echo "BUILT $5"
