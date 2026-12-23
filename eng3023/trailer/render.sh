#!/bin/sh
# Render all shots (or the ones named) to $OUT; finished frames are kept, so it can be stopped and restarted.
#   PY=/tmp/bvenv/bin/python OUT=/tmp/tr sh render.sh [shot ...]
cd "$(dirname "$0")" || exit 1
PY=${PY:-/tmp/bvenv/bin/python}; OUT=${OUT:-/tmp/tr}
export RESUME=1 RES=${RES:-75}
[ $# -gt 0 ] || set -- emission skin coupling ret slot trace wave smith cable wifi quantum sky product hero
for s in "$@"; do
  case $s in emission|cable|skin) n=8 ;; smith|wifi|wave|sky) n=5 ;; *) n=6 ;; esac
  "$PY" shots.py "$s" -- --render "$OUT/$s" --samples "$n"
done
