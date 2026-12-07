# Studio-Code: Import und «HTML-Original» in der Live-Version 1796570727-88e5

Gemessen am 07.12.2026, nur lesend. Kennzeichen: **gemessen** (Befehl ausgeführt), **gelesen** (Datei:Zeile), **vermutet** (Schluss ohne Messung).
Es wurde nichts geändert und kein Browser benutzt. Pfade ohne Zusatz liegen unter `src/js/` des Quellstands (siehe 1).

## 1. Welcher lokale Stand ist die Live-Version?

- **Treffer, exakt:** `/private/tmp/claude-501/s/137290886935/scratchpad/wt-ag/neu/index.html`. Dieselbe Datei liegt unter `.../wt-ag/werkzeuge/site/neu/index.html`. [gemessen: `shasum -a 256` = d7cd5b119d29b3cc508cc012378bf43610c18a932efa28b17be6d54478217a5e, 15159994 Bytes (`ls -l`)]
- **Quelle dazu:** Worktree `wt-ag`, Zweig `lesen-merge`, Commit **b73cb54b** («STAND: PLAN-LESEN hochgeladen (1796570727-88e5), Livetest LS 1.05 bestanden»). [gemessen: `git log` im Worktree]
  - Derselbe Commit ist `origin/claude-studio` und `lesen-merge` im Hauptrepo. [gemessen: `git log -1 --format='%h %D' lesen-merge`]
  - Die Quellen sind im Hauptrepo lesbar, z. B. `git show b73cb54b:src/js/48-import-html.js` (846 Zeilen). [gemessen]
- **Achtung, flüchtig:** `wt-ag` liegt im Scratchpad einer anderen Sitzung (137290886935). Ein Neustart oder eine Bereinigung kann den Ordner löschen. `neu/index.html` ist nicht in git (`git ls-tree` findet sie nicht), sondern wird von `bauen.py` gebaut. [gemessen] Wiederherstellbar wäre sie aus b73cb54b mit `bauen.py` [vermutet, nicht ausgeführt].
- **Alle anderen index.html mit mehr als 14 MB passen nicht:** Im Hauptrepo und in den `.worktrees/*` liegen nur frühere Stände (14,7 bis 15,14 MB; grösster `cs-a8` mit 15139745 B). Das Hauptverzeichnis `neu/index.html` hat 11462185 B (Stand 29.11.). [gemessen: `find -size`, `ls -l`; Suche über das ganze Dateisystem nach genau 15159994 B findet nur `wt-ag`]
- Der Code unten ist aus diesem Stand gelesen. Die gebaute Datei enthält die gelesenen Stellen: «Datei übernehmen» und `ausText = function (text, dateiname, extra)` kommen in `neu/index.html` vor. [gemessen: `grep -o`]
- Die Knöpfe heissen im Code **«Neues Dokument»**, **«Datei übernehmen»** und **«PDF-Werkstatt»**, nicht «PDF-Werkzeug». [gelesen: 16-rahmen.js:195, 197–208; gemessen: «PDF-Werkstatt» 14-mal in `neu/index.html`, «PDF-Werkzeug» 0-mal]

## 2a. Wie «Datei übernehmen» eine .html importiert

- **Menü:** «Datei übernehmen» öffnet ein Menü mit «Word-Datei», «PowerPoint-Datei», «HTML-Dossier (.html)», «Projektdatei». [gelesen: 16-rahmen.js:199–206] Der Eintrag «HTML-Dossier (.html)» führt den Befehl `import.html` aus. [gelesen: 48-import-html.js:846]
- **Dateiwahl:** `waehle()` nimmt zuerst `LW.hoWeb.waehle()` (File System Access, nur in Chrome auf oberster Ebene mit https oder localhost, nicht in iframe/sandbox). Sonst `waehleKlassisch()`: ein **nicht im DOM hängendes** `<input type=file accept=".html,.htm,text/html">` wird per `.click()` ausgelöst. [gelesen: 48-import-html.js:723–742; 35n-ho-speichern-web.js:19–23] Im Artifact-iframe gilt wegen `window.self === window.top` der klassische Weg [gelesen; Schluss vermutet].
- **Dialog bei jeder HTML-Datei** (Entscheid D2): Knöpfe «In Bausteine umwandeln», «Bearbeitbar übernehmen» (nur Lernpfad), «Frei gestalten» (nur Lernpfad), **«Original bearbeiten»** (Hauptknopf, empfohlen, `htmloriginal`), «Abbrechen». [gelesen: 48-import-html.js:762–772]
- **Ja, es wird als «HTML-Original» angelegt**, wenn «Original bearbeiten» gewählt wird: `LW.hoOriginal.ausText(text, name, {bom, zeichensatz})`. [gelesen: 48-import-html.js:799] Das legt ein Dokument `art: 'htmloriginal'` an. Im Feld `dateitext` steht der **Dateitext unverändert** (die Datei bleibt das Original). Dazu `bauart` A, A-L, B, C oder D. [gelesen: 35d-ho-ansicht.js:94–119, 54–70]
  - Die Bauart ist rein statisch bestimmt: «A» = `section.page` mit `.faden2` (Lernpfad), «A-L» = `section.page` ohne `.faden2`, «B» = ein Skript, das `createElement('section'|'div')` mit «page» enthält, «C» = `div.page`, sonst «D». [gelesen: 35d-ho-ansicht.js:54–70]
- **Anzeige:** `iframe sandbox="allow-scripts"` mit `srcdoc`. [gelesen: 35d-ho-ansicht.js:1303 und 479] Der Dateitext wird mit Kennungen (`LW.hoQuelle.stempel`) versehen. Als erstes Skript im `<head>` kommt die Brücke (`LW.hoBruecke.einsetzen`, 35c). [gelesen: 35d-ho-ansicht.js:473–479; 35c-ho-bruecke.js:1–10]
- **Skripte der Datei laufen:** Ja. `allow-scripts` ist gesetzt, das Skript der Datei läuft im iframe. Der Hinweis lautet «In der Ansicht ist das erlaubt». Es gibt keine Netz-Sperre und keine CSP (Entscheid D11). [gelesen: 35d-ho-ansicht.js:1303, 1326; 35c-ho-bruecke.js:7–8]
  - Es gibt kein `allow-same-origin`. Die Datei hat also einen eigenen, undurchsichtigen Ursprung. [gelesen; Wirkung auf z. B. `localStorage` der Datei vermutet]
- **Keine Sanitisierung im Original-Modus:** Es gibt keine Bereinigung des Dateitexts. Geschützt wird nur durch die Sandbox und den Nachrichtenkanal (nur der erste MessageChannel-Port mit passender Nonce; alle Botschaften gehen durch `pruefe()`). [gelesen: 35c-ho-bruecke.js:10–19]
  - Anders beim Weg «In Bausteine umwandeln» (`LW.importHtml`): Dort liest `DOMParser` inert, es läuft kein Skript, und das Ergebnis geht durch `LW.saeubern`. [gelesen: 48-import-html.js:3–6, 458]
- **CSS wird übernommen:** Ja, vollständig, weil die Datei 1:1 im iframe läuft. `<style>`, `<link>` und `@font-face` der Datei wirken. [gelesen; Folgerung aus dem iframe-Aufbau]
  - Relative Nachbardateien (img, script, link, video …) werden **nur in der Mac-App** als `data:`-Adressen eingesetzt (`ansichtsQuelle`, je Datei max. 25 MB, Summe 100 MB). Im Browser und im Artifact gelten sie als «fehlend». [gelesen: 35d-ho-ansicht.js:419–457]
- **Schriften, auch Century Gothic:** Der iframe bekommt nur, was die Datei selbst mitbringt.
  - Im Code der Hülle (35c, 35d) gibt es keine Schriftübergabe. «Century Gothic» steht in 35* nur in 35p-a-master.js:327, 35p-c-vorfuehrung.js:553 und 35o-ho-band.js:1782, nicht als Einspeisung in den iframe. [gemessen: `grep -i century` über 35*.js, 48-import-html.js, 35*.css]
  - Das Studio registriert `schriften/centurygothic.ttf` und `centurygothic_bold.ttf` über `@font-face` und FontFace im Haupt-Dokument (12-text.js:279–284, 320–328). Ein `srcdoc`-iframe teilt diese Schriften nicht [vermutet: Browserverhalten, nicht gemessen].
  - **Folge:** Eine Datei mit `font-family: 'Century Gothic'` ohne eigenes `@font-face` zeigt die Schrift nur, wenn sie auf dem Rechner installiert ist [vermutet]. Eingebettete oder `data:`-Schriften der Datei wirken [gelesen: Folgerung].
  - Die Brücke prüft nach dem Laden `document.fonts`: Schriften mit Status `error` werden gemeldet (35c-ho-bruecke.js:1404). [gelesen]
- Beim Weg «In Bausteine umwandeln» gilt dagegen die Studio-Schrift Inter (`schriftenLaden`, Inter 400/700/italic). [gelesen: 48-import-html.js:572–575]

## 2b. Änderungen erfassen und speichern im Modus «Original bearbeiten»

**Erfassen** [gelesen]
- Doppelklick im iframe: Die Brücke meldet einen Wunsch (`wunsch {q}`), das Werkzeug antwortet mit `bearbeite`. Die Brücke macht das Element bearbeitbar und sendet `text`, `texte` (gebündelt über mehrere Knoten) und `fertig`. [gelesen: 35c-ho-bruecke.js:12–19]
- Das Werkzeug wendet jede Änderung als Patch auf die Quellzeichenkette an: `LW.hoOriginal.aendere(titel, neu, opt)` über `LW.hoQuelle` (parse5-Positionen). Es ändert nur die betroffene Stelle, alles andere bleibt Byte für Byte. [gelesen: 35d-ho-ansicht.js:281–306; 35b-ho-quelle.js:1–6]
- **Verlauf:** Jeder Schritt landet als Patch-Eintrag in `S.verlauf` (Rückgängig, Wiederholen, `wendePatch`, byte-gleich). [gelesen: 35d-ho-ansicht.js:292–301, 340–364]
- Textänderungen stehen schon im Rahmen. Attribut- und Stiländerungen gehen per Botschaft `wende`. Alles andere lädt die Ansicht mit neuem `srcdoc` neu. [gelesen: 35d-ho-ansicht.js:310–328]
- Das Band im Original-Modus (35o) schreibt seine Funktionen als kleine HTML-Änderungen über denselben Weg (`def(id, aktiv, tun)`). [gelesen: 35o-ho-band.js:1–10, 2565–2567]

**Art a** (fester Text) [gelesen]
- Der Text steht als Textknoten im Quelltext (ohne den Inhalt von `script`, `style`, `template`). Die Änderung geht direkt in diesen Knoten (`Q().ersetzeText`, 35d:535–558). Die Brücke erfasst die Textknoten vor dem Skriptlauf. [gelesen: Nachtbericht Teil 1, Commit c5e6146]

**Art b** (vom Skript der Datei erzeugter Text) [gelesen: 35q-ho-erzeugt.js:1–15; 35d-ho-ansicht.js:567–585]
Die Brücke meldet den Wortlaut eines Knotens, der nicht aus dem Quelltext stammt. `LW.hoErzeugt.klassifiziere` ordnet ihn einer Stelle zu:
- **'k' Kopie:** Der Wortlaut steht genau einmal im Körper. Die Änderung geht an dieses Original. Beispiel: Kopie des Kapiteltitels im Inhaltsverzeichnis.
- **'l' Literal:** Der Wortlaut steht in genau einer Zeichenkette im `<script>` (auch zusammengesetzt, auch JSON-Daten). `setzeLiteral` schreibt dort um.
- **'v' mehrere mögliche Orte:** Das Werkzeug probiert die Orte der Reihe nach und lädt die Ansicht neu. Der erste Ort, der den neuen Text am bearbeiteten Ort ergibt, bleibt (`vSetze`, 35d ab ca. 600). Es wird nie geraten.
- **'w' nur Leerraum / 'x' nicht änderbar** (berechnet, mehrfach, mehrdeutig, Attribut), mit Satz für die Meldung.
- **Prüfung nach der Änderung:** Die Ansicht wird aus der Quelle neu geladen (`erzeugtPruefen`) und fragt, ob der neue Wortlaut dort steht. Sonst wird die Änderung **zurückgenommen** mit der Meldung «Die Änderung ergibt nach dem Neuladen nicht den neuen Text …». [gelesen: 35d-ho-ansicht.js:567–585]

**Speichern: wo?** [gelesen]
- `O.speichern`: Zuerst steht `doc.dateitext = quelle`. Dann `LW.ablage.speichern(O.persistent(doc))`. Der Text wird dabei in Stücke `{id, ho}` an Elementgrenzen (6000–24000 Zeichen, hart 60000) zerlegt. [gelesen: 35d-ho-ansicht.js:24–48, 1138–1160]
- Ablage `LW.ablage` (04-ablage.js): `'konto'` = Konto-Datenbank des Artifacts (Eintrag max. 190000 B), `'browser'` = localStorage plus IndexedDB «lw1-ablage» (ab 100000 Zeichen je Eintrag IndexedDB), `'datei'` = Dateien in `~/Bau/Lernwerkzeug-Artefakt/Daten` (nur Mac-App). [gelesen: 04-ablage.js:7, 108–118; 03-ablage-datei.js:1–10]
- **In die Original-Datei geschrieben wird nur** (`amOrt`, 35d:1176–1201):
  - **Mac-App:** `LW.hoDatei.schreibe` (sha-Prüfung auf Konflikt, Sicherung, Temp-Datei, zurücklesen, `rename`). Beim Schliessen ohne Rückfrage. [gelesen: 35e-ho-datei.js:1–5]
  - **Browser:** `LW.hoWeb.speichere` (File System Access, IndexedDB «lw-ho-web»). Nur wenn `moeglich()`: oberste Ebene, kein iframe/sandbox, sicherer Kontext. [gelesen: 35n-ho-speichern-web.js:1–23] **Im claude.ai-Artifact ist `window.self !== window.top`, der Weg ist dort also aus** [vermutet aus dem Code, nicht im Artifact gemessen; die Messung des Nachtberichts nennt dasselbe, ebenfalls «vermutet»].
  - Sonst: «HTML herunterladen» (`O.herunterladen`, UTF-8 mit/ohne BOM, windows-1252 und UTF-16 bleiben erhalten). [gelesen: 35d-ho-ansicht.js:1221–1249]
- Zusätzlich liegt vor dem Schreiben in die Datei (Mac-App) die Fassung im localStorage als Notbehelf (`lw1-ho-ausstehend:<Pfad>`). [gelesen: 35d-ho-ansicht.js:123–145]
- Autospeichern: `S.autoUhr`, stilles Speichern. [gelesen: 35d-ho-ansicht.js:248, 1138–1145]

**Was geschieht mit Text, den das Skript erst erzeugt?**
- Seitenaufteilung: Bauart **B** («Skript baut Seiten») bekommt den Hinweis «Ändern lässt sich nur Text, der genau einmal vorkommt; Kopien und Text vom Skript nicht». [gelesen: 35d-ho-ansicht.js:1329] Es gibt keinen Umbruch: `O.umbrechen` läuft nur für Bauart A. Für A-L und C gibt es nur die Überlaufmeldung. Sonst kommt «Diese Datei hat keine Seiten; einen Umbruch gibt es hier nicht.» [gelesen: 35d-ho-ansicht.js:1088–1091]
- Seitenzahlen, Zähler, Nummern: **berechnet**, gesperrt, mit Meldung. [gelesen: 35q-Kopf «x … berechnet, mehrfach, mehrdeutig»; gemessen laut Probe m11: «6 / 10 berechnet (Zähler, Nummern)»]
- Inhaltsverzeichnis: Die Kopie des Titels ist 'k'. Geändert wird der Titel im Körper, das Skript baut das Verzeichnis beim Neuladen neu. [gelesen: 35q-Kopf; Probe «Rechtliche→Gesprächsleitung (über die Inhaltsspur)», im Nachtbericht gemessen]
- Sonderfälle mit Datenwerten: Das Timer-Beispiel der Modelllektion-Folien («12:00» entspricht `"timer": 12` in den Daten) wurde nach Davids Entscheid gebaut (Zweig nacht/timer, im Live-Stand enthalten laut STAND.md [gelesen]).

## 2c. Interface-Funktionen im Modus HTML-Original: aktiv oder gesperrt

**Aufbau** [gelesen]
- Beim offenen Original ist `LW.zustand.doc` `null`. Die Hülle `.lw-ho` (position fixed, über der Oberfläche) zeigt Kopf, Band, Hinweise und Körper (Bühne mit iframe, rechte Spalte «Element und Werkzeuge»). [gelesen: 94c-claude-sperren.js:158; 35d-ho-ansicht.js:1303–1318; 35o-ho-band.js:7–8]
- Das Band `#lw-band` wandert beim Öffnen in die Hülle. `LW.befehlAktiv` und `LW.fuehreAus` werden **nur solange der Modus offen ist** für die Band-Befehle umgeleitet: Jede Kennung ist entweder gebaut (`BEF`) oder trägt einen Grund (`GRUND`). [gelesen: 35o-ho-band.js:7–9, 4683–4696]

**Aktiv (BEF, mit Beispielen)** [gelesen: 35o-ho-band.js, 35p-*.js]
- Text und Absatz: Fett/Kursiv/Unterstrichen/Durchgestrichen/Hoch/Tief, Farbe, Markierung, Schrift, Grösse, Ausrichtung, Einzüge, Abstände, Listen, Überschriften, Formatvorlagen (35p-k), Sprache.
- Tabellen: `tabelle.einfuegen`, `.werkzeug`, `.loeschen`, `.teilen`, `.zelle-teilen`, `.zellen-verbinden`, `.breiten`, `.sortieren-auf/ab`, `.stil`, `.beschriftung`, `.ampel`.
- Bilder: `bild.einfuegen`, `.ersetzen`, `.einsetzen`, `.alttext`, `.beschriftung`, `.frei`, `.loesen`, `.verhaeltnis`, `.zuschneiden-prozent`, `.zuschneiden` (Maus, 35p-b).
- Objekte: wählen (auch Shift mehrfach), vor/hinter, Duplizieren, Löschen, Grösse, Hintergrund, Rahmen, Abstand, Anordnen, Drehen, freies Verschieben mit der Maus, Gruppen, Ebenen, Sperren.
- Weiteres: Felder (35h, 35p-e), Verzeichnisse (35p-h), Kopf- und Fusszeile, Kommentare, Notizen/Referent/Handzettel, Animationen, Master/Muster als Stilregel (35p-a), Hilfslinien/Raster/Lineal/Absatzmarken als Anzeige (35p-g), Suchen/Ersetzen (35l), Vergleichen (35p-l), Textfluss/Ketten (35p-b), PDF-Fassungen und Word/PowerPoint-Export (35p-h, 35o:3402–3425).
- Der Umfang laut Nachtbericht, Zwischenstand 7749d5d (bericht.js, gemessen von der Leitung): aktiv mit Test 317, aktiv ohne eigenen Test 50, deaktiviert 78 (vor der Korrektur, danach 28), durch 19, noch nicht gebaut 13. [gelesen: Nachtbericht-2026-12-04.md] **Der Endstand b73cb54b wurde hier nicht neu gemessen** (kein Browser erlaubt).

**Gesperrt, Code-Stelle der Sperre**
- Die Tabelle `GRUND` (35o-ho-band.js:4622–4678) hat im Endstand 32 Einträge. Sie wird durch Löschungen und Zusatzdefinitionen schon beim Laden ausgedünnt. [gemessen: die Zeilen 4620–4678 in node ausgeführt: 32 Schlüssel]
  - **Alle 32 haben einen `BEF`-Eintrag** in 35p-a-master.js oder 35p-g-anzeige.js. Der Grund-Text ist also **tot**, weil `B.aktiv` zuerst `BEF` prüft (35o:4682). [gemessen: `grep` je Schlüssel auf `def('…')`, alle 32 gefunden; 4 davon (ansicht.absatzmarken, lineal.zeigen, hilfslinien.zeigen, hilfslinien.sperren) über die Hilfsfunktion `schalter(…)` in 35p-g-anzeige.js:710–730 [gelesen]]
- Was effektiv gesperrt bleibt, steht in `B.aktiv` (35o:4681–4687): Befehle ohne `BEF` und ohne `DURCH`-Treffer bekommen «Im Original-Modus noch nicht gebaut.». `DURCH` (35o:4680) lässt `ho.*`, `befehlsfeld`, `einstellungen`, `hilfe.*`, `app.*` (ausser `app.drucken`), `band.*`, `anzeige.*` und sechs Werkzeug-Befehle durch. [gelesen]
  - **Gesperrte Einzelfälle laut Quelle** (nicht neu gezählt): Zustandsabhängig sperrt jede Funktion selbst über `aktiv()`, z. B. «Wähle zuerst ein Element» (`zielGrund`, `wahlGrund`), «Das Original lädt noch.» (35o:4683). Ausserdem sind laut Nachtbericht 28 Funktionen als «Werkzeug-Ablage / Prüfer-Liste A» abgeschaltet gewesen, davon 12 später mit «Trotzdem versuchen» wieder gebaut. [gelesen: Nachtbericht, «Die 28 Abgeschalteten»]
- **Studio-Funktionen, die das HTML-Original nicht kennen** [gelesen]:
  - Papierformat ändern: 06-modell.js:154 («Das Papierformat lässt sich dort nicht ändern», gilt für htmldossier und htmloriginal).
  - Füllfarbe des Studio-Modells: 63h-fuellung-menue.js:19.
  - Hilfslinien des Studio-Editors: 13g-hilfslinien.js:81 und 135 (im Original eigene Hilfslinien in 35p-g).
  - Dokument-Reiter: 16c-tabs.js:6, 42, 252, 297 (Original bekommt keinen Tab).
  - Einstellungen je Dokument: 17f-einstellungen.js:90.
  - Schwebe-Fenster, Claude-Sperren: 78-schwebe.js:120; 94c-claude-sperren.js:158–163.
- Beim Wechsel zu einem normalen Dokument wird die Original-Ansicht weggenommen, zuvor gesichert. [gelesen: 16-rahmen.js:235, 254]

## 2d. PDF-Export für ein HTML-Original

Zwei Wege je nach Umgebung (`inApp()` = `LW.app.da()`).

1. **Installierte Mac-App** [gelesen: 35p-h-rest.js:175–183; 35i-ho-pdf.js:1–10; 35m-ho-ausgabe.js:1–10]
   - **Chrome druckt die Datei selbst.** Lauf 1 misst (`--dump-dom`, Messskript eingespritzt, Ergebnis in `<pre id=…>`). Lauf 2 druckt (`--print-to-pdf`, `--no-pdf-header-footer`). Je Lauf ein frisches Chrome-Profil, die Arbeitsdatei liegt versteckt im Ordner des Originals.
   - **Die Seitenaufteilung des Datei-Skripts wird dadurch übernommen**, weil das Skript in Chrome läuft und das PDF das Ergebnis druckt (`exakt: true`, Meldung «So, wie Chrome die HTML druckt»). [gelesen]
   - Felder: `LW.hoFelder.setze` setzt echte PDF-Felder aus der Messung, `pruefe` prüft. Ist die Seitenzahl der Messung ≠ Seitenzahl PDF, wird das PDF ohne Felder gespeichert, mit Meldung. Bauart ohne Seiten (D, E, F): PDF ohne Felder. [gelesen: 35i-ho-pdf.js:1–10]
   - Gemessen laut Nachtbericht: LS 2.08 72 Felder in HTML und PDF; Lernbegleiter LS 1.07 **239 Felder, alle in versteckten Reitern, im PDF 0**; später als erledigt gemeldet (Entscheid D8: alle Reiter werden gedruckt, 66 Seiten, 239 Felder [Leitung, STAND.md, gelesen]); ls105 «kein PDF entstanden» in der Endmessung [STAND.md, gelesen].
2. **Browser und claude.ai-Artifact** [gelesen: 35p-h-rest.js:181–182, 211, 237–250; 35o-ho-band.js:3392–3402]
   - **Nachbau, nicht Druck des iframe:** `B.mitKopie` ruft `LW.importHtml.lies(…)` auf. Das ist der **inerte DOMParser** ohne Skriptlauf. Es entsteht ein Studio-Dokument im Speicher, die Seiten werden mit `verteilen` neu aufgeteilt, dann `LW.pdf.bytes(doc, {art:'pdf'})` (eigene PDF-Engine des Studios, pdf-lib).
   - Folge: **Die Seitenaufteilung des Datei-Skripts wird nicht übernommen.** Das Skript läuft ja nicht. Seiten, die erst das Skript baut (Bauart B), fehlen [vermutet, aus dem DOMParser-Weg gefolgert, nicht gemessen]. Die Meldung sagt selbst: «Im Browser ist es ein Nachbau aus Text, Tabellen und Bildern». [gelesen: 35p-h-rest.js:211]
   - **«PDF mit Feldern»** (`ho.pdf-felder`, 35m): im Browser nur der Hinweis «PDF mit Feldern gibt es in der installierten App.» `export.pdf-formular` im Browser erzeugt ein ausfüllbares PDF nur, wenn `LW.pdf.hatFelder(doc)`; sonst Fehlermeldung. [gelesen: 35m-ho-ausgabe.js:14; 35p-h-rest.js:237–250]
   - **Drucken** (`app.drucken`): verstecktes iframe `sandbox="allow-scripts allow-modals"` mit der Datei, ruft `print()` auf. Dort läuft das Skript, und der Browser druckt nach seinen Regeln. Im Artifact kann das Drucken gesperrt sein; es gibt 120 s Wartezeit und dann einen Hinweis. [gelesen: 35p-h-rest.js:272–288; Sperre im Artifact vermutet]
   - Broschüre und Doppelseiten: aus diesem PDF mit pdf-lib ausgeschossen. [gelesen: 35p-h-rest.js:184–210]
   - Word und PowerPoint: ebenfalls Nachbau über `mitKopie` (`LW.docxExport`, `LW.pptx`). Die Meldung sagt: «Lage, Farben und Schriften der HTML sind vereinfacht». [gelesen: 35o-ho-band.js:3402–3425]

## 2e. Programmatische Import-Schnittstelle

- **Ja. Direkt ohne Dateidialog, ohne Frage-Dialog:**
  ```js
  await LW.hoOriginal.ausText(htmlText, 'meine-datei.html', {})
  ```
  - Rückgabe: `Promise<{ doc, stand }>`. Die Funktion legt das Dokument (`art:'htmloriginal'`) an, speichert es über `LW.ablage.speichern(O.persistent(doc))` und öffnet es mit `LW.oeffne(doc.id)`. Das ruft `LW.hoOriginal.zeige(doc)` auf. [gelesen: 35d-ho-ansicht.js:94–119, 1271–1279; 16-rahmen.js:295]
  - Optional im dritten Argument: `{ bom: true, zeichensatz: 'windows-1252' }`, außerdem `dateiPfad`/`dateiSha` (nur Mac-App, mit Rückfrage bei ausstehender Fassung, 35d:94–98). [gelesen]
  - Der Aufruf bindet **kein** Datei-Handle (kein «Speichern» in die Originaldatei). Das macht nur `LW.hoWeb.verbinde(doc, handle, bytes)` im Dialog-Weg (48:801). [gelesen]
  - `LW.hoOriginal.ausText` lädt `lib/parse5.js` über `LW.ladeSkript` nach (im Build eingebettet). [gelesen: 35d-ho-ansicht.js:103; 00-kern.js:817–820]
- **Zugriff:** `LW` ist `window.LW`. [gelesen: 00-kern.js:4] In einem lokalen Build von `neu/index.html` ist das direkt per Konsole erreichbar. Im claude.ai-Artifact läuft die Seite im Sandbox-iframe, `LW` gehört also nur dem Frame des Artifacts, nicht der Elternseite [vermutet]. Ein Werkzeug wie Playwright müsste im Frame des Artifacts auswerten [vermutet, nicht geprüft].
- **Andere Einstiege:**
  - `LW.fuehreAus('import.html')` startet den Dateidialog (Befehl `import.html`, 48:846). [gelesen]
  - `LW.importHtml.ausText(htmlText, name)` baut «In Bausteine umwandeln» (Studio-Dokument). Es ruft `H.lies`, Bilder, `verteilen`, speichern, öffnen. `LW.importHtml.lies(htmlText, opt)` liest nur und speichert nichts. [gelesen: 48-import-html.js:1–6, 452, 672–695]
  - **Dateiauswahl künstlich auslösen:** Das `<input type=file>` hängt nicht im DOM. Ein Werkzeug müsste das `filechooser`-Ereignis abfangen (z. B. Playwright `page.waitForEvent('filechooser')`) [vermutet]. Ein Eingabefeld zum Setzen gibt es nicht. Wo `showOpenFilePicker` existiert (Chrome, oberste Ebene), öffnet `waehle()` stattdessen den Systemdialog. Die Messskripte löschen `showOpenFilePicker` darum vorher. [gelesen: vergleich/artb/UEBERGABE.md §4 Messskripte, lib.js; 48-import-html.js:723–735]
- **Kein Drag und Drop** für HTML-Dateien in die Bibliothek. Die vorhandenen Drop-Handler gelten PDFs (43-pdfwerkstatt.js:150), Bildern (58d, 35k:195) und Claude-Anhängen (95c:577). [gemessen: `grep` auf dragover/drop in src/js, keiner nimmt .html an]

## 3. Berichte zu Art b und zu Modelllektionen

Gelesen: Nachtbericht-2026-12-04.md, Analyse-HTML-Original-2026-12-03.md, Vergleich-Bauwege-2026-12-03.md; im Quellstand STAND.md, `vergleich/mac-modell-skript/BERICHT.md`, `vergleich/artb/UEBERGABE.md`. Unter `aenderungen/html-original/` liegen BAUPLAN, PRUEFBERICHT, CRAFT-BERICHT, GATES-ENTWURF, UEBERGABE-LEITUNG (nur auf Treffer «Modelllektion» geprüft, kein Messbericht zu Art b darin).

**Was zu Art b gemessen wurde**
- **Vor Art b (Art a gebaut), Probe an ZF LS 1.05** (Probe m11): 61 Stellen / 212 von 9008 Wörtern bleiben gesperrt. Davon 29 Stellen / 91 Wörter «Skript setzt Text neu» (am ehesten lösbar). 14 / 38 Kopien im Inhaltsverzeichnis. 1 / 49 Tabellenunterschrift. 9 / 17 fest im Skript, 2 / 7 zusammengesetzt, 6 / 10 berechnet (Zähler, Nummern). Dazu 113 Wörter aus CSS. [Nachtbericht, «Agent gemessen», Leitung nachgeprüft]
- **Probe des Prüfers (Wegwerf-Kopie):** 4 Wörter über Art b geändert: Skript-Literal «Fachliche→Fachbezogene», Überschrift, Satzteil «sehen→erkennen» («Sie sehen die Fachrichtung»), Inhaltsspur «Rechtliche→Gesprächsleitung». Jeweils nur das Wort geändert, nach Rückgängig byte-gleich. `test-ho-erzeugt` 55 grün. [Nachtbericht, von der Leitung mit eigenem Skript nachgerechnet]
- **Art b gebaut** (Zweig nacht/artb, b3bda0b, im Live-Stand enthalten laut STAND.md). Am Messstand 92a28de: `test-ho-erzeugt` 76 grün [Agent gemessen], später 112 grün nach timer [Leitung gemessen].
- **modell-folien** (Folientext steckt als JSON `const DATA` im einzigen `<script>`; Art l = Zeichenkette im Skript): 244 Stellen auf Folie 1–15 und im Notizen-Panel geklopft: 231 bearbeitbar, 13 abgelehnt. Rundlauf Folie 1 (Titel mit `&shy;`) sha nach Rückgängig = Original 899e8849… [Agent gemessen, vergleich/artb/UEBERGABE.md]. Die 13 Ablehnungen: «12:00» berechnet (später über den Timer-Entscheid gelöst), mehrfach vorkommende Texte, SVG-Text, Texte, die das Notizen-Panel verdeckt [vermutet].
- **zf-ls105:** 66 Stellen geklopft, Download danach = Kopie (2e4783ee…). 13 Stellen Art k (Titel und Nummern der Inhaltsspur) wurden abgelehnt, Ursache offen [vermutet: Link-Pfad der Brücke, 450 ms Wartezeit]. [gemessen/vermutet, UEBERGABE.md]
- **Fett auf Skript-Text:** Entscheid David: nicht ablehnen. Zweig skriptfett (30 Unit-Tests grün), Browserbeleg an ls107 verlangt. [STAND.md, gelesen]
- **Einschränkung, die die Berichte nennen:** Berechneter und mehrdeutiger Text bleibt gesperrt (mit Meldung). Nach dem Ändern wird die Ansicht neu geladen. Klick-Eigenaktionen auf Fliesstext werden im Bearbeitungsmodus angehalten (Brücke, stopPropagation), das war als «Entscheid zur Prüfung durch David» markiert. [UEBERGABE.md]

**Was zu Modelllektionen gemessen wurde**
- **Vergleich der Bauwege (03.12.):** Modelllektion Original (92041 B, Bauart B): Der Dialog «Frei gestalten» wird nicht angeboten (nur bei `section.page`). Direktaufruf an der Probekopie: 2 von 27 Seiten, 84 Wörter. «Bearbeitbar übernehmen»/«Frei gestalten» bricht ab («Skripte gelöscht»), mit vorgerechneter Seite 27/27 Seiten, 6407/6407 Wörter. In «Original bearbeiten»: Wort auf dem Deckblatt änderbar (nur das Wort, 7 Bytes anders), Wort aus Skript-Text abgelehnt. Probekopie 86,2 % änderbar [Nachbau, nicht am Original gemessen]. Wörter: 6780 im Quelltext, 7809 sichtbar nach dem Skriptlauf. [Vergleich-Bauwege, Zeilen 173–180; gemessen/Nachbau markiert]
- **Folien der Modelllektion (Bauart D):** Direktaufruf «Frei gestalten»: Abbruch, 0 von 663 Wörtern. In Original: 46 von 1053 Wörtern änderbar (4,4 %) [Nachbau]. Später durch Art b stark verbessert (231 von 244 Stellen, s. o.).
- **Neubau aus Python:** Modelllektion (docx, zerlegen.py, blocks.json, bauen.py) wird beim Neubau komplett neu geschrieben: «Alltagsdilemma» durch Marke ersetzt, danach 0 Treffer; Neubau ohne Änderung bytegleich [gemessen M7 an Kopie]. Keine Datei trägt ein Kennzeichen «aus Python gebaut». Davids Entscheid: Das Werkzeug soll bei lernpfad-bauen, Lernzielketten und Modelllektion **warnen**. Der Nachtbericht führt die Erkennung und Warnung als offen (nicht in den Nachtauftrag gezählt). [Vergleich-Bauwege 204–206; Nachtbericht «Offen»]
- **Endmessung am Messstand 92a28de** [STAND.md, Leitung aus der JSON nachgerechnet]:
  - `modell`: 21 A (Datei geändert), 11 B Dialog, 13 B Meldung, 4 C (nichts), Rückgängig-sha = Original 9c951431. Schritt 8 (Skript-Stellen): 485 Stellen, 159 bearbeitbar, 326 abgelehnt, 304 davon «ohne Meldung». 26 Seiten, 0 Felder (Datei hat keine).
  - `modell-original`: 25 A, 12 + 16 B, 3 C, sha 4db774ab; Schritt 8: 158 bearbeitbar, 326 abgelehnt (304 ohne Meldung).
- **mac-modell-skript (04.12., Mac):** Die 304 stillen Ablehnungen sind zum grössten Teil nicht still, sondern Meldungen, die die Endmessung nicht zählt, weil der Text gleich dem vom vorherigen Klick ist. Hauptursache: die Seitenleiste (11 Einträge × 26 Seiten = 286 Stellen). Nur der erste Doppelklick je Leiste wird bearbeitbar, danach nimmt die Brücke die alte Auswahl. Behoben mit `wortAmPunkt` in 35c (+19 Zeilen). Neuer Bau 90d6c581: bearbeitbar 167 → **356** von 487, Seitenleiste 1 → 193 von 286, abgelehnt mit Meldung «kommt vom Skript» 89 → 0. Rundlauf nach Regel 5: ändern, Rückgängig = Original (9c951431…). [vom Agenten gemessen, BERICHT.md]
  - Noch offen: Klasse C (Text aus `data-*`-Attribut, z. B. «Kapitel 1»): «bearbeitbar» laut Messung, wird beim Speichern **zurückgenommen** («ergibt nach dem Neuladen nicht den neuen Text»). Klasse D: falsches Literal bei doppeltem «Start». Klasse E: Kopf geklonter Tabellen (32 Stellen, Meldung «Kopie»). Klasse F: 3 mehrdeutige Stellen. 39 stumme Leistenstellen erreichen das Werkzeug nicht. [BERICHT.md]
  - Nach dem Neuladen geht Rückgängig nicht mehr (Verlauf überlebt das Neuladen nicht). [BERICHT.md, früher Versuch gemessen]
- **Gesamte Prüfung:** Im Nachtbericht gilt das Kriterium «alle 13 Dateien nach Rückgängig bytegleich» noch nicht als erfüllt (12 von 13 belegt, LS 1.05 wegen vollem localStorage nicht messbar). Später löste «nacht-ablage» das mit IndexedDB. Das Artifact wurde danach mehrfach hochgeladen (zuletzt 1796570727-88e5). Die erneute Endmessung steht in STAND.md (Tabelle) nur für 5 von 14 Dateien als nachgerechnet.

## Die 8 wichtigsten Befunde

1. **Exakter Quellstand gefunden:** Commit **b73cb54b** (Zweig lesen-merge = origin/claude-studio). Die passende gebaute Datei (sha d7cd5b11…) liegt nur in `/private/tmp/claude-501/s/137290886935/scratchpad/wt-ag/neu/index.html`. Sie ist flüchtig (Scratchpad einer anderen Sitzung) und nicht in git.
2. **Import:** «Datei übernehmen» → «HTML-Dossier (.html)» → Dialog mit «Original bearbeiten» als Hauptknopf (`48-import-html.js:723–800`). Das legt `art:'htmloriginal'` an: Dateitext unverändert im Feld `dateitext`, Bauart A/A-L/B/C/D statisch bestimmt.
3. **Anzeige:** iframe `sandbox="allow-scripts"` mit `srcdoc` und der Brücke als erstem Skript. Skripte und CSS der Datei laufen vollständig, keine Sanitisierung und keine Netz-Sperre (35d:1303, 479). Studio-Schriften (Century Gothic) kommen im iframe **nicht** an. Nur was die Datei selbst mitbringt oder der Rechner hat [gelesen, Browserverhalten vermutet].
4. **Speichern:** Änderungen sind Byte-genaue Patches auf den Quelltext (`LW.hoQuelle`, `O.aendere`), mit Rückgängig-Verlauf. Abgelegt wird in `LW.ablage` (Konto-Datenbank des Artifacts, sonst Browser localStorage/IndexedDB) in Stücken von 6–24k. **In die Originaldatei schreibt nur die Mac-App** oder Chrome auf oberster Ebene. Im Artifact-iframe bleibt «HTML herunterladen» [Artifact-Messung nicht gemacht, vermutet].
5. **Art b** ordnet vom Skript erzeugten Text einer Quelle zu (Kopie 'k', Literal 'l', mehrere Orte 'v', sonst gesperrt 'x') und **prüft nach dem Neuladen**, sonst Rückgängig. Seitenzahlen und Zähler (berechnet) bleiben gesperrt. Bauart B hat keinen Umbruch (`O.umbrechen` nur für Bauart A).
6. **Modelllektion:** Frühere Messung (03.12.) nur 2 von 27 Seiten / 4,4 % Folienwörter. Nach Art b und `wortAmPunkt`: modell 356 von 487 Skript-Stellen bearbeitbar, modell-folien 231 von 244 [vom Agenten gemessen]. Offen: Klasse C wird beim Speichern zurückgenommen, 32 Tabellenkopf-Kopien gesperrt. «Aus Python gebaut»-Erkennung und Warnung vor Neubau sind nicht gebaut.
7. **Interface:** Das Band wandert in die Hülle, jede Funktion ist `BEF` (aktiv, Änderung der HTML) oder `GRUND` (gesperrt). Die `GRUND`-Tabelle (35o:4622–4678) hat 32 Einträge, **alle durch `BEF` in 35p-a und 35p-g überstimmt** [gemessen mit node und grep]. Zahlen des Nachtberichts (Zwischenstand): 317 aktiv mit Test, 50 aktiv ohne Test, 13 offen. Der Endstand ist von mir **nicht** neu gemessen. Bleibende Studio-Sperren im Original: Papierformat (06-modell:154), Füllfarbe (63h:19), Dokument-Reiter (16c).
8. **PDF und Import per Skript:** PDF in der Mac-App = Chrome druckt die Datei (Skript-Seitenaufteilung übernommen, Felder aus Messung). Im Browser/Artifact = Nachbau über inerten DOMParser plus eigene PDF-Engine, **ohne** Skriptlauf. Skriptgebaute Seiten (Bauart B) dürften fehlen [vermutet]; «PDF mit Feldern» nur in der App. **Programmatisch:** `await LW.hoOriginal.ausText(htmlText, 'name.html', {})` öffnet direkt ein HTML-Original (ohne Dialog, ohne Datei-Handle). Kein Drag und Drop für .html.
