# STATUS

Task | wer | Stand | Commit | Beleg
---|---|---|---|---
0 | Leitung | bereit | (dieser Commit) | siehe «Task 0: Ausgangswerte», pruefung/task0-grundbau/bericht.md
1 | Leitung | bereit | | nachrichten/leitung-an-b.md 07.12. 15:30
2 | Leitung | bereit | (dieser Commit) | test_umbruch.sh 9/9 ok, pruefung/task2-vergleich/bericht.md
3 | Leitung | bereit | (dieser Commit) | pruefung/marker-liste.md, pruefung/m9-studio.html
4 | Opus B | läuft: Steps 1–4 fertig, Step 5 (Browser) offen | lernwerkzeug m9/b 86690ec, 196a703 | laut B: test-ho-marker 41 ok mit pruefung/m9-studio.html; alle-tests rot nur die 2 bekannten
5 | Opus B | läuft: Steps 1–4 gebaut, Browser gemessen (27 Seiten, quer 16–21) | m9/b d438f32 | laut B: test-ho-m9-echt 14 ok (Chromium headless), Gegenprobe b73cb54 rot
6 | Opus B | läuft: Steps 1–2 gebaut und gemessen, Step 3 offen | m9/b d438f32 | laut B: 1 Schriftblock, dateitext-sha gleich
7 | Opus B | offen | | 
8 | Opus B | offen | | 
9 | beide | offen | | 
10 | beide | offen | | 
11 | Leitung | offen | | 
12 | Leitung | offen | | 
13 | Leitung | offen | | 

## Task 0: Ausgangswerte (Leitung, 07.12.2026)

Schritte 1–3 erledigt in der Cloud-Sitzung. Deren STATUS-Eintrag wurde nie gepusht und ist hier neu geschrieben.

- Zweige: `m9/leitung` und `m9/b` sind auf GitHub angelegt. Lokal liegt der Worktree unter `Lernwerkzeug-Ueberarbeitung/.worktrees/m9-leitung` (gemessen).
  - `m9/leitung` = `b73cb54b` (gemessen, `git ls-remote`).
  - `m9/b` = `86690ecc` «m9 Task 4 (Teil): Zuordnung über Marker data-lw-quelle/-attr/-berechnet», ein Commit über `b73cb54b` (gemessen). Opus B hat also mit Task 4 begonnen. In `nachrichten/b-an-leitung.md` steht noch nichts.
- Bau: `neu/index.html` sha256 `d7cd5b11…` = Live-Fassung (Angabe der Cloud-Sitzung, hier nicht neu gemessen).
- Tests: `werkzeuge/q01/alle-tests.sh` ist schon bei `b73cb54b` ROT, 2 von 160 Reihen (Angabe der Cloud-Sitzung, hier nicht neu gemessen):
  - `test-m01-app-schliessen`: «HTML-Original speichert still»
  - Rundgang-Liste veraltet
  Diese 2 Reihen sind der **Ausgangswert**. Rot zählt erst, wenn mehr oder andere Reihen fehlschlagen.
- Lokaler Befund (gemessen): Eine kaputte Ref-Datei `.git/refs/remotes/origin/claude-studio 2` (Duplikat, zeigte auf ein fehlendes Objekt) hat `git fetch` blockiert. Sie ist mit Davids OK in den Scratchpad verschoben, nicht gelöscht.

### Task 0 Schritte 4–5 (07.12.2026, Haiku ausgeführt, Leitung nachgeprüft)
- Generator nach `generator/` kopiert (ohne png, __pycache__, dom.html, err.txt, sheet*.png, band-12.png), dazu `quelle/Modelllektion_Merkmal9_Planung_v2.docx`. Im Original-Ordner nichts verändert (gemessen: Änderungszeiten).
- `python3.11 -I bauen.py` → `ok 10 chapters 13 tables` (gemessen). Arbeitsfassung `Modelllektion_Merkmal9_Planung.html`, sha256 `d93eba2a…`.
- Chrome headless: `body data-pages="27" data-over="0" data-done="1"` (gemessen).
- `vergleich.py` Neubau-PDF gegen `messung/referenz/original.pdf`: **alle 27 Seiten gleich**, 0,000 % (gemessen). Die Leitung hat unabhängig nachgerechnet: 0 von 27 Seiten mit auch nur einem abweichenden Pixel. Also gibt es keine Diff-Bilder anzusehen.
- Schriften (`strings | grep /BaseFont`): in beiden PDFs dieselben 18 Einträge, nur Century Gothic normal, fett und kursiv (gemessen).
- Werkzeug-Hinweis: Im System-Python fehlt Pillow. `vergleich.py` läuft mit `/Users/davidbasic/Studio/.venv/bin/python3` (vorhanden, nichts installiert). `pdffonts` fehlt, `pdfinfo` und `pdftoppm` liegen in `~/.local/bin`.

### Task 2 (07.12.2026, Sonnet gebaut, Leitung nachgeprüft)
- `generator/tests/test_umbruch.sh`: 9 von 9 ok, Exit 0 (gemessen von der Leitung).
- Korrektur am Test (mit Davids OK): Block `q-3-2` hat die Klasse `keep`, nicht `p`. Das Suchmuster ist jetzt klassenunabhängig, die Prüfaussage bleibt (Plan Task 2 ergänzt).
- Pixelvergleich gegen `messung/referenz/original.pdf`: alle 27 Seiten gleich (gemessen).
- `seite.js` = Plan-Code, Zeichen für Zeichen (gemessen mit diff). 192 Block-IDs, keine doppelt. Alle Zeilen im Tabellenkörper haben eine ID, alle 13 Köpfe eine ID (gemessen).
- docx hat 0 feste Seitenumbrüche (gemessen von Sonnet). Typ `umbruch` gibt es nur in `bauen.py` (`{"t":"umbruch"}` in blocks.json).
- Arbeitsfassung sha256 `2868b8c2…`.

### Task 3 (07.12.2026, Haiku gezählt, Leitung nachgeprüft)
- `pruefung/m9-studio.html` = Arbeitsfassung (sha256 `2868b8c2…`).
- 25 erzeugte Seiten + Deckblatt + Inhaltsverzeichnis = 27. 294 × `data-lw-quelle`, 25 × `data-lw-quelle-attr`, 112 × `data-lw-berechnet`. 0 ungemarkerte Textstellen ausser 15 × «Fortsetzung» (`span.band-fs`, fester Skript-Text). Alle 192 Block-IDs kommen als Marker vor (gemessen, Leitung nachgezählt).

### Meldungen von Opus B (Übertragung durch die Leitung)
Opus B kann nicht nach `Modellektion` pushen (HTTP 403 aus dem Cloud-Container, auch nach Davids Freigabe). Darum legt B seine Nachrichten auf `lernwerkzeug` Zweig `m9/b` in `aenderungen/m9/b-an-leitung.md` ab. Die Leitung überträgt die STATUS-Zeilen hierher, mit «laut B» gekennzeichnet. Nachgeprüft werden sie erst in Task 10.
- 07.12.2026: übertragen aus `m9/b` `e48c0a8` (B-Nachricht 15:43, Container-Uhr).
- Befund von B (gemessen von B): Ohne Century Gothic ergibt die Datei 26 Seiten. Das alte Skript ergibt auch mit eingespeister Schrift 26, das neue `seite.js` (Task 2) wartet auf die Schrift und ergibt 27.
