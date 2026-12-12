#!/bin/sh
# Builds every TikZ figure into an SVG for the slides.
#   sh figures/build.sh            all lectures
#   sh figures/build.sh lecture1   one lecture
# Needs pdflatex (TeX Live: latex-extra, pictures, science) and pdf2svg.
# Each figures/<lecture>/<name>.tex becomes public/figures/<lecture>/<name>.svg.
set -e
cd "$(dirname "$0")"
OUT=../public/figures
BUILD=build
for dir in ${1:-lecture*}; do
  mkdir -p "$BUILD/$dir" "$OUT/$dir"
  for tex in "$dir"/*.tex; do
    name=$(basename "$tex" .tex)
    TEXINPUTS=".:$(pwd):" pdflatex -interaction=nonstopmode -halt-on-error \
      -output-directory "$BUILD/$dir" "$tex" > "$BUILD/$dir/$name.out" 2>&1 \
      || { echo "FAILED: $tex (see figures/$BUILD/$dir/$name.out)"; tail -20 "$BUILD/$dir/$name.out"; exit 1; }
    pdf2svg "$BUILD/$dir/$name.pdf" "$OUT/$dir/$name.svg"
    echo "built $OUT/$dir/$name.svg"
  done
done
