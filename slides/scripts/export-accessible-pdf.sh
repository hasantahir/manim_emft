#!/bin/sh
# Builds a lecture PDF for Moodle: tagged, with bookmarks, language, title and
# artifacts, then checks it.   sh scripts/export-accessible-pdf.sh lecture1
# Output: lecture1.pdf. Needs python3 with pikepdf. Set CHROME to use another Chromium.
set -e
cd "$(dirname "$0")/.."
L=${1:-lecture1}
CHROME_ARG=""
[ -n "$CHROME" ] && CHROME_ARG="--executable-path $CHROME"
node scripts/patch-slidev-export.mjs
npx slidev export "$L.md" $CHROME_ARG --with-toc --output "$L-raw.pdf" --timeout 90000
python3 scripts/postprocess-pdf.py "$L-raw.pdf" "$L.pdf"
rm -f "$L-raw.pdf"
python3 scripts/check-pdf-accessibility.py "$L.pdf"
