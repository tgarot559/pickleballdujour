/* Petite bulle « Nouveau sur la carte » / « Bientôt » : une fois par visite, pages en français.
   Données : /annonces.json, produit par build.py (clubs ajoutés récemment, tournois des 15 prochains jours). */
(function () {
  if (document.documentElement.lang !== 'fr') return;
  var P = location.pathname;
  if (/^\/(admin|avis|merci|jeu\/jouer)/.test(P)) return;
  try {
    if (sessionStorage.getItem('pbj_an')) return;
    sessionStorage.setItem('pbj_an', '1');
  } catch (e) { return; }
  var mobile = matchMedia('(max-width:820px)').matches;
  setTimeout(function () {
    if (document.querySelector('.avtoast,.insttoast,.antoast')) return;
    fetch('/annonces.json').then(function (r) { return r.json(); }).then(function (d) {
      var L = (d && d.items) || [];
      if (!L.length) return;
      var last = '';
      try { last = localStorage.getItem('pbj_an_last') || ''; } catch (e) {}
      var pool = L.filter(function (x) { return x.id !== last; });
      if (!pool.length) pool = L;
      var a = pool[Math.floor(Math.random() * pool.length)];
      try { localStorage.setItem('pbj_an_last', a.id); } catch (e) {}
      var el = document.createElement('div');
      el.className = 'antoast';
      el.setAttribute('role', 'status');
      var lien = document.createElement('a');
      lien.href = a.u;
      var k = document.createElement('b');
      k.textContent = a.k;
      var t = document.createElement('span');
      t.textContent = a.t;
      var go = document.createElement('em');
      go.textContent = a.c + ' →';
      lien.appendChild(k); lien.appendChild(t); lien.appendChild(go);
      var x = document.createElement('button');
      x.className = 'anx'; x.setAttribute('aria-label', 'Fermer'); x.textContent = '×';
      el.appendChild(lien); el.appendChild(x);
      document.body.appendChild(el);
      requestAnimationFrame(function () { el.classList.add('in'); });
      var gone = false, timer;
      function close() { if (gone) return; gone = true; el.classList.remove('in'); setTimeout(function () { el.remove(); }, 400); }
      function arm() { clearTimeout(timer); timer = setTimeout(close, 7000); }
      x.onclick = function () { close(); window.pbj && pbj('annonce', 'ferme'); };
      lien.onclick = function () { window.pbj && pbj('annonce', 'clic'); };
      el.addEventListener('mouseenter', function () { clearTimeout(timer); });
      el.addEventListener('mouseleave', arm);
      arm();
      window.pbj && pbj('annonce', 'vu');
    }).catch(function () {});
  }, mobile ? 6000 : 8000);
})();
