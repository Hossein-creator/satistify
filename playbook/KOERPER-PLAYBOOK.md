# Playbook „Body From the Inside“ (englisch, ohne Sprecher)

Rendern: `python3 video-studio/koerper.py <thema>` (Thema-Datei `video-studio/koerper_<thema>.py`, Vorlage: `koerper_papierschnitt.py`).
`--preview` erzeugt Standbilder, Cover und Glance-Test.

## Reihenfolge pro Video (Verpackung zuerst)
1. Thema wählen: eine Alltagsverletzung oder Körperreaktion.
2. **Zuerst 3 Titel + Cover-Idee**:
   - 2. Person („your“)
   - Cover-Text max. 4 Wörter
   - Neugier „was passiert als Nächstes?“
3. Fakten prüfen: Ablauf und Zeiten anhand von Fachquellen.
4. 8–9 Schritte, **jeder Schritt-Text max. ca. 30 Zeichen**, einfache Wörter (Niveau 12 Jahre).
5. Zu jedem sichtbaren Ereignis ein Soundeffekt. Musik: `music_loop`, kein Sprecher.
6. Aufbau:
   - Hook mitten in der Handlung (erstes Bild!)
   - Zoom in den Querschnitt
   - SLOW MO, dann Zeitraffer-Zähler
   - Schritte
   - HEALED
   - Frage an die Zuschauer
   - Loop zurück zum ersten Bild
7. Text nur in den sicheren Bereichen:
   - y 290–1520
   - x 60–880
   - Schritt-Text oben, Beschriftungen mittig
8. Länge 25–35 s, bei komplexen Themen bis 40 s.
9. Ausgabe:
   - `video.mp4`
   - `cover_9x16.jpg` (Shorts/Reels/TikTok)
   - `thumbnail_16x9.jpg`
   - `caption.txt`, mit `tools/caption_check.py` und `tools/human_check.py` prüfen
   - `upload.md`
10. Nach dem Posten: Klickrate, Wiedergabedauer und Prozentsatz in Metricool prüfen. Bei langen Videos 3 Thumbnails per Test & Compare testen.

Recherche dazu: `dokumente/2026-12-02-recherche-thumbnails-und-videos.md`.

## „generiere“ – Schritt für Schritt
1. `memory/nutzer.md` lesen. Bereits gemachte Themen stehen in `videos/*-en/`.
2. Neues Thema wählen und **3 Titel + Cover-Text** schreiben.
3. `video-studio/koerper_papierschnitt.py` nach `koerper_<thema>.py` kopieren und anpassen:
   - Gewebe/Szene
   - SEGS (Schritt-Texte)
   - LABELS
   - COUNTER
   - Soundeffekte
   - **`META` (eigene Titel + Thumbnail-Texte für JEDES Video):**
     - 3 neue Titel
     - `cover_top` (1–2 Wörter, weiß)
     - `cover_main` (1–2 Wörter, weiß auf rotem Band)
     - `badge` (z. B. Zeitspanne)
     - `make_covers` liefert Querschnitt und Außenansicht für die Lupe.
     - Doppelte Titel/Cover-Texte bricht `write_meta` automatisch ab.
   - OUT_DIR `videos/JJJJ-MM-TT-<thema>-en`
4. `python3 video-studio/koerper.py <thema> --preview` ausführen und Standbilder, Cover und Glance-Test prüfen.
5. Video rendern und prüfen: Lautstärke um -14 dB, keine Stille, Loop (erstes Bild = letztes Bild).
6. Komprimieren (crf 24, maxrate 3M), `caption.txt` + `upload.md` schreiben und prüfen.
7. Committen, pushen, dem Nutzer schicken. Posten über Metricool erst, wenn die neuen Accounts verbunden sind.

## Thumbnail-Design (Nutzer-Wunsch 02.12.2026: mehr ROT)
- Jedes Video bekommt ein **eigenes** Thumbnail und **eigene** Titel. Wiederholungen sind verboten, die Prüfung läuft über `meta.json`.
- **Rot-Look** (`K.make_thumbnails`):
  - Bild rot eingefärbt, dunkelrote Vignette und dunkelroter Verlauf oben
  - Haupt-Stichwort weiß auf **leuchtend rotem Band** (leicht schräg)
  - Badge mit rotem Rand
  - Lupe mit Außenansicht, rot-weißer Ring und Pfeil
- 16:9-Thumbnail: dunkelroter Hintergrund, Text links, Motiv rechts, Lupe unten rechts.
- **Thumbnail im Video:** Das Cover 9:16 wird automatisch als **letzte 3 Bilder (~0,1 s)** ans Video gehängt (`K.COVER_TAIL_FRAMES`). Beim Hochladen dieses letzte Bild als Cover auswählen, wenn kein eigenes Cover hochgeladen werden kann.
