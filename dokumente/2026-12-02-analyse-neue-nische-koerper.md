# Analyse Referenzvideos (02.12.2026) – neue Nische „Körper von innen“

## Was die 5 Referenzvideos sind
- Themen: Blase am Fuß, Bluterguss unter dem Fingernagel (Hammer), gestoßener Zeh, Nasenbluten (Ball), Holzsplitter.
- **Nische:** Medizin- und Biologie-Erklärvideos. Genauer: „Was in deinem Körper nach einer Alltagsverletzung passiert“, also ein Heilungs-Zeitraffer im Querschnitt (Body Healing Timelapse, Anatomie-Animation).
- **Content-Formel (immer gleich, 25–28 s):**
  1. Makro-Aufnahme: Verletzung im Alltag mit Aufprall-Strahlen, Punktkreis und rotem Fleck.
  2. Zielrahmen um die Stelle, Zoom, Glitch-Übergang in den Gewebe-Querschnitt.
  3. Zuerst ▶ SLOW (Zeitlupe), dann ▶▶ Zeitraffer-Zähler oben links (SEK → MIN → STD → DAY → WEEK).
  4. Pro Schritt eine Beschriftung mit Linie und Schreibmaschinen-Text: Zeile 1 weiß, Zeile 2 gelb.
     Reihenfolge: Gewebe → Riss → Blut → Plättchen → Fibrin → Fresszellen → neue Zellen.
  5. Ende: zurück zur Makro-Aufnahme mit „HEALED“, nahtlose Schleife.
- **Look:** Pixel-Art auf dunklem Hintergrund mit Raster, Pixel-Schrift.
- **Ton:** kein Sprecher, nur Musik und Soundeffekte, kurze Laufzeit (Wiederholungen).

## Unsere verbesserte Version
- **Realistischer:** weich schattierte Gewebeschichten statt Pixel. Die Schichten sind Hornschicht, Oberhaut mit Zellkernen, Lederhaut mit Kollagenfasern, Kapillarschlingen, Gefäße mit fließenden roten Blutkörperchen, Nerv und Fettgewebe. Alles ist per Code gezeichnet, es gibt keine KI-Bilder.
- **Spannender und anschaulicher:**
  - deutscher Sprecher (Piper „thorsten-tief“) und Untertitel
  - Hook-Titel
  - Nerv-Impulse beim Schmerz
  - Blutstropfen, Kruste, Fresszellen, die Bakterien fressen
  - Kamera-Zoom pro Phase und Soundeffekte pro Ereignis
  - **keine Hintergrundmusik** (Nutzer-Regel)
- **Renderer:**
  - `python3 video-studio/koerper.py papierschnitt`
  - Engine: `video-studio/koerper.py`
  - Thema: `video-studio/koerper_<thema>.py`
- **Testvideo:** `videos/2026-12-02-test-papierschnitt/` (41 s).

## Offene Fragen an den Nutzer
- Neuer Account oder den Kanal „Was wirklich geschah“ umbenennen? Die Nische passt nicht mehr zu History.
- Länge: eher 25–30 s wie die Referenz oder 40 s mit Sprecher?
