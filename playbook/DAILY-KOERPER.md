# Tägliche Aufgabe „Body From the Inside“: 3 Videos pro Tag

Stand: 15.12.2026 (NEU: 2 Harpers-Folgen + 1 Body-Video pro Tag). Seit 11.12.2026 abends Posting über eigenes Tool statt Metricool. Nutzer-Wunsch ab heute. Ersetzt die alte History-Aufgabe (`DAILY.md`, nur noch Archiv).

## NEU seit 15.12.2026 (Nutzer): Mischung pro Tag
- **Jeden Tag 3 Videos, gleicher Plan und gleiche Uhrzeiten:**
  - **2 Folgen „The Harpers“** (Serie, `playbook/HARPERS-PLAYBOOK.md`, Ordner `harpers/`)
  - **1 Video „Body From the Inside“** (Einzelvideo wie bisher, `KOERPER-PLAYBOOK.md`, `koerper.py`)
- Slots: Mo–Fr 10:00 Harpers, 16:00 Body, 18:00 Harpers. Sa/So 10:00 Harpers, 12:00 Body, 18:00 Harpers.
- Die „Themen-Mischung pro Tag“ unten (Stich, Verletzung, Reaktion) gilt jetzt für alle 3 zusammen.
  Kein Thema doppelt über beide Formate (`videos/*-en/` und `harpers/episodes/` prüfen).
- ElevenLabs: Eine Harpers-Folge braucht ca. 1100 Zeichen. Pro Tag sind das ca. 2750 Zeichen, im Monat ca. 85.000 Zeichen.
  Reicht das Guthaben nicht für alles, gilt diese Reihenfolge: 1 Harpers, dann das Body-Video, dann die 2. Harpers-Folge. Den Rest melden.
- Familienstimmen sind seit 15.12.2026 vom Nutzer bestätigt (Zoe = Jessica, Max = Will, Dad = Chris, Mom = Sarah, `harpers/lib/stimmen.json`).

## Entscheidungen des Nutzers (11.12.2026)
- **Jeden Tag 3 verschiedene Videos** in der Nische „Body From the Inside“ (englisch, Liam, keine Musik).
- **Selbst posten, NICHT nachfragen.** Die Aufgabe läuft abends um 21:37 Uhr (Berlin) und plant für den NÄCHSTEN Tag.
  Nur bei echten Blockern melden.
- **SEIT 11.12.2026 ABENDS: NICHT mehr Metricool, NICHT mehr waswirklich-videos.** Gepostet wird über das eigene Tool
  `Hossein-creator/tool` (GitHub Actions postet alle 15 Min. alles Fällige aus `schedule.yml`). Konten:
  `bodyfromtheinside_yt`, `bodyfromtheinside_ig`, `bodyfromtheinside_tt`. TikTok postet vorerst nur privat (SELF_ONLY, steht in accounts.yml).
  **Instagram erst, wenn der Nutzer den Test freigegeben hat** (steht dann in `memory/nutzer.md`). Bis dahin nur `_yt` + `_tt`.
- **Uhrzeiten Mo–Fr:** 10:00, 16:00, 18:00 Uhr (Europe/Berlin), jedes Video auf Instagram Reel + TikTok + YouTube Short zur selben Uhrzeit.
- **Uhrzeiten Sa + So:** 10:00, 12:00, 18:00 Uhr (Metricool 11.12.2026, siehe POSTING-PLAN-KOERPER.md). Auch am Wochenende IMMER posten (Nutzer 11.12.2026).
  (Bei nur einem Video pro Tag war YouTube um 16:00 besser; bei 3 Videos bekommt jedes Video einen Slot auf allen 3 Plattformen.)
- **Themen-Mischung pro Tag:**
  1. 1 Tier-Stich oder -Biss (Serie „Animal Stings & Bites“)
  2. 1 Alltagsverletzung
  3. 1 Körperreaktion
- **Stimme:** Der Nutzer kauft einen größeren ElevenLabs-Plan (Bedarf ca. 45.000 Zeichen im Monat). Vor jedem Lauf das Guthaben prüfen.
  **Ist das Guthaben leer (reicht nicht für ein ganzes Video): NICHTS mehr produzieren, bis der Nutzer den Plan gekauft hat**
  (Nutzer, 11.12.2026). Dann nur kurz melden: „ElevenLabs leer, keine Videos, bitte Plan kaufen.“ Keine andere Stimme.
  Reicht es für 1–2 Videos: nur diese machen und den Rest melden.

## Ablauf jeden Abend
1. Repo holen (`claude/gallant-davinci-7e2ami`), `CLAUDE.md`, `memory/nutzer.md`, dieses Dokument, `KOERPER-PLAYBOOK.md`,
   `POSTING-PLAN-KOERPER.md`, `notizen/stil-log.md`, `notizen/ig-viral-funde.md` lesen.
2. Checks:
   - Posting-Tool: `/home/user/tool` (sonst `add_repo` Hossein-creator/tool mit push, `git clone --depth 1`), `git pull --rebase`, dort `CLAUDE.md` + `schedule.yml` lesen. Stickman nie anfassen.
   - ElevenLabs: `curl -s https://api.elevenlabs.io/v1/user/subscription -H "xi-api-key: proxy-injected"`, ca. 550 Zeichen pro Video einplanen.
   - `schedule.yml` im Tool: welche Slots für morgen (Mo–Fr 10/16/18, Sa/So 10/12/18) sind schon belegt? Nur freie Slots füllen.
3. **Ideen mit `/ig-viral:ig-viral`** in der Nische (body, medical animation, what happens inside your body, stings & bites).
   Was gut läuft, in unseren Stil umwandeln. Funde in `notizen/ig-viral-funde.md` speichern. Kann der Skill nichts holen: WebSearch nutzen und das im Bericht sagen.
4. **3 Themen wählen** (2 Harpers + 1 Body, Mischung oben), kein Thema doppelt (`videos/*-en/`, `harpers/episodes/` prüfen).
   Ideen-Vorrat unten und im HARPERS-PLAYBOOK. Harpers-Folgen nach `playbook/HARPERS-PLAYBOOK.md` bauen (Schritte 1–9), Länge max. 85 s.
5. **Stil wählen:** `notizen/stil-log.md` lesen, für JEDES Video 2–3 sichtbar neue Dinge (Szene, Perspektive, Farben, Effekte, Übergänge).
   Die 3 Videos eines Tages sehen auch untereinander verschieden aus.
6. Body-Video nach `KOERPER-PLAYBOOK.md` (Harpers: HARPERS-PLAYBOOK): 3 Titel + Cover zuerst, Fakten aus medizinischen Quellen prüfen, neue Datei
   `video-studio/koerper_<thema>.py` (Vorlage `koerper_skorpionstich.py`, Look wie Skorpion v3, Motive zum Thema), `--preview` ansehen,
   ALLE Bilder per KI (SDXL-Turbo img2img auf Code-Vorlage, KOERPER-PLAYBOOK Regel 6), Animation und Texte per Code.
   Vorher prüfen, ob die KI-Werkzeuge da sind (neuer Container = alles weg):
   `python3 -c "import torch, diffusers, rembg"`. Fehlt etwas:
   `pip install torch diffusers transformers accelerate safetensors rembg onnxruntime` und `export HF_HUB_DISABLE_XET=1`
   (das SDXL-Turbo-Modell lädt beim ersten Bild von selbst, ca. 7 GB, dauert ein paar Minuten).
   Look wie Skorpion v3 (Regel 7), Motive passend zum Thema. Cover 0,2 s am Anfang kommt automatisch (Regel 8), im Video prüfen.
   Sprechertext VOR ElevenLabs mit `/ig-human:ig-human` (`tools/human_check.py`) auf PASS bringen (mit Zahlen), `K.clean_voice` benutzen,
   rendern, prüfen (Länge 30–40 s, ca. -14 LUFS, Loop, Hook unter ~3,3 s, silencedetect: keine Stille >= 0,5 s außer am Ende).
7. `caption.txt` (caption_check READY, human_check PASS), Hashtags je Plattform (Instagram max. 5, TikTok 5, YouTube `#shorts` + 2 und Tags), `upload.md`.
8. **Video ins Tool legen:** `output/video.mp4` (H.264 + AAC, 1080x1920, 3–90 s, unter 50 MB, Cover ist das ERSTE Bild 0,2 s lang)
   nach `/home/user/tool/videos/JJJJ-MM-TT-thema.mp4` kopieren (Datum = Posting-Tag). Dazu IMMER das Cover als `/home/user/tool/videos/JJJJ-MM-TT-thema.jpg` ablegen (output/cover_9x16.jpg, 1080x1920, JPG unter 2 MB), gleicher Name wie das Video. Das Tool nutzt es als Vorschaubild (YouTube thumbnails.set, Instagram cover_url, TikTok über cover_timestamp_ms 0) – Nutzer-Wunsch 12.12.2026.
9. **In `schedule.yml` einplanen** (Tool-Repo, Liste `posts:`), pro Video EIN Eintrag:
   ```yaml
     - id: 2026-12-12-wespenstich          # = Dateiname ohne .mp4, eindeutig, nie wiederverwenden, nach dem Posten nie umbenennen
       video: videos/2026-12-12-wespenstich.mp4
       publish_at: "2026-12-12 10:00"       # Berlin, mind. 30 Min. nach dem Push
       accounts: [bodyfromtheinside_yt, bodyfromtheinside_tt, bodyfromtheinside_ig]   # IMMER alle drei (Tool-Regel seit 13.12.2026)
       caption: |
         Hook-Zeile ...
         ... (Text aus caption.txt, max. 2200 Zeichen)
         #thema #humanbody #biology #science #health   # 3–5 Hashtags
       youtube:
         title: "Titel unter 100 Zeichen #shorts"
         privacy: public
         tags: [ ... 6–8 Tags ... ]
       instagram:
         thumb_offset: 0          # Cover = erstes Bild (Regel 8)
       tiktok:
         cover_timestamp_ms: 0
   ```
   - Eine Caption gilt für alle Konten des Eintrags. Andere Texte pro Plattform nur mit eigenem Eintrag und eigener id.
   - Prüfen: `python scripts/post.py --check` → „Alles in Ordnung“, `python -m pytest -q` → grün.
   - Videos + `schedule.yml` zusammen committen und direkt auf `main` pushen (vorher `git pull --rebase`, der Bot schreibt Status ins Repo).
   - NIE anfassen: `state/posted.json`, `accounts.yml`, `.github/workflows/`, `scripts/`. Keine Tokens eintragen.
   - Status der Posts von heute: `state/posted.json` (done + Link / failed + Fehler). Videos in `videos/` erst löschen, wenn sie dort auf
     ALLEN Konten done/skipped/failed sind; der Eintrag in `schedule.yml` bleibt stehen.
9b. **Rolle VIDEO (seit 13.12.2026, 3 Sessions arbeiten zusammen, Regeln in `/home/user/tool/CLAUDE.md` + `HANDOFF.md`):**
   - Start: im Tool-Repo `git pull`, `HANDOFF.md` und `TIKTOK_QUEUE.md` lesen.
   - Jedes neue Video zusätzlich in `TIKTOK_QUEUE.md` eintragen (Zeit, Video, Cover, Beschreibung, Status offen). TikTok postet LOKAL über TikTok Studio.
   - KEINE Posting-Läufe (workflow_dispatch) selbst starten, das macht TOOL. Neue Posts spätestens 1 h vor der ersten Uhrzeit pushen.
   - Nur den eigenen Abschnitt „VIDEO“ in `HANDOFF.md` ändern, Bitten an andere als „An [ROLLE]: …“. Ende: `git pull --rebase`, pushen.
10. Stil-Log ergänzen, `memory/nutzer.md` (eine Zeile pro Tag), committen und pushen (sauberer Baum).
11. **Kurzer Tagesbericht** an den Nutzer auf Deutsch: 3 Themen + Hook, Uhrzeiten, ElevenLabs-Rest, Status der heutigen Posts (posted.json), Probleme. Nicht fragen.
    Lieber 2 gute als 3 schlechte Videos, und das dann im Bericht sagen.

## Ideen-Vorrat (abhaken, was gemacht ist)
- **Stiche & Bisse:** ~~scorpion~~, ~~bee~~, ~~wasp~~, ~~stinging nettle~~ (Pflanze, 01.01.2027), ~~mosquito~~, ~~tick~~, ~~jellyfish~~, spider, ~~snake~~, ~~fire ant~~, dog bite, ~~cat scratch~~ (02.01.2027), ~~leech~~
- **Alltagsverletzungen:** ~~paper cut~~, ~~burn (hot pan)~~, ~~splinter~~, ~~bruise~~, ~~sunburn~~ (Harpers Ep11), ~~blister~~ (Harpers Ep10), nosebleed, stubbed toe, broken bone,
  bitten tongue, scraped knee, ingrown toenail, frostbite
- **Körperreaktionen:** ~~sneeze~~ (Harpers Ep12), ~~goosebumps~~, ~~hiccups~~, ~~brain freeze~~, yawn, ~~muscle cramp~~, ~~pins and needles~~, crying (onion),
  fever, stomach growl, sore muscles, hangover, allergy (pollen), food poisoning
