#!/bin/sh
# Build the complete ENG3023 static course portal into slides/dist/:
#   - all 10 lectures and 6 tutorials (each with --base ./); the revision decks are not published yet
#   - the landing page (site/index.html)
#   - printable handouts and animation transcripts (public/handouts/)
set -e
cd "$(dirname "$0")/.."

DECKS="lecture1 lecture2 lecture3 lecture4 lecture5 lecture6 tutorial1 lecture7 tutorial3 lecture8 tutorial2 lecture9 lecture10 tutorial4 tutorial5 tutorial6"
mkdir -p dist

# Live notebooks embedded in L4-L8, T1 and T2. The site keeps one copy in dist/notebooks/
# (about 40 MB) for all decks; without marimo the slides show their still images.
rm -rf dist/notebooks
if command -v marimo > /dev/null; then
  sh ../notebooks/build.sh
  mkdir -p dist/notebooks
  cp -R public/notebooks/*.html public/notebooks/assets public/notebooks/public dist/notebooks/
else
  echo "warning: marimo not installed; notebook slides will show their still images only" >&2
fi

# The speaker notes hold expected results and answers, so they stay out of the public build.
for d in $DECKS; do
  echo "=== Building $d ==="
  VITE_NOTEBOOK_BASE=../notebooks/ npx slidev build "$d.md" --out "dist/$d" --base ./ --without-notes
  rm -rf "dist/$d/notebooks/assets" "dist/$d/notebooks/public"
  rm -f "dist/$d"/notebooks/*.html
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
