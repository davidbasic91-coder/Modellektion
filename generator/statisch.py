#!/usr/bin/env python3.11
"""Statische Lernpfad-Datei (Studio «Bauart A») aus dem Chrome-DOM-Dump der Modelllektion.

Eingabe : dom.html  (Chrome --dump-dom der von bauen.py gebauten Arbeitsfassung, nach dem Umbruch-Skript)
Ausgabe : Modelllektion_Merkmal9_Studio.html (über lw_gebaut.schreibe: Sicherung einer bearbeiteten Datei)

Was geändert wird (gegenüber dem Dump):
  - kein <script>, kein #src: die Seiten sind fertig, nichts rechnet mehr im Browser
  - div.page -> section.page mit Ids cover / inhalt / kap-N / kap-Nb, kap-Nc ... (Folgeseiten eines Kapitels)
  - div.body wird aufgelöst: der Inhalt sind direkte Kinder der Seite (Platz kommt aus dem Seiten-Padding)
  - .foot bekommt zusätzlich .faden2 und steht als letztes Kind; nav.rail zusätzlich .thumbs;
    span.band-fs zusätzlich .ref
  - Inhaltsverzeichnis: die Seitenzahl ist ein Link <a class="pl" href="#kap-N"> (die Zeile selbst ist
    ein <a>, deshalb wird sie zum <div>: <a> in <a> ist ungültig)
  - Seitenzahl im Fuss (.f-nr): leer, kommt per CSS-Zähler (das Studio führt Zahlen beim Umbruch nicht nach)
  - .faden2 reicht bis zum Ende des Inhaltsbereichs (das Studio rechnet den Platz bis zur Oberkante von .faden2)
Nur Standardbibliothek. Aufruf: python3.11 -I statisch.py [dom.html [ziel.html]]
"""
import sys
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # nötig, weil bau.sh mit python3.11 -I läuft
import lw_gebaut

VOID = {'meta','br','img','hr','link','input','source','wbr'}

class N:
    def __init__(s, tag, attrs, parent):
        s.tag, s.attrs, s.parent, s.kids = tag, attrs, parent, []
    def cls(s): return (dict(s.attrs).get('class') or '').split()
    def get(s, k): return dict(s.attrs).get(k)
    def set(s, k, v):
        s.attrs = [(a, v if a == k else b) for a, b in s.attrs] if k in dict(s.attrs) else s.attrs + [(k, v)]
    def addcls(s, c):
        cl = s.cls()
        if c not in cl: s.set('class', ' '.join(cl + [c]))

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=False)
        s.root = N('#root', [], None); s.cur = s.root; s.raw = False
    def handle_decl(s, d): s.root.kids.append(('decl', d))
    def handle_starttag(s, tag, attrs):
        n = N(tag, attrs, s.cur); s.cur.kids.append(n)
        if tag not in VOID: s.cur = n
    def handle_endtag(s, tag):
        if tag in VOID: return
        n = s.cur
        while n and n.tag != tag: n = n.parent
        s.cur = n.parent if n else s.cur
    def handle_data(s, d): s.cur.kids.append(('t', d))
    def handle_entityref(s, n): s.cur.kids.append(('t', '&%s;' % n))
    def handle_charref(s, n): s.cur.kids.append(('t', '&#%s;' % n))
    def handle_comment(s, d): s.cur.kids.append(('c', d))

def esc(v): return v.replace('&', '&amp;').replace('"', '&quot;')

def out(n, o):
    if isinstance(n, tuple):
        k, v = n
        o.append('<!%s>' % v if k == 'decl' else ('<!--%s-->' % v if k == 'c' else v))
        return
    if n.tag == '#root':
        for k in n.kids: out(k, o)
        return
    o.append('<' + n.tag + ''.join(' %s="%s"' % (a, esc(b)) if b is not None else ' ' + a for a, b in n.attrs) + '>')
    if n.tag in VOID: return
    for k in n.kids: out(k, o)
    o.append('</%s>' % n.tag)

def walk(n):
    if isinstance(n, tuple): return
    yield n
    for k in n.kids: yield from walk(k)

def elkids(n):
    return [k for k in n.kids if not isinstance(k, tuple)]


# Zusatz-CSS, nur nötig, weil .body entfällt und weil das Studio Zähler/.faden2 braucht.
# Masse: Inhalt endet bei 297-22 = 275 mm (Hochformat) bzw. 210-20 = 190 mm (.quer); .foot: bottom 6mm, height 10mm
# -> Oberkante .foot bei 281 bzw. 194 mm. .faden2 wird um 6 mm bzw. 4 mm höher (padding-top gleich gross),
# der Fuss-Inhalt bleibt an derselben Stelle.
STIL = """
/* Bauart A: .body entfaellt, Inhalt = direkte Kinder der Seite */
.page:not(.cover){padding:23mm 23mm 22mm 12mm}
.page.quer:not(.cover){padding-bottom:20mm}
.page>.band+.blk h2{margin-top:0}
a.pl{color:inherit;text-decoration:none}
/* Seitenzahl per Zaehler (Deckblatt zaehlt als Seite 1) */
body{counter-reset:lw-seite}
section.page{counter-increment:lw-seite}
.f-nr::before{content:counter(lw-seite)}
/* .faden2: Oberkante genau am Inhaltsende, Aussehen unveraendert */
section.page .faden2{height:16mm;padding-top:6mm}
section.page.quer .faden2{height:14mm;padding-top:4mm}
"""


def main(src, dst):
    p = P()
    p.feed(Path(src).read_text(encoding='utf-8'))
    html_n = [k for k in p.root.kids if not isinstance(k, tuple)][0]
    head = [k for k in elkids(html_n) if k.tag == 'head'][0]
    body = [k for k in elkids(html_n) if k.tag == 'body'][0]
    # Skripte raus
    for n in list(walk(p.root)):
        if isinstance(n, N):
            n.kids = [k for k in n.kids if isinstance(k, tuple) or k.tag != 'script']
    st = N('style', [('id', 'bauart-a')], head)
    st.kids.append(('t', STIL))
    head.kids.append(st)
    outd = [k for k in elkids(body) if k.get('id') == 'out'][0]
    body.kids = [k for k in body.kids if isinstance(k, tuple) or k.get('id') != 'src']
    seen = {}
    for pg in [k for k in elkids(outd) if 'page' in k.cls()]:
        pg.tag = 'section'
        kn = pg.get('data-kapnum')
        if 'cover' in pg.cls():
            pg.set('id', 'cover')
        elif 'toc-page' in pg.cls():
            pg.set('id', 'inhalt')
        else:
            idx = seen.get(kn, 0)
            seen[kn] = idx + 1
            pg.set('id', 'kap-%s%s' % (kn, '' if idx == 0 else chr(ord('a') + idx)))
        # div.body aufloesen
        new = []
        for k in pg.kids:
            if not isinstance(k, tuple) and k.tag == 'div' and 'body' in k.cls():
                for c in k.kids:
                    if not isinstance(c, tuple):
                        c.parent = pg
                    new.append(c)
            else:
                new.append(k)
        pg.kids = new
        for n in elkids(pg):
            if n.tag == 'nav' and 'rail' in n.cls():
                n.addcls('thumbs')
            if 'foot' in n.cls():
                n.addcls('faden2')
        for n in walk(pg):
            if not isinstance(n, N):
                continue
            if n.tag == 'span' and 'band-fs' in n.cls():
                n.addcls('ref')
            if 'f-nr' in n.cls():
                n.kids = []  # Zahl kommt aus dem CSS-Zaehler
        # Inhaltsverzeichnis-Zahlen als Link
        for n in walk(pg):
            if isinstance(n, N) and 'toc-p' in n.cls():
                a = n.parent
                href = a.get('href')
                if a.tag == 'a':
                    a.tag = 'div'
                    a.attrs = [(k, v) for k, v in a.attrs if k != 'href']
                num = ''.join(k[1] for k in n.kids if isinstance(k, tuple))
                n.kids = []
                inner = N('a', [('class', 'pl'), ('href', href)], n)
                inner.kids.append(('t', num))
                n.kids.append(inner)
        # .faden2 als letztes Kind
        for x in [k for k in elkids(pg) if 'faden2' in k.cls()]:
            pg.kids.remove(x)
            pg.kids.append(x)
    o = []
    out(p.root, o)
    lw_gebaut.schreibe(str(dst), ''.join(o), 'modelllektion-statisch')
    print('ok', len(seen), 'Kapitel,', sum(seen.values()), 'Kapitelseiten ->', dst)


if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0] if a else HERE / 'dom.html',
         a[1] if len(a) > 1 else HERE.parent / 'Modelllektion_Merkmal9_Studio.html')
