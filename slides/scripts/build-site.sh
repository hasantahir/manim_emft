#!/bin/sh
# Build the complete ENG3023 static course portal into slides/dist/:
#   - all 10 lectures and 6 tutorials (each with --base ./); the revision decks are not published yet
#   - the landing page (site/index.html)
#   - printable handouts, and the page with all videos and their transcripts (public/handouts/)
#   - one copy of the lecture videos for all decks (dist/videos/)
set -e
cd "$(dirname "$0")/.."

DECKS="lecture1 lecture2 lecture3 lecture4 lecture5 lecture6 tutorial1 lecture7 tutorial3 lecture8 tutorial2 lecture9 lecture10 tutorial4 tutorial5 tutorial6"
mkdir -p dist

# The site is not on a University server, so it must not show the University logo.
export VITE_UOG_LOGO=0

# Live notebooks embedded in L4-L8, T1 and T2. The site keeps one copy in dist/notebooks/
# (about 40 MB) for all decks. If the export fails, the slides show their still images
# and the rest of the site is still built.
rm -rf dist/notebooks
if command -v marimo > /dev/null && sh ../notebooks/build.sh; then
  mkdir -p dist/notebooks
  cp -R public/notebooks/*.html public/notebooks/assets public/notebooks/public dist/notebooks/
else
  echo "::warning::Notebook export failed (it needs marimo and uv). The notebook slides show still images only."
fi

# Lecture videos: the MP4s are not on main. GitHub checks out the branch course-videos into ../course-videos;
# on your own machine the files in public/videos/ are used. Without MP4s the slides show their still images.
rm -rf dist/videos
mkdir -p dist/videos
cp -R public/videos/. dist/videos/
if [ -d ../course-videos/videos ]; then cp -R ../course-videos/videos/. dist/videos/; fi
rm -rf dist/videos/external # third-party clips for the lecture room only
n=$(find dist/videos -name '*.mp4' | wc -l | tr -d ' ')
if [ "$n" -gt 0 ]; then
  echo "$n lecture videos in dist/videos/"
  export VITE_VIDEO_BASE_URL="${VITE_VIDEO_BASE_URL:-../videos}"
else
  echo "::warning::No lecture videos found (branch course-videos). The slides show still images only."
fi

# The speaker notes hold expected results and answers, so they stay out of the public build.
for d in $DECKS; do
  echo "=== Building $d ==="
  VITE_NOTEBOOK_BASE=../notebooks/ npx slidev build "$d.md" --out "dist/$d" --base ./ --without-notes
  rm -rf "dist/$d/notebooks/assets" "dist/$d/notebooks/public"
  rm -f "dist/$d"/notebooks/*.html
  rm -rf "dist/$d/videos/external"
  rm -f "dist/$d"/assets/UoG_*
  find "dist/$d/videos" -name '*.mp4' -delete
  python3 scripts/prune_media.py "dist/$d"
done

cp site/index.html dist/index.html
if [ -d public/handouts ]; then
  mkdir -p dist/handouts
  cp -R public/handouts/. dist/handouts/
fi
if [ -d public/assets ]; then
  mkdir -p dist/assets
  cp public/assets/brocade-pattern.png public/assets/motif-block*.png dist/assets/
fi

echo "Built course portal in slides/dist/"
