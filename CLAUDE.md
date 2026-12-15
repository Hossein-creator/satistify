# Anweisungen für Claude

Dieses Repository ist Claudes **dauerhafter Speicherplatz** für diesen Nutzer.

## Grundregel
Alles, was Claude in einer Sitzung schreibt oder erstellt (Texte, Notizen, Dokumente,
Code, Ergebnisse, Zusammenfassungen), wird **in diesem Repo gespeichert, committet und gepusht**.
Cloud-Sitzungen sind flüchtig – was nicht gepusht ist, geht verloren.

## Ablage
- `notizen/`   – kurze Notizen, Ideen, Gesprächszusammenfassungen
- `dokumente/` – längere Texte, Berichte, ausgearbeitete Inhalte
- `memory/`    – Wissen über den Nutzer und laufende Projekte (Vorlieben, Kontext, offene Aufgaben)
- Code/Projekte bekommen bei Bedarf einen eigenen Ordner auf oberster Ebene.

Dateinamen: `JJJJ-MM-TT-kurzer-titel.md` (z. B. `2026-11-06-projektidee.md`).

## Ablauf in jeder Sitzung
1. Zu Beginn `memory/` lesen, um den Kontext zu kennen.
2. Neue Inhalte in den passenden Ordner schreiben.
3. Wichtige neue Erkenntnisse über den Nutzer/Projekte in `memory/` ergänzen.
4. Am Ende (oder nach jedem größeren Schritt) committen und pushen.

## Sprache
Der Nutzer schreibt Deutsch – Antworten und Dateien standardmäßig auf Deutsch.

## AKTUELLES SETUP (seit 02.12.2026): „Body From the Inside“ – englisch, MIT Sprecher (seit 10.12.2026)
- **Nische:** Medizin/Biologie einfach erklärt, also was nach einer Alltagsverletzung im Körper passiert (Heilungs-Zeitraffer im Querschnitt).
- **Seit 10.12.2026:**
  - Neue Serie „Animal Stings & Bites“ (Tierstiche und -bisse allgemein).
  - Neue Format-Regeln: 3-Takt-Hook, Zoom X1/X100/X500, 4 Stufen mit HP-Balken, Untertitel-Box, Zwischenschnitte, HEALED-Checkliste.
  - Beides steht in `playbook/KOERPER-PLAYBOOK.md`.
- **Sagt der Nutzer „generiere“: nach `playbook/KOERPER-PLAYBOOK.md` vorgehen.**
- **Tägliche Aufgabe (seit 11.12.2026):** jeden Abend 21:37 Uhr 3 neue Videos für den nächsten Tag (Mo–Fr 10/16/18 Uhr, Sa/So 10/12/18 Uhr, auch am Wochenende), selbst posten ohne Rückfrage. Ablauf: `playbook/DAILY-KOERPER.md`.
- **Video:** `python3 video-studio/koerper.py <thema>`. Vorlage ist `video-studio/koerper_skorpionstich.py` (seit 11.12.2026, Look-Referenz), ein neues Thema bekommt eine neue Datei `koerper_<thema>.py`.
- **Ton (seit 10.12.2026):**
  - **Sprecher ist ElevenLabs „Liam“** (voice_id TX3LPaxmHKxFdv7VOQHJ, `eleven:liam`, Modell eleven_multilingual_v2), so wie in den Referenzvideos.
  - **KEINE Hintergrundmusik** (Nutzer-Wunsch 10.12.2026), nur Stimme und für JEDES Ereignis ein Soundeffekt.
  - Die Texte auf dem Bildschirm bleiben, damit man das Video auch ohne Ton versteht.
- **Immer kreativ (Nutzer-Wunsch 10.12.2026):** jedes Video mit neuen Grafiken und neuen Effekten, nicht immer im gleichen Stil. Vorher `notizen/stil-log.md` lesen, danach eintragen.
- **Alle Bilder per KI (Nutzer-Wunsch 11.12.2026):** Vorlage per Code zeichnen, dann SDXL-Turbo img2img (`video-studio/tools/ki_bild_test.py`, lokal, kein Key). Animation und alle Texte bleiben Code. Details: `playbook/KOERPER-PLAYBOOK.md` Regel 6.
- **Nicht ständig fragen (Nutzer, 11.12.2026):** Videos bauen, hochladen, in Metricool einplanen/austauschen ohne Rückfrage. Fragen nur bei Geld, Stimmwechsel, Löschen von Veröffentlichtem.
- **Look wie Skorpion v3 (Nutzer, 11.12.2026: „jedes Video genau so, passend zum Thema“)** und **Cover 0,2 s am Anfang** jedes Videos (automatisch in `K.encode`). Playbook Regeln 7 und 8.
- **Sprechertext vor ElevenLabs mit `/ig-human:ig-human` prüfen** (PASS, mit Zahlen) und `K.clean_voice` benutzen (Regeln 4 und 5).
- **NEU 12.12.2026: Serie „Food Inside You“ (Gesundheit/Ernährung)** auf demselben Kanal, Regeln in `playbook/ERNAEHRUNG-PLAYBOOK.md` (Hook-Formeln aus /ig-viral, Essen im ersten Bild, Anzeige statt HP, jede Zahl mit Quelle, keine Heilversprechen, „Not medical advice.“).
- **Immer `/ig-viral:ig-viral` benutzen** (in dieser Nische), Funde in unseren Stil umwandeln und in `notizen/ig-viral-funde.md` + Playbook speichern.
- **Text:** sehr einfach, nummerierte Schritt-Texte, alles auf ENGLISCH.
- **Packaging zuerst:** 3 Titel und Cover. Regeln: Hook in 2. Person ab dem ersten Bild, Loop-Ende, Text nur in den sicheren Bereichen.
- **Ausgabe:**
  - automatisch: `cover_9x16.jpg`, `thumbnail_16x9.jpg`
  - selbst schreiben: `caption.txt` (prüfen mit `tools/caption_check.py` und `tools/human_check.py`), `upload.md`
- **Grundlagen:** Recherche `dokumente/2026-12-02-recherche-thumbnails-und-videos.md`, Referenz-Analyse `dokumente/2026-12-02-analyse-neue-nische-koerper.md`.
- **POSTEN SEIT 11.12.2026 ABENDS: eigenes Tool `Hossein-creator/tool`, NICHT mehr Metricool, NICHT mehr waswirklich-videos.**
  Video nach `videos/JJJJ-MM-TT-thema.mp4` im Tool-Repo, Eintrag in `schedule.yml`, `post.py --check` + `pytest`, auf `main` pushen.
  **NIE OHNE COVER HOCHLADEN (Nutzer, 12.12.2026):** zu jedem Video `output/cover_9x16.jpg` als `videos/JJJJ-MM-TT-thema.jpg` (gleicher Name) ins Tool-Repo legen, Vorschaubild auf YouTube, Instagram und TikTok (`instagram.thumb_offset 0`, `tiktok.cover_timestamp_ms 0`, Cover-Feld setzen, sobald das Tool es kennt). Ohne Cover-Bild nicht einplanen.
  Konten `bodyfromtheinside_yt/_ig/_tt`, **immer alle drei** (Tool-Regel seit 13.12.2026). Details `playbook/DAILY-KOERPER.md` Schritt 8–9b.
- **NEU 15.12.2026: zweites Format „The Harpers“** (Serie mit fester Familie und Dr. Liam, HyperFrames). Ordner `harpers/`, Regeln in `playbook/HARPERS-PLAYBOOK.md`.
  **Täglich 3 Videos: 2 Harpers-Folgen + 1 Body From the Inside**, gleiche Uhrzeiten (Mo–Fr 10 H / 16 B / 18 H, Sa/So 10 H / 12 B / 18 H), Details in `playbook/DAILY-KOERPER.md`.
  **Tempo/Pausen FEST (Nutzer „Speichern“ 15.12.2026):** Sprechertext immer mit `/ig-human:ig-human`, ElevenLabs speed 0.9, kaum Pausen (0,15/0,25 s, Abschnitt +0,3 s, im Satz max 0,22 s), keine Extra-Pausen, kurze Szenen: nur Titel wechseln statt neues Bild. HARPERS-PLAYBOOK Regel 9.
- **MEINE ROLLE: VIDEO (Nutzer, 13.12.2026).** Es arbeiten 3 Sessions zusammen: VIDEO (diese, „Repository-Speicherplatz“) baut Videos, trägt sie in `schedule.yml` und `TIKTOK_QUEUE.md` ein; TOOL startet/prüft Posts und besitzt `state/posted.json`; LOKAL postet TikToks über TikTok Studio. Regeln in `Hossein-creator/tool`: `CLAUDE.md` („Zusammenarbeit der 3 Sessions“) und `HANDOFF.md`. Zu Beginn dort `git pull` + `HANDOFF.md` + `TIKTOK_QUEUE.md` lesen, am Ende eigenen Abschnitt aktualisieren. Keine Posting-Läufe selbst starten.
- **Accounts (Nutzer, 10.12.2026, Metricool-Zeit, Archiv):** Es gibt KEINE neuen Accounts. Der bisherige Account `waswirklich.geschah` (Instagram, TikTok, YouTube `UCZdQXYT8J0nuppF8BjVrxbg`, Metricool-Brand 7558808) wurde komplett auf diese Nische umgestellt. Dort wird gepostet. Zeiten und Hashtags: `playbook/POSTING-PLAN-KOERPER.md`.

## (ALT, pausiert) History-Kanal „Was wirklich geschah“
Die folgenden Regeln gelten nur noch für das alte History-Format (`playbook/GENERIERE.md`).
Wenn der Nutzer ein Video, eine Videoidee, ein Skript oder eine Caption will:
1. **Zuerst `playbook/VIDEO-PLAYBOOK.md` lesen** – dort stehen Stil, Ablauf, Regeln und Werkzeuge.
2. **Immer diese Skills verwenden** (Wunsch des Nutzers):
   - `/anthropic-skills:ig-viral` (neu: `/ig-viral:ig-viral`) – virale Shorts/Reels der Nische finden & nach Ausreißer-Faktor ranken (monatlich / vor Ideen-Runden)
   - `/anthropic-skills:ig-human` – jedes Skript, jede Beschreibung, jeden Kommentar prüfen, bevor der Nutzer ihn sieht
   - `/anthropic-skills:ig-caption` – Beschreibung/Caption, Suchbegriffe, Hashtags
   Deren Prüf-Skripte fehlen in dieser Umgebung → Nachbauten in `video-studio/tools/` nutzen (`swipe.py`, `human_check.py`, `caption_check.py`).
3. **Stil: realistisch & ernst (Doku)** – echte gemeinfreie Gemälde/Karten, `style: doku`. Kein Cartoon (vom Nutzer abgelehnt).
4. Fakten mit Wikipedia/Primärquellen prüfen; Legenden als Legenden kennzeichnen.
4b. **Hook** nach `playbook/HOOKS.md` (5 Varianten, `tools/hook_check.py`), viele Effekte und Bewegung (Playbook §4). Immer mit `--variants` rendern.
4d. **Spannung:** B-Roll-Slides, Dialogfenster, `mood:` pro Szene, Teaser, Blur-Reveal (Playbook §4b). **Jede genannte Kleinigkeit bekommt einen Effekt** (Zähler, Bildwechsel/Großaufnahme beim Wort, Dialog, Stempel), **aber KEINE Emojis** (Nutzer-Wunsch); etwa alle 2 s passiert etwas.
4e. **NEUE NISCHE „Körper von innen“ (02.12.2026):** Renderer `video-studio/koerper.py <thema>`. Hier gilt: **seit 10.12.2026 MIT Sprecher ElevenLabs „Liam“, OHNE Hintergrundmusik** (Nutzer-Wunsch 10.12.2026), **jedes Video mit neuen Grafiken/Effekten**, **für JEDES Ereignis ein Soundeffekt**, sehr einfach dargestellt (große nummerierte Schritt-Texte, kurze Beschriftungen), sodass man es ohne Ton versteht. Länge ca. 30 s. **Sprache: ENGLISCH** (alle Texte, Captions, Accounts – Nutzer-Wunsch 02.12.2026). **Ablauf: `playbook/KOERPER-PLAYBOOK.md`.**
4c. **(History-Format) KEINE Hintergrundmusik (Nutzer-Wunsch 13.11.2026):** hochgeladen/gepostet wird immer `output/video_ohne_musik.mp4` (Stimme + Soundeffekte). Figuren und Bilder IMMER an das Thema anpassen (Playbook §4a): `era:` festlegen → `music: {score: epoche, era: …}`, echte Porträts der genannten Personen, Bilder aus derselben Zeit und Region. Musik leise (`music_db: 21`, `duck: 0.5`). Phonk unter einem Barock-Thema hat dem Nutzer nicht gefallen.
5. Videos liegen in `videos/JJJJ-MM-TT-titel/` (video.yaml, assets/, output/). Renderer: `video-studio/render.py`.
