#!/bin/zsh
# Prüft die statische Studio-Datei (Bauart A) der Modelllektion. Exit 0 = alle Prüfungen bestanden.
# Voraussetzung: bau.sh ist gelaufen (Modelllektion_Merkmal9_Studio.html liegt vor).
set -u
DIR="${0:A:h}"; F="${DIR:h:h}/Modelllektion_Merkmal9_Studio.html"; fehler=0
pruef() { if eval "$2"; then echo "ok   $1"; else echo "FEHL $1"; fehler=1; fi; }
[[ -f "$F" ]] || { echo "FEHL Datei fehlt: $F"; exit 1; }
# Zählen mit Python (-I), damit Verschachtelung und Ids sicher geprüft werden
Z=$(python3.11 -I - "$F" <<'PY'
import sys, re
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.sec=0; s.script=0; s.ids=[]; s.faden=0; s.toc_pl=0; s.src=0; s.nr_text=0
        s.stack=[]; s.in_toc=False; s.page_depth=None; s.fnr=False; s.body_div=0
    def handle_starttag(s,t,a):
        a=dict(a); c=(a.get('class') or '').split()
        if t=='script': s.script+=1
        if a.get('id'): s.ids.append(a['id'])
        if a.get('id')=='src': s.src+=1
        if t=='section' and 'page' in c: s.sec+=1; s.page_depth=len(s.stack)
        if t=='div' and 'body' in c: s.body_div+=1
        if 'faden2' in c and s.stack and len(s.stack)==s.page_depth+1: s.faden+=1
        if t=='a' and 'pl' in c and (a.get('href') or '').startswith('#kap-'): s.toc_pl+=1
        if 'f-nr' in c: s.fnr=True
        if t not in ('meta','br','img','hr','link','input'): s.stack.append(t)
    def handle_endtag(s,t):
        if s.stack and t in s.stack:
            while s.stack and s.stack.pop()!=t: pass
        s.fnr=False
    def handle_data(s,d):
        if s.fnr and d.strip(): s.nr_text+=1
p=P(); p.feed(open(sys.argv[1],encoding='utf-8').read())
print(p.sec,p.script,p.faden,len(p.ids),len(set(p.ids)),p.toc_pl,p.src,p.nr_text,p.body_div)
PY
)
Z=(${=Z}); nsec=$Z[1]; nscr=$Z[2]; nfad=$Z[3]; nid=$Z[4]; nidu=$Z[5]; npl=$Z[6]; nsrc=$Z[7]; nnr=$Z[8]; nbody=$Z[9]
pruef "27 section.page ($nsec)"            '[[ $nsec -eq 27 ]]'
pruef "kein <script> ($nscr)"              '[[ $nscr -eq 0 ]]'
pruef "26x direktes .faden2 ($nfad)"       '[[ $nfad -eq 26 ]]'
pruef "Ids eindeutig ($nid Ids, $nidu verschieden)" '[[ $nid -eq $nidu ]]'
pruef "10 a.pl im Inhaltsverzeichnis ($npl)" '[[ $npl -eq 10 ]]'
pruef "kein #src ($nsrc)"                  '[[ $nsrc -eq 0 ]]'
pruef ".f-nr leer ($nnr mit Text)"        '[[ $nnr -eq 0 ]]'
pruef "kein div.body ($nbody)"              '[[ $nbody -eq 0 ]]'
pruef "Zählerregel .f-nr::before"       'grep -q "\.f-nr::before{content:counter(lw-seite)}" "$F"'
pruef "Zähler section.page"             'grep -q "section.page{counter-increment:lw-seite}" "$F"'
pruef "Seiten-Ids cover/inhalt/kap-1"   'grep -q "id=\"cover\"" "$F" && grep -q "id=\"inhalt\"" "$F" && grep -q "id=\"kap-1b\"" "$F"'
exit $fehler
