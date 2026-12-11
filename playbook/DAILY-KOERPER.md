# Tägliche Aufgabe „Body From the Inside“: 3 Videos pro Tag

Stand: 11.12.2026. Nutzer-Wunsch ab heute. Ersetzt die alte History-Aufgabe (`DAILY.md`, nur noch Archiv).

## Entscheidungen des Nutzers (11.12.2026)
- **Jeden Tag 3 verschiedene Videos** in der Nische „Body From the Inside“ (englisch, Liam, keine Musik).
- **Selbst posten, NICHT nachfragen.** Die Aufgabe läuft abends um 21:37 Uhr (Berlin) und plant für den NÄCHSTEN Tag.
  Der Nutzer kann im Metricool-Planer löschen oder ändern. Nur bei echten Blockern melden.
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
   - Metricool-Brand 7558808 zeigt Instagram `waswirklich.geschah` (sonst abbrechen und melden). Stickman nie anfassen.
   - ElevenLabs: `curl -s https://api.elevenlabs.io/v1/user/subscription -H "xi-api-key: proxy-injected"`, ca. 550 Zeichen pro Video einplanen.
   - `getScheduledPosts` für morgen: welche Slots (Mo–Fr 10/16/18, Sa/So 10/12/18) sind schon belegt? Nur freie Slots füllen.
3. **Ideen mit `/ig-viral:ig-viral`** in der Nische (body, medical animation, what happens inside your body, stings & bites).
   Was gut läuft, in unseren Stil umwandeln. Funde in `notizen/ig-viral-funde.md` speichern. Kann der Skill nichts holen: WebSearch nutzen und das im Bericht sagen.
4. **3 Themen wählen** (Mischung oben), kein Thema doppelt (`videos/*-en/` prüfen). Ideen-Vorrat unten.
5. **Stil wählen:** `notizen/stil-log.md` lesen, für JEDES Video 2–3 sichtbar neue Dinge (Szene, Perspektive, Farben, Effekte, Übergänge).
   Die 3 Videos eines Tages sehen auch untereinander verschieden aus.
6. Pro Video nach `KOERPER-PLAYBOOK.md`: 3 Titel + Cover zuerst, Fakten aus medizinischen Quellen prüfen, neue Datei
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
8. `video_klein.mp4` (crf 24, maxrate 3M) + `cover_9x16.jpg` nach `Hossein-creator/waswirklich-videos` unter `JJJJ-MM/` pushen, Raw-Links prüfen.
   Dateien dort, die älter als 7 Tage sind, löschen (Metricool hat eigene Kopien).
9. **Metricool einplanen** (blogId 7558808, autoPublish true), je Video 3 Posts (eigene Hashtags pro Plattform):
   - Instagram: `instagramData {type: REEL, showReelOnFeed: true}`
   - TikTok: `tiktokData {title, privacyOption: PUBLIC_TO_EVERYONE}`: Titel ist Pflicht
   - YouTube: `youtubeData {title, type: short, privacy: public, category: EDUCATION, madeForKids: false, tags}`
   - **Vorschau IMMER setzen:** Instagram + YouTube `videoThumbnailUrl` = das NEUE `cover_9x16.jpg` des Videos (vorher nach waswirklich-videos pushen, Raw-Link; nie ein altes Metricool-Cover weiterverwenden). TikTok stattdessen `videoCoverMilliseconds` = 100 (Cover steht 0,2 s am Anfang, Regel 8), KEIN `videoThumbnailUrl`.
   - Danach mit `getScheduledPosts` prüfen.
10. Stil-Log ergänzen, `memory/nutzer.md` (eine Zeile pro Tag), committen und pushen (sauberer Baum).
11. **Kurzer Tagesbericht** an den Nutzer auf Deutsch: 3 Themen + Hook, Uhrzeiten, ElevenLabs-Rest, Probleme. Nicht fragen.
    Lieber 2 gute als 3 schlechte Videos, und das dann im Bericht sagen.

## Ideen-Vorrat (abhaken, was gemacht ist)
- **Stiche & Bisse:** ~~scorpion~~, bee, wasp, mosquito, tick, jellyfish, spider, snake, fire ant, dog bite, cat scratch, leech
- **Alltagsverletzungen:** ~~paper cut~~, burn (hot pan), splinter, bruise, sunburn, blister, nosebleed, stubbed toe, broken bone,
  bitten tongue, scraped knee, ingrown toenail, frostbite
- **Körperreaktionen:** sneeze, goosebumps, hiccups, brain freeze, yawn, muscle cramp, pins and needles, crying (onion),
  fever, stomach growl, sore muscles, hangover, allergy (pollen), food poisoning
