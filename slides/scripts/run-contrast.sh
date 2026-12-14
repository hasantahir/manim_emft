#!/usr/bin/env bash
# Serve a built Slidev deck on a free localhost port and run the WCAG 2.1 AA
# contrast audit against every slide, then stop the temporary server.
#
# Usage:
#   sh slides/scripts/run-contrast.sh lecture1
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SLIDES_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
DECK="${1:-lecture1}"
DIST="$SLIDES_DIR/dist/$DECK"

if [ ! -f "$DIST/index.html" ]; then
  echo "Built deck not found at $DIST — run 'make slides-$DECK' first." >&2
  exit 1
fi

PORT="$(python3 -c 'import socket; s=socket.socket(); s.bind(("127.0.0.1",0)); print(s.getsockname()[1]); s.close()')"

python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$DIST" >/dev/null 2>&1 &
SRV_PID=$!
trap 'kill "$SRV_PID" >/dev/null 2>&1 || true' EXIT

for _ in $(seq 1 30); do
  if python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:$PORT/index.html', timeout=1)" >/dev/null 2>&1; then
    break
  fi
  sleep 0.1
done

if [ -z "${CHROME:-}" ] && [ -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ]; then
  export CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
fi

echo "=== WCAG 2.1 AA contrast audit: $DECK ==="
node "$SCRIPT_DIR/check-contrast.mjs" "http://127.0.0.1:$PORT"
