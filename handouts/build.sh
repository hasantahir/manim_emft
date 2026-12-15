#!/bin/sh
# Build every ENG3023 handout PDF, then merge them into one course-notes PDF.
# Needs: texlive-latex-extra texlive-pictures texlive-science latexmk (and poppler-utils for pdfunite).
set -e
cd "$(dirname "$0")"
for f in lecture1 lecture2 lecture3 lecture4 lecture5 lecture6 tutorial1 lecture7 lecture8 tutorial2 lecture9 lecture10; do
  latexmk -pdf -interaction=nonstopmode -halt-on-error "$f.tex" >/dev/null 2>&1 && echo "built $f.pdf"
  set -- "$@" "$f.pdf"
done
if command -v pdfunite >/dev/null; then
  pdfunite "$@" eng3023-handouts.pdf && echo "merged into eng3023-handouts.pdf"
fi
latexmk -c >/dev/null 2>&1 || true
