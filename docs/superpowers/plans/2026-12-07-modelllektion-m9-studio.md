# Modelllektion Merkmal 9 vollständig im Studio bearbeiten – Arbeitsplan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** David übernimmt `Modelllektion_Merkmal9_Planung.html` im Basic Skills Studio, bearbeitet dort alles mit allen Funktionen des Interface, das Design bleibt 1:1, Seiten/Seitenzahlen/Inhaltsverzeichnis passen sich selbst an, und er exportiert ein PDF auf den Mac.

**Architecture:** Die Datei bleibt eine Skript-Datei (Studio-«Bauart B»), wird aber im Generator so gebaut, dass jedes vom Skript erzeugte Stück mit einem unsichtbaren Marker `data-lw-quelle` auf seinen Quellblock im versteckten `#src` zeigt und das Skript beliebig oft neu umbrechen kann. Das Studio nutzt diese Marker, um jede Änderung eindeutig in die Quelle zu schreiben, lädt danach neu (das Skript bricht neu um), zeigt alle Seiten und exportiert das PDF aus der fertig umbrochenen Ansicht.

**Tech Stack:** Python 3.11 (Generator `bau/`), Vanilla-JS im Studio (`src/js/*.js`, gebaut mit `bauen.py`/`pruefen.sh`), Chrome headless, Poppler `pdftoppm`, Pillow, Node 26 für Tests.

## Global Constraints

- Davids Arbeitsregeln (CLAUDE.md) gelten für beide Opus und alle Subagenten. Vor jeder Phase: Ziel in 2–3 Sätzen zurückspiegeln **im STATUS.md**, nicht David fragen, ausser bei echtem Gleichstand.
- Nichts still weglassen oder verkürzen. Was nicht geht: in `pruefung/funktionen.md` als «geht nicht, Grund» führen.
- Jede Aussage im Bericht: **gemessen / gelesen (Datei:Zeile) / vermutet**.
- Design 1:1: Kriterium = `werkzeuge/vergleich.py`, höchstens **0,05 %** Pixel je Seite mit Abweichung > 32, **und** jedes Diff-Bild mit Abweichung von der Leitung angesehen.
- Century Gothic ist im Studio (`schriften/centurygothic.ttf`, `centurygothic_bold.ttf`). Keine Aussagen zu Lizenz. Keine Aussagen «fehlt», ohne gemessen zu haben.
- Unsichtbare Marker `data-lw-*` sind erlaubt (Entscheid David 03.12.). Aussehen darf sich nicht ändern.
- Das Original auf Davids Mac (`/Users/davidbasic/Desktop/BFS/C Material nach LS/Lernpfad Dossier/Modelllektion Merkmal 9/`) wird erst in Task 12 und nur mit Sicherung angefasst.
- Live-Studio (Artifact `XsghVjfzoCh3rcJJ9DFfLx`, slug `fa05d02c-c2fe-4052-86e0-e2398e93e18d`) lädt **nur die Leitung** hoch (Eigentümer-Konto). Opus B nie.
- Davids Bibliothek im Studio: nichts löschen, nichts überschreiben. Neue Dokumente anlegen.
- Subagenten (Haiku/Sonnet) benutzen **keinen Browser** (gemeinsamer Browser blockiert, gemessen 28.11.). Browserprüfungen machen Leitung und Opus B selbst. Subagenten bauen/lesen/rechnen und melden «gebaut, ungeprüft».
- Nie zwei Schreiber an derselben Datei. Ports: Leitung 8961–8969, Opus B 8971–8979.

---

## Rollen und Abstimmung

| Wer | Wo | Aufgaben |
|---|---|---|
| **Leitung** (Opus, Davids Hauptkonto, MacBook 1) | Repo `lernwerkzeug` Zweig `m9/leitung`, Repo `Modellektion` | Tasks 0, 1, 2, 3, 9 (Hälfte L), 10, 11, 12, 13. Prüft Opus B nach. |
| **Opus B** (zweites Claude-Konto) | Repo `lernwerkzeug` Zweig `m9/b` | Tasks 4, 5, 6, 7, 8, 9 (Hälfte B). Prüft Leitung nach (Task 10). |
| **Haiku** | je eigener Auftrag | Zählen, auflisten, Seitenbilder erzeugen, Tabellen füllen |
| **Sonnet** | je eigener Auftrag | Code nach Task-Vorgabe schreiben, Tests schreiben, Code lesen und Stellen finden |

Abstimmung nur über Dateien im Repo `Modellektion` (https://github.com/davidbasic91-coder/Modellektion):
- `STATUS.md`: eine Zeile je Task: `Task N | wer | offen/läuft/bereit/geprüft | Commit | Beleg`.
- `nachrichten/leitung-an-b.md`, `nachrichten/b-an-leitung.md`: neueste Nachricht oben, mit Datum/Uhrzeit.
- «bereit» setzt der Bauer, «geprüft» nur der andere Opus.
- David leitet höchstens einen Satz weiter («Opus B: lies nachrichten/leitung-an-b.md»).

Reihenfolge: Task 0–1 zuerst (Leitung). Danach laufen **Leitung Tasks 2–3** und **Opus B Tasks 4–8** parallel. Task 9–10 nach beiden. 11–13 am Schluss.

---

## Dateien

| Datei | Verantwortung | Wer |
|---|---|---|
| `Modellektion/generator/` (Kopie von `…/Modelllektion Merkmal 9/bau/`) | Quelle der Modelllektion | Leitung |
| `generator/seite.js` | Umbruch-Skript: idempotent, Marker, feste Umbrüche, wartet auf Schrift | Leitung (Task 2) |
| `generator/bauen.py` | IDs für Blöcke/Zeilen, Marker in `#src` | Leitung (Task 2) |
| `generator/modell.css` | rote Überlauf-Linie nur am Bildschirm | Leitung (Task 2) |
| `generator/tests/test_umbruch.sh` | Chrome-headless-Tests des Skripts | Leitung (Task 2) |
| `werkzeuge/vergleich.py` | Pixelvergleich (fertig, getestet) | – |
| `lernwerkzeug/src/js/35q-ho-erzeugt.js` | Zuordnung Skript-Text → Quelle, neu über `data-lw-quelle` | B (Task 4) |
| `lernwerkzeug/src/js/35d-ho-ansicht.js` | Seitenliste Bauart B, Neuladen/Scroll, Schrift einspeisen | B (Tasks 5, 6) |
| `lernwerkzeug/src/js/35c-ho-bruecke.js` | Brücke: fertiges DOM aus dem iframe holen | B (Task 7) |
| `lernwerkzeug/src/js/35p-h-rest.js`, `35o-ho-band.js` | PDF-Export Bauart B aus fertigem DOM | B (Task 7) |
| `lernwerkzeug/src/js/06-modell.js:154` u. a. | Funktionen auf Quellblöcke umleiten (Format, Einfügen, Umbruch, Querformat) | B (Task 8) |
| `Modellektion/pruefung/funktionen.md` | Liste jeder Funktion: geht / geht nicht, Grund | beide (Task 9) |

Quellstand Studio: Commit **`b73cb54b`** im Repo `lernwerkzeug` (= Live-Version 1796570727-88e5, gebaute `index.html` sha256 `d7cd5b11…`, Sicherung in `Modellektion/studio-live-fassung/`).

---

### Task 0: Arbeitsorte und Grundmessung (Leitung)

**Files:**
- Create: `Modellektion/STATUS.md`, `Modellektion/nachrichten/leitung-an-b.md`, `Modellektion/nachrichten/b-an-leitung.md`
- Create: `Modellektion/generator/` (Kopie von `bau/` ohne `png/`, `__pycache__/`, `dom.html`, `err.txt`, `sheet*.png`, `band-12.png`)

**Interfaces:** Produces: Zweige `m9/leitung` und `m9/b` (beide ab `b73cb54b`), Grundwerte in `STATUS.md`.

- [ ] **Step 1: Zweige anlegen**

```bash
cd "/Users/davidbasic/Desktop/Basic Skills Studio Umzug/Lernwerkzeug-Ueberarbeitung"
git fetch origin
git worktree add .worktrees/m9-leitung -b m9/leitung b73cb54b
git branch m9/b b73cb54b && git push -u origin m9/leitung m9/b
```

- [ ] **Step 2: Grundmessung Studio-Tests**

Run: `cd .worktrees/m9-leitung && sh werkzeuge/q01/alle-tests.sh`
Expected: letzte Zeile `GRÜN`. Ergebnis (Anzahl Reihen) in `STATUS.md`.

- [ ] **Step 3: Bau reproduzierbar?**

Run: `shasum -a 256 neu/index.html`
Expected: `d7cd5b119d29b3cc508cc012378bf43610c18a932efa28b17be6d54478217a5e`. Weicht es ab: Abweichung in `STATUS.md` notieren (gemessen), weiterarbeiten, Vergleich bleibt die Sicherung in `studio-live-fassung/`.

- [ ] **Step 4: Generator kopieren und Grundbau messen**

```bash
M="/Users/davidbasic/Desktop/BFS/C Material nach LS/Lernpfad Dossier/Modelllektion Merkmal 9"
R=<Pfad zum Modellektion-Klon>
rsync -a --exclude png --exclude __pycache__ --exclude dom.html --exclude err.txt --exclude 'sheet*.png' --exclude band-12.png "$M/bau/" "$R/generator/"
mkdir -p "$R/generator/quelle" && cp "$M/quelle/"*.docx "$R/generator/quelle/"
```

`bauen.py` schreibt fest nach `HERE.parent/Modelllektion_Merkmal9_Planung.html`. Im Repo-Klon ist das `Modellektion/Modelllektion_Merkmal9_Planung.html` (gewollt: Arbeitsfassung im Repo). Run: `cd "$R/generator" && python3.11 -I bauen.py` → Expected: `ok 10 chapters 13 tables`.

- [ ] **Step 5: Ist der heutige Generator = heutige Datei?**

Run: `python3 werkzeuge/vergleich.py <PDF des Neubaus aus Chrome headless> messung/referenz/original.pdf /tmp/m9-grundbau`
(PDF wie in `generator/bau.sh` Zeile 10 erzeugen.)
Expected: `alle Seiten gleich`. Wenn nicht: Abweichung als Befund in `STATUS.md`, Leitung entscheidet nach Regel 1:1 = Referenz ist `messung/referenz/original.pdf`.

- [ ] **Step 6: Commit**

```bash
git add STATUS.md nachrichten generator && git commit -m "Task 0: Arbeitsorte, Generator, Grundmessung"
git push
```

---

### Task 1: Auftrag an Opus B schreiben (Leitung)

**Files:** Modify: `nachrichten/leitung-an-b.md`

- [ ] **Step 1:** Nachricht mit: Link auf diesen Plan, Zweig `m9/b`, Ports 8971–8979, Tasks 4–8 + Hälfte B von Task 9, die Marker-Schnittstelle aus Task 2 (unten, «Interfaces»), Regel «bereit/geprüft».
- [ ] **Step 2:** Commit + push. In `STATUS.md` Task 1 = bereit.

---

### Task 2: Umbruch-Skript und Generator mit Markern (Leitung, Sonnet schreibt, Leitung prüft)

**Files:**
- Modify: `generator/seite.js` (ganz ersetzen, Code unten)
- Modify: `generator/bauen.py:150-162` (Funktion `chapter_src`, IDs)
- Modify: `generator/modell.css` (Überlauf-Linie)
- Create: `generator/tests/test_umbruch.sh`

**Interfaces (Produces, verbindlich für Opus B):**
- Jeder Quellblock in `#src`: `<div class="blk …" id="q-K-N">` (K = Kapitel 1–10, N = Block 1…).
- Jede Tabellenzeile im Quell-`tbody`: `<tr id="q-K-N-rZ">` (Z = Zeile 1…); Kopfzeile `<thead id="q-K-N-h">`.
- Jedes vom Skript erzeugte Element mit Inhalt aus der Quelle trägt `data-lw-quelle="<id>"` der Quelle (Block, Zeile oder Kopf).
- Bandtitel: `<span class="band-t" data-lw-quelle-attr="kap-K:data-title">`; Quelle ist das Attribut `data-title` von `section.kap[data-num=K]`.
- Seiten-, Rand-, Fuss-, Fortschritts- und Inhaltsverzeichnis-Zahlen tragen `data-lw-berechnet="1"` (nicht direkt bearbeitbar, ergeben sich neu).
- `#src` bleibt im DOM (`hidden`), wird nicht mehr entfernt.
- `window.M9 = { umbrechen(): Promise<{seiten:number, ueber:number}> }`: entfernt alle erzeugten Seiten (`[data-lw-erzeugt]`) und baut neu. Idempotent.
- Fester Umbruch: Quellblock `<div class="blk umbruch" id="q-K-N"></div>` erzwingt neue Seite.
- `body[data-done="1"]` erst, wenn fertig (nach `document.fonts.ready`).

- [ ] **Step 1: Failing test schreiben** – `generator/tests/test_umbruch.sh`

```bash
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
```

> Korrektur 07.12.2026 (Leitung, mit Davids OK): Block `q-3-2` hat die Klasse `keep`, nicht `p`. Das Suchmuster für «fester Umbruch» ist darum klassenunabhängig: `class="blk [a-z ]*" id="q-3-2"`. Die Prüfaussage (≥ 28 Seiten) bleibt.

- [ ] **Step 2: Test laufen lassen** – Run: `zsh generator/tests/test_umbruch.sh` – Expected: FEHL bei «#src bleibt», «Marker vorhanden», «Bandtitel-Marker», «idempotent», «fester Umbruch».

- [ ] **Step 3: `bauen.py` – IDs vergeben.** In `chapter_src` (heute `out.append(f'<div class="blk {kind}">{h}</div>')`, Z. ~160) Zähler je Kapitel führen und ausgeben: `out.append(f'<div class="blk {kind}" id="q-{num}-{n}">{h}</div>')`. Für Tabellen im HTML-Text `h` vor dem Anhängen: `<thead>` → `<thead id="q-{num}-{n}-h">`, jedes `<tr>` im `<tbody>` → `<tr id="q-{num}-{n}-r{z}">` (z ab 1). Ausserdem Block `umbruch` erlauben (kind `umbruch`, leerer Inhalt), wenn das docx einen Seitenumbruch hat (`w:br w:type="page"` in `zerlegen.py`/`blocks.json` als Typ `umbruch` – Sonnet liest `zerlegen.py`, wie Blöcke typisiert werden, und ergänzt den Typ).

- [ ] **Step 4: `seite.js` ersetzen**

```js
// Paginate the hidden source chapters into fixed A4 pages, then fill page numbers, TOC, rail and progress.
// Studio-Fassung: idempotent (window.M9.umbrechen), #src bleibt, jedes erzeugte Stück trägt data-lw-quelle.
(function () {
  const out = document.getElementById('out');
  const src = document.getElementById('src');
  const RAIL = ['Start', 'Kap. 1', 'Kap. 2', 'Kap. 3', 'Kap. 4', 'Kap. 5', 'Kap. 6', 'Kap. 7', 'Kap. 8', 'Kap. 9', 'Kap. 10'];
  const over = b => b.scrollHeight > b.clientHeight + 1;

  function newPage(kap, cont) {
    const p = document.createElement('div');
    p.className = 'page r-' + kap.dataset.role + (kap.dataset.quer === '1' ? ' quer' : '');
    p.dataset.kapnum = kap.dataset.num;
    p.dataset.lwErzeugt = '1';
    p.innerHTML =
      '<div class="band"><span class="band-chip" data-lw-berechnet="1">Kapitel ' + kap.dataset.num + '</span>' +
      '<span class="band-t"></span>' + (cont ? '<span class="band-fs">Fortsetzung</span>' : '') +
      '<span class="prog" data-lw-berechnet="1"><i></i></span></div><div class="body"></div>';
    const bt = p.querySelector('.band-t');
    bt.textContent = kap.dataset.title;
    bt.dataset.lwQuelleAttr = 'kap-' + kap.dataset.num + ':data-title';
    if (kap.dataset.title.length > 45) bt.classList.add('lang');
    if (!cont) p.id = 'kap-' + kap.dataset.num;
    out.appendChild(p);
    return p.querySelector('.body');
  }
  function klon(el) { const c = el.cloneNode(true); c.removeAttribute('id'); c.dataset.lwQuelle = el.id; return c; }
  function kopf(tbl) { const h = tbl.tHead.cloneNode(true); h.removeAttribute('id'); h.dataset.lwQuelle = tbl.tHead.id; return h; }

  function placeTable(blk, kap, state) {
    const tbl = blk.querySelector('table');
    const rows = Array.from(tbl.tBodies[0].rows);
    let i = 0;
    while (i < rows.length) {
      const piece = document.createElement('div');
      piece.className = 'blk table';
      piece.dataset.lwQuelle = blk.id;
      const t = tbl.cloneNode(false);
      t.appendChild(kopf(tbl));
      const tb = document.createElement('tbody');
      t.appendChild(tb);
      piece.appendChild(t);
      state.body.appendChild(piece);
      let n = 0;
      while (i < rows.length) {
        tb.appendChild(klon(rows[i]));
        if (over(state.body)) { tb.lastChild.remove(); break; }
        i++; n++;
      }
      if (n === 0) {
        piece.remove();
        if (state.body.children.length === 0) {
          tb.appendChild(klon(rows[i])); state.body.appendChild(piece); i++;
          state.body.closest('.page').dataset.over = '1';
        }
      }
      if (i < rows.length) state.body = newPage(kap, true);
    }
  }

  function umbrechenSync() {
    out.querySelectorAll('[data-lw-erzeugt]').forEach(p => p.remove());
    out.querySelectorAll('.page .rail, .page .foot').forEach(n => n.remove());
    src.querySelectorAll('section.kap').forEach(kap => {
      const state = { body: newPage(kap, false) };
      const blks = Array.from(kap.children);
      for (let k = 0; k < blks.length; k++) {
        const blk = blks[k];
        if (blk.classList.contains('umbruch')) { if (state.body.children.length) state.body = newPage(kap, true); continue; }
        if (blk.classList.contains('table')) { placeTable(blk, kap, state); continue; }
        const node = klon(blk);
        state.body.appendChild(node);
        if (over(state.body)) {
          node.remove();
          const carry = [];
          while (state.body.lastChild && state.body.lastChild.classList.contains('keep')) carry.unshift(state.body.removeChild(state.body.lastChild));
          state.body = newPage(kap, true);
          carry.forEach(c => state.body.appendChild(c));
          state.body.appendChild(node);
          if (over(state.body)) state.body.closest('.page').dataset.over = '1';
        } else if (blk.classList.contains('keep') && blks[k + 1] && blks[k + 1].classList.contains('table')) {
          const t = blks[k + 1].querySelector('table');
          const probe = document.createElement('div');
          probe.className = 'blk table';
          const tt = t.cloneNode(false);
          tt.appendChild(t.tHead.cloneNode(true));
          const tb = document.createElement('tbody'); tb.appendChild(t.tBodies[0].rows[0].cloneNode(true)); tt.appendChild(tb);
          probe.appendChild(tt);
          state.body.appendChild(probe);
          const tooTight = over(state.body);
          probe.remove();
          if (tooTight) {
            const carry = [];
            while (state.body.lastChild && state.body.lastChild.classList.contains('keep')) carry.unshift(state.body.removeChild(state.body.lastChild));
            state.body = newPage(kap, true);
            carry.forEach(c => state.body.appendChild(c));
          }
        }
      }
    });

    const pages = Array.from(out.querySelectorAll('.page'));
    const firstPage = {};
    pages.forEach((p, idx) => {
      const nr = idx + 1;
      const kn = p.dataset.kapnum;
      if (kn && !(kn in firstPage)) firstPage[kn] = nr;
      if (p.classList.contains('cover')) return;
      const rail = document.createElement('nav');
      rail.className = 'rail';
      rail.dataset.lwBerechnet = '1';
      RAIL.forEach((r, i) => {
        const a = document.createElement('a');
        a.href = i === 0 ? '#inhalt' : '#kap-' + i;
        a.innerHTML = '<span>' + r + '</span>';
        if (String(i) === kn) a.className = 'on';
        rail.appendChild(a);
      });
      p.appendChild(rail);
      const f = document.createElement('div');
      f.className = 'foot';
      f.dataset.lwBerechnet = '1';
      const t = p.querySelector('.band-t').textContent;
      f.innerHTML = '<div class="f-box"><b>Modelllektion</b>Merkmal 9</div><div class="f-kap"><b></b><span></span></div><div class="f-nr">' + nr + '</div>';
      f.querySelector('.f-kap b').textContent = kn === '0' ? 'Start' : 'Kapitel ' + kn;
      f.querySelector('.f-kap span').textContent = t;
      p.appendChild(f);
    });
    out.querySelector('.toc-page').id = 'inhalt';
    const byKap = {};
    pages.forEach(p => { const k = p.dataset.kapnum; if (k && k !== '0') (byKap[k] = byKap[k] || []).push(p); });
    Object.values(byKap).forEach(list => list.forEach((p, i) => {
      p.querySelector('.prog i').style.width = ((i + 1) / list.length * 100) + '%';
    }));
    document.querySelectorAll('.toc-p').forEach(s => { s.textContent = firstPage[s.dataset.kap]; s.dataset.lwBerechnet = '1'; });
    const ueber = pages.filter(p => p.dataset.over === '1').length;
    document.body.dataset.pages = pages.length;
    document.body.dataset.over = ueber;
    document.body.dataset.done = '1';
    return { seiten: pages.length, ueber: ueber };
  }

  function umbrechen() {
    delete document.body.dataset.done;
    const fertig = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    return fertig.then(umbrechenSync);
  }
  window.M9 = { umbrechen: umbrechen };
  umbrechen();
})();
```

Hinweis: `.toc-page` ist keine erzeugte Seite; `out.querySelectorAll('.page .rail, .page .foot')` entfernt deren alte Rand-/Fusszeile vor dem Neubau.

- [ ] **Step 5: `modell.css`** – Regel `.page[data-over="1"]{outline:3px solid red}` (heute ausserhalb jedes Medienblocks, Original-HTML Z. 143) in `@media screen{…}` verschieben. Grund: Kommentar sagt «screen check only», Linie darf nie ins PDF.

- [ ] **Step 6: Test laufen lassen** – `cd generator && python3.11 -I bauen.py && zsh tests/test_umbruch.sh` – Expected: alle `ok`, Exit 0.

- [ ] **Step 7: Design 1:1 prüfen** – PDF des Neubaus wie in `bau.sh` Z. 10, dann `python3 werkzeuge/vergleich.py <neu.pdf> messung/referenz/original.pdf pruefung/task2-vergleich` – Expected: `alle Seiten gleich`. Leitung sieht jedes `diff-*.png` mit Abweichung > 0 an.

- [ ] **Step 8: Commit** – `git add generator Modelllektion_Merkmal9_Planung.html pruefung/task2-vergleich && git commit -m "Task 2: Umbruch idempotent, Marker data-lw-quelle, feste Umbrüche"` + push; STATUS = bereit.

---

### Task 3: Prüfdateien für Opus B (Leitung, Haiku)

**Files:** Create: `pruefung/marker-liste.md`, `pruefung/m9-studio.html` (= gebaute Datei aus Task 2)

- [ ] **Step 1 (Haiku):** Aus dem DOM der Task-2-Datei (Chrome `--dump-dom`) Liste aller erzeugten Elemente mit `data-lw-quelle` / `data-lw-quelle-attr` / `data-lw-berechnet`: Anzahl je Art, je Kapitel. Expected: 0 erzeugte Textstellen ohne einen der drei Marker. Haiku-Befehl: `grep`/Python über `dom.html`, Ergebnis-Tabelle.
- [ ] **Step 2:** Leitung rechnet zwei Zahlen nach, Commit, Nachricht an B «Task 2 bereit, Prüfdatei pruefung/m9-studio.html».

---

### Task 4: Zuordnung über Marker im Studio (Opus B, Sonnet schreibt)

**Files:**
- Modify: `src/js/35q-ho-erzeugt.js` (Zuordnung Skript-Text → Quelle; heute Arten k/l/v/x)
- Modify: `src/js/35c-ho-bruecke.js` (Brücke meldet Marker des angeklickten Elements mit)
- Test: neue Testreihe `werkzeuge/q01/test-ho-marker.js`, in `werkzeuge/q01/alle-tests.sh` eintragen

**Interfaces:** Consumes: Marker aus Task 2. Produces: `LW.hoErzeugt.quelleVonMarker(markerId, dateitext) -> {start:number, ende:number} | null` (Byte-Bereich des Quellelements im `dateitext`), `LW.hoErzeugt.quelleVonAttr("kap-K:data-title", dateitext) -> {start, ende}` (Bereich des Attributwerts).

- [ ] **Step 1: Stellen lesen.** Sonnet liest `35q-ho-erzeugt.js` ganz und `35d-ho-ansicht.js:540-600` (Speichern, Neuladen, Rückgängig bei Fehlschlag, laut Bericht Z. 567–585) und schreibt in `nachrichten/b-an-leitung.md` die 3 Funktionen, über die heute k/l/v/x entschieden wird (Datei:Zeile).
- [ ] **Step 2: Failing test** – `test-ho-marker.js` lädt `pruefung/m9-studio.html` als Text, ruft `quelleVonMarker('q-3-5', text)` und prüft, dass `text.slice(start, ende)` mit `<div class="blk` beginnt und `id="q-3-5"` enthält; ruft `quelleVonAttr('kap-4:data-title', text)` und prüft, dass der Ausschnitt `Didaktische Analyse und didaktische Reduktion (Kriterium 2)` ist; prüft für alle 192 Block-IDs: Bereich gefunden, Bereiche überlappen nicht. Run: `node werkzeuge/q01/test-ho-marker.js` → FAIL.
- [ ] **Step 3: Umsetzen.** Vorrang-Regel in 35q: Trägt das angeklickte Element oder ein Vorfahre `data-lw-quelle`, wird **nur** diese Quelle benutzt (Art «m», eindeutig) – Textsuche entfällt. Trägt es `data-lw-quelle-attr`, wird der Attributwert gepatcht (behebt «Text aus data-* wird beim Speichern zurückgenommen»). `data-lw-berechnet` → gesperrt mit Meldung «Ergibt sich beim Umbruch neu (Seitenzahl/Inhaltsverzeichnis).».
- [ ] **Step 4:** `node werkzeuge/q01/test-ho-marker.js` → PASS; `sh werkzeuge/q01/alle-tests.sh` → GRÜN.
- [ ] **Step 5: Browser (Opus B selbst):** Testkopie bauen (`sh pruefen.sh`), lokal ausliefern (Port 8971), `pruefung/m9-studio.html` mit `await LW.hoOriginal.ausText(text,'m9.html',{})` öffnen; je 1 Wort ändern in: Fliesstext Kap. 3, Tabellenzelle Kap. 4 auf Fortsetzungsseite, wiederholter Tabellenkopf, Bandtitel Kap. 7. Expected: jede Änderung bleibt nach Neuladen, Rückgängig ergibt sha des Ausgangstexts. Belege (Screenshots) nach `Modellektion/pruefung/task4/`.
- [ ] **Step 6:** Commit auf `m9/b`, STATUS = bereit.

---

### Task 5: Alle Seiten im Studio sichtbar (Opus B)

**Files:** Modify: `src/js/35d-ho-ansicht.js` (Seitenliste/Seitenzählung für Bauart B; Hinweis Z. 1329). Test: in `test-ho-marker.js` ergänzen oder eigene Reihe.

- [ ] **Step 1 (Sonnet):** Finden, woher der Reiter «Seiten» seine Liste für HTML-Originale nimmt (heute 2 Einträge = statische `div.page`). Datei:Zeile melden.
- [ ] **Step 2: Failing test:** Nach `ausText` der M9-Datei liefert die Seitenliste 27 Einträge, Einträge 16–21 mit Querformat-Kennzeichen. → FAIL.
- [ ] **Step 3:** Bei Bauart B die Liste aus dem iframe lesen, nachdem `body[data-done="1"]` gesetzt ist (Brücke meldet `{seiten:[{nr, quer, kapnum, titel}]}`); bei jedem Neuladen neu.
- [ ] **Step 4:** Hinweistext Z. 1329 für Dateien **mit** Markern ersetzen durch: «Das Skript dieser Datei verteilt den Inhalt auf Seiten. Seitenzahlen und Inhaltsverzeichnis passen sich nach jeder Änderung an.» (Dateien ohne Marker: alter Text bleibt.)
- [ ] **Step 5:** Test PASS, alle-tests GRÜN, Browser: Seitenliste 27, Klick auf Seite 18 springt dorthin. Commit.

---

### Task 6: Neuumbruch nach jeder Änderung und Schrift im iframe (Opus B)

**Files:** Modify: `src/js/35d-ho-ansicht.js` (Neuladen nach Patch; `srcdoc`-Aufbau Z. ~479/1303).

- [ ] **Step 1: Schrift einspeisen.** Beim Bau des `srcdoc` für HTML-Originale vor dem ersten `<style>` der Datei ein `<style data-lw-schriften>` einfügen mit `@font-face` für jede Studio-Schrift, deren Familienname im CSS der Datei vorkommt. Für M9: `font-family:"Century Gothic"` → `src:url(data:font/ttf;base64,…)` aus `schriften/centurygothic.ttf` (normal) und `schriften/centurygothic_bold.ttf` (font-weight:700). Data-URL, weil das iframe `sandbox="allow-scripts"` ohne same-origin läuft. Der Block wird **nicht** in `dateitext` geschrieben (nur Anzeige).
- [ ] **Step 2: Test:** Nach `ausText` enthält das `srcdoc` genau einen `style[data-lw-schriften]` mit `Century Gothic`; `dateitext` unverändert (sha gleich). Browser (B): in einem Profil **ohne** installierte Century Gothic (oder mit `--disable-features=FontAccess`-freiem Chrome-Profil, Ergebnis notieren) zeigt Seite 3 Century Gothic (Messung: `document.fonts.check('10pt "Century Gothic"')` in der Brücke = true).
- [ ] **Step 3: Neuumbruch.** Nach jedem gespeicherten Patch lädt die Ansicht neu (bestehender Weg, laut Bericht Z. 567–585); danach zur Seite scrollen, auf der das Element mit `data-lw-quelle=<geänderte id>` liegt. Test (Browser): in Kap. 3 einen Absatz um 15 Zeilen verlängern → Seitenzahl im Inhaltsverzeichnis für Kap. 4–10 steigt, Ansicht steht beim geänderten Absatz.
- [ ] **Step 4:** alle-tests GRÜN, Commit, STATUS bereit.

---

### Task 7: PDF aus der fertigen Ansicht (Opus B)

**Files:** Modify: `src/js/35c-ho-bruecke.js` (Nachricht `dom-fertig` → `outerHTML` nach `data-done`), `src/js/35p-h-rest.js:181`, `src/js/35o-ho-band.js:3392` (PDF-Export Bauart B).

- [ ] **Step 1 (Sonnet):** `35p-h-rest.js:160-220` und `35o-ho-band.js:3370-3420` lesen, melden, wie der Browser-PDF-Weg heute den DOMParser-Nachbau macht.
- [ ] **Step 2:** Für Bauart B: statt DOMParser auf `dateitext` das `outerHTML` aus dem iframe nach `data-done` nehmen (Brücke), `#src` und `style[data-lw-schriften]` bleiben erhalten (Schrift!), `[hidden]` bleibt unsichtbar. Seitengrösse je `div.page`: `.quer` = A4 quer. «PDF mit Feldern» für Bauart B aktivieren (Datei hat 0 Felder → normales PDF mit Hinweis «keine Felder in dieser Datei»).
- [ ] **Step 3: Test 1:1:** Ungeänderte M9-Datei im Studio als PDF exportieren, dann `python3 werkzeuge/vergleich.py <studio.pdf> messung/referenz/original.pdf pruefung/task7-vergleich`. Expected: 27 Seiten, `alle Seiten gleich`. Schriften im PDF: nur Century Gothic (Messung `pdffonts` oder `strings | grep FontName`).
- [ ] **Step 4:** Commit, Belege nach `Modellektion/pruefung/task7/`, STATUS bereit.

---

### Task 8: Alle Interface-Funktionen auf Bauart B mit Markern (Opus B, je Gruppe ein Sonnet)

**Files:** die Ziel-Dateien je Gruppe (Sonnet findet sie über die BEF-Tabelle in `35o-ho-band.js:4622-4678` und `35p-a-master.js`, `35p-g-anzeige.js`), dazu `src/js/06-modell.js:154` (Papierformat-Sperre), `src/js/63h-fuellung-menue.js:19` (Füllfarbe), `src/js/16c-tabs.js` (Dokument-Reiter).

Grundregel für jede Funktion: Ziel ist das Quellelement (`data-lw-quelle` → `#src`), nie die erzeugte Kopie. Danach Neuumbruch (Task 6).

- [ ] **Step 1 (Haiku):** Vollständige Liste aller Funktionen (BEF + GRUND) mit Reiter, Gruppe, Befehls-ID nach `Modellektion/pruefung/funktionen.md` (Spalten: Nr, Reiter, Funktion, Befehl, Datei:Zeile, Ergebnis L/B, Grund). Expected: ≥ 380 Zeilen (Nachtbericht: 317 + 50 + 13).
- [ ] **Step 2: Gruppen umleiten** (je Gruppe ein Sonnet, eigene Dateien, keine Überschneidung):
  - a) Zeichen/Absatz/Formatvorlagen → Format auf Quellblock schreiben.
  - b) Einfügen (Tabelle, Bild, Form, Textfeld, Liste, Symbol) → neuer Quellblock nach dem Quellblock der Schreibmarke, `id` = nächste freie `q-K-N`.
  - c) Objekte frei positioniert → `data-lw-anker="<id>"` am Objekt, im Quellblock gespeichert; `seite.js` zieht verankerte Objekte mit (Leitung ergänzt `klon()` nicht nötig: Objekt steckt im Block).
  - d) Seitenumbruch/Neue Seite → Quellblock `blk umbruch`.
  - e) Papierformat/Querformat → bei Bauart B mit Markern Sperre `06-modell.js:154` aufheben: setzt `data-quer` am `section.kap` der Schreibmarke.
  - f) Löschen/Duplizieren/Verschieben von Blöcken → am Quellblock.
  - g) Füllfarbe (`63h:19`), Dokument-Reiter (`16c`) → Sperre prüfen; wo nötig auf Quellblock umleiten; sonst «geht nicht, Grund» in `funktionen.md`.
- [ ] **Step 3:** Je Gruppe ein Test in `werkzeuge/q01/test-ho-m9-<gruppe>.js` (Text der Datei vorher/nachher: Änderung steht im richtigen Quellblock; Rückgängig = Ausgangs-sha). alle-tests GRÜN.
- [ ] **Step 4:** Commit je Gruppe, STATUS bereit.

---

### Task 9: Funktionsprüfung im Browser (beide, je Hälfte, selbst – nicht Subagenten)

**Files:** Modify: `pruefung/funktionen.md`

- [ ] **Step 1:** Zusammengeführte Testkopie (Leitung merged `m9/b` in `m9/leitung` lokal, `sh pruefen.sh`), M9-Datei aus Task 2 öffnen.
- [ ] **Step 2:** Leitung: Reiter Referenzen, Überprüfen, Ansicht, rechter Bereich (alle Panels), Objekte. Opus B: Start, Einfügen, Entwurf, Layout. Jede Zeile: ausführen, Seite ansehen, Neuladen, Ergebnis «geht» / «geht nicht, Grund» + Screenshot-Pfad.
- [ ] **Step 3:** Nach jeder Zeile mit Änderung: Rückgängig, sha = Ausgangs-sha.
- [ ] **Step 4:** Commit. Jedes «geht nicht» mit behebbarem Grund → neue Zeile in STATUS als Task 8-Nachtrag (B baut, Leitung prüft).

---

### Task 10: Gegenkontrolle (Leitung prüft B, B prüft Leitung)

- [ ] **Step 1 (Leitung):** Für Tasks 4–8: Tests selbst laufen lassen, 3 Stichproben je Task im Browser nachmachen, Zahlen nachrechnen. Ergebnis in STATUS «geprüft» oder Befund an B.
- [ ] **Step 2 (B):** Für Tasks 2–3: `test_umbruch.sh` selbst laufen lassen, `vergleich.py` selbst laufen lassen, 5 Diff-Bilder ansehen. «geprüft» oder Befund.

---

### Task 11: Endvergleich Design 1:1 (Leitung)

- [ ] **Step 1:** Ungeänderte M9 im Studio: Bildschirm jeder Seite (27) aus dem iframe (Leitung, Browser) und PDF-Export. Beide gegen `messung/referenz/` mit `vergleich.py`. Expected: `alle Seiten gleich` (Bildschirm: gleiche Auflösung wie Referenz, 100 dpi = Zoom so, dass Seite 827 × 1170 px).
- [ ] **Step 2:** Geänderte M9 (Satz in Kap. 3 verlängert, Tabellenzeile in Kap. 5 ergänzt, fester Umbruch in Kap. 6): PDF aus Studio = PDF aus Chrome derselben gespeicherten HTML (`vergleich.py`). Expected: gleich.
- [ ] **Step 3:** Ergebnis in `pruefung/endvergleich.md`, Commit.

---

### Task 12: Zusammenführen und Hochladen (Leitung)

- [ ] **Step 1:** `m9/b` in `m9/leitung` mergen, `sh werkzeuge/q01/alle-tests.sh` GRÜN, `sh pruefen.sh`.
- [ ] **Step 2:** Generator zurück auf Davids Mac: vorher Sicherung `cp -a "…/Modelllektion Merkmal 9/bau" "…/Modelllektion Merkmal 9/bau.vor-studio-20261207"`, dann `rsync` von `Modellektion/generator/` nach `…/bau/`, `zsh bau.sh` (sichert die alte HTML selbst über `lw_gebaut`). Expected: neue HTML trägt `<meta name="lw-gebaut" …>`, 27 Seiten.
- [ ] **Step 3:** Live-Studio hochladen: `publish_files` mit slug `fa05d02c-c2fe-4052-86e0-e2398e93e18d`, vorher `list_files` (Pfade), `base_version` = live. Danach `list_files`: sha256 von `index.html` = lokal gebaut.
- [ ] **Step 4:** Im Live-Studio: «Datei übernehmen» → neue M9-HTML als **neues** Dokument (das vom 04.12. bleibt). Seitenliste 27, ein Wort ändern, PDF exportieren → landet im Download-Ordner des Macs. `vergleich.py` gegen die Referenz (ohne Änderung) bzw. gegen Chrome-PDF (mit Änderung).

---

### Task 13: Bericht an David (Leitung)

- [ ] Kurzbericht in `Modellektion/BERICHT.md`: was geht (Zahlen aus `funktionen.md`), was nicht (mit Grund), Vergleichsergebnisse, Link Live-Studio, wo die neue Datei liegt. Jede Aussage gemessen/gelesen/vermutet. Erst «fertig», wenn Tasks 2–12 «geprüft» sind.

---

## Selbstprüfung des Plans (07.12.2026)

- Bedingungen 1–9 aus `README.md` → Tasks: Studio-Link (12), Ablauf übernehmen/bearbeiten/PDF (4–8, 12), Design 1:1 inkl. Querseiten (2, 7, 11), Neuumbruch (2, 6), feste Umbrüche (2, 8d), PDF mit Feldern (7), HTML mitgespeichert (bestehend: Byte-Patches in `dateitext`, Task 4), Python-Warnung (bestehend `lw_gebaut.py`, Task 12 Step 2), Fertig-Kriterium (9, 11, 13). Keine Lücke.
- Offene Messpunkte, die der Plan selbst klärt: Generator = heutige Datei? (Task 0 Step 5). Schrift im iframe ohne installierte Schrift (Task 6 Step 2).
