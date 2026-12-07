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
