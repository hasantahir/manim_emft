#!/bin/sh
# Build every ENG3023 handout PDF, then merge them into one course-notes PDF.
# It also builds lectureN-questions.pdf: the same handout without model answers, short answers and solutions.
# Needs: texlive-luatex texlive-latex-extra texlive-pictures texlive-science latexmk (and poppler-utils for pdfunite).
# The University logo is not in this repository. If it is on this computer (../slides/public/assets/UoG_logo_boxed.svg, see
# ../slides/README.md, "Logo"), the first page of each handout shows it. That needs rsvg-convert (librsvg2-bin).
set -e
cd "$(dirname "$0")"
logo=../slides/public/assets/UoG_logo_boxed.svg
rm -f uog-logo.pdf
if [ -f "$logo" ]; then
  if command -v rsvg-convert >/dev/null; then rsvg-convert -f pdf -o uog-logo.pdf "$logo"
  else echo "No logo in the handouts: rsvg-convert is not installed (librsvg2-bin)"; fi
fi
order="lecture1 lecture2 lecture3 lecture4 lecture5 lecture6 tutorial1 lecture7 lecture8 tutorial2 lecture9 lecture10"
# one NAME builds NAME.pdf, one NAME-questions builds it from NAME.tex without the answers
cat > .one.sh <<'EOF'
job=$1; src=${job%-questions}; pre=
[ "$src" = "$job" ] || pre='\def\noanswers{}'
if latexmk -lualatex -interaction=nonstopmode -halt-on-error -jobname="$job" -usepretex="$pre" "$src.tex" >/dev/null 2>&1
then echo "built $job.pdf"; else echo "FAILED $job (see handouts/$job.log)"; exit 1; fi
EOF
trap 'rm -f .one.sh' EXIT
# The first run alone writes the font cache of LuaLaTeX. The others then run in parallel (JOBS=1 for one at a time).
sh .one.sh board-notes
{ for f in $order; do echo "$f"; done; for n in 1 2 3 4 5 6 7 8 9 10; do echo "lecture$n-questions"; done; } |
  xargs -P "${JOBS:-4}" -n 1 sh .one.sh
if command -v pdfunite >/dev/null; then
  set --; for f in $order; do set -- "$@" "$f.pdf"; done
  pdfunite "$@" eng3023-handouts.pdf && echo "merged into eng3023-handouts.pdf"
fi
# Lines that are too long, letters that the font does not have, and references without a target
grep -cE '^Overfull|Missing character|undefined on' lecture*.log tutorial*.log board-notes.log | grep -v ':0$' | sed 's/^/READ THE LOG: /' || true
for f in *.tex; do latexmk -c "$f"; latexmk -c -jobname="${f%.tex}-questions" "$f"; done >/dev/null 2>&1 || true
