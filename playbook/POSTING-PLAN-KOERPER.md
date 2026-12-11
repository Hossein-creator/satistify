# Posting-Plan „Body From the Inside“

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
- Wochenende nur, wenn nötig (etwa halb so viel Reichweite).

## Eingeplant (10.12.2026, Metricool-IDs)
| Termin | Video | Instagram Reel | TikTok | YouTube Short |
|---|---|---|---|---|
| Fr 11.12. | Paper Cut | 463060555 (10:00, online) | 463062998 (10:00, online) | 463620390 (10:20) |
| Fr 11.12. | Scorpion Sting | 463620531 (16:00) | 463620574 (16:00) | 463620668 (16:00) |
Nutzer 11.12.: jedes Video auf allen 3 Plattformen zur SELBEN Uhrzeit (kein Extra-Slot 16:00 nur für YouTube). Skorpion von Mo auf Fr 16:00 vorgezogen.
Hinweis Metricool: TikTok braucht immer `tiktokData.title`, sonst Fehler.

## Vorschaubild (Nutzer-Wunsch 10.12.2026): IMMER bei JEDEM Post setzen
- `videoThumbnailUrl` = `cover_9x16.jpg` bei Instagram, TikTok UND YouTube (nicht nur Instagram).
- Grenzen der Plattformen: TikTok übernimmt ein eigenes Cover nur bei Business-Konten; YouTube zeigt eigene Shorts-Cover nur bei verifizierten Kanälen.
  Deshalb steckt das Cover zusätzlich als letzte 3 Bilder im Video, damit es überall als Vorschau wählbar ist.

Medien: komprimierte Datei (`video_klein.mp4`) über das öffentliche Repo `Hossein-creator/waswirklich-videos`
(Raw-Link), Cover über `videoThumbnailUrl` mit `cover_9x16.jpg`. Captions und Hashtags je Plattform stehen in `upload.md`.

## Hashtag-Regeln
- Instagram: höchstens 5 Hashtags (Instagram-Grenze), 1–2 Thema + 2 Nische + 1 Format.
- TikTok: 5 Hashtags, Thema + Nische + Entdecken (`#sciencetok`, `#learnontiktok`).
- YouTube Shorts: `#shorts` + 2 in der Beschreibung, dazu 6–8 Tags.
- Immer zum Thema passend, keine fremden Trend-Hashtags ohne Bezug.
