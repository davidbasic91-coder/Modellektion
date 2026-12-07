# Modelllektion Merkmal 9 im Basic Skills Studio

Stand: 07.12.2026. Es ist noch nichts gebaut, nur gemessen.

## Ziel (David)

Die HTML `original/Modelllektion_Merkmal9_Planung.html` wird im Basic Skills Studio
(https://claude.ai/artifact/XsghVjfzoCh3rcJJ9DFfLx) übernommen und dort vollständig
bearbeitet, mit allen Funktionen des Interface wie in Word. Das Design bleibt 1:1.
Danach wird ein PDF auf den Mac exportiert, das David Aussenstehenden gibt.

## Geklärte Bedingungen

1. Studio: der Link oben. Century Gothic ist im Studio (gemessen 07.12.: `schriften/centurygothic.ttf`, `centurygothic_bold.ttf`, Version 1796570727-88e5).
2. Ablauf: übernehmen → im Studio bearbeiten → PDF auf den Mac.
3. Design 1:1 in der Studio-Ansicht und im PDF, jede Seite, auch die Querseiten.
4. Seitenumbrüche, Seitenzahlen und Inhaltsverzeichnis passen sich beim Bearbeiten selbst an.
5. Feste Seitenumbrüche, die David setzt, bleiben stehen (wie Word).
6. PDF mit Feldern (Entscheid 03.12.). Die bearbeitete HTML wird mitgespeichert.
7. Neubau aus Python warnt und sichert die bearbeitete Fassung als Kopie (Entscheid 04.12.).
8. Geändert werden darf die HTML (neue Fassung neben dem Original) und, wo nötig, der Code des Studios.
9. Fertig heisst: jede Seite (Studio und PDF) per Bild gegen das Original verglichen; jede Funktion des Interface an dieser Datei ausprobiert, Liste «geht» / «geht nicht, Grund».

## Messungen (07.12.2026)

### Original (gemessen mit Chrome, `messung/referenz/`)
- 27 Seiten. Seiten 1–15 und 22–27 A4 hoch, Seiten 16–21 A4 quer.
- Schrift: nur Century Gothic (normal, fett, kursiv), im PDF eingebettet.
- Keine leeren oder abgeschnittenen Seiten. Seiten 15 und 23 sind kurze Fortsetzungsseiten.
- Referenz: `original.pdf`, `seite-01.png` … `seite-27.png`, Bericht `bericht.md`.

### Aufbau der HTML (gelesen, `messung/inventar.md`)
- Fest im HTML: nur Deckblatt und Inhaltsverzeichnis (2 Seiten).
- Die 10 Kapitel stehen versteckt in `div#src` (Zeile 171): 192 Blöcke, davon 13 Tabellen.
- Das Skript (Zeile 376–509) verteilt die Kapitel auf A4-Seiten, teilt Tabellen mit wiederholtem Kopf, setzt Kopfbänder, Randleiste, Fortschritt, Seitenzahlen und Inhaltsverzeichnis.
- Danach löscht es die versteckte Vorlage (`src.remove()`, Zeile 470). Nach dem Öffnen gibt es nur noch die fertigen Seiten.
- Zwei Seitenformate: `@page` A4 hoch und `@page quer` (Zeilen 17–18). Kein `@font-face`, die Schrift kommt vom System bzw. vom Studio.

### Heute im Studio (gemessen im Browser, `messung/studio-live/`)
- Die Modelllektion liegt schon in der Bibliothek: «HTML-Original · 2 Seiten» (übernommen 04.12.).
- Das Studio zeigt beim Öffnen: «Das Skript dieser Datei baut die Seiten selbst. Ändern lässt sich nur Text, der genau einmal vorkommt; Kopien und Text vom Skript nicht.»
- Seitenliste: nur 2 Seiten (Deckblatt, Inhalt). Die 25 Seiten des Skripts fehlen in der Liste.
- Inhaltsverzeichnis mit Seitenzahlen bis 27 wird angezeigt (das Skript läuft im Studio).
- «PDF mit Feldern» ist ausgegraut.
- Nicht gemessen: ob die Seiten 3–27 im Studio richtig erscheinen (Scrollen in der Browser-Ansicht ging nicht).

### Kernproblem
Bearbeitbar ist heute nur fester Text. Alles, was das Skript baut (fast das ganze Dokument), ist gesperrt,
und das Studio kennt die Seiten nicht. Für das Ziel muss die Seitenaufteilung so umgebaut werden,
dass der Inhalt im Studio bearbeitbar bleibt und sich die Seiten danach neu aufteilen.

## Offen
- Bericht zum Studio-Code (Import, Bearbeiten, PDF-Export): `messung/studio-code.md`, folgt.
- Bauplan: erst nach den Messungen, mit «drin / nicht drin», dann Davids Freigabe.
