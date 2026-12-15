# Serienbibel „The Harpers“ – Inside Your Body (Stand 15.12.2026, Folge 1 abgenommen)

## Idee
Jede Folge ist ein Notfall-Moment der Familie Harper zu Hause. Dr. Liam erzählt, zoomt in den Körper und zeigt die richtigen Schritte.
Englisch, etwa 60–80 s (max. 85 s mit Cover), Format 9:16, gebaut mit HyperFrames (HTML + GSAP).

## Figuren (fest, immer gleich)
| Figur | Rolle | Aussehen | Stimme (Familie: Vorschlag, wartet auf Zustimmung) |
|---|---|---|---|
| Dr. Liam | Hauptfigur, Sprecher, Arzt | türkiser Kittel, weißer Mantel, Brille | ElevenLabs Liam (fest) |
| Zoe (8) | kleine Schwester, meist die Verletzte | orange Locken, gelber Hoodie, Sommersprossen | Jessica (jung, hell) |
| Max (13) | großer Bruder, stellt die Fragen | rote Kappe, blaues Shirt | Will oder Charlie |
| Dad (Mike) | macht oft den typischen Fehler | Bart, rotes Karohemd | Chris |
| Mom (Anna) | ruhig, weiß manchmal Bescheid | blonder Zopf, lila | Sarah oder Bella |

## Schauplatz
Fester Hintergrund passend zum Thema: die Küche der Harpers (`lib/set.js`), später auch Wohnzimmer, Bad und Garten.
Die Kamera steht still, es gibt keine wechselnden Farbflächen. Nur Filter: rot bei Gefahr, grau bei Fehlern, unscharf bei Erklärungen.
Figuren immer mit ganzem Körper. Zoom nur, wenn der Inhalt ihn braucht (einmal pro Folge in den Körper, X100/X500).
Innenansichten: KI-Bild (realistisch, detailliert) plus Beschriftungen und Bewegung per Code.

## Ablauf einer Folge
1. **Hook** (2. Person + angekündigter Fehler): „Your little sister's … And Dad does the one thing that makes it worse.“
2. **Szene:** Alltag, dann der Unfall, Ausruf der Figur.
3. **Gefühle und Gedanken:** Gedankenblase, Angst- oder Panik-Anzeige, Herzklopfen, Schweißtropfen, Erinnerung („Mom always said …“).
4. **Fehler:** grau + rotes X + „WRONG!“, dazu der Grund im Querschnitt.
5. **„Let's zoom in.“** Liam schrumpft. Innenansicht, eine Zahl mit Quelle.
6. **Schritte 1–3** mit Haken, Timer und Zählern.
7. **Gefühls-Moment 2:** Warum der zweite Fehler passiert (Ungeduld, Panik).
8. **Zweiter Fehler** („This is where most people get it wrong“), dann „Save this for later“ mit Lesezeichen.
9. **Schritt 4:** Wann zum Arzt.
10. **Erleichterung:** Anzeigen fallen auf 0, Konfetti. Frage A/B für die nächste Folge in die Kommentare.

## Regeln
- Etwa jede Sekunde passiert etwas. Jede Folie hat einen großen schrägen Titel (klein gelb + groß farbig).
- Untertitel als Karaoke, in der Farbe des Sprechers.
- Fakten nach NHS/Mayo, keine Heilversprechen. Sprechertext vorher mit human_check prüfen (PASS).
- Für jedes Ereignis ein Soundeffekt, keine Musik.
