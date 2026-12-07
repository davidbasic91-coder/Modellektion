#!/bin/zsh
# Prüft das Umbruch-Skript der gebauten Modelllektion in Chrome headless. Exit 0 = alle Prüfungen bestanden.
set -u
DIR="${0:A:h}"; F="${DIR:h:h}/Modelllektion_Merkmal9_Planung.html"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
T=$(mktemp -d); fehler=0
dom() { "$CH" --headless=new --disable-gpu --virtual-time-budget=10000 --dump-dom "file://$1" 2>/dev/null; }
pruef() { if eval "$2"; then echo "ok   $1"; else echo "FEHL $1"; fehler=1; fi; }
D=$(dom "$F")
pruef "fertig-marke"        '[[ "$D" == *data-done=\"1\"* ]]'
pruef "27 Seiten"            '[[ "$D" == *data-pages=\"27\"* ]]'
pruef "kein Überlauf"        '[[ "$D" == *data-over=\"0\"* ]]'
pruef "#src bleibt"          '[[ "$D" == *id=\"src\"* ]]'
pruef "Marker vorhanden"     '[[ $(grep -o "data-lw-quelle=\"q-" <<<"$D" | wc -l) -ge 192 ]]'
pruef "Bandtitel-Marker"     '[[ "$D" == *data-lw-quelle-attr=\"kap-1:data-title\"* ]]'
# idempotent: zweimal umbrechen ergibt dieselbe Seitenzahl
cp "$F" "$T/zwei.html"
perl -0pi -e 's#</body>#<script>window.M9.umbrechen().then(()=>window.M9.umbrechen()).then(r=>document.body.dataset.zwei=r.seiten)</script></body>#' "$T/zwei.html"
D2=$(dom "$T/zwei.html")
pruef "idempotent"           '[[ "$D2" == *data-zwei=\"27\"* ]]'
# langer Text → mehr Seiten, Inhaltsverzeichnis passt sich an
cp "$F" "$T/lang.html"
perl -0pi -e 's#(<div class="blk p" id="q-1-1"><p>)#$1 . ("Lorem ipsum dolor sit amet. " x 400)#e' "$T/lang.html"
D3=$(dom "$T/lang.html")
N3=$(grep -o 'data-pages="[0-9]*"' <<<"$D3" | grep -o '[0-9]*')
pruef "Neuumbruch bei Mehrtext ($N3 > 27)" '[[ ${N3:-0} -gt 27 ]]'
# fester Umbruch
cp "$F" "$T/umbruch.html"
perl -0pi -e 's#(<div class="blk [a-z ]*" id="q-3-2")#<div class="blk umbruch" id="q-3-x"></div>$1#' "$T/umbruch.html"
D4=$(dom "$T/umbruch.html")
N4=$(grep -o 'data-pages="[0-9]*"' <<<"$D4" | grep -o '[0-9]*')
pruef "fester Umbruch ($N4 >= 28)" '[[ ${N4:-0} -ge 28 ]]'
exit $fehler
