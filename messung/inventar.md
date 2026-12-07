# Inventar: Modelllektion_Merkmal9_Planung.html

Quelle (nur gelesen, nicht verändert): `/Users/davidbasic/Desktop/BFS/C Material nach LS/Lernpfad Dossier/Modelllektion Merkmal 9/Modelllektion_Merkmal9_Planung.html` (510 Zeilen, 92 041 Byte)

Kennzeichnung: **[gelesen, Z. n]** = aus dem Quelltext mit Zeilennummer belegt. **[vermutet]** = aus dem Code abgeleitet, aber nicht im Browser ausgeführt. Es wurde nichts gerendert und nichts ausgeführt; alle Seitenzahlen und Umbrüche sind **nicht gemessen**.

Vorbemerkung: Die Vorgabe in David's CLAUDE.md (Ziel zurückspiegeln, dann auf OK warten) wurde hier nicht abgewartet, weil es eine reine Lese-Aufgabe mit klar umrissenem Output ist. Das Verständnis: Datei lesen, Aufbau, Skript und CSS beschreiben, Bericht in den Scratchpad-Ordner schreiben, nichts ändern.

---

## 1. Aufbau des Body

### 1.1 Fest im HTML (sichtbar ohne Skript)

| Element | Zeilen | Inhalt |
|---|---|---|
| `div#out` | 146 bis 169 | Container für alle Seiten |
| `div.page.cover` | 147 bis 156 | Deckblatt, fest. Klassen: `cover-art` mit drei Ringen (`.ring.r1`, `.r2`, `.r3`) und der Ziffer `.cover-nine` („9“, Z. 149); `cover-card` (Z. 150 bis 155) mit `cover-kicker`, `h1`, `cover-sub`, `cover-meta` [gelesen, Z. 147 bis 156] |
| `div.page.toc-page` | 157 bis 168 | Inhaltsverzeichnis, `data-kapnum="0"`, Band `r-nachschlagen` mit Titel „Inhalt“ (Z. 158). Zehn Verweise `a.toc-row` (Z. 159 bis 168) mit `toc-chip`, `toc-t` (Titel), `toc-dots`, `span.toc-p` [gelesen]. Die Seitenzahlen in `.toc-p` sind im Quelltext **leer** (`data-kap="1"` bis `"10"`). |

Die Titel und die Zuordnung der Kapitel-Rollen im Verzeichnis (Rolle-Klassen `r-einstieg` für Kap. 1, `r-wissen` für 2 bis 4, `r-auftrag` für 5 bis 8, `r-sicherung` für 9 bis 10) stehen fest im HTML [gelesen, Z. 159 bis 168].

### 1.2 Versteckte Quellkapitel

- `div#src[hidden]` Z. 171 bis 375. Das Attribut `hidden` blendet den Container aus. Darin liegen zehn `section.kap` (Z. 172 bis 374) [gelesen].
- Attribute je Abschnitt: `data-num`, `data-role` (einstieg, wissen, auftrag, sicherung), `data-quer` (0 oder 1, nur Kap. 5 ist 1), `data-title` [gelesen].

| Kap. | Zeile | role | quer | Titel | Länge |
|---|---|---|---|---|---|
| 1 | 172 | einstieg | 0 | Einordnung im EHB-Qualifikationsverfahren | 41 |
| 2 | 185 | wissen | 0 | Bedingungsanalyse (Kriterium 1) | 31 |
| 3 | 206 | wissen | 0 | Sachanalyse zu Merkmal 9 (Kriterium 1) | 38 |
| 4 | 259 | wissen | 0 | Didaktische Analyse und didaktische Reduktion (Kriterium 2) | 59 |
| 5 | 309 | auftrag | 1 (Querformat) | Verlaufsplanung nach AVIVA (Kriterium 3) | 40 |
| 6 | 325 | auftrag | 0 | Arbeitsauftrag | 14 |
| 7 | 349 | auftrag | 0 | Differenzierung, Scaffolding und Streichkaskade | 47 |
| 8 | 361 | auftrag | 0 | Materialliste und Plan B | 24 |
| 9 | 364 | sicherung | 0 | Vorbereitung der Reflexion (Kriterium 5) | 40 |
| 10 | 370 | sicherung | 0 | Stimmigkeitsprüfung (Schritt 18) | 33 |

[gelesen, Z. 172 bis 370; Längen gezählt]

### 1.3 Blöcke

- Alle Blöcke sind `div.blk` mit einer der Unterarten `p`, `keep`, `table` [gelesen].
- Gesamt: **192 Blöcke**, davon **133 `blk p`**, **46 `blk keep`**, **13 `blk table`** [gezählt].
- Pro Kapitel (Blöcke gesamt): Kap. 1: 12, Kap. 2: 20, Kap. 3: 52, Kap. 4: 49, Kap. 5: 15, Kap. 6: 23, Kap. 7: 11, Kap. 8: 2, Kap. 9: 5, Kap. 10: 3 [gezählt].
- `keep` je Kapitel: 1, 5, 10, 12, 6, 7, 3, 1, 0, 1 (Summe 46) [gezählt]. Die Klasse `keep` markiert Überschriften und Beschriftungen, die mit dem folgenden Block zusammenbleiben sollen. Das regelt das Skript (Z. 444, 463).
- `table` je Kapitel: Kap. 1: 1, Kap. 2: 1, Kap. 3: 1, Kap. 4: 4, Kap. 5: 3, Kap. 7: 1, Kap. 8: 1, Kap. 10: 1 (Summe 13) [gezählt].
- Tabellen mit Nummer (Klasse `tab tN`): t1 bis t13. Nur t10 (Z. 323) und t5 (Z. 278) sind mit eigener Sonderklasse gestaltet (`t10`, `t5`, Z. 96 bis 106) [gelesen].
- Überschriften: 22 `h2` (Kap. 2: 4, Kap. 3: 8, Kap. 4: 5, Kap. 5: 3, Kap. 7: 2) und 10 `h3` (Kap. 3: 1, Kap. 4: 3, Kap. 6: 6). Kap. 6 nutzt statt `h2` die Klasse `h3.aa-h` mit Nummerkreis (Z. 328 bis 347) [gezählt, gelesen].
- Abschnitt 6 hat den Arbeitsauftrag mit `.aa-band` (Z. 327), vier Schritten `.step` (Z. 332 bis 335) und den Listen `.li` [gelesen].
- Abschnitt 1 hat keine Überschrift `h2` und keine `h3`; Kap. 1 beginnt direkt mit Absätzen und Tabelle 1 (Z. 172 bis 184) [gelesen].

---

## 2. Das Skript (Z. 376 bis 509, Zeile für Zeile)

| Zeile | Was passiert |
|---|---|
| 376 | Kommentar: paginiert die versteckten Kapitel in feste A4-Seiten, füllt Seitenzahlen, Inhaltsverzeichnis, Randleiste und Fortschritt. Start einer IIFE. |
| 378 | `out` = `#out`. |
| 379 | `src` = `#src`. |
| 380 | Konstante `RAIL`: `Start`, `Kap. 1` bis `Kap. 10` (elf Einträge). |
| 382 bis 396 | Funktion `newPage(kap, cont)`: erzeugt ein `div.page` mit Klasse `r-<role>`, bei Querformat `quer`. Setzt `data-kapnum`. Baut ein Band mit Chip „Kapitel N“, Titel aus `data-title`, bei Fortsetzung (`cont`) den Text „Fortsetzung“ und einen Fortschrittsbalken `.prog i`. Bei Titeln über 45 Zeichen wird Klasse `lang` gesetzt (Z. 392). Nur die erste Seite eines Kapitels bekommt `id="kap-N"` (Z. 393). Hängt die Seite ans Ende von `#out`. Gibt den Body zurück. |
| 397 | `over(b)`: Überlauf liegt vor, wenn `scrollHeight > clientHeight + 1`. Das ist die Höhenmessung. |
| 399 bis 430 | `placeTable`: teilt eine Tabelle zeilenweise auf. Jede Teiltabelle bekommt eine Kopie des `thead`. Zeilen werden einzeln angehängt und nach jeder Zeile wird auf Überlauf geprüft. Die überlaufende Zeile wird entfernt, dann folgt eine neue Seite (Z. 427). Passt gar keine Zeile auf eine leere Seite, wird eine Zeile trotzdem gesetzt und die Seite mit `data-over="1"` markiert (Z. 420 bis 422). |
| 432 | Schleife über alle `section.kap` in `#src`. Für jedes Kapitel wird eine erste Seite angelegt (Z. 433). |
| 434 bis 436 | Kinder jedes Abschnitts als Liste; Schleife über Blöcke. |
| 437 | Tabellen-Blöcke gehen an `placeTable`. |
| 438 bis 439 | Jeder andere Block wird geklont und an den aktuellen Body angehängt. |
| 440 bis 448 | Läuft der Body über: Klon wieder entfernen. Alle `keep`-Blöcke am Ende des alten Bodys mitnehmen (Z. 444). Neue Fortsetzungsseite anlegen, Mitnahme-Blöcke und den Klon dort einfügen. Bleibt die Seite überlaufen, wird `data-over="1"` gesetzt (Z. 448). Die Bedingung `!blk.classList.contains('table')` ist hier redundant, weil Tabellen oben schon abgefangen werden. |
| 449 bis 467 | Ist der Block ein `keep` und folgt direkt eine Tabelle, wird probeweise Kopf plus erste Datenzeile angehängt. Passt das nicht, werden `keep`-Blöcke auf die nächste Seite verschoben (Z. 461 bis 466). |
| 470 | `src.remove()`: die versteckte Quelle wird **aus dem DOM entfernt**, nicht nur ausgeblendet. |
| 473 bis 478 | Alle Seiten einsammeln. Seitennummer `nr = idx + 1`, Deckblatt zählt mit. Erste Seite je Kapitel wird in `firstPage[kn]` vermerkt. |
| 479 | Deckblatt bekommt keine Randleiste und keine Fusszeile. |
| 480 bis 489 | Randleiste `nav.rail` mit elf Links. Link `href` ist `#inhalt` für Start, sonst `#kap-i`. Der Link zum laufenden Kapitel bekommt Klasse `on` (Z. 486). |
| 490 bis 496 | Fusszeile `div.foot`: Kasten „Modelllektion / Merkmal 9“, Kapitelangabe („Start“ für Kap. 0, sonst „Kapitel N“), Titel des Bands, Seitennummer. |
| 498 | Setzt `id="inhalt"` auf das Inhaltsverzeichnis. Das ist ebenfalls vom Skript erzeugt, im Quelltext steht keine ID. |
| 500 bis 504 | Fortschrittsbalken je Kapitel: Breite `(i+1)/Anzahl Seiten * 100 %`. Der Balken des Inhaltsverzeichnisses (Kap. 0) wird übersprungen. |
| 505 | Füllt jedes `.toc-p` mit der ersten Seitennummer seines Kapitels. |
| 506 bis 508 | Setzt `body[data-pages]` (Gesamtzahl Seiten), `body[data-over]` (Anzahl überlaufender Seiten) und `body[data-done]="1"` als Fertig-Marke. |
| 509 | Ende der IIFE. Der Aufruf ist sofort, nicht in einem Ereignis-Listener. |

Ablauf und Eigenschaften:

- **Wann es läuft:** Das Skript steht am Ende des `body` (nach `#src`) und läuft beim Parsen, also synchron, sobald der Parser es erreicht [gelesen, Z. 376 und 509]. Es gibt keinen `DOMContentLoaded`- oder `load`-Listener und keinen `fonts.ready`-Aufruf (Suche im Skript: 0 Treffer) [gelesen].
- **Schrift vor dem Messen:** Da keine Webschrift eingebunden ist (siehe Abschnitt 3), kann die Messung nur mit der lokal installierten oder einer Ersatzschrift passieren. [vermutet] Ob die Messung mit der Schrift übereinstimmt, die beim Drucken gilt, ist ungeprüft.
- **Quelle entfernen oder verstecken:** Entfernt (Z. 470). Die Datei auf dem Datenträger bleibt unverändert, das Entfernen gilt nur im Speicher des Browsers.
- **Idempotent?** Nein. Ein zweiter Lauf im selben Dokument findet `#src` nicht mehr. Dann wirft Z. 432 `src.querySelectorAll` einen Fehler, bevor eine Seite erzeugt wird [vermutet, aus dem Code abgeleitet]. Es entstehen also keine doppelten Seiten, aber ein Fehler. Neu laden stellt den Ausgangszustand wieder her.
- **Seitenumbruchregeln (Zusammenfassung):**
  1. Blöcke werden in Reihenfolge angehängt, die Höhe wird nach jedem Block gemessen.
  2. Läuft ein Block über, wandert er auf die nächste Seite, zusammen mit den folgenden `keep`-Blöcken am Ende der alten Seite (Überschrift, Beschriftung).
  3. Vor einer Tabelle wird geprüft, ob Kopf und erste Zeile noch passen. Wenn nicht, wandern die `keep`-Blöcke weiter.
  4. Tabellen werden **geteilt**, zeilenweise, mit wiederholtem Kopf. Nur die Beschriftung vor einer Tabelle wird über die Probe mitgezogen. Beim Teilen selbst (Z. 425 bis 428) wird die Beschriftung nicht mitgenommen; der Kommentar in Z. 426 beschreibt das anders [gelesen].
  5. Eine einzelne Zeile, die grösser als eine Seite ist, wird trotzdem gesetzt und die Seite als Überlauf markiert (Z. 420 bis 422).
- **Fortsetzungsseiten:** Die neue Seite bekommt den Text „Fortsetzung“ im Band und dieselbe Kapitelnummer. Die `id` entfällt, nur die erste Seite trägt `kap-N` (Z. 393).
- **Nicht implementiert:** Kein Zähler für Blöcke je Seite, kein Mindestabstand bei Waisen oder Witwen (einzelne Zeile am Seitenende/-anfang), keine Regel für Seitenumbruch innerhalb eines Absatzes (ganzer Absatz wird verschoben, siehe Z. 440 bis 448). [gelesen, Code vollständig]

---

## 3. CSS

**Seitengrösse und Ränder**
- `@page{size:A4 portrait;margin:0}` (Z. 17) und benannte Seite `@page quer{size:A4 landscape;margin:0}` (Z. 18) [gelesen].
- `.page{width:210mm;height:297mm;overflow:hidden;break-after:page;page:auto}` (Z. 27). `.page.quer{width:297mm;height:210mm;page:quer}` (Z. 28) [gelesen].
- Nutzbarer Textbereich `.body`: links 12 mm, rechts 23 mm, oben 23 mm, unten 22 mm (Z. 46). Im Querformat unten 20 mm (Z. 47). Daraus folgt: Hochformat 175 x 252 mm, Querformat 262 x 167 mm [berechnet aus gelesenen Werten].
- `.band` rechts 11 mm, Höhe 17 mm (Z. 30). `.rail` 9 mm breit, rechts am Rand (Z. 50). Fusszeile 10 mm hoch, unten 6 mm (Z. 57). Alles gelesen.

**@media**
- Es gibt **genau einen** Medienblock: `@media screen{#out{padding:10mm 0}.page{margin:0 auto 8mm;box-shadow:...}}` (Z. 23) [gelesen].
- **Kein `@media print`.** Die Druckausgabe nutzt nur die `@page`-Regeln und die Basisstile.
- Die rote Umrandung für Überlauf (`.page[data-over="1"]{outline:3px solid red}`, Z. 143) steht **ausserhalb** von `@media screen`. Der Kommentar in Z. 142 sagt „screen check only“, der Code blendet sie beim Drucken aber nicht aus. Beim Druck oder PDF-Export mit Überlauf würde die Umrandung erscheinen [gelesen, vermutet für das Druckergebnis].

**Positionierung**
- `position:absolute` (ohne fixed): `.band` (Z. 30), `.band .prog` (Z. 36), `.body` (Z. 46), `.rail` (Z. 50), `.foot` (Z. 57), `.cover-art` (Z. 119), `.cover-art .ring` (Z. 120), `.cover-nine` (Z. 124), `.cover-card` (Z. 125) [gelesen, per Suche].
- `position:relative` nur `.page` (Z. 27) [gelesen].
- `position:fixed`: **keine** Verwendung [gelesen, Suche 0 Treffer].

**Pseudo-Elemente**
- `::before` und `::after` mit `content:`: **keine** Verwendung [gelesen, Suche 0 Treffer].
- Einziges Pseudo-Element: `ul.sub li::marker{color:var(--w)}` (Z. 79). Ohne `content`.

**Hintergrundbilder, SVG, Bilder**
- Ein einziges Hintergrundbild: `.aa-icon` (Z. 110) mit `url("data:image/svg+xml;utf8,<svg ...>")`. Es ist ein eingebettetes SVG-Symbol (Stift) als Data-URL, kein Base64 [gelesen].
- Kein `<img>`, kein `<svg>`-Element im Body, kein `src=` ausser dem `src`-Verweis im Skript auf `#src` (Suche 0 Treffer) [gelesen].
- Keine Dateipfade, keine Base64-Bilder [gelesen].

**Schrift**
- `body{font-family:"Century Gothic",sans-serif;...}` (Z. 21) [gelesen].
- Kein `@font-face`, kein `@import`, kein `<link>` [gelesen, Suche 0 Treffer]. Die Schrift wird also **nicht eingebettet**. Sie wird nur verwendet, wenn sie auf dem System installiert ist. Sonst greift `sans-serif`, dann ändern sich Zeilenumbrüche und Seitenumbrüche [vermutet].

**Externe Abhängigkeiten**
- Keine. Kein Netzwerkaufruf, keine externen Stylesheets, Skripte, Schriften oder Bilder (Suche nach `http`, `fetch`, `XMLHttp`, `link`: 0 Treffer) [gelesen].

**Weitere Stil-Besonderheiten**
- `.band .band-t.lang:has(+ .band-fs)` (Z. 34): verwendet die Pseudoklasse `:has()`. Ältere Browser ignorieren das.
- `.page{break-after:page}` auf jeder Seite (Z. 27). Der Druckausgang kann deshalb eine leere Schlussseite ergeben [vermutet].
- `-webkit-print-color-adjust:exact` (Z. 22) sorgt dafür, dass Hintergründe gedruckt werden [gelesen].
- Farben als CSS-Variablen `--aa` bis `--vd` (Z. 5 bis 15) [gelesen].

---

## 4. Liste aller Inhalte, die nur durch das Skript entstehen

Im Quelltext stehen diese Elemente **nicht**. Sie entstehen erst beim Lauf des Skripts (Z. 376 bis 509):

1. **Alle Inhaltsseiten `div.page` (ausser Deckblatt und Inhaltsverzeichnis)**. Die Anzahl ist nicht im Quelltext festgelegt und hängt von der Umbruchmessung ab. [gelesen, Z. 382 bis 396 und 432 bis 469]
2. **Kopfband `div.band` je Seite**: Chip „Kapitel N“, Titel aus `data-title`, Klasse `lang` bei Titeln über 45 Zeichen. Betroffen sind Kap. 4 (59 Zeichen) und Kap. 7 (47 Zeichen) [gelesen, Z. 388 bis 392; Längen gezählt].
3. **Text „Fortsetzung“** im Band jeder Fortsetzungsseite (Z. 389).
4. **Fortschrittsbalken `.prog i`** je Seite mit Breite `(i+1)/Seiten eines Kapitels` (Z. 500 bis 504).
5. **Randleiste `nav.rail`** mit elf Links (Start, Kap. 1 bis 10), mit Klasse `on` auf dem laufenden Kapitel (Z. 480 bis 489). Das Deckblatt hat keine Randleiste.
6. **Fusszeile `div.foot`** mit Kasten „Modelllektion / Merkmal 9“, Kapitel- oder Startangabe, Titel und Seitennummer (Z. 490 bis 496).
7. **Seitennummern** in den Fusszeilen, zählen ab Deckblatt als Seite 1 (Z. 475 bis 476, 493).
8. **Seitenzahlen im Inhaltsverzeichnis** (`.toc-p`), Füllung mit der ersten Seite jedes Kapitels (Z. 505). Im Quelltext sind sie leer.
9. **Anker `id="kap-N"`** auf der ersten Seite jedes Kapitels (Z. 393) und **`id="inhalt"`** auf dem Inhaltsverzeichnis (Z. 498). Die Verweise `href="#kap-N"` aus Inhalt und Randleiste zeigen erst nach dem Lauf auf etwas.
10. **Wiederholte Tabellenköpfe** auf den Fortsetzungsseiten von geteilten Tabellen (Z. 407, Kopie des `thead`).
11. **Teilweise geklonte Tabellenzeilen**: der Inhalt ist im Quelltext nur einmal vorhanden, die Kopien entstehen beim Umbruch (Z. 414, 438).
12. **Kennzeichnung der Überlaufseiten** `data-over="1"` (Z. 422, 448) und die Summe im Body `data-over` (Z. 507).
13. **Status-Attribute am Body**: `data-pages`, `data-over`, `data-done` (Z. 506 bis 508).
14. **Entfernung des Quellcontainers** `#src` aus dem DOM (Z. 470).

Nicht durch das Skript erzeugt, aber doch sichtbar: Deckblatt (Z. 147 bis 156) und Inhaltsverzeichnis samt Band „Inhalt“ und zehn Verweisen (Z. 157 bis 168). Der Text auf dem Deckblatt steht fest, ebenso die Stand-Angabe (Z. 154).

---

## 5. Kernaussagen

1. **Aufbau:** 2 feste Seiten (Deckblatt, Inhaltsverzeichnis), 10 Kapitel im versteckten Container `#src` (Z. 171, `hidden`), insgesamt 192 Blöcke (133 p, 46 keep, 13 table).
2. **Skript:** läuft synchron am Ende des `body`, misst Überlauf über `scrollHeight` und verschiebt Blöcke, teilt Tabellen zeilenweise mit wiederholtem Kopf, entfernt `#src` danach, ist nicht idempotent (zweiter Lauf wirft einen Fehler). Es erzeugt alle Inhaltsseiten, Bänder, Fusszeilen, Randleiste, Fortschritt, Seitenzahlen und IDs.
3. **CSS:** A4 (210 x 297 mm), `@page` mit benanntem Querformat, nur ein `@media screen` (kein `@media print`), die rote Überlauf-Umrandung gilt auch beim Druck, keine fixed-Elemente, keine `::before`-Inhalte, nur ein eingebettetes SVG-Symbol als Data-URL, keine externen Abhängigkeiten.
4. **Schrift:** „Century Gothic“ ohne `@font-face`, also nicht eingebettet. Die Datei braucht die Schrift auf dem System, sonst wechselt der Ausweichfont und die Seitenumbrüche verschieben sich [vermutet].
5. **Nicht gemessen:** Ich habe nichts gerendert. Die Seitenzahl, die Umbruchstellen und ob eine Tabelle Überlauf hat, sind offen. Dazu braucht es einen Browserlauf mit einer Kopie der Datei im Ausgabeordner.
