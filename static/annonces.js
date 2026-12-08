/* Position approximative du visiteur (ville, d'après sa connexion, via notre service : rien n'est enregistré),
   ou position précise si le visiteur l'a déjà autorisée pour le site. Sert à montrer les tournois proches. */
(function () {
  var API = 'https://pickleballdujour-stats.thierry-garot-17.workers.dev/geo';
  var P = null;
  window.pbjGeo = function () {
    if (P) return P;
    P = new Promise(function (ok) {
      try { var c = JSON.parse(sessionStorage.getItem('pbj_geo') || 'null'); if (c) return ok(c); } catch (e) {}
      function save(g) { try { sessionStorage.setItem('pbj_geo', JSON.stringify(g)); } catch (e) {} ok(g); }
      function approx() {
        fetch(API).then(function (r) { return r.ok ? r.json() : {}; }).then(function (g) {
          save(g && isFinite(g.la) && (g.pays === 'FR') ? { la: g.la, lo: g.lo, v: g.ville || '', p: 0 } : {});
        }).catch(function () { ok({}); });
      }
      try {
        if (navigator.permissions && navigator.geolocation) {
          navigator.permissions.query({ name: 'geolocation' }).then(function (s) {
            if (s.state !== 'granted') return approx();
            navigator.geolocation.getCurrentPosition(function (q) { save({ la: q.coords.latitude, lo: q.coords.longitude, v: '', p: 1 }); }, approx, { maximumAge: 6e5, timeout: 4000 });
          }, approx);
        } else approx();
      } catch (e) { approx(); }
    });
    return P;
  };
  window.pbjKm = function (a, b, c, d) {
    var R = 6371, r = Math.PI / 180, x = Math.sin((c - a) * r / 2), y = Math.sin((d - b) * r / 2);
    return 2 * R * Math.asin(Math.sqrt(x * x + Math.cos(a * r) * Math.cos(c * r) * y * y));
  };
  var M = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
  window.pbjQuand = function (s, e) {
    var a = new Date(s + 'T12:00:00'), b = new Date(e + 'T12:00:00'), t = new Date(); t.setHours(12, 0, 0, 0);
    var j = Math.round((a - t) / 864e5);
    if (j <= 0 && b >= t) return "en ce moment";
    if (j === 1) return 'demain';
    var f = function (d) { return d.getDate() + (d.getDate() === 1 ? 'er' : '') + ' ' + M[d.getMonth()]; };
    return s === e ? 'le ' + f(a) : (Math.round((b - a) / 864e5) === 1 && a.getMonth() === b.getMonth() ? 'les ' + a.getDate() + ' et ' + f(b) : 'du ' + (a.getMonth() === b.getMonth() ? a.getDate() + (a.getDate() === 1 ? 'er' : '') : f(a)) + ' au ' + f(b));
  };
  /* Tournois à venir (60 jours) triés par distance, au plus 250 km */
  window.pbjProches = function (g, n) {
    return fetch('/tournois.json').then(function (r) { return r.json(); }).then(function (T) {
      var now = new Date(); now.setHours(0, 0, 0, 0);
      var lim = new Date(now.getTime() + 60 * 864e5);
      return T.filter(function (t) { return new Date(t.e + 'T23:59:00') >= now && new Date(t.s + 'T00:00:00') <= lim && isFinite(t.la); })
        .map(function (t) { t.km = Math.round(pbjKm(g.la, g.lo, t.la, t.lo)); return t; })
        .filter(function (t) { return t.km <= 250; })
        .sort(function (a, b) { return Math.floor(a.km / 25) - Math.floor(b.km / 25) || (a.s < b.s ? -1 : a.s > b.s ? 1 : a.km - b.km); }).slice(0, n);
    });
  };
  /* Encart « Prochains tournois » des articles et des actus : version « près de chez vous » */
  document.addEventListener('DOMContentLoaded', function () {
    var box = document.querySelector('.ptourn');
    if (!box) return;
    pbjGeo().then(function (g) {
      if (!isFinite(g.la)) return;
      return pbjProches(g, box.querySelectorAll('li').length || 3).then(function (L) {
        if (!L.length) return;
        var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
        box.querySelector('h2').textContent = 'Les tournois près de chez vous';
        box.querySelector('ul').innerHTML = L.map(function (t) {
          var q = pbjQuand(t.s, t.e);
          return '<li><span class="pt-d">' + esc(q.charAt(0).toUpperCase() + q.slice(1)) + ' · à ' + t.km + ' km</span><b>' + esc(t.n) + '</b><span class="pt-l">' + esc(t.c) + ' (' + esc(t.d) + ') · ' + esc(t.l) + '</span></li>';
        }).join('');
        var a = box.querySelector('a'); if (a) a.textContent = 'Pas chez vous ? Chercher autour d’une autre ville →';
        window.pbj && pbj('tournoi_proche', 'encart');
      });
    }).catch(function () {});
  });
})();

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
    var proche = window.pbjGeo ? pbjGeo().then(function (g) {
      if (!isFinite(g.la)) return null;
      return pbjProches(g, 1).then(function (L) {
        var t = L[0]; if (!t) return null;
        var lieu = t.n.toLowerCase().indexOf(t.c.toLowerCase()) >= 0 ? t.n : t.n + ', ' + t.c;
        return { id: 'p-' + t.s + t.n, k: 'Le tournoi le plus proche de chez vous', t: lieu + ', ' + pbjQuand(t.s, t.e) + ' · à ' + t.km + ' km', c: 'Voir les tournois', u: '/tournois-pickleball/#recherche', near: 1 };
      });
    }).catch(function () { return null; }) : Promise.resolve(null);
    Promise.all([proche, fetch('/annonces.json').then(function (r) { return r.json(); })]).then(function (R) {
      var d = R[1], near = R[0];
      var L = (d && d.items) || [];
      if (near) L = [near];
      if (!L.length) return;
      var last = '';
      try { last = localStorage.getItem('pbj_an_last') || ''; } catch (e) {}
      var pool = L.length > 1 ? L.filter(function (x) { return x.id !== last; }) : L;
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
      window.pbj && pbj('annonce', a.near ? 'vu_proche' : 'vu');
    }).catch(function () {});
  }, mobile ? 6000 : 8000);
})();

/* Inscription directe à la lettre */
document.addEventListener('submit',function(e){var f=e.target;if(!f.classList||!f.classList.contains('nlf'))return;e.preventDefault();
var i=f.querySelector('input[type=email]'),b=f.querySelector('button'),er=f.querySelector('.nlerr'),v=(i.value||'').trim();
if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)){er.textContent=f.dataset.err;i.focus();return}
er.textContent='';b.disabled=true;var src=f.dataset.src,lg=f.dataset.lang;window.pbj&&pbj('clic_inscription',src);
fetch('https://pickleballdujour-stats.thierry-garot-17.workers.dev/nl/inscription',{method:'POST',body:JSON.stringify({email:v,lang:lg,src:src,hp:f.querySelector('.hp').value})}).then(function(r){if(!r.ok)throw r.status;return r.json()}).then(function(){
var d=document.createElement('div');d.className='nlok'+(f.classList.contains('dk')?' dk':'');d.setAttribute('role','status');var s=document.createElement('b');s.textContent=f.dataset.ok;d.appendChild(s);d.appendChild(document.createElement('br'));d.appendChild(document.createTextNode(f.dataset.ok2));f.replaceWith(d);
window.pbj&&pbj('inscription_newsletter',lg);try{localStorage.setItem('pbj_nl','1')}catch(x){}}).catch(function(c){b.disabled=false;if(c===400){er.textContent=f.dataset.err}else{location.href=f.dataset.fb}})},true);
