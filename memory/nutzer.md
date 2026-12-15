# Nutzer

- Sprache: Deutsch
- Wunsch (2026-11-06): Dieses Repo dient als Claudes Speicherplatz – alles Geschriebene wird hier gespeichert.

## Laufende Projekte / Interessen
- 2026-11-06: Interesse an einem **faceless YouTube-Kanal**, Ziel: schnell Abonnenten und schnell Geld.
  Recherche-Bericht: `dokumente/reports/Profitabelste faceless YouTube Nischen.md`
  (Notizen in `dokumente/research_notes/Profitabelste faceless YouTube Nischen/`).
  Kernempfehlung: Deutsch als Hauptsprache, Nischen mit Kaufabsicht (1. Finanzen DACH,
  2. Software-/KI-Tool-Tutorials, 3. Bildungs-/Business-Dokus), Affiliate vor Werbung,
  Langform statt Shorts (YPP ab 01.02.2027: 8.000 Std.).
  Offen: Hat der Nutzer Finanz-Fachwissen? Welche Nische wird gewählt? Zeit/Budget pro Woche?

## Entscheidung Nische (2026-11-06)
- Gewählt: **History / Doku / True (Crime) History / Fakten-History**.
- Vorbild-Kanäle: Extra History, Historically (@HeyHistorically), Build A Better You, Mapfusion.
- Analyse: `dokumente/2026-11-06-analyse-history-kanaele.md` (Rohdaten in `dokumente/daten/2026-11-06-history-kanaele/`).
- Kern: Story statt Liste, Humor, Serien, Shorts für Abos + lange „Die GANZE Geschichte von …“-Videos fürs Geld, „[Ohne KI]“ als Markenversprechen.
- Offen: Zeit/Budget pro Woche, eigene Stimme ja/nein.

## Technik-Notiz
- `yt-dlp` funktioniert hier für Metadaten und Untertitel; Videostreams sind gesperrt.

## Video-Produktion (Stand 2026-11-06)
- Nutzer will, dass Claude die Videos **selbst generiert**. Ablauf und Regeln: `playbook/VIDEO-PLAYBOOK.md` (in CLAUDE.md verankert).
- **Stil-Entscheidung:** realistisch, ernst, Doku-Vibe (echte gemeinfreie Gemälde, filmischer Look). Abgelehnt: Strichmännchen ("langweilig") und bunter Cartoon.
- **Skills immer nutzen:** ig-viral, ig-human, ig-caption (letzte Nachricht endete mit "und …" – evtl. ein vierter Skill gemeint, nachfragen).
- Erstes Video: `videos/2026-11-06-kartoffel-trick/` (Friedrich der Große & Kartoffelbefehl, Doku-Short).
- Eigene Cloud-Umgebung "satistify" angelegt (Wikimedia/Wikipedia freigeschaltet, Setup-Skript installiert Tools + Stimme).
- 2026-11-06: Weitere Vorbild-Kanäle vom Nutzer: Absolute History, Extra History (Shorts), InfiniteCracker → Analyse `dokumente/2026-11-06-analyse-kanaele-2.md`. Kern: feste Serien + makabre Themen; Serien-Ideen ins Playbook übernommen.
- 2026-11-06 Feedback zum Kartoffel-Video: „sieht gut aus“, Stil behalten. Musik war **zu laut** → jetzt `music_db: 17.5` + `duck: 0.45` (≈6 dB leiser). Musik muss **Trend** sein → selbst komponierte Trend-Sounds (`video-studio/beats.py`: Dark Phonk / Trailer). **Mehr Effekte und Motion** (Punch-In, Whip, Stempel, Schreibmaschine, Nebel, Spotlight, Handkamera, Beat-Pulse). **Hook weiter verbessern** → `playbook/HOOKS.md` + `tools/hook_check.py`.
- 2026-11-06 Feedback v4: Video „sehr gut“, Effekte/Hook bleiben. **Phonk passte gar nicht zum Thema** → Regel: **Musik, Figuren und Bilder immer an Thema/Epoche anpassen** (`era:` + `video-studio/epochen.py`, Tabelle im Playbook §4a). Musik **noch leiser**: jetzt `music_db: 21`, `duck: 0.5`.
- 2026-11-06 Wunsch: mehr Spannung bis zum Ende → B-Roll-Slides, Dialogfenster mit Emotion, Farbstimmung pro Szene, Neugier-Leiste, Blur-Reveal, Kino-Balken (Playbook §4b). Bildquelle zusätzlich: The Met Open Access.
- 2026-11-06 Wunsch: auf Kleinigkeiten achten – jedes genannte Detail bekommt Effekt/Emoji/Szene, „richtig unterhaltsam“ → emoji/count-Elemente + auto_emoji (Playbook §4b).
- 2026-11-06 Korrektur: **KEINE Emojis** im Video. Details stattdessen mit ernsten Effekten (count, Bildwechsel beim Wort, dialog, stamp, mark).
- 2026-11-06: **History-Fakten** als zweite Nischen-Säule hinzugefügt (Fakten-Shorts neben Story-Dokus). Formate A/B/C im Playbook §2a.
- 2026-11-06: Ablauf bei „generiere“ als Schrittliste gespeichert: `playbook/GENERIERE.md`.
- 2026-11-06: **Bestehende Accounts (über Metricool, Brand-ID 7558808):** Instagram `silent.stickman`, TikTok `the.silent.stickman`, YouTube-Kanal `UC4FOhemWxnUaBZMC9kNwOvA`.
  Inhalt dort: **englische Strichmännchen-Reels zu Liebe/Beziehung/Motivation** (nicht History!). Seit 23.10.2026: 1 → ca. 2.700 Follower; Top-Reel 7,7 Mio. Aufrufe (27.10.), mehrere 200–500 Tsd.
  **REGEL (Nutzer, 06.11.2026): Stickman-Accounts NICHT anfassen** – nichts ändern, nichts posten, nicht bewerten.
  Für History hat der Nutzer einen **neuen Account** angelegt: **„Was wirklich geschah“** – Instagram `waswirklich.geschah`, TikTok „Was wirklich geschah | History“, YouTube `UCZdQXYT8J0nuppF8BjVrxbg`. Seit 06.11. in derselben Metricool-Brand 7558808 verbunden (Stickman ist dort nicht mehr verbunden).
- 2026-11-06: Wunsch **Daily Task: 4 Videos pro Tag, je 1:10–1:15 Min., über Metricool auf YouTube, Instagram, TikTok posten.** Zeiten: `playbook/POSTING-ZEITEN.md` (10, 12, 16, 18 Uhr).
- 2026-11-06 Klarstellung: Fakten = **nur historische Fakten** (keine allgemeinen Fakten).
- 2026-11-06 Entscheidungen Daily Task: **3 Videos pro Tag** (nicht 4). **Stimme: ElevenLabs**, aber die Stimme lässt der Nutzer vorher **genehmigen** (Hörproben schicken). **Videos in eigenem GitHub-Repo** ablegen (öffentlicher Link für Metricool).
- 2026-11-06 **Stimme: ElevenLabs „George“ – nach Testvideo vom Nutzer GENEHMIGT („ja“)** (voice_id JBFqnCBsd6RMkjVDRZzb, Standard-Stimme, Modell eleven_multilingual_v2), im yaml `voice: "eleven:george"`. Nutzer bleibt vorerst im **Gratis-Plan** (10.000 Zeichen/Monat ≈ 8 Videos). Empfehlung Claude: Creator-Plan + deutsche Stimme „Alexander – Deep TV Narrator“ (kkJxCnlRCckmfFvzDW5Q, nur Bezahl-Plan). Key ist als **Netzwerk-Secret der Cloud-Umgebung „satistify“** gespeichert (Host api.elevenlabs.io, Header xi-api-key, Proxy setzt ihn ein); **nie im Repo**. Renderer nutzt Platzhalter `proxy-injected`. Host api.elevenlabs.io in Umgebung „satistify“ freigeschaltet.
- 2026-11-06: Video-Ablage **Hossein-creator/waswirklich-videos** (öffentlich, Push geht). Raw-Link `https://raw.githubusercontent.com/Hossein-creator/waswirklich-videos/main/<pfad>.mp4` wird von Metricool angenommen; **Metricool kopiert das Video auf static.metricool.com** → Datei im Repo darf nach dem Einplanen gelöscht werden. Videos für Upload mit crf 24 / maxrate 3M komprimieren (~28 MB pro 70 s). Test-Entwurf in Metricool: Post-ID 419428043 (08.11., Entwurf, privat) – Nutzer soll ihn löschen.
- 2026-11-06: George-Test: Kartoffel-Video mit George = 69,2 s (George spricht langsamer als Thorsten).
- **2026-11-07 FREIGABE: Claude postet ab jetzt selbstständig und regelmäßig, OHNE Rückfrage** („ab jetzt brauchst du meine ja nicht mehr und frage mich auch nicht mehr“). Gilt für die tägliche Aufgabe (3 Videos/Tag über Metricool).
- 2026-11-07: Erste 3 Videos eingeplant (Metricool-IDs 419830990 Napoleon 12:30, 419831054 Mumia 16:00, 419831126 Tanzwut 18:00). ElevenLabs danach: 4.437 / 10.000 Zeichen verbraucht.
- 2026-11-07: **Tägliche Aufgabe** angelegt: „Taegliche History-Videos“ (trig_0115RRkWZGXF2QRWx1NJ62P2), jeden Tag 04:37 Uhr Berlin, läuft in der Sitzung session_01CRoryTSAfZb5YsHu1gsecv (nur dort ist der Metricool-Connector verfügbar; Trigger mit neuer Sitzung pro Lauf bekommen in dieser Organisation keine Connectoren). Anweisung: nur nach Repo arbeiten (playbook/DAILY.md).
- 2026-11-07: ElevenLabs-Gratis-Kontingent reicht noch für ca. 4–5 Videos (Reset erst 07.12.2026). Danach braucht es Bezahl-Plan oder neuen Key (Hinweis an Nutzer: mehrere Gratis-Konten verstoßen gegen ElevenLabs-Regeln).
- 2026-11-07: Nutzer schickte Referenzvideo (Dschingis Khan, TikTok, KI-Illustration). Regeln + neue Effekte übernommen und in unseren realistischen Stil übertragen: `playbook/REFERENZ-DSCHINGIS.md` (blackcard, triptych, spread, ghost, glow, mood blood).
- 2026-11-07: Zweites Referenzvideo (@surprising.facts6, „The 3 historical events that changed the world“) = Nische **History-Countdown / Top 3** (Teil von „historische Fakten“). Nutzer will genau solche Videos auch → Format D, `playbook/FORMAT-TOP3.md`, neuer Untertitel-Stil `caption_style: pop`. Tägliche Rotation jetzt: Story-Doku + Fakt + Top-3.
- 2026-11-07: Demo-Video der Referenz-Effekte (Entwurfsstimme, gemischte Bilder, rote Augen, Geister, brennende Karte) hat dem Nutzer **gar nicht gefallen** (Stimme und alles). Diese Effekte nicht ungefragt einsetzen; Glow auf Porträts und Geister vermeiden. Nie wieder Demos mit Entwurfsstimme zeigen.
- 2026-11-07: Bild-Look bestätigt: **echte Gemälde** (keine KI-Bilder), auch für Formate nach den Vorbild-Videos.
- 2026-11-08: Nutzer verärgert, weil Claude wieder gefragt hat („Soll ich einplanen?“). **Regel: NIE fragen, ob gepostet/eingeplant werden soll. Fertige Videos immer selbst einplanen und nur berichten.**
- 2026-11-08 Tageslauf: 3 Videos eingeplant (Metricool 420638032 Top-3 absurde Tode 12:30, 420638114 Pompeji/Plinius 16:00, 420638669 Mythos flache Erde 18:00). 10:00 verpasst, weil die Sitzung nach dem Start neu gestartet wurde.
- 2026-11-08: **Plan geändert:** Tägliche Aufgabe läuft jetzt abends 21:37 Uhr und plant für den nächsten Tag (10/16/18 Uhr). Nutzer prüft im Metricool-Planer (genehmigen = drin lassen, sonst löschen).
- 2026-11-08 Abendlauf (für 09.11.): nur 2 Videos (ElevenLabs-Kontingent): 421153906 Top-3 falsche Zitate 10:00, 421495644 Dürers Nashorn 16:00. 18:00 leer. Neustarts der Sitzung haben das Einplanen bis 09:27 verzögert.
- 2026-11-09 Abendlauf (für 10.11.): 0 Videos. ElevenLabs weiter 9.705/10.000 (Rest 295 Zeichen, Reset 07.12.2026), kein neuer Key hinterlegt. Nutzer informiert.
- 2026-11-09: Nutzer hat keinen ElevenLabs-Key mehr → kostenlose Piper-Stimmen geladen (huggingface.co + us.aws.cdn.hf.co in Umgebung freigeschaltet): de_DE-thorsten-high, de_DE-thorsten_emotional-medium (Sprecher 4 = neutral). Hörproben A/B/C in notizen/stimmproben/, Nutzer soll eine wählen. Keine neuen Gratis-Konten anlegen (verstößt gegen ElevenLabs-Regeln).
- 2026-11-09 **Stimme C gewählt** („Thorsten tief“ = Piper de_DE-thorsten-high, gepitcht, `voice: "piper:thorsten-tief"`), ab jetzt für neue Videos (kein ElevenLabs-Key mehr). Modelle liegen nicht im Repo (gitignored) → bei neuer Sitzung von huggingface.co laden (siehe DAILY.md).
- 2026-11-09 **BUG gefunden:** seit 07.11. (Schwarzbild-`silence`-Code) wurde die Sprecherstimme nur in Schwarzbild-Szenen gemischt → die 5 Videos vom 08.11. und 09.11. liefen fast OHNE Sprecher. Behoben in render.py. Die 5 werden mit gecachter George-Stimme neu gerendert (kein Kontingent nötig) und als korrigierte Fassung neu eingeplant; Nutzer soll die stummen Originale löschen.
- 2026-11-10 (morgens, nach Neustarts): korrigierte Fassungen eingeplant. 10.11.: 422809116 Pompeji 10:00, 422809468 Flache Erde 16:00, 422809642 Top-3 Tode 18:00. 11.11.: 422817715 Dürer 10:00, 422818208 Top-3 Zitate 16:00. **11.11. 18:00 noch frei → Abendlauf 10.11. macht nur 1 neues Video (Stimme piper:thorsten-tief) für 18:00.** Nutzer soll die 5 stummen Originale löschen.
- 2026-11-10 Abendlauf (für 11.11.): 1 neues Video mit Stimme C: 423701214 Mythos Hexenverbrennung (72 s) 18:00. Abend-Aufgabe (Trigger-Prompt) auf piper:thorsten-tief umgestellt. Erfahrung Stimme C: ~17 Zeichen/s → für 72 s ca. 1.200 Zeichen Sprechtext.

- 2026-11-13: Nutzer: „ab jetzt verwende keine Hintergrundmusik mehr“ → nur noch video_ohne_musik.mp4 posten. 12.11.-Videos waren wegen Worker-Neustart nie eingeplant → am 13.11. ohne Musik eingeplant: 426664210 Vasa 10:00, 426665611 Nero 16:00, 426665678 Top-3 Kriege 18:00.
- 2026-11-14 bis 17.11.: **Blocker Einplanen.** Seit 14.11. nachmittags bleibt jeder Metricool-`createScheduledPost`-Aufruf an einer Freigabe-Abfrage hängen, die niemand beantwortet; danach startet der Worker neu. Folge: Top-3 Tödliche Mode (fertig, Raw-Link 2026-11/2026-11-14-top3-toedliche-mode-nomusik.mp4) ist bis heute NICHT gepostet; 15.11. und 16.11. blieben leer. Am 14.11. liefen noch: 427908943 Lissabon 13:00 (10:00 verpasst), 427979529 Eiserne Jungfrau 16:00. Lösung braucht den Nutzer: Metricool-Einplanen für diese Sitzung dauerhaft erlauben (Berechtigungsmodus / „Immer erlauben“).
- 2026-11-17 Abendlauf: Blocker besteht weiter (keine Antwort vom Nutzer, 17./18.11. leer). Keine neuen Videos produziert, kein Einplan-Versuch (hängt sonst die Sitzung auf). Erst weitermachen, wenn der Nutzer das Einplanen erlaubt hat.
- 2026-11-18 Abendlauf: Blocker unverändert, keine Antwort vom Nutzer, 19.11. leer. Wieder pausiert.
- 2026-11-19 Abendlauf: Blocker unverändert, keine Antwort, 20.11. leer. Pausiert.
- 2026-11-20 bis 22.11.: Abendläufe kamen gesammelt am 22.11. an. Blocker unverändert, keine Antwort vom Nutzer, nichts eingeplant (bis 23.11. leer). Pausiert.
- 2026-11-23 Abendlauf: Blocker unverändert, keine Antwort, 24.11. leer. Pausiert.
- 2026-11-24 Abendlauf: Blocker unverändert, keine Antwort, 25.11. leer. Pausiert.
- 2026-11-25 Abendlauf: Blocker unverändert, keine Antwort, 26.11. leer. Pausiert.
- 2026-11-26 Abendlauf: Blocker unverändert, keine Antwort, 27.11. leer. Pausiert.
- 2026-11-27 Abendlauf: Blocker unverändert, keine Antwort, 28.11. leer. Pausiert.
- 2026-11-28 Abendlauf: Blocker unverändert, keine Antwort, 29.11. leer. Pausiert.
- 2026-11-29 Abendlauf: Blocker unverändert, keine Antwort, 30.11. leer. Pausiert.
- 2026-11-30 Abendlauf: Blocker unverändert, keine Antwort, 01.12. leer. Pausiert.
- 2026-12-01 Abendlauf: Blocker unverändert, keine Antwort, 02.12. leer. Pausiert.
- **2026-12-02 NEUE CONTENT-RICHTUNG:** Der Nutzer will seinen Content ändern und hat 5 Referenzvideos geschickt (Pixel-Art, Heilung von Alltagsverletzungen im Querschnitt). Sein Auftrag: Stil, Grafik und Nische kopieren, aber realistischer, spannender und anschaulicher machen.
  - Nische: „Körper von innen“ (Heilungs-Zeitraffer).
  - Analyse: `dokumente/2026-12-02-analyse-neue-nische-koerper.md`.
  - Neuer Renderer: `video-studio/koerper.py`.
  - Testvideo Papierschnitt: `videos/2026-12-02-test-papierschnitt/`, 41 s, an den Nutzer geschickt, Feedback offen.
  - Bis zur Rückmeldung nichts posten. Die Abend-Aufgabe (History) ist durch den Metricool-Blocker ohnehin pausiert.
- 2026-12-02 Feedback zum Testvideo: „sieht gut aus“. Neue Regeln für das Format „Körper von innen“:
  - **ohne Sprecher, mit Hintergrundmusik, für alles ein Soundeffekt**
  - **sehr einfach**, auch ohne Sprecher verständlich
  - Version 2: `videos/2026-12-02-test-papierschnitt-v2/`, 30 s, 9 nummerierte Schritte, an den Nutzer geschickt.
  Der Nutzer wollte außerdem einen Prompt, um seine Social-Media-Accounts einzurichten: `dokumente/2026-12-02-prompt-social-media-einrichten.md`.
  Offen: Accountname, ob neue Accounts angelegt werden, Feedback zu v2.
- 2026-12-02: **ALLES AUF ENGLISCH** (Nutzer-Wunsch) für das Format „Körper von innen“: Texte im Video, Beschriftungen, Zähler (SLOW MO, SEC, MIN, HR, DAY), Captions, Accounts. Englische Testfassung: `videos/2026-12-02-test-papercut-en/` (an den Nutzer geschickt). Englischer Setup-Prompt: `dokumente/2026-12-02-prompt-social-media-setup-english.md`.
- 2026-12-02: Recherche „Wie große YouTuber und Agenturen Thumbnails und Videos bauen“ → `dokumente/2026-12-02-recherche-thumbnails-und-videos.md`. Umgesetzt im Renderer und festgehalten im neuen Playbook `playbook/KOERPER-PLAYBOOK.md`:
  - sichere Bildbereiche
  - Hook in 2. Person ab dem ersten Bild
  - Loop-Ende
  - automatisches Cover 9:16, Thumbnail 16:9 und Glance-Test
  - Caption und Upload-Paket
- 2026-12-02: Nutzer: „speichere das alles in meine Setup“. Das neue Format „Body From the Inside“ ist jetzt das **Haupt-Setup** in CLAUDE.md (oben). History ist als alt/pausiert markiert. Der „generiere“-Ablauf steht in `playbook/KOERPER-PLAYBOOK.md`.
- 2026-12-02: Wunsch **„jedes Video soll eigene Thumbnail und Titel haben“** und **„Thumbnails mehr rot“**.
  - Umgesetzt: `K.make_thumbnails` (Rot-Design) und `META` pro Video.
  - Doppelte Titel werden über `meta.json` automatisch blockiert.
  - Neues Papierschnitt-Cover an den Nutzer geschickt.
- 2026-12-02: Nutzer will das Thumbnail IM Video, und zwar **am Ende** (letzte ~0,1 s, 3 Bilder). Umgesetzt in koerper.py (encode tail_image), gilt für alle Videos.
- 2026-12-02 Abendlauf (History-Trigger): History ist laut Setup pausiert, der Nutzer hat auf „Body From the Inside“ (englisch) umgestellt. Keine History-Videos produziert, nichts eingeplant. Der Trigger muss auf das neue Format umgestellt werden, sobald die neuen Accounts in Metricool verbunden sind.
- 2026-12-03 Abendlauf (History-Trigger): History pausiert, keine Antwort vom Nutzer. Nichts produziert, nichts eingeplant.
- 2026-12-04 Abendlauf (History-Trigger): History pausiert, weiterhin keine Antwort vom Nutzer. Nichts produziert, nichts eingeplant.
- 2026-12-05 Abendlauf (History-Trigger): History pausiert, weiterhin keine Antwort vom Nutzer. Nichts produziert, nichts eingeplant.
- 2026-12-06 Abendlauf (History-Trigger): History pausiert, weiterhin keine Antwort vom Nutzer. Nichts produziert, nichts eingeplant.
- 2026-12-07 Abendlauf (History-Trigger): History pausiert, weiterhin keine Antwort vom Nutzer. Nichts produziert, nichts eingeplant.
- 2026-12-08 Abendlauf (History-Trigger): History pausiert, weiterhin keine Antwort vom Nutzer. Nichts produziert, nichts eingeplant.
- 2026-12-09 Abendlauf (History-Trigger): History pausiert, weiterhin keine Antwort vom Nutzer. Nichts produziert, nichts eingeplant.
- 2026-12-10: Nutzer hat 2 Referenzvideos geschickt (Karmin aus Schildläusen in 3D und Skorpionstich in Pixel-Art).
  - Analyse in `dokumente/2026-12-10-analyse-referenz-stiche-und-karmin.md`, auf Wunsch gespeichert.
  - Neue Format-Regeln im KOERPER-PLAYBOOK: 3-Takt-Hook, Zoom X1/X100/X500, 4 Stufen, HP-Balken, Untertitel-Box, Zwischenschnitte, HEALED-Checkliste.
  - Neues Thema: Tierstiche und -bisse ALLGEMEIN (nicht nur Skorpion), als Serie „Animal Stings & Bites“.
- 2026-12-10: Nutzer will bei jedem Stich und jeder Verletzung im Video einen ganz kurzen Kamera-Ruck (0,2–0,3 s, steht im KOERPER-PLAYBOOK). Testvideo noch NICHT bauen, erst auf Ansage.
- 2026-12-10: Nutzer will jetzt doch einen SPRECHER (englisch, wie in den Referenzvideos), über ElevenLabs (Key als Netzwerk-Secret, funktioniert, Gratis-Plan, Kontingent zurückgesetzt). 6 Proben in notizen/stimmproben-en/ (A Brian, B Liam, C Charlie, D Daniel, E George, F Alice). Wahl des Nutzers ist noch offen.
- 2026-12-10: **Sprecher gewählt: ElevenLabs „Liam“** (TX3LPaxmHKxFdv7VOQHJ, eleven:liam) für „Body From the Inside“. Das Setup ist jetzt MIT Sprecher, Musik leise darunter, Effekte und Bildtexte bleiben. Steht in CLAUDE.md, im KOERPER-PLAYBOOK und in render.py.
- 10.12.2026: Nutzer wollte das Papierschnitt-Video im neuen Format mit Sprecher Liam -> `video-studio/koerper_papercut.py` gebaut (nutzt Grafik aus koerper_papierschnitt.py), Ausgabe `videos/2026-12-10-papercut-liam-en/`. Diese Datei ist ab jetzt die Vorlage für neue Themen.
- 10.12.2026: Nutzer fand das Papercut-Video gut („sieht gut aus“) und wollte als nächstes Thema den Skorpionstich -> `video-studio/koerper_skorpionstich.py` (Fuß + Skorpion in Seitenansicht per Code, Gift/Nerven/Abwehr im Querschnitt, Zwischenschnitt Fuß->Gehirn, Erste-Hilfe mit GET MEDICAL HELP), Ausgabe `videos/2026-12-10-scorpion-sting-en/`.
- 10.12.2026 (abends, ~21:37 Berlin): täglicher History-Auftrag gefeuert, History-Kanal pausiert -> nichts produziert, nichts eingeplant (Nutzer arbeitet an „Body From the Inside“). Heute fertig: Papercut + Skorpionstich mit Liam.
- 10.12.2026: Nutzer-Wunsch, gilt ab jetzt IMMER: 1) KEINE Hintergrundmusik in „Body From the Inside“ (Papercut + Skorpion ohne Musik neu gemischt, build_audio music=False Standard). 2) Jedes Video kreativ mit neuen Grafiken und neuen Effekten, nicht immer gleicher Stil (notizen/stil-log.md). 3) Immer /ig-viral:ig-viral in der eigenen Nische benutzen, Funde in eigenen Stil umwandeln und speichern (notizen/ig-viral-funde.md + Playbook). Nicht sofort suchen, nur bei der nächsten Ideen-Runde/neuem Video.
- 10.12.2026: Nutzer will die Videos zu den besten Metricool-Zeiten mit passenden viralen Hashtags posten. In Metricool ist nur der alte History-Account verbunden; Nutzer-Entscheidung: ERST neue englische Accounts verbinden, dann einplanen. Plan + Hashtags vorbereitet: playbook/POSTING-PLAN-KOERPER.md (IG+TikTok 10:00, YouTube Short 16:00, Tag 1 Papercut, Tag 2 Skorpion). Nach dem Verbinden die besten Zeiten neu abfragen.
- 10.12.2026 (spät): Nutzer klärt: waswirklich.geschah ist DERSELBE Account, Nische komplett auf „Body From the Inside“ umgestellt. Dort posten. Eingeplant: Papercut Fr 11.12. (IG 463060555 + TikTok 463061012 um 10:00, YouTube Short 463060788 um 16:00), Skorpion Mo 14.12. (IG 463061229 + TikTok 463061297 um 10:00, YouTube 463061393 um 16:00). Medien: waswirklich-videos/2026-12/. Einplanen per Metricool lief ohne Freigabe-Hänger.
- 10.12.2026: Nutzer fragt nach Vorschaubild -> bei TikTok/YouTube nachgetragen (neue IDs: TikTok 463062998/463063169, YouTube 463063087/463063312). Regel: videoThumbnailUrl IMMER bei allen Plattformen setzen.
- 11.12.2026: NEUE TÄGLICHE AUFGABE „Body From the Inside“: jeden Abend 21:37 3 Videos (1 Stich/Biss, 1 Alltagsverletzung, 1 Körperreaktion) für morgen 10/16/18 Uhr auf IG+TikTok+YouTube, selbst posten ohne Rückfrage, Nutzer prüft im Planer. Nutzer kauft größeren ElevenLabs-Plan (Gratis reicht nur ~5 Tage). Ablauf: playbook/DAILY-KOERPER.md. Trigger trig_0115RRkWZGXF2QRWx1NJ62P2 umgestellt (History-Prompt ersetzt).
- 11.12.2026: Regel ElevenLabs: Wenn Guthaben leer -> GAR NICHT produzieren, bis Nutzer den Plan kauft (keine Ersatzstimme). Papercut: IG um 10:00 veröffentlicht, TikTok um 10:07 noch „publishing“, YouTube kommt 16:00.
- 11.12.2026: Nutzer: jedes Video auf allen Plattformen zur selben Uhrzeit. Paper Cut YouTube auf 10:20 (463620390), Skorpion komplett auf heute 16:00 (IG 463620531, TikTok 463620574, YT 463620668). Montag ist wieder frei.
- 11.12.2026: Wochenende wird auch gepostet. Metricool-Zeiten Sa/So: 10:00, 12:00, 18:00 (statt 16:00). Mo–Fr bleibt 10/16/18. Gespeichert in POSTING-PLAN-KOERPER.md, DAILY-KOERPER.md, Trigger-Prompt.
- 11.12.2026: TikTok-Vorschau war weiß (videoThumbnailUrl wird ohne TikTok-Business ignoriert). Neue Regel: TikTok bekommt videoCoverMilliseconds = Länge minus 70 ms (letztes Bild = Cover). Skorpion-TikTok umgestellt (neue ID 463624544). Paper Cut TikTok ist schon online, Vorschau nur in der TikTok-App änderbar.
- 11.12.2026: Nutzer will /ig-human:ig-human auch für den Sprechertext (vor ElevenLabs). Skorpion-Text: FAIL (SPECIFICITY 0, keine Zahlen). Regel im Playbook.
- 11.12.2026: Skorpion-Stimme hatte Pausen/komische Laute: ElevenLabs-Reste am Satzende (s3: 1,2 s Stille + Klick, s4: 0,8 s + Silbenrest). Neu: K.clean_voice() in koerper.py, Skorpion ohne neue ElevenLabs-Zeichen neu gerendert (33,0 s, -15,2 LUFS, keine Stille außer am Ende).
- 11.12.2026: Nutzer will Google Flow für manche Bilder testen (z. B. Körper-Frame). Flow hat keine API, Gemini-Key hat der Nutzer nicht. Test stattdessen mit SDXL-Turbo lokal (Hugging Face, kein Key).
- 11.12.2026: Cover als erstes Bild im Video (0,2 s) vorgeschlagen, damit TikTok/YouTube es als Vorschau nehmen (YouTube-Kanal nicht verifiziert -> Thumbnail-Upload scheitert). Nutzer hat Metricool-Austausch abgebrochen, wollte erst sehen. Noch nicht entschieden.
- 11.12.2026: KI-Körperbild (SDXL-Turbo, img2img auf Code-Vorlage, strength 0.82, Seed 5) im Skorpion getestet. Nutzer: „sieht gut aus, ich will dass du alle Bilder so erstellst“. Regel 6 im KOERPER-PLAYBOOK, CLAUDE.md, DAILY. Ersetzt die alte Regel „keine KI-Bilder“.
- 11.12.2026: Skorpion v3 (alle Bilder KI) gefällt dem Nutzer („viel besser“) → JEDES Video soll so aussehen, passend zum Thema (Playbook Regel 7). Cover 0,2 s am ANFANG jedes Videos (Regel 8, `K.COVER_HEAD_SEC`), TikTok videoCoverMilliseconds = 100.
- 11.12.2026: Skorpion v3 in die 3 Posts 16:00 getauscht (IG 463805345, TikTok 463805555 Cover 100 ms, YT 463805437), KI-Kennzeichnung an, weil Fuß fotorealistisch.
- 11.12.2026: Nutzer will NICHT ständig nach Erlaubnis gefragt werden. Videos in diesem Kanal bauen, hochladen, in Metricool einplanen oder austauschen ohne Rückfrage. Fragen nur bei Geld (ElevenLabs-Plan), Stimme wechseln, Löschen von schon Veröffentlichtem, Stickman-Accounts.
- 11.12.2026: Skorpion nochmal gepusht, jetzt mit NEUEM KI-Cover als Vorschau (IG 463813856, TikTok 463813984, YT 463813901). Vorher hing noch das alte gezeichnete Cover als Thumbnail dran.
- 11.12.2026: Nutzer hat Metricool-Werkzeuge im Connector auf „Immer erlauben“ gestellt → tägliche Aufgabe sollte ohne Erlaubnis-Fenster posten können.
- 11.12.2026 16:00: Skorpion v3 online: IG https://www.instagram.com/reel/Dg0BBvLhibH/ · TikTok https://www.tiktok.com/@waswirklich.geschah/video/7718063491717827862 · YT https://www.youtube.com/shorts/ytzvLBDAAHM (Thumbnail-Warnung, Kanal nicht verifiziert). IG/TikTok brauchten ca. 10 min.
- 11.12.2026 abends: NEUER POSTING-ABLAUF. Metricool und waswirklich-videos nicht mehr benutzen. Videos ins Repo Hossein-creator/tool (videos/ + schedule.yml, main), GitHub Actions postet alle 15 Min. Konten bodyfromtheinside_yt/_ig/_tt. Test-Post id 2026-12-11-test-scorpion (Skorpion v3) um 22:05, nur YouTube unlisted + TikTok privat. INSTAGRAM ERST, WENN DER NUTZER DEN TEST FREIGIBT (dann hier eine Zeile „Test freigegeben“ ergänzen). Täglicher Auftrag trig_0115RRkWZGXF2QRWx1NJ62P2 auf neuen Ablauf umgestellt.
- 11.12.2026 22:05: Sa 12.12. im Tool eingeplant (Commit 1f54fe4): 2026-12-12-mosquito-bite 10:00, 2026-12-12-splinter 12:00, 2026-12-12-goosebumps 18:00, nur YT public + TT (IG wartet auf Test-Freigabe). ElevenLabs danach 4127/10000. Neuer Unterbau koerper_v3basis.py.
- 11.12.2026 22:25: Test-Ergebnis: YouTube done (unlisted) https://youtube.com/shorts/LZ6Em7LYqf0. TikTok status retry, Fehler unaudited_client_can_only_post_to_private_accounts → TikTok-KONTO muss in der App auf privat stehen, solange die App nicht geprüft ist (Nutzer-Aufgabe, nicht accounts.yml anfassen). Instagram weiter erst nach Freigabe.
- 12.12.2026 12:05: Im Tool hat der Zeitplan (cron im Workflow Videos posten) seit Erstellung NIE ausgelöst (0 Läufe mit event=schedule), nur Handstarts. Ich habe von Hand gestartet (workflow_dispatch per gh api geht): YT Mücke https://youtube.com/shorts/piU4u2PtT3M, Splitter https://youtube.com/shorts/_VpmW2lCa8c. TikTok: Refresh-Token ungültig → Nutzer muss TikTok neu verbinden. Bis der Zeitplan geht: nach jedem Slot von Hand dispatchen (Erinnerung 18:03 trig_01Ub8pr2StYrzoLXX9h4m2MP). Achtung: Posts > 12 h überfällig werden übersprungen.
- 12.12.2026: Nutzer will Cover als Vorschaubild auf YT, IG und TikTok. Prompt an Tool-Session gegeben (thumbnails.set, IG cover_url, TT cover_timestamp_ms 0). Ab jetzt jedes Video mit videos/<id>.jpg im Tool-Repo.
- 12.12.2026: Nutzer will zusätzlich Gesundheits-/Ernährungs-Videos (Serie „Food Inside You“ auf dem Kanal Body From the Inside). Recherche mit /ig-viral gespeichert, Regeln in playbook/ERNAEHRUNG-PLAYBOOK.md. Erstes Test-Video gewünscht.
- 12.12.2026 18:03: Gänsehaut YT done https://youtube.com/shorts/xBlTJhSDX1I (Lauf 17:02 UTC von anderer Stelle gestartet, nicht von mir). YouTube-Vorschaubild failed 403 → Kanal unter youtube.com/verify per Telefon bestätigen (Nutzer). TikTok im Tool ausgeschaltet (enabled: false, Commit fafd2a4 der Tool-Session). Instagram postet inzwischen (Mücke + Splitter IG done mit Cover). Weiter 0 Läufe mit event=schedule.
- 12.12.2026 abends (Tages-Auftrag für So 13.12.): Bee Sting 10:00, Hot Pan Burn 12:00, Pruney Fingers 18:00 im Tool eingeplant (YT + TT-Eintrag; TT im Tool aus, IG weiter nicht ohne „Test freigegeben“). ElevenLabs danach 6373/10000. Walk-After-Eating-Test (Food Inside You #1) liegt fertig in videos/2026-12-13-walk-after-eating-en, NICHT eingeplant, Antwort des Nutzers steht aus.
- 13.12.2026: Rolle VIDEO (3-Sessions-Modell, siehe tool/HANDOFF.md). Instagram ist jetzt fest bei jedem Post (Tool-Regel), TikTok über TIKTOK_QUEUE.md -> LOKAL. Keine Posting-Läufe mehr selbst starten.
- 13.12.2026: Walk After Eating (Food Inside You #1) auf Nutzer-Wunsch heute 19:00 eingeplant (yt+tt+ig).
- 13.12.2026 abends (Tages-Auftrag für Mo 14.12.): Jellyfish Sting 10:00, Bruise 16:00, Brain Freeze 18:00 im Tool eingeplant (yt+tt+ig, Cover, TIKTOK_QUEUE, HANDOFF VIDEO-Abschnitt). ElevenLabs danach 8810/10000 (Rest 1190, reicht nur noch für ca. 2 Videos). Cover jetzt auch die letzte 1 s im Video (LOKAL-Bitte). Videos 39-46 s.
- 14.12.2026 abends (Tages-Auftrag für Di 15.12.): wegen ElevenLabs nur 2 Videos: Tick Bite 10:00, Hiccups 18:00 (16:00 bleibt frei). ElevenLabs danach 9803/10000 (Rest ca. 197 = KEIN weiteres Video mehr möglich bis Reset 09.01.2027 oder bis der Nutzer einen Plan kauft). Ab dem nächsten Abendlauf: nur Memory + HANDOFF-Vermerk + Meldung „ElevenLabs leer, keine Videos, bitte Plan kaufen“, nie eine andere Stimme.
- 15.12.2026: Nutzer analysiert Kanal „Körperwissen“ (Familien-Cartoon, Fehler-Moment, Schritte). Neues Serien-Format „The Harpers“ in Arbeit (HyperFrames, HTML+GSAP): feste Familie (Zoe 8, Max 13, Dad Mike, Mom Anna) + Hauptfigur Dr. Liam (Stimme Liam), Familie bekommt eigene passende Stimmen (Nutzer fügt neuen ElevenLabs-Key später hinzu). Wünsche: Figuren mit GANZEM Körper; FESTER Hintergrund passend zum Thema (zu Hause: Küche, Wohnzimmer …), keine wechselnden Farbflächen; Gefühle + Gedanken der Figuren zeigen (Gedankenblasen, Angst-/Panik-Anzeige); Zoom-Effekt NUR wenn inhaltlich nötig; Innenansicht realistisch und detailliert (Playbook Regel 9, gilt für alle Formate). Testfolge 1 „Nosebleed“ noch nicht im Repo, Nutzer will gefragt werden, ob gespeichert wird.
- 15.12.2026 mittags: Folge 1 „The Harpers – Nosebleed“ vom Nutzer abgenommen (Vorschau ohne Ton, KI-Bilder DreamShaper XL Lightning lokal ohne Schlüssel für alle Innenansichten, kurze Szene Blut läuft in den Magen). Gespeichert GETRENNT als neues Format: Ordner `harpers/`, Regeln `playbook/HARPERS-PLAYBOOK.md`. NEUER TAGESPLAN (Nutzer): gleicher Plan und gleiche Uhrzeiten, aber pro Tag 2 Harpers-Folgen + 1 Body-From-the-Inside-Video (Mo–Fr 10 H / 16 B / 18 H, Sa/So 10 H / 12 B / 18 H). Familienstimmen (Vorschlag Zoe=Jessica, Max=Will, Dad=Chris, Mom=Sarah) noch NICHT bestätigt. Bedarf ElevenLabs damit ca. 85.000 Zeichen/Monat. Gemini-/Google-Flow-Key will der Nutzer NICHT eintragen (nie wieder danach fragen), KI-Bilder lokal machen.
- 15.12.2026 abends: Nutzer hat ein ZWEITES ElevenLabs-Konto (neuer Schlüssel) und will BEIDE behalten. Ein Proxy-Schlüssel pro Umgebung, darum zwei Cloud-Umgebungen: `satistify` (altes Konto, leer bis Reset 09.01.2027) und `satistify Konto 2` (env_01UMa7bvdgDU3XKY5uWtNYLF, neues Konto, gleiche Hosts + Setup-Skript). Diese Session läuft seit 15.12. auf `Konto 2`. Den Schlüssel trägt der Nutzer selbst in den Einstellungen ein (Network secrets, Host api.elevenlabs.io, Header xi-api-key). Vor jedem Lauf Guthaben prüfen (`/v1/user/subscription`); ist ein Konto leer und das andere voll, mit `switch_environment` wechseln (Nutzer bestätigt per Klick).
- 15.12.2026 abends: Nutzer: „richte alles ein, den Schlüssel trage ich am Ende ein“. Harpers-Ton fertig gebaut: `harpers/tools/ton.py` (ElevenLabs mit Zeitstempeln, Stimmen aus `harpers/lib/stimmen.json`, automatische Soundeffekte aus der Animation, Cover 0,2 s vorne + 1 s hinten). Mit lokaler Platzhalter-Stimme getestet (63,6 s, 147 Effekte), echte Stimme fehlt noch, bis der Schlüssel für Konto 2 eingetragen ist. Familienstimmen weiter „bestaetigt“: false.
- 15.12.2026 abends: Nutzer hat die Familienstimmen BESTÄTIGT („Stimmen passen“): Zoe = Jessica, Max = Will, Dad = Chris, Mom = Sarah (ElevenLabs, `harpers/lib/stimmen.json` „bestaetigt“: true). Harpers-Folgen dürfen jetzt mit diesen Stimmen gemacht werden. Nie ohne Rückfrage wechseln.
- 15.12.2026 spät: Nutzer-Feedback zum Ton-Test: Stimmen klangen nach KI (das war nur die Platzhalter-Stimme), zu schnell, Szenen wechseln zu schnell (Dad-„Let's check“-Szene war kaum zu sehen). Wunsch: IMMER `/ig-human:ig-human` für Sprechertexte; etwas langsamer; Absätze nach Bedarf. Umgesetzt (Tempo 0.9, längere Pausen, Absatz nach jedem Abschnitt, Szenen mind. 2,4 s mit Pausen nur an Satzgrenzen), neue Testversion gezeigt. Nutzer will erst ansehen und dann „speichern“ sagen; erst DANN als feste Regel ins HARPERS-PLAYBOOK. Nutzer hat einen Schlüssel in den Chat geschrieben: NICHT benutzt, nie speichern; Nutzer soll ihn im Formular eintragen (Sitzung „ElevenLabs-Schlüssel Konto 2 eintragen“) und bei ElevenLabs erneuern.
- 15.12.2026 21:37 (Tages-Auftrag für Mi 16.12.): KEINE Videos. ElevenLabs-Schlüssel für Konto 2 noch nicht eingetragen (401 invalid_api_key), altes Konto leer. HANDOFF VIDEO vermerkt. Heutige Posts tick-bite + hiccups auf yt + ig done.
