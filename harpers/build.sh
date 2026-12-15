#!/bin/bash
# Baut eine Harpers-Folge zum Ansehen/Rendern.
#   bash harpers/build.sh harpers/episodes/<folge>            -> slides.js + timing.js
#   bash harpers/build.sh harpers/episodes/<folge> render     -> zusaetzlich output/preview.mp4 (draft)
#   bash harpers/build.sh harpers/episodes/<folge> final      -> output/video_stumm.mp4 (Qualitaet looks)
#   Fertiges Video MIT Ton + Cover: python3 harpers/tools/ton.py harpers/episodes/<folge>
set -e
H=$(cd "$(dirname "$0")" && pwd); E=$(cd "$1" && pwd)
# Bibliothek in die Folge kopieren (Kopien sind in .gitignore)
for f in chars.js set.js gsap.min.js anton.ttf mont.ttf timing.py package.json; do cp "$H/lib/$f" "$E/"; done
cat "$H/lib/head_part.js" "$E/body_part.js" "$H/lib/tail_part.js" > "$E/slides.js"
node --check "$E/slides.js"
# HyperFrames einmal pro Container installieren
if [ ! -d "$H/lib/node_modules/hyperframes" ]; then (cd "$H/lib" && npm install --no-audit --no-fund); fi
ln -sfn "$H/lib/node_modules" "$E/node_modules"
if [ -f "$E/ton/align.json" ]; then (cd "$E" && python3 timing.py --align ton/align.json); else (cd "$E" && python3 timing.py); fi
mkdir -p "$E/output"
export HYPERFRAMES_TELEMETRY=0
case "$2" in
  render) (cd "$E" && npx hyperframes render -q draft -o output/preview.mp4) ;;
  final)  (cd "$E" && npx hyperframes render -q looks -o output/video_stumm.mp4) ;;
esac
