#!/usr/bin/env bash
# Render ENG3023 per-block Li brocade covers (1920x1080) and section-divider
# motif tiles using librocade v3.4.0 (hasantahir/LiBrocade@artisan-feedback).
#
# Usage:
#   LIBROCADE_DIR=/path/to/LiBrocade bash slides/brocade/build-librocade.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$(cd "$HERE/../public/assets" && pwd)"
BUILD="$HERE/build"
LIBROCADE_DIR="${LIBROCADE_DIR:-}"

if [ -z "$LIBROCADE_DIR" ]; then
  echo "Set LIBROCADE_DIR to a local checkout of https://github.com/hasantahir/LiBrocade (branch artisan-feedback)." >&2
  exit 1
fi

mkdir -p "$BUILD"
cd "$BUILD"
TEXINPUTS=".:$LIBROCADE_DIR:$HERE:" LUAINPUTS=".:$LIBROCADE_DIR:" \
  lualatex -interaction=nonstopmode -halt-on-error "$HERE/eng3023-brocade.tex" > "$BUILD/build.log" 2>&1 \
  || { echo "FAILED (see $BUILD/build.log)"; tail -n 25 "$BUILD/build.log"; exit 1; }

for b in 1 2 3 4 5 6; do
  pdftoppm -png -scale-to-x 1920 -scale-to-y 1080 -f "$b" -l "$b" -singlefile eng3023-brocade.pdf "$OUT/brocade-block$b"
done
cp "$OUT/brocade-block6.png" "$OUT/brocade-title.png"

pdftoppm -png -scale-to-x 1920 -scale-to-y 1080 -f 7 -l 7 -singlefile eng3023-brocade.pdf "$OUT/brocade-break"
pdftoppm -png -scale-to-x 1920 -scale-to-y 1080 -f 8 -l 8 -singlefile eng3023-brocade.pdf "$OUT/brocade-pattern"

for b in 1 2 3 4 5 6; do
  p=$((b + 8))
  pdftoppm -png -r 240 -f "$p" -l "$p" -singlefile eng3023-brocade.pdf "$OUT/motif-block$b"
done

# Trim any 1–12 px white standalone-page margin from the woven navy motif tiles.
python3 - "$OUT" <<'PY'
import glob, os, sys
from PIL import Image

out = sys.argv[1]
for path in sorted(glob.glob(os.path.join(out, 'motif-block*.png'))):
    im = Image.open(path).convert('RGB')
    w, h = im.size
    px = im.load()
    def is_white_col(x):
        return all(px[x, y][0] > 245 and px[x, y][1] > 245 and px[x, y][2] > 245 for y in range(0, h, 4))
    def is_white_row(y):
        return all(px[x, y][0] > 245 and px[x, y][1] > 245 and px[x, y][2] > 245 for x in range(0, w, 4))
    x0 = 0
    while x0 < w - 1 and is_white_col(x0): x0 += 1
    x1 = w
    while x1 > x0 + 1 and is_white_col(x1 - 1): x1 -= 1
    y0 = 0
    while y0 < h - 1 and is_white_row(y0): y0 += 1
    y1 = h
    while y1 > y0 + 1 and is_white_row(y1 - 1): y1 -= 1
    # Inset 1 px past any antialiased edge
    im.crop((min(x0 + 1, x1 - 1), min(y0 + 1, y1 - 1), max(x1 - 1, x0 + 2), max(y1 - 1, y0 + 2))).save(path)
PY

ls -lh "$OUT"/brocade-*.png "$OUT"/motif-block*.png
