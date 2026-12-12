#!/usr/bin/env bash
# Compile TikZ figures to PDF and SVG (SVG is what the Marp slides use).
#   ./figures/build.sh            # every figure
#   ./figures/build.sh coax bc    # only the named figures
# Needs pdflatex (TeX Live) and pdf2svg.
set -euo pipefail
cd "$(dirname "$0")"

if [ "$#" -eq 0 ]; then
  set -- *.tikz
fi

for src in "$@"; do
  name="${src%.tikz}"
  echo "-> ${name}"
  pdflatex -interaction=nonstopmode -halt-on-error "${name}.tikz" > /dev/null
  pdf2svg "${name}.pdf" "${name}.svg"
done
rm -f ./*.aux ./*.log
