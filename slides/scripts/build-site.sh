#!/bin/sh
# Build the complete ENG3023 static course portal into slides/dist/:
#   - all 10 lectures and 4 tutorials (each with --base ./); the revision decks are not published yet
#   - the landing page (site/index.html)
#   - printable handouts and animation transcripts (public/handouts/)
set -e
cd "$(dirname "$0")/.."

DECKS="lecture1 lecture2 lecture3 lecture4 lecture5 lecture6 tutorial1 lecture7 tutorial3 lecture8 tutorial2 lecture9 lecture10 tutorial4 tutorial5"
mkdir -p dist

# Live notebooks embedded in T1 and T2 (public/notebooks/*.html, git-ignored).
if command -v marimo > /dev/null; then
  sh ../notebooks/build.sh
else
  echo "warning: marimo not installed; notebook slides will show their still images only" >&2
fi

for d in $DECKS; do
  echo "=== Building $d ==="
  npx slidev build "$d.md" --out "dist/$d" --base ./
done

cp site/index.html dist/index.html
if [ -d public/handouts ]; then
  mkdir -p dist/handouts
  cp -R public/handouts/. dist/handouts/
fi
if [ -d public/assets ]; then
  mkdir -p dist/assets
  cp public/assets/brocade-pattern.png public/assets/UoG_keyline_clear.svg public/assets/motif-block*.png dist/assets/
fi

echo "Built course portal in slides/dist/"
