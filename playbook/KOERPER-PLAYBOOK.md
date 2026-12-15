# Playbook „Body From the Inside“ (englisch, mit Sprecher Liam seit 10.12.2026)

Rendern: `python3 video-studio/koerper.py <thema>` (Thema-Datei `video-studio/koerper_<thema>.py`, Vorlage: `koerper_skorpionstich.py`, Look-Referenz seit 11.12.2026).

**Seit 12.12.2026: gemeinsamer Unterbau `video-studio/koerper_v3basis.py`** (Stimme, Zeitplan, Stufen-Box, HP, Untertitel, Labels, Zoom in 4 Stilen
`brackets/lens/scan/thermal`, Körper-Zwischenschnitt auch mit Signal zurück, HEALED, Tipp, Frage, Loop, Cover, Grund-Soundeffekte).
Neue Themen kopieren eine der Thema-Dateien vom 12.12. (`koerper_mueckenstich.py` = Tier, `koerper_splitter.py` = Verletzung,
`koerper_gaensehaut.py` = Körperreaktion ohne Wunde) und ändern nur Inhalt, Szene, Querschnitt-Animation und eigene Effekte.
KI-Bilder: Vorlagen + SDXL in einem Lauf mit `video-studio/tools/ki_assets_1212.py` (als Muster kopieren, Modell lädt nur einmal);
Körper in neuer Farbe ohne KI-Lauf: `video-studio/tools/body_farbe.py ziel.png nerv_rgb haut_rgb` (Lage bleibt gleich).
`--preview` erzeugt Standbilder, Cover und Glance-Test.

## FESTE REGELN (Nutzer-Wunsch 10.12.2026, gelten für JEDES Video)
1. **Keine Hintergrundmusik.** Nur Sprecher Liam und Soundeffekte. Gilt auch rückwirkend: Papercut und Skorpion wurden ohne Musik neu gemischt.
2. **Jedes Mal kreativ und anders.** Nicht immer im gleichen Stil:
   - neue Grafiken (andere Szene, andere Perspektive, andere Farben, anderer Querschnitt-Look)
   - neue Effekte und Übergänge (z. B. Röntgen-Blick, Split-Screen, Wärmebild, Mikroskop-Linse, Lupen-Kreis, Tinten-Übergang, Zeitlupe mit Schlieren, Partikel, Glitch, Comic-Speedlines, Countdown, Lichtblitz)
   - vor jedem neuen Video in `notizen/stil-log.md` nachsehen, was die letzten Videos benutzt haben, und mindestens 2–3 Dinge sichtbar anders machen; danach das neue Video dort eintragen
   - Gleich bleiben nur die Format-Regeln (Hook, Zoom, 4 Stufen, HP-Balken, Untertitel, Tipp, Frage, Loop), rote Thumbnails, KI-Bilder nach Regel 6, keine Emojis.
3. **Immer `/ig-viral:ig-viral` benutzen**, und zwar in DIESER Nische (body / medical animation / what happens inside your body / stings & bites):
   - Bei Ideen-Runden bzw. vor neuen Themen virale Reels/Shorts suchen und nach Ausreißer-Faktor ranken.
   - Was funktioniert (Hook-Satz, Effekt, Schnitt, Thema, Cover), wird in UNSEREN Stil umgewandelt: per Code gezeichnet, englisch, Liam, rote Thumbnails, keine Musik. Nichts 1:1 kopieren.
   - Funde und die daraus abgeleiteten Änderungen in `notizen/ig-viral-funde.md` speichern (Datum, Fund, was wir übernehmen) und neue Regeln hier im Playbook ergänzen.
4. **Sprechertext mit `/ig-human:ig-human` prüfen, BEVOR ElevenLabs ihn spricht** (Nutzer-Wunsch 11.12.2026).
   - Die Skill-Skripte `humanize.py`/`detect.py` fehlen hier, deshalb den Nachbau nehmen: `python3 video-studio/tools/human_check.py sprechertext.txt`.
   - Ziel ist PASS (Gesamt >= 70, kein Wert unter 55). Der Skorpion-Text hatte SPECIFICITY 0 (FAIL), weil keine Zahlen drin waren.
     Also konkrete Zahlen und Namen in den gesprochenen Text: „in about 2 hours“, „only 25 of 2,500 species“, „Arizona bark scorpion“.
   - Auch Caption, Kommentare und Titel damit prüfen.
5. **Stimme sauber schneiden** (Nutzer hörte im Skorpion-Video Pausen und komische Laute, 11.12.2026):
   - ElevenLabs hängt manchmal ans Satzende Stille + Klick oder den angeschnittenen Anfang des nächsten Satzes.
   - In `load_voice()` IMMER `y, tmap = K.clean_voice(x)` benutzen (schneidet solche Reste ab, kürzt Pausen über 0,35 s) und in
     `word_at()` die Zeiten mit `tmap(st[i])` umrechnen (Vorlage: `koerper_skorpionstich.py`).
   - Pausen zwischen den Sätzen höchstens ca. 0,6 s (`min_len` in `put()` nicht zu groß).
   - Nach dem Rendern prüfen: `ffmpeg -i video.mp4 -af silencedetect=n=-45dB:d=0.5 -f null -` darf nur die Stille am Ende zeigen.
6. **ALLE Bilder per KI erzeugen** (Nutzer-Wunsch 11.12.2026, nach dem Test mit dem Körper-Frame im Skorpion-Video: „sieht gut aus, alle Bilder so“).
   - Werkzeug: `python3 video-studio/tools/ki_bild_test.py vorlage.png ausgabe.png "prompt" --strength 0.82 --seed N`
     (SDXL-Turbo von Stability AI, läuft lokal auf der CPU, kein API-Key, ca. 30 s pro Bild).
     Google Flow ging nicht: keine Schnittstelle, kein Gemini-Key.
   - Ablauf: Erst die Szene grob per Code zeichnen (Lage von Körper, Organen, Wunde = Vorlage), dann img2img.
     strength 0.82 gibt echte 3D-Anatomie bei fast gleicher Lage; 0.6 bleibt zu nah an der Code-Grafik, ab ca. 0.9 verrutscht alles.
     Immer 3 Seeds erzeugen und das beste nehmen (gerade, symmetrisch, keine falschen Organe/Flecken).
   - Prompt-Muster, das gut war: „symmetrical front view of a realistic full human body …, translucent dark blue glass skin,
     glowing golden nervous system, …, dark navy background, medical 3d render, educational anatomy animation, centered, high detail“.
   - KI-Bilder sind Standbilder. Bewegung, Partikel, Pfeile, Schmerzweg, Beschriftungen, Untertitel, HP-Balken, Zähler und
     alle TEXTE bleiben Code (KI kann keine sauberen Texte). Danach die Koordinaten der Animation an das KI-Bild anpassen
     (Vorlage: `USE_KI`, `ki_pt()`, `BODY_PATH`, `BRAIN` in `koerper_skorpionstich.py`).
   - **Bewegte Figuren (Tiere, Gegenstände) als KI-Sprites** (Skorpion, 11.12.2026):
     Code-Figur groß auf flachem hellgrauem Hintergrund zeichnen → img2img (strength 0.6, „isolated on plain light gray studio background“)
     → mit `rembg` freistellen (`new_session("isnet-general-use")`, `pip install rembg`) → als RGBA an die alte Stelle setzen, Schatten per Code.
     Für Bewegung 2 Posen mit DEMSELBEN Seed (z. B. Schwanz oben / Stich) und dazwischen überblenden, dazu leichtes Wippen per Code.
     NICHT direkt in der Szene erzeugen und mit Maske ausschneiden: gibt sichtbare Ränder und die KI verschiebt das Tier.
   - Kopf/Motiv nicht hinter Stufen-Box (oben bis ca. y 520) oder Untertitel-Box legen: Bild verkleinern/verschieben.
   - Cover/Thumbnail: Hintergrund darf KI sein, Titeltext und rote Banner bleiben Code.
   - Keine echten, erkennbaren Personen per KI. Wirkt ein Bild wie ein echtes Foto, beim Posten die KI-Kennzeichnung setzen
     (Instagram `isAiGenerated`, TikTok `isAigc`, YouTube `isAiGeneratedContent`). Klar gezeichnete 3D-Anatomie braucht sie nicht.
   - Modell-Download: `HF_HUB_DISABLE_XET=1` setzen (der xethub-Server ist gesperrt). Speicher: nur bfloat16 passt (fp32 = 14 GB, zu viel).
7. **Skorpion v3 ist die Vorlage für den Look** (Nutzer, 11.12.2026: „viel besser geworden … jedes Video soll genau so aussehen, passend zum Thema“).
   - Referenz: `videos/2026-12-10-scorpion-sting-en/output/video.mp4` bzw. `koerper_skorpionstich.py` (Stand 11.12.2026).
   - So soll JEDES Video aussehen: realistische KI-Szene für Hook und Ende (z. B. echter Fuß im Sand mit KI-Tier),
     KI-Querschnitt (3D-Hautschichten, Blutgefäße, Nerven) für alle 4 Stufen, KI-Körper (dunkles Glas, leuchtendes Nervensystem)
     für den Schmerzweg, bewegte Figuren als freigestellte KI-Sprites. Darüber Code: Stufen-Box, HP-Balken, Untertitel-Box,
     Partikel, Pfeile, Tipp-Liste, Cover-Text.
   - Die MOTIVE passen immer zum Thema (Biene → Arm/Hand und Biene, Verbrennung → Hand am Herd, Zecke → Bein im Gras …).
     Regel 2 gilt weiter: Szene, Perspektive, Farben, Effekte wechseln, aber Qualität und Aufbau bleiben auf Skorpion-v3-Niveau.
8. **Cover 0,2 s am ANFANG jedes Videos** (Nutzer-Wunsch 11.12.2026), zusätzlich weiter als letzte 3 Bilder.
   - Macht `K.encode(..., tail_image=cover)` automatisch (`K.COVER_HEAD_SEC = 0.2`, 6 Frames). Der Ton startet dadurch 0,2 s später (adelay).
   - `K.remux_audio` rechnet den Vorlauf mit ein; nur für alte Videos ohne Cover vorne `head_sec=0` (Papercut).
   - Beim Posten: TikTok `videoCoverMilliseconds = 100` (erstes Bild = Cover).

9. **Innenansicht bei Verletzungen REALISTISCH und DETAILLIERT** (Nutzer-Wunsch 15.12.2026, gilt für ALLE Formate und Themen, auch Serie „The Harpers“ und „Food Inside You“):
   „nicht nur paar rote Adern, das wars“. Jede Innen-/Zoom-Ansicht braucht:
   - einen echten Gewebe-Untergrund: KI-Bild (SDXL-Turbo img2img nach Regel 6) mit Schichten, Struktur, Licht und Tiefe, kein flaches Rosa;
   - echte Bausteine, im Code animiert: Zellschicht mit Zellkernen, Gefäßwand mit Lumen, rote Blutkörperchen (Scheiben mit Delle), Blutplättchen, weiße Blutkörperchen, Fibrinfäden/Netz, Schleim, Flimmerhärchen usw., je nach Thema;
   - Tiefe: Vordergrund-Partikel unscharf, Mitte scharf, Hintergrund dunkler (Parallaxe);
   - kurze Fachbeschriftungen mit Linien (z. B. „MUCOSA“, „CAPILLARY“, „PLATELETS“, „FIBRIN“), dazu der Zoom-Maßstab;
   - die Verletzung selbst sichtbar: Riss, austretende Blutzellen, Pfropf, der sich Schicht für Schicht bildet.
   Vorher prüfen: Würde ein Biologie-Lehrbuch das ungefähr so zeigen? Wenn nein, mehr Details.

## Reihenfolge pro Video (Verpackung zuerst)
1. Thema wählen: eine Alltagsverletzung oder Körperreaktion (bei Ideen-Runden zuerst `/ig-viral:ig-viral` in der Nische, siehe Feste Regeln).
1b. Stil festlegen: `notizen/stil-log.md` lesen und neue Grafik- und Effektideen wählen.
2. **Zuerst 3 Titel + Cover-Idee**:
   - 2. Person („your“)
   - Cover-Text max. 4 Wörter
   - Neugier „was passiert als Nächstes?“
3. Fakten prüfen: Ablauf und Zeiten anhand von Fachquellen.
4. 8–9 Schritte, **jeder Schritt-Text max. ca. 30 Zeichen**, einfache Wörter (Niveau 12 Jahre).
5. Zu jedem sichtbaren Ereignis ein Soundeffekt. **KEINE Hintergrundmusik** (Nutzer-Wunsch 10.12.2026, `build_audio` hat `music=False` als Standard). Sprecher Liam (seit 10.12.2026).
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
3. `video-studio/koerper_skorpionstich.py` nach `koerper_<thema>.py` kopieren und anpassen:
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
- **Thumbnail im Video:** Das Cover 9:16 steht automatisch **0,2 s am Anfang** (`K.COVER_HEAD_SEC`, seit 11.12.2026) und als **letzte 3 Bilder (~0,1 s)** am Ende (`K.COVER_TAIL_FRAMES`). Beim Hochladen das erste Bild als Cover nehmen, wenn kein eigenes Cover hochgeladen werden kann.

## Format-Regeln aus Referenz 10.12.2026 (gelten für alle neuen Videos)
Die Analyse steht in `dokumente/2026-12-10-analyse-referenz-stiche-und-karmin.md`.

1. **Hook in 3 Takten, zusammen unter 3 s:**
   - Warnsatz, zum Beispiel „WATCH YOUR STEP...“
   - großes rotes Aktionswort mit Blitz und Boom-Sound, zum Beispiel „STING!“
   - Frage in 2. Person mit farbigem Schlüsselwort, zum Beispiel „WHAT DOES THE VENOM DO TO YOU?“
2. **Zoom-Übergang:**
   - Text „LET'S ZOOM IN!“, dazu Sucher-Ecken (`draw_brackets`) und der Zähler X1, X100, X500.
   - Jede Stufe bekommt einen Whoosh.
3. **4 Stufen statt vieler Einzelschritte:**
   - Box oben „STAGE n OF 4“ mit Titel und Zeitspanne (FIRST SECONDS / MINUTES / HOURS / DAYS).
   - Jede Stufe hat eine eigene Rahmenfarbe: Schaden rot, Nerven gelb, Abwehr grün, Heilung cyan.
4. **HP-Balken unter der Stufen-Box:**
   - Er fällt bei Schaden und steigt beim Heilen; die Farbe geht von rot nach grün.
   - Prozentzahl daneben.
   - Bei jeder Änderung ein Soundeffekt (tick beim Fallen, sparkle beim Steigen).
5. **Untertitel-Box unten:**
   - 2 Zeilen, die zweite farbig, Schreibmaschinen-Effekt.
   - Sie steht über SAFE_BOTTOM, also oberhalb der App-Leiste.
   - Dazu wie bisher die Namensschilder mit Strich; bei Bedarf ein Kreis um die gemeinte Zelle.
6. **1–2 Zwischenschnitte pro Video:**
   - Körpersilhouette, auf der das Schmerzsignal zu SPINE und BRAIN läuft (Zap-Sound).
   - oder Herzmonitor mit BPM-Zähler und EKG (Heartbeat-Sound).
   - oder Warnsymbole über der Haut.
7. **Ende:**
   - „HEALED!“ mit Checkliste aller Stufen; jedes Häkchen bekommt einen Ding-Sound.
   - Ein kurzer Erste-Hilfe-Tipp, ehrlich formuliert, bei Gefahr „GET MEDICAL HELP!“.
   - Danach Loop zum Startbild und das rote Cover in den letzten 3 Frames (und 0,2 s ganz am Anfang, Regel 8).
8. **Tempo:** etwa alle 1,5 s ein neues Element.
9. **Kamera-Ruck (Nutzer-Wunsch 10.12.2026):**
   - Bei jedem Stich, Biss oder jeder Verletzung wackelt die Kamera kurz.
   - Dauer nur 0,2–0,3 s, kräftig am Anfang und schnell abklingend.
   - Immer zusammen mit dem Hit- oder Boom-Sound.
   - Nur in diesen Momenten, sonst bleibt die Kamera ruhig.

Unverändert bleiben:
- realistischer Querschnitt: Vorlage per Code, Bild per SDXL-Turbo (Regel 6), keine Pixel-Art
- Englisch, Sprecher Liam, keine Hintergrundmusik, ein Soundeffekt für jedes Ereignis
- rote Thumbnails und eigene Titel pro Video, rund 30–40 s

## Serie „Food Inside You“ (Gesundheit/Ernährung, seit 12.12.2026)
Eigene Regeln und Recherche: `playbook/ERNAEHRUNG-PLAYBOOK.md`. Alles aus diesem Playbook gilt dort weiter.

## Serie „Animal Stings & Bites“ (Nutzer-Wunsch 10.12.2026)
Die Serie umfasst nicht nur den Skorpion, sondern Tierstiche und -bisse allgemein. Jedes Tier ist ein eigenes Video:

| Tier | Körperstelle | Besonderheit, die gezeigt wird |
|------|--------------|--------------------------------|
| bee sting | Hand | Stachel mit Widerhaken bleibt stecken, Giftsack pumpt weiter |
| wasp sting | Arm | glatter Stachel, kann mehrfach stechen |
| mosquito bite | Arm | Rüssel sucht ein Gefäß, Speichel betäubt, Histamin macht die Quaddel |
| tick bite | Bein | Widerhaken-Rüssel, Zement, saugt tagelang |
| scorpion sting | Fuß | Gift blockiert die Nerven-Kanäle (ERLEDIGT 10.12.2026: `koerper_skorpionstich.py`) |
| jellyfish sting | Bein | Nesselzellen schießen Harpunen ab |
| spider bite | Hand | 2 Kieferklauen, Gift ins Gewebe |
| snake bite | Knöchel | 2 Giftzähne, Gift im Blut |
| fire ant sting | Fuß | beißt fest und sticht im Kreis |
| dog bite | Hand | Zahnabdruck, Bakterien, Entzündung |

- Für jedes Tier die Fakten prüfen (Wikipedia oder medizinische Quellen) und nichts dramatisieren.
- Bei gefährlichen Tieren (Schlange, Skorpion, Qualle) endet das Video immer mit dem Hinweis auf medizinische Hilfe.
- Einen Dateinamen pro Thema wählen, zum Beispiel `koerper_bienenstich.py` oder `koerper_mueckenstich.py`.

## Sprecher (Nutzer-Wahl 10.12.2026): ElevenLabs „Liam“
- **Stimme:**
  - voice_id `TX3LPaxmHKxFdv7VOQHJ`, Kürzel `eleven:liam` in `render.py`, Modell `eleven_multilingual_v2`.
  - Einstellungen wie in der genehmigten Probe: stability 0.4, similarity_boost 0.8, style 0.35, speaker_boost an.
  - Die Probe liegt in `notizen/stimmproben-en/B_Liam.mp3`.
- **Key:** Netzwerk-Secret der Umgebung (Header `xi-api-key: proxy-injected`), nie im Repo.
- **Kontingent:**
  - Gratis-Plan mit 10.000 Zeichen pro Monat, etwa 400–450 Zeichen pro Video, also ungefähr 20 Videos.
  - Vor jedem Render mit `/v1/user/subscription` prüfen.
  - Ist es leer: melden und ohne Rückfrage nicht auf eine andere Stimme ausweichen.
- **Skript wie in den Referenzen:**
  - Kurze Sätze in der 2. Person („your nerves fire“), Hook gesprochen in den ersten 3 s.
  - Etwa 2,5 Wörter pro Sekunde.
  - Pro Stufe 1–2 Sätze, Ende mit Erste-Hilfe-Tipp und Frage.
- **Mix:**
  - Stimme bei -15,5 LUFS.
  - Effekte darunter (`build_audio` mit voices skaliert die Effekte automatisch leiser).
  - Keine Musik (seit 10.12.2026). Nur Stimme und Soundeffekte.
- **Texte im Bild:** Die Untertitel-Box und die Namensschilder bleiben, damit man das Video auch ohne Ton versteht. Die Untertitel-Box zeigt eine kurze Fassung des Gesprochenen.

## Vorlage für das neue Format: `koerper_papercut.py` (10.12.2026)
- Erstes Video mit allen Regeln vom 10.12. und Sprecher Liam: `python3 video-studio/koerper.py papercut`.
- Neue Themen kopieren **diese** Datei:
  - `VOICE`: Sprechtext je Abschnitt
  - `STAGES`, `SUBS`, `HP`, `LABELS`
  - die Grafik (Querschnitt) aus der Themen-Datei
- Der Zeitplan richtet sich automatisch nach der Stimme (Wort-Zeitstempel von ElevenLabs).
- Die Aufnahmen werden in `.build` zwischengespeichert. Nur geänderte Texte kosten neue Zeichen.
- Hook-Tempo: `SPEED = {"hook": 1.12}`, damit der Hook unter etwa 3 s bleibt.
- Nur den Ton neu mischen (Bild bleibt): `python3 video-studio/koerper.py <thema> --audio-only`.
- Wichtig: Die Datei übernimmt nur den Ablauf (Timing, Stimme, Stufen). Grafik und Effekte werden jedes Mal neu erfunden (siehe nächster Abschnitt).
