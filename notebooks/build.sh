#!/bin/sh
# Export every notebook to a WebAssembly page for the Slidev decks.
# Python runs in the browser (Pyodide); no server is needed, but the browser
# needs internet the first time it loads Python (about 10 MB, then cached).
#
# Output (git-ignored, rebuilt on demand):
#   slides/public/notebooks/<name>.html   one page per notebook
#   slides/public/notebooks/assets/       the marimo front end, shared by all
#   slides/public/notebooks/public/       the Blender frames (copied from notebooks/public/)
# The slides embed <name>.html?embed with the <Notebook> component; open the
# same page without ?embed for the full notebook with its notes and exercises.
# Still images for the PDF export live in slides/public/notebooks/posters/ (tracked).
set -e
cd "$(dirname "$0")"
OUT=../slides/public/notebooks
TMP=$(mktemp -d)
mkdir -p "$OUT"
rm -rf "$OUT/assets" "$OUT/public" "$OUT"/*.html
for nb in l[0-9]*_*.py; do
  name="${nb%.py}"
  marimo check "$nb"
  marimo export html-wasm "$nb" -o "$TMP/$name" --mode run --no-show-code > /dev/null
  cp "$TMP/$name/index.html" "$OUT/$name.html"
  [ -d "$OUT/assets" ] || cp -R "$TMP/$name/assets" "$OUT/assets"
  rm -rf "$TMP/$name"
  echo "built $OUT/$name.html"
done
rm -rf "$TMP"
# The 3D pictures are rendered ahead of time in Blender (notebooks/blender/)
# and picked by the notebook from the slider values.
cp -R public "$OUT/public"
echo "copied $(find public -name '*.webp' | wc -l) Blender frames"
