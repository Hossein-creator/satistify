# Format „The Harpers“: Serie in der Nische „Inside Your Body“

Stand: 15.12.2026. Neues Format des Nutzers, getrennt von „Body From the Inside“ (Einzelvideo mit `koerper.py`).
Es wird auf denselben Konten gepostet (`bodyfromtheinside_yt/_ig/_tt`).
Täglich laufen **2 Harpers-Folgen und 1 Body-From-the-Inside-Video**, siehe `DAILY-KOERPER.md`.

Alles zur Serie liegt im Ordner `harpers/`:
- `harpers/SERIENBIBEL.md` beschreibt Figuren, Schauplatz und den Ablauf einer Folge.
- `harpers/lib/` enthält den gemeinsamen Code: Figuren (`chars.js`), Küche (`set.js`), Helfer (`head_part.js`), Untertitel (`tail_part.js`), Schriften, GSAP und `timing.py`.
- `harpers/tools/` enthält die Werkzeuge:
  - `ki_bilder.py` macht die KI-Bilder.
  - `shots.js` macht Standbilder.
  - `sheet.py` legt Standbilder als Übersicht nebeneinander.
  - `tpl_render.js` wandelt SVG-Vorlagen in PNG um.
- `harpers/episodes/JJJJ-MM-TT-epNN-thema/` ist eine Folge. Darin liegen `index.html`, `body_part.js` (die Folien), `script.json`, `script.txt`, `ki_jobs.json`, `tpl/`, `assets/` und `output/`.
- `harpers/build.sh <folge> [render|final]` baut die Folge.
- **Vorlage für neue Folgen:** `episodes/2026-12-15-ep01-nosebleed` (Folge 1, vom Nutzer abgenommen am 15.12.2026).

## Wünsche des Nutzers (15.12.2026, gelten immer)
1. **Feste Figuren wie in einer Serie.** Hauptfigur ist Dr. Liam (Arzt, Erzähler, Stimme ElevenLabs Liam).
   Dazu kommt Familie Harper: Zoe (8), Max (13), Dad (Mike) und Mom (Anna). Die Figuren haben immer **den ganzen Körper** und sehen immer gleich aus (`lib/chars.js`).
2. **Fester Hintergrund passend zum Thema:** zu Hause, also Küche, Wohnzimmer, Bad oder Garten.
   Keine wechselnden Farbflächen. Erlaubt sind nur Filter auf dem Hintergrund, also rot bei Gefahr, grau bei einem Fehler und unscharf bei einer Erklärung.
   Neue Räume kommen als neue Funktion in `lib/set.js` (wie `kitchenSVG()`).
3. **Gefühle und Gedanken der Figuren zeigen:**
   - Gedankenblase
   - Angst- oder Panik-Anzeige
   - Herzklopfen und Schweißtropfen
   - Erinnerung („Mom always said …“)
   - Liam erklärt kurz, warum jemand so handelt („Dad panics and does what his own mom always did.“)
4. **Zoom nur, wenn der Inhalt es braucht:** Es gibt keine Kamerafahrten und keine Dreh- oder Punch-Übergänge.
   Den Zoom in den Körper gibt es nur einmal pro Folge („Let's zoom in“, X1 → X100 → X500).
5. **Innenansichten realistisch und detailliert** (KOERPER-PLAYBOOK Regel 9). Der Hintergrund ist ein KI-Bild.
   Darüber liegen per Code Zellen, Blutkörperchen, Pfeile, Beschriftungen mit Linien und die Zoom-Stufe. „Nicht nur paar rote Adern.“
6. **KI-Bilder für jede Erklär-Szene im Körper und für jeden Handgriff**, klar und eindeutig, so wie in Folge 1:
   - Querschnitt des Kopfes
   - Speiseröhre und Magen
   - Gefäßnetz
   - Nase von der Seite
   - Gewebeschnitt

   Alle Texte, Pfeile und Bewegungen bleiben Code.
7. **Jede Folie hat einen großen Titel** (kleine gelbe Zeile und große farbige Zeile). Etwa jede Sekunde passiert etwas.
   Für jedes Ereignis gibt es einen Soundeffekt. Es gibt **keine Musik**.
8. **Englisch, sehr einfach.** Es gibt Karaoke-Untertitel in der Farbe des Sprechers, sodass man die Folge auch ohne Ton versteht.
9. **Tempo und Pausen (FEST, Nutzer sagte am 15.12.2026 „Speichern“, Referenz: Folge 1, 69,3 s):**
   - **Sprechertext IMMER mit `/ig-human:ig-human` prüfen** (`video-studio/tools/human_check.py`, PASS mit Zahlen), bevor ElevenLabs bezahlt wird.
   - **ElevenLabs `speed` 0.9** für alle Stimmen (`lib/stimmen.json`), etwas ruhiger als normal.
   - **Kaum Pausen.** Zwischen Sätzen 0,15 s, bei Wechsel der Figur 0,25 s, bei Abschnittswechsel (h → a → b …) zusätzlich 0,3 s
     (`lib/timing.py`: GAP 0.15, GAP_WHO 0.25, ABSATZ 0.30). Atempausen im Satz höchstens 0,22 s (`tools/ton.py` SATZ_PAUSE).
   - **KEINE Extra-Pausen**, um kurze Szenen zu strecken (der Nutzer will das nicht). `--szenen-pausen` nicht benutzen.
   - **Szenen nicht zu schnell weg:** Folienwechsel (`at(zeile, 'Wort')`) nur am Satzanfang. Steht eine Szene mit Text oder Sprechblase
     kürzer als etwa 2,5 s, kein neues Bild machen: die Figuren bleiben, und es wechselt nur der Titel im selben Bild
     (Beispiel Folge 1: Dad „Let's check!“ und „Most people get this wrong“ in einer Folie, 3,1 s).
   - Szenenlängen nach `build.sh` prüfen: `node harpers/tools/ton_helfer.js szenen $PWD/<folge>`.
   - Ziel 60–80 s. Pausen über 0,3 s messen (`ffmpeg ... silencedetect=n=-38dB:d=0.3` auf `ton/mix.wav`): nur an Abschnittswechseln erlaubt.

## Ablauf einer Folge (Formel aus Folge 1)
1. **Hook** in der 2. Person mit dem angekündigten Fehler, zum Beispiel: „Your little sister's nose won't stop bleeding. And Dad does the one thing that makes it worse.“
2. **Alltag:** zuerst die Szene, dann der Unfall, dann der Ausruf der Figur.
3. **Gefühle:** die Angst des Kindes und die Panik oder Erinnerung der Eltern.
4. **Fehler 1:** grau, rotes X und „WRONG!“. Danach zeigt ein KI-Querschnitt, *warum* es falsch ist (Folge 1: Blut läuft den Hals hinunter in den Magen).
5. **„Let's zoom in“:** Liam schrumpft. Es folgen die Innenansicht X100 und eine Zahl mit Quelle (Folge 1: 9 von 10 Nasenbluten kommen von der Nasenspitze).
6. **Ursache** im Alltag (Heizung, trockene Luft), dazu ein Gewebeschnitt X500.
7. **Schritte 1–3** mit Profilkarten, KI-Bild mit Finger und Timer.
8. **Gefühle 2:** Warum der zweite Fehler passiert (Ungeduld). Dann kommt Fehler 2 („This is where most people get it wrong“) mit dem Pfropf im Gewebe.
9. **„Save this“** mit Lesezeichen, dann Schritt 4: wann zum Arzt.
10. **Erleichterung:** Die Anzeigen fallen auf 0, Konfetti. Am Ende steht die Frage für die nächste Folge (A/B in die Kommentare).

Die Länge ist **höchstens 85 s inklusive Cover**, denn das Tool erlaubt nur 3–90 s. Das Ziel sind 60–80 s. Der Sprechertext hat ungefähr 1000–1100 Zeichen.

## Arbeitsschritte pro Folge
1. **Thema** aus dem Vorrat unten wählen. Gewinnt die A/B-Frage der letzten Folge, kommt dieses Thema zuerst.
   Neuen Ordner anlegen: `episodes/JJJJ-MM-TT-epNN-thema`. Darin `index.html` aus der Vorlage kopieren und `THE HARPERS · EP N` anpassen.
2. **Fakten** aus NHS, Mayo Clinic oder ähnlichen Quellen holen. Jede Zahl braucht eine Quelle (in `upload.md` notieren). Keine Heilversprechen.
3. **`script.json`** anlegen: `[id, sprecher, text]`, Sprecher ist `liam`, `zoe`, `max`, `dad` oder `mom`.
   Den Text mit `/ig-human:ig-human` prüfen (`video-studio/tools/human_check.py`, PASS mit Zahlen).
4. **KI-Bilder:** In `ki_jobs.json` stehen Name, Vorlage, Prompt und Stärke.
   - Die Vorlage wird per Code gezeichnet (SVG in `tpl/`) und grob in den richtigen Formen und Farben angelegt.
   - Aufruf: `python3 harpers/tools/ki_bilder.py harpers/episodes/<folge>`. Pro Bild und Seed dauert das etwa 70–90 s.
   - Beim ersten Mal lädt das Modell DreamShaper XL Lightning (7 GB, ohne Schlüssel).
   - Fehlen Pakete: `pip install torch diffusers transformers accelerate safetensors`.
   - Stärke 0,68–0,86: Ein niedrigerer Wert hält die Form, ein höherer bringt mehr Detail. Seeds 3 und 8 vergleichen.
   - Das bessere Bild als `assets/ki_<name>.jpg` speichern.
   - **Prüfen:** Ist es eindeutig? Ist es anatomisch richtig? Ist nichts Anzügliches, nichts Gruseliges und keine kaputte Hand zu sehen? Sonst das Bild per Code ersetzen.
     In Folge 1 fehlten beim „Pinch“-Bild die Finger. Deshalb gibt es dort das KI-Seitenbild der Nase mit einem Finger aus Code.
5. **Folien** in `body_part.js`. Ein neues Thema bekommt neue Bewegungen, die Bausteine aus `lib/head_part.js` können weiter benutzt werden.
   - Die Zeiten hängen an Wörtern: `at('a4','into')`.
   - Beschriftungs-IDs dürfen keine CSS-Klassen ergeben. Zum Beispiel wurde aus `'lb'` die Klasse `lbl`, und das Bild war schwarz.
   - **Filter immer mit `tl.fromTo`** und Startwert (z. B. `{ filter: 'brightness(1) saturate(1)' }`, `immediateRender: false`). Ein `tl.to(..., { filter: ... })` ohne Startwert beginnt bei `brightness(0)`: das KI-Bild bleibt fast schwarz (Ep 3 und Ep 4, 16.12.2026).
6. **Bauen und prüfen:**
   - `bash harpers/build.sh harpers/episodes/<folge>`
   - `node harpers/tools/shots.js $PWD/harpers/episodes/<folge> 1,5,10,... <ordner>` und danach `sheet.py` (`NODE_PATH=/opt/node22/lib/node_modules`). Die Standbilder ansehen.
7. **Ton und fertiges Video (seit 15.12.2026): `python3 harpers/tools/ton.py harpers/episodes/<folge>`**
   - Stimmen pro Zeile über ElevenLabs `with-timestamps` (eleven_multilingual_v2), Stimmen aus `harpers/lib/stimmen.json`.
     Nur Stimmen mit `"bestaetigt": true`. Sonst bricht das Skript ab, dann ein Body-Video statt der Folge machen.
   - Prüft vorher das Guthaben. Reicht es nicht, bricht es ab: melden, nie eine andere Stimme.
   - Schon bezahlte Zeilen liegen in `<folge>/ton/voice_<id>.mp3` und werden nicht neu bezahlt. Darum `ton/` mit committen.
   - `K.clean_voice` entfernt Klicks und kürzt Pausen im Satz auf höchstens 0,22 s (Regel 9). Die echten Wortzeiten gehen nach `ton/align.json`, und `build.sh` nimmt sie automatisch (`timing.py --align`).
   - **Soundeffekte automatisch:** Jede Bewegung aus `lib/head_part.js` trägt ihren Effekt in `window.SFX` ein.
     Folienwechsel/Blitz = whoosh, pop = pop, Wackeln = hit, Figur kommt = step, Tropfen/Schweiß = drip, Herz = heartbeat, Anzeige steigt = rise, Linie = stretch, Blutstrom = bubble.
     Eigene Effekte in `body_part.js` mit `sfx(t, 'art', lautstärke)`. Arten stehen in `video-studio/koerper.py` (`extra_sfx`) und `render.py` (`sfx`).
   - Mischung wie Body From the Inside (`K.build_audio`): keine Musik, etwa -15 LUFS.
   - Das Bild wird ohne Ton gerendert (`output/video_stumm.mp4`, Qualität looks). Danach wird das Cover angesetzt: 0,2 s am Anfang und 1 s am Ende.
   - Das Cover ist das Standbild bei `cover_t` aus `<folge>/folge.json` (Standard 0,8 s, der Hook-Titel), ohne Untertitel und ohne Badge.
   - Ergebnis: `output/video.mp4` und `output/cover_9x16.jpg`. Das Skript bricht ab, wenn die Folge länger als 85 s ist.
   - Schalter: `--entwurf` rendert schnell (draft), `--nur-ton` rendert das Bild nicht neu. `--test` nimmt eine lokale Platzhalter-Stimme (piper, Modelle in `harpers/tools/.testvoices/`, nicht im Repo).
     **Ein `--test`-Video wird NIE hochgeladen.** Es heißt `TEST_platzhalterstimme_NICHT_POSTEN.mp4`.
8. **Cover** `output/cover_9x16.jpg` macht `ton.py`. Dann `caption.txt` (caption_check READY, human_check PASS) und `upload.md`.
9. **Einplanen** wie in `DAILY-KOERPER.md` Schritt 8–9b. Die id ist `JJJJ-MM-TT-harpers-epNN-thema`.

## Stimmen
- **Dr. Liam:** ElevenLabs Liam (TX3LPaxmHKxFdv7VOQHJ). Diese Stimme ist fest.
- **Familie (vom Nutzer bestätigt am 15.12.2026):** Zoe = Jessica, Max = Will, Dad = Chris, Mom = Sarah (IDs in `harpers/lib/stimmen.json`).
  Stimmen nie ohne Rückfrage wechseln.
- KI-Bilder: Bei zu flachem Ergebnis Stärke auf 0,82–0,86 erhöhen und den Prompt detaillierter machen (Ep7: Zunge, Salz, Eis erst flach, mit 0,85 realistisch). Prompt im Stil „medical 3d render … dark background“ (Ep6) wirkt deutlich realistischer als „professional medical illustration“ (Ep4/Ep5, eher flach). Bevorzugen.
- `pop()` blendet ein Element erst bei seiner Zeit ein, vorher ist es schon sichtbar. Elemente, die später in einer Folie erscheinen, am Folienstart mit `tl.set(el, {opacity: 0}, t)` verstecken.
- Verbrauch: Eine Folge braucht etwa 1100 Zeichen. Pro Tag sind das 2 Folgen plus 1 Body-Video, also etwa 2750 Zeichen. Im Monat ergibt das etwa 85.000 Zeichen.

## Themen-Vorrat (abhaken)
- ~~Nosebleed (Ep 1)~~
- Bee sting (A aus Ep 1)
- ~~Burned hand (Ep 2)~~
- Splinter
- ~~Scraped knee (Ep 4)~~
- ~~Bitten tongue (Ep 7)~~
- Brain freeze
- Hiccups
- Paper cut
- ~~Sunburn~~ (Ep 11, Schnee)
- ~~Wasp sting~~ (als Body-Video 31.12.)
- Tick bite
- Stinging nettle
- ~~Stubbed toe (Ep 5)~~
- Bump on the head
- Choking on water (nur harmlos, kein Erste-Hilfe-Ersatz)
- ~~Food too spicy~~ (Ep 9)
- ~~Fever (Ep 3)~~
- ~~Muscle cramp (Ep 6)~~
- ~~Pins and needles (Ep 8)~~
- ~~Allergic sneeze~~ (Ep 12, Staub)
- ~~Blister from new shoes~~ (Ep 10)
- ~~Cat scratch~~ (Body-Video 02.01.)
- Dog bite
- Jellyfish
