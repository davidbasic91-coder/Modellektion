# Marker-Liste Modelllektion Merkmal 9 (Task 3)

Datum: 07.12.2026
Kennzeichnung: gemessen (Haiku), von der Leitung noch nicht nachgeprüft

## Quelle

- Datei: `Modellektion/Modelllektion_Merkmal9_Planung.html`
- Prüfkopie: `Modellektion/pruefung/m9-studio.html`
- SHA-256 (beide Dateien identisch): `2868b8c2e9491f5fd1d70ff87796215164899bba8f498a93b7966c7fc7cb1629`
- body-Tag im gerenderten DOM: `<body data-pages="27" data-over="0" data-done="1">`

## Befehl

DOM-Dump mit Chrome headless (`--headless=new --disable-gpu --virtual-time-budget=10000 --dump-dom`), danach:

```
python3 -I zaehlen.py dom.html
```

Skript und Zwischendatei liegen im Scratchpad, nicht im Projektordner.

## Tabelle je Kapitel

| Kapitel | Seiten | data-lw-quelle | data-lw-quelle-attr | data-lw-berechnet |
|---|---|---|---|---|
| 1 | 2 | 18 | 2 | 8 |
| 2 | 2 | 26 | 2 | 8 |
| 3 | 4 | 57 | 4 | 16 |
| 4 | 5 | 69 | 5 | 20 |
| 5 | 6 | 51 | 6 | 24 |
| 6 | 2 | 23 | 2 | 8 |
| 7 | 1 | 16 | 1 | 4 |
| 8 | 1 | 18 | 1 | 4 |
| 9 | 1 | 5 | 1 | 4 |
| 10 | 1 | 11 | 1 | 4 |
| **Gesamt** | **25** | **294** | **25** | **100** |

## Zahlen

- Erzeugte Seiten (data-lw-erzeugt): 25
- Verschiedene data-lw-quelle-Werte innerhalb der Seiten: 286
- data-lw-berechnet ausserhalb erzeugter Seiten (z. B. Inhaltsverzeichnis): 12
- data-lw-berechnet gesamt im Dokument: 112
- Block-IDs in `#src` (div.blk): 192, davon nicht als data-lw-quelle vorhanden: 0
- Textstellen ohne Marker (ohne Ausnahme): 0

## Ausnahmen (nicht als Fehler gezählt)

Text in Elementen mit class `band-fs` («Fortsetzung»), ohne Marker: 15 Stellen, alle innerhalb erzeugter Seiten (Kapitel 1 bis 6). Beispieltext jeweils: «Fortsetzung».

## Ungemarkerte Textstellen

Keine. Jedes nicht-leere Textstück innerhalb einer erzeugten Seite liegt in einem Element mit einem der drei Marker-Attribute, sofern die band-fs-Ausnahme abgezogen wird.

## Hinweise zur Messung

- Die Zählung 25 Seiten weicht vom body-Attribut `data-pages="27"` ab. Ungeklärt, ob die zwei übrigen Seiten (z. B. Deckblatt oder Inhaltsverzeichnis) keine data-lw-erzeugt-Markierung tragen. Nicht geprüft.
- Die Rohsuche per grep liefert 114 data-lw-berechnet, 26 data-lw-erzeugt und 16 band-fs. Die Differenz entsteht durch Vorkommen im JavaScript des Dokuments (`<script>`, `<style>`) und in Template-Strings, nicht im DOM-Text. Der Parser zählt nur DOM-Elemente.

## Nachprüfung durch die Leitung (07.12.2026)
- Unabhängig nachgezählt (eigenes Skript, gemessen): 27 `div.page`, davon 25 erzeugt. Die 2 nicht erzeugten sind `cover` (Deckblatt) und `toc-page` (Inhaltsverzeichnis), beide fest im HTML. `data-pages="27"` stimmt also.
- 192 Block-IDs in `#src`, 0 davon fehlen als `data-lw-quelle` (gemessen, übereinstimmend mit Haiku).
- 15 × «Fortsetzung» (`span.band-fs`) ohne Marker (gemessen). Das ist fester Text des Skripts, nicht aus der Quelle. Er steht nicht in der Marker-Schnittstelle. Das Studio soll ihn wie anderen Skript-Text sperren (Befund an Opus B).
