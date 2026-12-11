# Posting-Plan „Body From the Inside“

> **NEU 11.12.2026 abends: Metricool wird NICHT mehr benutzt.** Gepostet wird über das eigene Tool `Hossein-creator/tool`
> (`schedule.yml`, GitHub Actions alle 15 Min.). Konten: `bodyfromtheinside_yt`, `bodyfromtheinside_ig`, `bodyfromtheinside_tt`.
> Ablauf: `DAILY-KOERPER.md` Schritt 8–9. Vorschau: Cover = erstes Bild, `instagram.thumb_offset: 0`, `tiktok.cover_timestamp_ms: 0`;
> YouTube wählt die Vorschau selbst (darum Cover als erstes Bild). TikTok vorerst nur privat (SELF_ONLY), bis TikTok die App geprüft hat.
> Instagram erst nach Test-Freigabe durch den Nutzer. Die Uhrzeiten unten gelten weiter. Alles zu Metricool unten ist nur noch Archiv.
>
> **Test 11.12.2026:** id `2026-12-11-test-scorpion`, 22:05, nur YouTube (unlisted) + TikTok (privat).

Stand: 10.12.2026. Quelle: Metricool „Best time to post“ (Brand 7558808, Zeitraum 11.–17.12.2026, Zeitzone Europe/Berlin).
Metricool rechnet die Werte aus Reichweite und Interaktion (Aufrufe, Likes, Kommentare, Teilen).

**Account:** `waswirklich.geschah` ist derselbe Account, nur mit neuer Nische (Nutzer, 10.12.2026). Die Werte stammen
noch aus der History-Zeit (deutsches Publikum). Nach 2–3 Wochen mit der neuen Nische neu abfragen. Wenn das Publikum
dann vor allem aus den USA kommt, verschieben sich die Spitzen in den deutschen Abend (US-Ostküste = Berlin minus 6 Stunden).

## Spitzen pro Plattform (Werte = Metricool-Punkte, höher ist besser)
| Plattform | Beste Stunden Mo–Fr | Bester Tag | Schwach |
|---|---|---|---|
| Instagram | **10:00** (bis 6.734), 11–12, **18:00** (bis 5.078) | Fr, Mi, Do | Sa/So etwa halb so stark, nach 21 Uhr |
| TikTok | **10:00** (bis 1.471), **18:00** (bis 1.386), 12:00 | Do, Mi, Fr | 11, 13–14 Uhr, Wochenende |
| YouTube | **16:00** (bis 12.033), 15:00, 10:00 | Mi, Do, Fr | nach 20 Uhr |

## Feste Zeiten für dieses Format
| Slot | Uhrzeit (Berlin) | Plattformen | Warum |
|---|---|---|---|
| A | **10:00** | Instagram Reel + TikTok | stärkste Stunde auf beiden |
| B | **16:00** | YouTube Short | stärkste Stunde auf YouTube |
| C (zweites Video am Tag) | **18:00** | Instagram + TikTok, YouTube 17:00 | zweite Spitze nach Feierabend |

- Pro Video: IG + TikTok um 10:00, dasselbe Video als YouTube Short um 16:00.
- Das stärkere Video bekommt den Slot 10:00 an einem Mi, Do oder Fr.
- Wochenende: Es wird auch Sa und So gepostet (Nutzer 11.12.2026), mit eigenen Zeiten, siehe unten.

## Wochenende (Metricool-Abfrage 11.12.2026 für Sa 12.12. und So 13.12.)
Punkte pro Stunde (höher ist besser). „Summe“ = jede Plattform durch ihre Tages-Spitze geteilt, dann addiert (max. 3,0).

| Stunde | Sa IG | Sa TikTok | Sa YouTube | **Sa Summe** | So IG | So TikTok | So YouTube | **So Summe** |
|---|---|---|---|---|---|---|---|---|
| 10:00 | 3.409 | 852 | 5.392 | **2,92** | 2.582 | 816 | 4.402 | **2,78** |
| 12:00 | 2.822 | 815 | 5.108 | **2,65** | 2.410 | 720 | 3.542 | **2,44** |
| 16:00 | 2.091 | 620 | 5.880 | 2,34 | 1.696 | 595 | 5.648 | 2,39 |
| 18:00 | 2.393 | 709 | 4.747 | **2,34** | 2.253 | 677 | 5.189 | **2,62** |
| 19:00 | 2.028 | 573 | 3.753 | 2,07 | 2.232 | 632 | 4.224 | 2,39 |

**Feste Wochenend-Zeiten (Sa + So): 10:00, 12:00, 18:00 Uhr** (Berlin), jedes Video auf allen 3 Plattformen gleichzeitig.
- 10:00 ist an beiden Tagen klar am stärksten, dort das beste Video.
- 12:00 ersetzt 16:00: am Wochenende ist Mittag auf Instagram und TikTok stärker als 16 Uhr.
- 18:00 bleibt (So sogar zweitbeste Stunde). Sa sind 16 und 18 Uhr gleich stark, 18 Uhr gibt mehr Abstand.
- Wochenende hat etwa 30–50 % weniger Reichweite als Mi–Fr. Deshalb nicht das stärkste Thema der Woche aufs Wochenende legen.

## Eingeplant (10.12.2026, Metricool-IDs)
| Termin | Video | Instagram Reel | TikTok | YouTube Short |
|---|---|---|---|---|
| Fr 11.12. | Paper Cut | 463060555 (10:00, online) | 463062998 (10:00, online) | 463620390 (10:20) |
| Fr 11.12. | Scorpion Sting (v3, alle Bilder KI, Cover vorne) | 463826028 (16:00) | 463826058 (16:00, Cover 100 ms) | 463826042 (16:00) |
Nutzer 11.12.: jedes Video auf allen 3 Plattformen zur SELBEN Uhrzeit (kein Extra-Slot 16:00 nur für YouTube). Skorpion von Mo auf Fr 16:00 vorgezogen.
Hinweis Metricool: TikTok braucht immer `tiktokData.title`, sonst Fehler.

## Vorschaubild (Nutzer-Wunsch 10.12.2026): IMMER bei JEDEM Post setzen
- `videoThumbnailUrl` = `cover_9x16.jpg` bei Instagram, TikTok UND YouTube (nicht nur Instagram).
- **TikTok anders (11.12.2026):** `videoThumbnailUrl` wird bei TikTok ohne Business-Konto still ignoriert, die Vorschau war beim Paper Cut weiß.
  Deshalb bei TikTok KEIN `videoThumbnailUrl`, sondern `videoCoverMilliseconds` = 100.
  Seit 11.12.2026 steht das Cover 0,2 s am ANFANG jedes Videos (KOERPER-PLAYBOOK Regel 8), also ist das erste Bild das Cover.
  (Alte Videos ohne Cover vorne: Videolänge in ms minus 70 = letztes Bild.) Vorher prüfen, dass das Bild dort das Cover zeigt.
- Grenzen der Plattformen: TikTok übernimmt ein eigenes Cover nur bei Business-Konten; YouTube zeigt eigene Shorts-Cover nur bei verifizierten Kanälen.
  Deshalb steckt das Cover zusätzlich im Video (0,2 s am Anfang + letzte 3 Bilder), damit es überall die Vorschau ist.

Medien: komprimierte Datei (`video_klein.mp4`) über das öffentliche Repo `Hossein-creator/waswirklich-videos`
(Raw-Link), Cover über `videoThumbnailUrl` mit `cover_9x16.jpg`. Captions und Hashtags je Plattform stehen in `upload.md`.

## Hashtag-Regeln
- Instagram: höchstens 5 Hashtags (Instagram-Grenze), 1–2 Thema + 2 Nische + 1 Format.
- TikTok: 5 Hashtags, Thema + Nische + Entdecken (`#sciencetok`, `#learnontiktok`).
- YouTube Shorts: `#shorts` + 2 in der Beschreibung, dazu 6–8 Tags.
- Immer zum Thema passend, keine fremden Trend-Hashtags ohne Bezug.
