#!/bin/bash
# usage: shots.sh y1 y2 ...   -> ~/.hermes/cache/scratch/v2/k<y>.png
cd ~/.hermes/cache/scratch/v2
BIN=$(find ~/.cache/ms-playwright/chromium_headless_shell-1254 -type f -name chrome-headless-shell | head -1)
for y in "$@"; do
  timeout 100 "$BIN" --no-sandbox --disable-gpu --hide-scrollbars --window-size=1440,900 --virtual-time-budget=9000 --screenshot=k$y.png "http://localhost:8765/?seek=$y" >/dev/null 2>&1
done
ls k*.png
