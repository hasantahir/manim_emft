#!/bin/sh
# Builds every TikZ figure into an SVG for the slides.
#   sh figures/build.sh            all lectures and tutorials
#   sh figures/build.sh lecture1   one folder
# Needs pdflatex (TeX Live: latex-extra, pictures, science) and pdf2svg. Figures with a rendered
# picture also need python3 with Pillow (flatten_images.py keeps their background clear in the PDF export).
# Each figures/<folder>/<name>.tex becomes public/figures/<folder>/<name>.svg.
set -e
cd "$(dirname "$0")"
OUT=../public/figures
BUILD=build
DIRS="${*:-lecture* tutorial*}"
for dir in $DIRS; do
  [ -d "$dir" ] || continue
  mkdir -p "$BUILD/$dir" "$OUT/$dir"
  for tex in "$dir"/*.tex; do
    [ -f "$tex" ] || continue
    name=$(basename "$tex" .tex)
    TEXINPUTS=".:$(pwd):" pdflatex -interaction=nonstopmode -halt-on-error \
      -output-directory "$BUILD/$dir" "$tex" > "$BUILD/$dir/$name.out" 2>&1 \
      || { echo "FAILED: $tex (see figures/$BUILD/$dir/$name.out)"; tail -20 "$BUILD/$dir/$name.out"; exit 1; }
    if command -v pdf2svg >/dev/null 2>&1; then
      pdf2svg "$BUILD/$dir/$name.pdf" "$OUT/$dir/$name.svg"
    else
      pdftocairo -svg "$BUILD/$dir/$name.pdf" "$OUT/$dir/$name.svg"
    fi
    grep -q "<mask" "$OUT/$dir/$name.svg" && python3 flatten_images.py "$OUT/$dir/$name.svg"
    echo "built $OUT/$dir/$name.svg"
  done
done
