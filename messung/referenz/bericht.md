# Referenzfassung Modelllektion Merkmal 9 (Chrome headless)

Quelle (nur gelesen): /Users/davidbasic/Desktop/BFS/C Material nach LS/Lernpfad Dossier/Modelllektion Merkmal 9/Modelllektion_Merkmal9_Planung.html (92 041 Bytes, gemessen)
Ausgabeordner: /private/tmp/claude-501/s/337360547159/scratchpad/m9/referenz/

Zielbild des Auftrags (vor dem Lauf): Chrome-Referenz des Originals als PDF, Seitenmass, PNG-Seiten, Bildschirm-Screenshot und Schriftprüfung. Nur messen, Originaldatei nicht ändern. Der Lauf erfolgte direkt nach der vorgegebenen Befehlsliste, ohne Rückfrage.

## Befehle (gemessen, mit Exit 0)

1. PDF:
```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=10000 --print-to-pdf=/private/tmp/claude-501/s/337360547159/scratchpad/m9/referenz/original.pdf "file:///Users/davidbasic/Desktop/BFS/C%20Material%20nach%20LS/Lernpfad%20Dossier/Modelllektion%20Merkmal%209/Modelllektion_Merkmal9_Planung.html"
```
Ausgabe: "1251215 bytes written to file .../original.pdf". Stderr: nur harmlose Meldungen (CVDisplayLinkCreateWithCGDisplay, "Trying to load the allocator multiple times").

2. Seiten messen: `/Users/davidbasic/.local/bin/pdfinfo -f 1 -l 999 original.pdf` (pdfinfo vorhanden; pdffonts fehlt).

3. PNG: `/Users/davidbasic/.local/bin/pdftoppm -r 100 -png original.pdf seite` → 27 Dateien seite-01.png bis seite-27.png.

4. Bildschirm-Screenshot: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --screenshot=.../bildschirm.png --window-size=1400,20000 --virtual-time-budget=10000 "file://..."` → 3 792 630 Bytes, 1400 x 20000 px (gemessen mit PNG-Header/sips).

## Seiten (gemessen)

- Seitenzahl: **27** (gemessen, pdfinfo; Creator HeadlessChrome/158, Producer Skia/PDF m158).
- Seitengrösse:
  - Hochformat, Seiten 1–15 und 22–27: 594.96 x 841.92 pt = **209.9 x 297.0 mm (A4)**.
  - Querformat, Seiten 16–21: 841.92 x 594.96 pt = **297.0 x 209.9 mm (A4 quer)**.
  - Rotation 0 auf allen Seiten.
- Wörter pro Seite (gemessen, pdftotext): S1=23, S2=98, S3=398, S4=176, S5=451, S6=266, S7=409, S8=400, S9=392, S10=211, S11=388, S12=360, S13=471, S14=434, S15=65, S16=279, S17=296, S18=338, S19=388, S20=321, S21=346, S22=298, S23=67, S24=355, S25=185, S26=199, S27=226. Keine Seite ohne Text.

## Eingebettete Schriften (gemessen)

- Alle Schriften sind eingebettet: 18 Schriftobjekte, Subtyp Type0 mit CIDFontType2 und FontFile (Subsets mit Präfix, z. B. AAAAAA+CenturyGothic-Bold).
- Verwendete Familien: **CenturyGothic** (Regular), **CenturyGothic-Bold**, **CenturyGothic-Italic**. Keine andere Schrift im PDF gefunden.
- Century Gothic ist auf dem Mac installiert (gemessen): ~/Library/Fonts/Century Gothic.ttf, Century Gothic Bold.ttf, Century Gothic Bold Italic.ttf, Century Gothic Italic.ttf (Monotype, Version 2.35, system_profiler: Enabled, Embeddable). fc-list liefert nichts, da kein fontconfig installiert ist.

## Sichtprüfung (gelesen = PNG angesehen; Text gelesen = pdftotext)

- Seite 1 (Deckblatt, gelesen): vollständig, Titel, Untertitel, Stand-Zeile sichtbar, keine Seitenzahl. Auffällig: Die Autorenzeile "David Basic" und "Stand: 01.12.2026" steht im Dokument selbst (gelesen).
- Seite 16 (Querformat, gelesen): Kopfzeile, Tabelle 8 und Fliesstext vollständig, Registerleiste rechts, Fusszeile mit Seitenzahl. Nichts abgeschnitten.
- Seite 22 (Hochformat, gelesen): Arbeitsauftrag mit nummerierten Abschnitten 1–5 vollständig, Fusszeile vorhanden. Nichts abgeschnitten, Text endet über der Fusszeile.
- Seite 27 (Hochformat, gelesen): Tabelle 13 vollständig, Rest der Seite leer (gewollt, letzte Seite).
- Seiten 15 und 23 (nur Text gelesen, nicht als PNG angesehen): kurze Rest-Seiten mit Kopfzeile "Fortsetzung" (gelesen). Kein Abschneiden erkennbar, der Inhalt ist der Rest des Vorabschnitts. Die Kürze ist vermutet als Folge des Seitenumbruchs, nicht als Fehler gemessen.
- Leere Seiten: keine (gemessen über Wortzahl).

## Offen / nicht geprüft

- bildschirm.png wurde nicht visuell angesehen (1400 x 20000 px). Ob der Inhalt unten bei 20000 px abgeschnitten ist, ist nicht gemessen; die Höhe war eine feste Vorgabe.
- Die PNG-Seiten wurden nur für die Seiten 1, 16, 22, 27 angesehen, wie verlangt.
- Die Originaldatei wurde nicht geändert (vermutet, da nur als Eingabe an Chrome übergeben; kein Hash vor und nach dem Lauf gemessen).
