/* abstaende.js – läuft nur beim Bauen (abstaende.py spritzt es ein, Chrome --dump-dom, danach wieder entfernt).
   Zweck: Jeder Inhaltsblock (section.page > .blk) soll seinen ganzen Platz in der eigenen Höhe tragen.
   Grund: Das Studio misst je Block nur Höhe + eigenen margin-bottom. Abstände von Kindern, die aus dem Block
   herausragen (Margin-Collapse, z. B. <p> margin-bottom 2.4mm), fehlen dort, und volle Seiten laufen über.
   Vorgehen, ohne dass sich das Aussehen ändert:
   1. Lage aller Elemente merken.
   2. .blk wird flow-root: Abstände ragen nicht mehr heraus, der untere Abstand gehört zur Blockhöhe.
   3. Oberer Abstand: margin-top der ersten Kinder-Kette auf 0, dafür padding-top am Block, so gross,
      dass der Inhalt genau wieder an der alten Stelle steht (von oben nach unten, je Block neu gemessen).
   4. Kontrolle: alle Elemente an derselben Stelle (Abweichung in px wird gemeldet).
   Ergebnis steht in <html data-lw-abstand="…"> (JSON), abstaende.py liest und entfernt es. */
(async function () {
  try {
    await document.fonts.ready;
    var seiten = Array.prototype.slice.call(document.querySelectorAll('section.page'));
    var blks = [];
    seiten.forEach(function (p) {
      Array.prototype.forEach.call(p.children, function (c) {
        if (c.classList.contains('blk') && getComputedStyle(c).position !== 'absolute') blks.push(c);
      });
    });
    var alle = [];
    seiten.forEach(function (p) { Array.prototype.forEach.call(p.querySelectorAll('*'), function (e) { if (blks.indexOf(e) < 0) alle.push(e); }); });   // die Blöcke selbst ändern Lage/Höhe absichtlich, ihr Inhalt nicht
    function lage(e) { var r = e.getBoundingClientRect(); return [r.top + scrollY, r.left, r.width, r.height]; }
    var vorher = alle.map(lage);
    var erstesVorher = blks.map(function (b) { return b.firstElementChild ? lage(b.firstElementChild)[0] : null; });

    var st = document.createElement('style');
    st.id = 'bauart-a-abstand';
    st.textContent = '/* Abstaende im Block (fuer die Hoehenmessung des Studios) */\nsection.page>.blk{display:flow-root}\n';
    document.head.appendChild(st);

    var genullt = 0;
    blks.forEach(function (b) {
      for (var e = b.firstElementChild; e; e = e.firstElementChild) {
        var cs = getComputedStyle(e);
        if (parseFloat(cs.marginTop)) { e.style.marginTop = '0'; genullt++; }
        if (cs.display !== 'block' || parseFloat(cs.paddingTop) || parseFloat(cs.borderTopWidth) || cs.overflow !== 'visible') break;
      }
    });
    var gesetzt = 0, negativ = [];
    blks.forEach(function (b, i) {
      if (erstesVorher[i] === null) return;
      var d = erstesVorher[i] - lage(b.firstElementChild)[0];
      if (d > 0.0005) { b.style.paddingTop = (Math.round(d * 1000) / 1000) + 'px'; gesetzt++; }
      else if (d < -0.0005) negativ.push((b.closest('section.page') || {}).id + ':' + i + ':' + d.toFixed(3));
    });

    var max = 0, wo = '';
    alle.forEach(function (e, i) {
      var n = lage(e), v = vorher[i];
      for (var k = 0; k < 4; k++) {
        var a = Math.abs(n[k] - v[k]);
        if (a > max) { max = a; wo = ((e.closest('section.page') || {}).id || '?') + ' ' + e.tagName + '.' + e.className + ' [' + k + ']'; }
      }
    });
    document.documentElement.setAttribute('data-lw-abstand', JSON.stringify({
      bloecke: blks.length, paddingGesetzt: gesetzt, margenGenullt: genullt, negativ: negativ, maxAbweichungPx: max, wo: wo
    }));
  } catch (err) {
    document.documentElement.setAttribute('data-lw-abstand', JSON.stringify({ fehler: String(err && err.stack || err) }));
  }
  var s = document.getElementById('lw-abstand-skript');
  if (s) s.remove();
})();
