# The Harpers – Serie „Inside Your Body“

Zweites Format auf den Konten `bodyfromtheinside_*` (seit 15.12.2026), gebaut mit HyperFrames (HTML + GSAP).
Regeln und Arbeitsschritte: `playbook/HARPERS-PLAYBOOK.md`. Figuren und Ablauf: `SERIENBIBEL.md`.

Schnellstart:
```
bash harpers/build.sh harpers/episodes/2026-12-15-ep01-nosebleed          # slides.js + timing.js
bash harpers/build.sh harpers/episodes/2026-12-15-ep01-nosebleed render   # output/preview.mp4 (ohne Ton)
python3 harpers/tools/ki_bilder.py harpers/episodes/<folge> [name]         # KI-Bilder (DreamShaper, lokal)
python3 harpers/tools/ton.py harpers/episodes/<folge>                      # Stimmen + Effekte + Cover -> output/video.mp4
```
Folgen: `episodes/2026-12-15-ep01-nosebleed` (Nasenbluten, Vorschau ohne Ton in `output/preview_ohne_ton.mp4`).

Ton testen ohne ElevenLabs (Platzhalter-Stimme, nie posten): einmal die piper-Modelle holen, dann `--test`:
```
mkdir -p harpers/tools/.testvoices && cd harpers/tools/.testvoices
for v in ryan amy; do for e in onnx onnx.json; do curl -sSLfO https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/$v/medium/en_US-$v-medium.$e; done; done
cd - && python3 harpers/tools/ton.py harpers/episodes/<folge> --test --entwurf
```
