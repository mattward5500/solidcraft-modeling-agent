#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
CLI=${SOLIDCRAFT_CLI:-solidcraft-cli}
python3 scripts/generate.py
for model in rear-io-plate electronics-tray electronics-lid; do
  d="library/$model"
  "$CLI" run "$d/build.json" --param-check strict --save "$d/design.sc" \
    --out "$d/part.step" --out "$d/part.3mf" --json-out "$d/measurements.json" --quiet
  "$CLI" snapshot "$d/design.sc" --out "$d/preview.png" --width 1000 --height 750 --no-grid --no-axes
done
"$CLI" snapshot library/electronics-lid/design.sc --view bottom \
  --out library/electronics-lid/underside.png --width 1000 --height 750 --no-grid --no-axes
