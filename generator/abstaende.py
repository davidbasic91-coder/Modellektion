#!/usr/bin/env python3
"""abstaende.py ROH ZIEL – holt die Abstände der Inhaltsblöcke in die Blöcke (siehe abstaende.js).
Spritzt abstaende.js in eine Kopie von ROH, lässt Chrome headless laufen (--dump-dom), entfernt Skript und
Messattribut und schreibt ZIEL über lw_gebaut (Sicherung vor dem Überschreiben). Bricht ab, wenn sich
irgendein Element um mehr als 0.05 px verschiebt oder ein Fehler gemeldet wird."""
import json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))   # nötig, weil mit python3 -I aufgerufen
import lw_gebaut

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
GRENZE_PX = 0.05   # Layout-Rundung des Browsers: 1/64 px


def main(roh, ziel):
    text = Path(roh).read_text(encoding='utf-8')
    js = (HERE / 'abstaende.js').read_text(encoding='utf-8')
    assert text.count('</body>') == 1
    tmp = HERE / 'abstaende-tmp.html'
    tmp.write_text(text.replace('</body>', '<script id="lw-abstand-skript">' + js + '</script></body>'), encoding='utf-8')
    try:
        dom = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--virtual-time-budget=10000', '--dump-dom',
                              'file://' + str(tmp)], capture_output=True, text=True, check=True).stdout
    finally:
        tmp.unlink()
    m = re.search(r' data-lw-abstand="([^"]*)"', dom)
    if not m:
        sys.exit('abstaende: kein Messergebnis (Skript lief nicht?)')
    import html as H
    info = json.loads(H.unescape(m.group(1)))
    print('abstaende:', info)
    if 'fehler' in info or info['negativ'] or info['maxAbweichungPx'] > GRENZE_PX:
        sys.exit('abstaende: Abbruch, Aussehen würde sich ändern oder Fehler')
    dom = dom[:m.start()] + dom[m.end():]
    if '<script' in dom:
        sys.exit('abstaende: Skript nicht entfernt')
    if not dom.lstrip().lower().startswith('<!doctype html>'):
        dom = '<!DOCTYPE html>\n' + dom
    dom = lw_gebaut.ohne_kennzeichen(dom)   # das Kennzeichen von statisch.py fällt weg, schreibe() setzt ein neues
    lw_gebaut.schreibe(str(ziel), dom, 'modelllektion-statisch')
    print('ok ->', ziel)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
