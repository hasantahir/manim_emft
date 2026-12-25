#!/bin/sh
# Build every ENG3023 handout PDF, then merge them into one course-notes PDF.
# It also builds lectureN-questions.pdf: the same handout without model answers, short answers and solutions.
# Needs: texlive-latex-extra texlive-pictures texlive-science latexmk (and poppler-utils for pdfunite).
set -e
cd "$(dirname "$0")"
for f in lecture1 lecture2 lecture3 lecture4 lecture5 lecture6 tutorial1 lecture7 lecture8 tutorial2 lecture9 lecture10; do
  latexmk -pdf -interaction=nonstopmode -halt-on-error "$f.tex" >/dev/null 2>&1 && echo "built $f.pdf"
  set -- "$@" "$f.pdf"
done
for n in 1 2 3 4 5 6 7 8 9 10; do
  latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname="lecture$n-questions" \
    -usepretex='\def\noanswers{}' "lecture$n.tex" >/dev/null 2>&1 && echo "built lecture$n-questions.pdf"
done
latexmk -pdf -interaction=nonstopmode -halt-on-error board-notes.tex >/dev/null 2>&1 && echo "built board-notes.pdf"
if command -v pdfunite >/dev/null; then
  pdfunite "$@" eng3023-handouts.pdf && echo "merged into eng3023-handouts.pdf"
fi
latexmk -c >/dev/null 2>&1 || true
