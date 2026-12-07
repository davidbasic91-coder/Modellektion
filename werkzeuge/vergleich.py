#!/usr/bin/env python3
"""Pixelvergleich zweier Fassungen der Modelllektion, Seite für Seite.

Aufruf:
  python3 werkzeuge/vergleich.py <A> <B> <ausgabeordner> [--dpi 100] [--grenze 0.05]
A und B sind je ein PDF oder ein Ordner mit seite-01.png … (gleiche Seitenzahl).
Ausgabe: <ausgabeordner>/diff-NN.png (rot = abweichend) und bericht.md.
Eine Seite gilt als «gleich», wenn höchstens --grenze Prozent der Pixel um mehr als 32
(in einem Farbkanal) abweichen. Exitcode 0 = alle Seiten gleich, 1 = Abweichung, 2 = Fehler.
Braucht pdftoppm (Poppler) und Pillow.
"""
import glob, os, subprocess, sys, tempfile
from PIL import Image, ImageChops

PDFTOPPM = os.environ.get("PDFTOPPM", "/Users/davidbasic/.local/bin/pdftoppm")


def seiten(pfad, dpi, tmp):
    if os.path.isdir(pfad):
        return sorted(glob.glob(os.path.join(pfad, "seite-*.png")))
    ziel = os.path.join(tmp, os.path.basename(pfad))
    subprocess.run([PDFTOPPM, "-r", str(dpi), "-png", pfad, ziel], check=True)
    return sorted(glob.glob(ziel + "-*.png"))


def main(a):
    if len(a) < 3:
        print(__doc__); return 2
    dpi = int(a[a.index("--dpi") + 1]) if "--dpi" in a else 100
    grenze = float(a[a.index("--grenze") + 1]) if "--grenze" in a else 0.05
    aus = a[2]; os.makedirs(aus, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        sa, sb = seiten(a[0], dpi, tmp), seiten(a[1], dpi, tmp)
        zeilen = [f"# Vergleich\n\nA: `{a[0]}`  \nB: `{a[1]}`  \nGrenze: {grenze} % Pixel mit Abweichung > 32\n",
                  "| Seite | Grösse A | Grösse B | abweichend % | Ergebnis |", "|---|---|---|---|---|"]
        ok = len(sa) == len(sb) and len(sa) > 0
        if len(sa) != len(sb):
            zeilen.append(f"\n**Seitenzahl verschieden: A {len(sa)}, B {len(sb)}**")
        for i, (pa, pb) in enumerate(zip(sa, sb), 1):
            ia, ib = Image.open(pa).convert("RGB"), Image.open(pb).convert("RGB")
            if ia.size != ib.size:
                zeilen.append(f"| {i} | {ia.size} | {ib.size} | – | FORMAT ANDERS |"); ok = False; continue
            d = ImageChops.difference(ia, ib)
            maske = d.point(lambda v: 255 if v > 32 else 0).convert("L")
            maske = maske.point(lambda v: 255 if v else 0)
            n = sum(1 for v in maske.getdata() if v)
            proz = 100.0 * n / (ia.size[0] * ia.size[1])
            gut = proz <= grenze
            ok = ok and gut
            rot = Image.new("RGB", ia.size, (255, 0, 0))
            Image.composite(rot, ia, maske).save(os.path.join(aus, f"diff-{i:02d}.png"))
            zeilen.append(f"| {i} | {ia.size} | {ib.size} | {proz:.3f} | {'gleich' if gut else 'ABWEICHUNG'} |")
        zeilen.append(f"\n**Gesamt: {'alle Seiten gleich' if ok else 'ABWEICHUNG'}**")
        open(os.path.join(aus, "bericht.md"), "w", encoding="utf-8").write("\n".join(zeilen) + "\n")
        print("\n".join(zeilen))
        return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
