# The Harpers – Serie „Inside Your Body“

Zweites Format auf den Konten `bodyfromtheinside_*` (seit 15.12.2026), gebaut mit HyperFrames (HTML + GSAP).
Regeln und Arbeitsschritte: `playbook/HARPERS-PLAYBOOK.md`. Figuren und Ablauf: `SERIENBIBEL.md`.

Schnellstart:
```
bash harpers/build.sh harpers/episodes/2026-12-15-ep01-nosebleed          # slides.js + timing.js
bash harpers/build.sh harpers/episodes/2026-12-15-ep01-nosebleed render   # output/preview.mp4 (ohne Ton)
python3 harpers/tools/ki_bilder.py harpers/episodes/<folge> [name]         # KI-Bilder (DreamShaper, lokal)
```
Folgen: `episodes/2026-12-15-ep01-nosebleed` (Nasenbluten, Vorschau ohne Ton in `output/preview_ohne_ton.mp4`).
