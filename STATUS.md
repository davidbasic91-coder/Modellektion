# STATUS

Task | wer | Stand | Commit | Beleg
---|---|---|---|---
0 | Leitung | bereit | (dieser Commit) | siehe «Task 0: Ausgangswerte», pruefung/task0-grundbau/bericht.md
1 | Leitung | bereit | | nachrichten/leitung-an-b.md 07.12. 15:30
2 | Leitung | bereit | (dieser Commit) | test_umbruch.sh 9/9 ok, pruefung/task2-vergleich/bericht.md
3 | Leitung | bereit | (dieser Commit) | pruefung/marker-liste.md, pruefung/m9-studio.html
4 | Opus B | bereit | m9/b 86690ec, 196a703, d46b806 | laut B: test-ho-marker 41 ok; test-ho-m9-echt 73 ok (5 Wortänderungen über Marker, Neuladen, Rückgängig = sha); Belege m9/b aenderungen/m9/task4/
5 | Opus B | bereit | m9/b d438f32 | laut B: 27 Seiten, quer 16–21, Reiter Seiten 27, Sprung zu S. 18; Gegenprobe b73cb54 rot
6 | Opus B | bereit | m9/b d438f32, d46b806 | laut B: Schriftblock 1×, dateitext-sha gleich; Kap. 3 +15 Zeilen → TOC Kap. 4–10 steigt, Ansicht springt zur Änderung
7 | Opus B | läuft: domFertig gebaut (b7681c9); PDF-Weg: Punkte 1+3 von Leitung freigegeben, Punkt 2 (Browser) bei David | m9/b ad855af, b7681c9 | laut B: Chrome-Druck der fertigen Ansicht = Direktdruck 0,000 %
8 | Opus B | läuft: Step 1 Zwischenstand (302 Zeilen) | m9/b 93990a0 | laut B
9 | beide | offen | | 
10 | beide | B-Teil (Tasks 2–3) laut B geprüft auf Linux, kein Befund; 1:1 nur am Mac messbar. L-Teil offen | m9/b b7681c9 | m9/b aenderungen/m9/task10/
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
- 07.12.2026: übertragen aus `m9/b` bis `93990a0` (B-Nachrichten 16:40, 15:44, 15:52 Container-Uhr).

## WEGWECHSEL 07.12.2026, 18:00 (Entscheid David)
Die Modelllektion wird als statische Lernpfad-Datei (Studio-Bauart A) ausgegeben statt als Skript-Datei (Bauart B). Opus B ist angehalten (Tasks 7/8). Neuer Plan folgt.
Beleg Versuch (Leitung, gemessen): Probe `zu_a.py` aus dem DOM. Ergebnis:
- 27/27 Seiten pixelgleich,
- im Studio als Bauart A erkannt,
- Umbruch: 40 Absätze in Kap. 3 eingefügt → 29 Seiten, Inhaltsverzeichnis nachgeführt, «Fortsetzung» gesetzt.

Fehler aus dem Versuch:
- Fuss-Seitenzahl wird nicht nachgeführt.
- Text läuft 6 mm in die Fusszeile (faden2-Oberkante 281 mm statt 275 mm).
- Fortschrittsbalken auf neuen Seiten (vermutet).

## Neuer Weg, Stand 07.12.2026 abends (Leitung)
**Studio-Datei (Bauart A) gebaut, geprüft, abgelegt.** `Modelllektion_Merkmal9_Studio.html` (statisch, kein Skript), Kopie neben dem Original in `BFS/C Material nach LS/Lernpfad Dossier/Modelllektion Merkmal 9/` (Original unverändert, sha256 vorher = nachher, gemessen).
- Generator: `bau.sh` → `bauen.py` → Chrome-DOM → `statisch.py` (studio-roh.html) → `abstaende.py`/`abstaende.js` (Abstände in die Blöcke, Abbruch bei Verschiebung > 0,05 px; gemessen max. 0,016 px).
- Korrekturen: Seitenzahl per CSS-Zähler; `.faden2`-Oberkante = Inhaltsende (275/190 mm); DOCTYPE korrigiert (vorher `<!DOCTYPE DOCTYPE html>` = Quirks); Abstände in den Blöcken (Studio mass herausragende p-Abstände nicht → Überlauf hinter Fusszeile).
- Gemessen: Pixelvergleich 27/27 gleich; `test_statisch` 11/11, `test_umbruch` 9/9; Studio-Testkopie: 40 Absätze Kap. 3, 12 Tabellenzeilen Kap. 4, 25 Absätze Kap. 5 → kap-3e, kap-3f, kap-5g (quer), 30 Seiten, Inhaltsverzeichnis nachgeführt, zweiter Lauf «kein Umbruch nötig»; gespeicherte Datei: kein Text in der Fusszone (knappste Seite 0,4 mm); PDF 30 Seiten, Zahlen 1–30, angesehen.
- Bekannt, bewusst so: Fortschrittsbalken statisch (neue Seite übernimmt Wert der Vorlage).
- Offen: Weg B (Opus B, `m9/b`): Höhenmessung in `35c-ho-bruecke.js`; danach Gesamttest A+B (Merge nur mit Davids OK). Live-Studio nicht angefasst.

## Nachprüfung Weg B, 07.12.2026 abends (Leitung)
- Geprüft: lernwerkzeug `m9/b` `c3ec7da2` (Opus B). Weicht von 19:55 ab: Der Abstand nach dem letzten Block zählt in 35g (`benutzt`) nicht, statt in `messe()`. Dazu kleine Änderungen in 35d. Begründung von B (Proben 7/7b pendelten, 8c/8d falscher Platz) gelesen und nachvollzogen. **Merge erst mit Davids OK.**
- LS 1.05 (gemessen): Runde 1 gleich wie vor der B-Messung (nur k1-Kette), kein t4sb mehr. Lösungsdatei: kein Überlauf.
- alle-tests (gemessen): rot nur die 2 bekannten (m01-app-schliessen, rundgang-liste), 161 von 163 ok.
- Studio-Test auf dem B-Bau (Port 8963, gemessen): +40 Absätze Kap. 3, +12 Tabellenzeilen Kap. 4, +25 Querabsätze Kap. 5, umbrechen bis «Kein Umbruch nötig».
  - Mit A (`Modelllektion_Merkmal9_Studio.html`): 30 Seiten (kap-3e, 3f, 5g neu), Inhaltsverzeichnis 3 5 7 13 18 25 27 28 29 30, Ergebnis byte-gleich wie im alten Studio.
  - Ohne A (`generator/studio-roh.html`): ebenfalls 30 Seiten, gleiche Aufteilung. Im alten Studio lief diese Datei über.
  - Beide: kein Text unter der Fusslinie auf allen 29 Seiten mit Fusszeile (knappste ohne A: kap-3d, 5,4 px), PDF je 30 Seiten.
- **Übernommen (Davids OK, 07.12.2026):** `m9/b` `c3ec7da2` in `m9/leitung` übernommen (fast-forward, kein Konflikt), gebaut und gepusht. Der Stand ist derselbe, den ich oben getestet habe (alle-tests, Studio mit/ohne A). `main` und das Live-Studio sind nicht verändert.
