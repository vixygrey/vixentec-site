#!/usr/bin/env bash
# Render scripts/og/og.html to site/og.png (1200×630, tasks T1.4) with
# headless Chrome. Re-run after changing the headline or the palette.
set -euo pipefail

root="$(git rev-parse --show-toplevel)"
chrome="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[[ -x "$chrome" ]] || { echo "build-og: set CHROME to a Chrome or Chromium binary." >&2; exit 1; }

"$chrome" --headless=new --disable-gpu --hide-scrollbars --no-first-run \
  --force-device-scale-factor=1 --window-size=1200,630 \
  --allow-file-access-from-files --virtual-time-budget=3000 \
  --screenshot="$root/site/og.png" "file://$root/scripts/og/og.html" 2>/dev/null

echo "build-og: wrote site/og.png"
