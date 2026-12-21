#!/bin/sh
# Export every notebook to a self-contained WebAssembly page (Python runs in the
# browser via Pyodide; no server, but the browser needs internet on first load).
# Output: dist/<name>/index.html. Serve over HTTP (not file://), e.g. GitHub Pages
# or `python -m http.server -d dist`.
set -e
cd "$(dirname "$0")"
for nb in l*.py t*.py; do
  [ -f "$nb" ] || continue
  name="${nb%.py}"
  marimo check "$nb"
  marimo export html-wasm "$nb" -o "dist/$name" --mode run --no-show-code
done
