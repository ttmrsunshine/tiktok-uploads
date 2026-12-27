# REGELWERK R6-CLIPS (aus der Tiefenanalyse So 27.12.2026; Daten: 115 YouTube-Shorts, 137 TikToks, 41 Zuschauerkurven, 47 Referenzen, 150 Markt-Shorts, 40 TikTok-Ausreisser)
Rohdaten + Skripte: /home/claude/an27 (yl.pkl, tt.pkl, ret.pkl, own.pkl; NICHT ins oeffentliche Repo). Report fuer den Nutzer: artifact KL2ng893d7JPSysRUAHfP4.
## >>> GROESSTER FUND <<<
YT main 5.8.-25.11.2026: 142 Gameplay-Memes OHNE Facecam (Spieltext/TikTok-Schrift, Trend-Sound, absurde Szene) = 4,87 Mio Views, Median 10,3K, 71x >=10K, 9x >=100K (Maverick "All in a day's work" 770K, "Third time method" 287K, "Mannequin challenge" 286K, "Ela method" 280K, "lunch break" 252K). September-Median 33K.
Seit 26.11. (Claude): 76 Videos, 307K, Median 2,3K. Clips auf main Median 2,0K. Abstieg begann schon im Oktober/November (Woche ab 18.11. Median 3,9K), Ursache nicht bewiesen (YouTube-Regel 1.10. gegen Re-Uploads, Saisonverlauf, anderes Material).
"Method"-Videos: 5 Stueck, Median 107K. -> Fuer main braucht es wieder eigene Gameplay-Memes. Material fehlt: Nutzer fragen, woher die alten Szenen kamen. Bis zur Antwort nicht eigenmaechtig umstellen (Nutzer 12./16.12.: nur Clips).
## KERN
Der MOMENT entscheidet, nicht der Schnitt. Innerhalb unserer r9-Clips hat KEIN Schnitt-Merkmal (Laenge 7-21 s, Schnitte, Bewegung, Wortdichte, Endpause) Zusammenhang mit Views (|rho| <= 0,15; n=31). -> Zeit in die SUCHE stecken, Stil einfrieren.
## AUSWAHL: Punkte je Moment (0/1/2). Schneiden ab 7 von 10. Unter 7 = weglassen, auch wenn der Tag dann leer bleibt.
1. ALLTAG: Kennt das jeder Spieler aus eigenem Leben? (zu wenig Mauspad, Klo, Kumpel kann es nicht, erstes Mal mit Op X) 2 = sofort
2. NEU/NUETZLICH: zeigt etwas, das viele noch nie gesehen haben (Trick, Winkel, neues Feature, neue Waffe)? 2 = "what type of tech is that?"
3. OHNE VORWISSEN: Fremder versteht die Pointe ohne Streamer-Namen, Turnier, Chatwitz? 0 = SOFORT RAUS
4. BILD ZEIGT DIE POINTE: im Spielbild passiert es sichtbar (nicht nur erzaehlt, kein Menue/Warteschirm)
5. ZWEITE HAELFTE STAERKER ALS DIE ERSTE: Pointe/Wendung nach der Mitte, dann sofort Schluss
Pflicht dazu: Wochenthema sichtbar, positiver Ton, kein Leak, nichts Beleidigendes.
## MEDIANE YT (Views je Clip): Alltag 9,2K (5 von 7 >= 5K) | Tipp 4,4K | Neue Sache 4,0K (8 von 27) | Black-Ice/Skins 1,8K (0 von 5) | Clutch/Skill 1,8K (1 von 24) | Turnier-/Streamer-Insider 1,8K (3 von 12, Ausreisser Noor 20K, "Operator" 13,7K)
## VERBOTE
- KEINE reinen Clutches/1vX/"locked in". - KEIN zweiter Clip mit derselben Pointe: Rocket-League-Freund 25,4K -> 2,7K -> 1,3K; Mauspad 29K -> 12,9K; DOOM 24.12. Schnitt 11,3K -> 25.12. 3,1K.
- Je Thema max. 2 Clips pro Tag, max. 5 pro Woche, jeder mit anderer Pointe. - NIE derselbe Clip auf 2 YT-Kanaelen (34,5K vs 1,5K; 8,2K vs 1,7K).
- Titel: Alltagssatz ("When ...", "Bro needs ..."), Streamer-Name weglassen (kein Vorteil: 2,3K mit, 3,0K ohne).
## KURVE: Treffer und Flops verlieren in der 1. Haelfte gleich viel (66 vs 62 % bei Mitte). Unterschied kommt danach: bei 90 % der Laenge noch 51 % vs 37 %. -> 9-13 s, Pointe hinten, kein Nachlauf.
## POSTEN
- 73 % der Views kommen am 1. Tag, 16 % am 2. Nach 48 h ist ein Clip entschieden. Zweite Welle selten (DOOM-Meme, 5 Champs).
- Reihenfolge am Tag und Abstand (1-3 h) ohne messbaren Effekt -> viele Posts am 1. Tag sind ok, wenn die Clips gut sind.
- Wechsel der Themen im Tagesplan: nie 2x dasselbe Thema hintereinander.
## TIKTOK
- Clips haengen fest: Wiedergabe stieg von ~50 auf 71-80 %, Views blieben ~400 (main) / ~800 (orig1). Also Verteilung, nicht Qualitaet.
- Einziges Format mit >8K: Quiz "Only real Siege players get 5/5" (20,1K / 9,3K / 8,3K / 3,3K / 1,9K). 4 von 9 floppten: Karten-Quiz und "new season edition" mit <=30 % Wiedergabe. Allgemeine Operator-Fragen gewinnen. Auf YouTube Quiz nur 0,9-2,2K.
- TREND seit 19.12.: "Siege Krillion" (Quiz, seltene Antworten). Jynxzis erster Versuch 2,3 Mio. Spoit hat es am 18./19.12. gestreamt (VOD 2962148717, noch offen).
## MARKT (nur Ausreisser = Ueberlebende, keine Trefferquote): kleine Kanaele <10K Abos mit >100K: Alltag/Mitspieler-Gag, neuer Trick, Ranking, lustig. Dxstroy (6,3K Abos): "taught Spoit new tech" 1,7 Mio, "lowkey tech" 830K. Laenge dort meist 16-35 s.
## ABLAUF JE WOCHE
Mi: Themen -> themen.txt -> Vorrat bewerten (Punkte neu!) -> posten. Taeglich: neu.py, voll.py, Punkte vergeben, max. die besten 3-6. Do+Sa+Di: an27/auswert.py (48-h-Urteil), Thema mit 2 Flops stoppen, Thema mit Treffer mit ANDERER Pointe weiterfuehren.
