# >>> ZUERST auch /home/claude/REGELWERK.md lesen (Auswahl per Punkte, seit 27.12.) <<<
# STAND R6-CLIPS (zuerst lesen, gilt vor sched16.md) - Sa 26.12.2026, 15:50
## Jetzt
- Programmwoche VOLL: bis Mi 30.12. 16:00 NICHTS posten. Nur suchen, schneiden, Vorrat bauen. Gilt auch fuer die Aufgaben So/Mo/Di 10:15 und Mo 07:30 (deren alter Text sagt noch "einplanen").
- Nutzer sortiert gerade Accounts und Tools neu, neue TikTok/YouTube-Accounts kommen dazu. VOR dem naechsten Posten: S&C get_accounts, Buffer list_channels, vidIQ social_account_list, Metricool getBrandSettings neu abfragen. ALLE alten Kanal-IDs gelten als ungeprueft.
- Offen vom Nutzer: Rollen der neuen Accounts, Bedeutung "mainstream content", Wochenthemen Mi 16:00.
## Vorrat NEU So 27.12.: A1 (main, Beaulo) "When chat pays you for an ace you never got" 14 s, DOOM-Skin, eigene Geschichte Angebot->Tod->Siegerpose->Refund. URL Muster 2026-12-24_A1r9.mp4. NICHT gepostet.
- S&C geprueft So 27.12.: 0 geplante Posts. Offene alte Streams: Beaulo 2964220034, Ricci 2967247289.
## Vorrat (fertig, nicht gepostet, Ordner clips/w28/out bzw. w27/out)
- Stark: Z1 Teamkill Matchpoint, Y1 Ricci hasst Tachanka/DOOM-Skin (liegt auf YT main privat, evtl. noch mit Uhrzeit), P10 BFG (orig1 24K; auf main ggf. Sa 22:05 live gegangen -> pruefen).
- Turnier 19.12. (nur wenn Thema weiter gilt): O3, O4, K7, P4, P5, P7, Q6. Raus: P8, P12, P14, P15, Q1, Q3.
- S&C-Posts sind storniert, per restore_post zurueckholbar (Nummern in sched16.md).
## Regeln fuer neue Clips
1. Gag versteht auch jemand, der den Streamer nicht kennt. Sonst weglassen.
2. Reaktion/Action in Sekunde 1. 8-13 s. Ende max ~0,8 s nach letztem Wortbeginn.
3. Stil r9 bleibt eingefroren (kein Zoom, keine Badges, Komika Axis, Musik 6 dB unter Stimme).
4. 3-4 Clips/Tag/Kanal, erster Wochentag mehr. Bis zu 1 Aenderung gleichzeitig testen.
5. Unteres Bild = gleicher Moment wie Facecam. Untertitel Wort fuer Wort pruefen.
## Tests ab Mi
- A: lauteste Reaktion zuerst / B: normaler Ablauf (halb/halb), Vergleich nach 48 h ueber engagedViews/views und Wiedergabe-%.
- 1-2 Tipp-Clips mit klarem Nutzen.
## Ablauf
neu.py -> voll.py ID -> r_ID.md -> dlsec.sh -> w.py a b -> genNN.py -> q2.sh -> maske/zweit/Sicht -> up9.sh -> posten -> neu.py --fertig. Danach c_ID.mp4 loeschen.
## Wege (Stand vor dem Umsortieren)
S&C: ~6 YT-Uploads um 09:00 (privat+publish_at), TikTok jederzeit. vidIQ: 3 YT/Tag main. Buffer: 1 YT/Tag main. Metricool: Monatslimit voll, nicht nutzen.
## ACCOUNTS + TOOLS (geprueft Sa 26.12. 16:15)
- S&C (alle): TT main 945, TT orig1 523, TT NEU sunshine_r6s 1193 (kann oeffentlich posten) | YT main 522, YT orig1 555, YT NEU ytsunshine_r6s 1194 | Instagram 1195.
- vidIQ: nur YT main, 3 Uploads/Tag. Metricool: NICHT mehr benutzen (Nutzer).
- WINDSOR kann auf YouTube hochladen/aendern: Konto 135406 = YT MAIN (UCyynk...), 135407 = YT ORIG1 (UCw8z160...). upload_video (oeffentliche URL, max 100 MB, publish_at) + update_video_details. Plan = Trial, Ende unbekannt. Noch kein Upload getestet.
- Buffer: geht wieder (Sa 26.12. geprueft), sparsam abfragen.
- Empfehlung an Nutzer: Buffer = 3 YouTube-Kanaele; drittes Tool Zernio (2 Accounts frei, YT orig1 + YT neu), Connector https://mcp.zernio.com/mcp. TikTok alles ueber S&C. Neue Accounts = nur Beaulo (Vorschlag, noch nicht bestaetigt).
- GESTOPPT ueber Windsor (privat, Platzhalter-Zeit 31.01.2027, vorher neu setzen oder loeschen!): P10 VUT3cEzXC2o, Y1 FtqjJCm3iks, X2 p5S6GBE8UKc (main); P14 oL-XotXNHCs, P15 94Gzwdt_0Ug (orig1). Schon online: V1, Q5, P6.
## PLAN WOCHE AB MI 30.12. (Analyse Sa 26.12. 16:40, 89 eigene Shorts seit 28.11., Windsor)
- TOOLS OK: Zernio YT neu 6b2fdb6268b119b9ad6c429d, YT orig1 6b2fdb73cfad6f87924e797d (posts_create_post via call_tool: platformSpecificData title/visibility/madeForKids/categoryId, scheduled_for ISO; max 50 Posts/Tag/Account; NIE 3. Account verbinden = kostet). Buffer: YT main 6b2fda7f01be4a856c097bd1, YT orig1 6b2fda8d01be4a856c097ca5, YT neu 6b2fda9b01be4a856c097d5a (alte Buffer-IDs ungueltig, Limit wieder frei).
- BEFUND 1: Alle 6 Clips >=10K hatten >100 % Wiedergabe (106-149 %). >100 % -> Median ~4K, darunter ~1,8K. ZIEL: Loop/zweites Anschauen. Bleiber-Quote (engaged/views) sagt NICHTS voraus (Spearman -0,19) -> frueheren Satz "Start ist groesster Hebel" korrigieren.
- BEFUND 2: >17 s Median 1,9-2,3K, 9-13 s 3,8K. 6 von 89 >=10K. ~92 % der Views aus dem Shorts-Feed.
- BEFUND 3: eigenes DOOM-Meme (07.12.) 13,7K mit 64 Shares und 26 Likes/1000; fast alle Clips 0-2 Shares.
- BEFUND 4: YouTube 1.10.2026: Empfehlungen bevorzugen Originales, weniger Reichweite fuer Kanaele, die v. a. fremde Clips ohne eigenen Beitrag hochladen; Untertitel/Zuschnitt/immer gleiche Vorlage reichen laut Berichten nicht, Erlaubnis hilft nicht. TikTok: Fremdes ohne kreative Aenderung nicht im For-You-Feed. -> koennte TikTok-Schwaeche erklaeren (Vermutung).
- FOLGE: jeder Clip braucht eigene Aussage/Story (Einordnung im Text, Vorher/Nachher, Zaehler, eigene Pointe), nicht nur Untertitel. NIE denselben Clip auf mehreren Kanaelen. Vorlage variieren.
- MENGE: main 3-4/Tag (vidIQ 3 + Buffer 1), orig1 3/Tag (Zernio), neu 1-2/Tag nur eigene Clips (Zernio). TikTok je Kanal dieselben ueber S&C.
- RECHNUNG: Schnitt 4,3K/Clip -> 1 Mio/Woche braucht mehrere 100K-Hits, noch nie erreicht. Etappen: 300K -> 500K.
- FRAGE an Nutzer offen: 1 eigenes Meme/Erklaerclip pro Tag als Test ok? (er hatte Memes am 12./16.12. gestoppt)

## GEPRUEFT So 27.12. 19:40: S&C 7/7 Konten ok, Zernio 2/2 gesund, Buffer 3 YouTube-Kanaele verbunden, vidIQ nur main (5 Credits), Windsor Trial (nur 30 Tage Rueckblick -> jeden Mi Rohdaten nach an27/ sichern). Aufgaben: Mo 07:30, Mo-So 10:15, Mi 16:10 stehen.
- KORREKTUR: "Fr/Sa deutlich schwaecher" stimmt nur fuer main; orig1 K2 (Fr) steht bei 13,7K. "Spoit nur orig1" ist keine Regel mehr: BFG (Beaulo) 28K und K2 (Ricci) liefen auf orig1. Bester Clip des Tages auf den Kanal, der heute noch keinen starken hat.
- "A/B lauteste Reaktion zuerst" gestrichen: Start erklaert nichts. Neuer Test ab Mi: 1 Clip/Tag mit Moment aus der Kategorie Trick/Tech, 1 Alltag; Vergleich nach 48 h.
- Offene Streams nach Prioritaet: Spoit 2962148717 (Krillion + Loadouts), Spoit 2963330032, Beaulo 2964220034, Ricci 2967247289.
- Vorrat nach Punkten: A1 8, V-Typ; Y1 6 (Streamer-Wissen), Z1 8 (Teamkill = Alltag), P10 schon auf orig1 (nicht nochmal posten!). Turnier O3 O4 K7 P4 P5 P7 Q6: alle <7 -> raus.

## PLAN AB MI (Vorschlag im Report, wartet auf Freigabe des Nutzers fuer Memes + Quiz)
main 3/Tag (1-2 Gameplay-Memes + Clips), orig1 2-3 beste Clips (Streamer egal), YT/TT neu je 1 eigene Idee, TikTok + Quiz alle 2 Tage. Ohne Freigabe: nur Clips nach REGELWERK. Tests: Mi-Fr Meme vs Clip; ab Sa weniger Schnitte/leisere Pausen.
Offene Fragen: Herkunft der alten Meme-Szenen, 10-15 neue Szenen, Themen/Payout/"mainstream", neue Accounts, 3-5 beste Discord-Videos.
