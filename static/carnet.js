/* Mon Carnet Pickleball : tout reste sur l'appareil du joueur (localStorage), sans compte.
   Clé : pbj_carnet. Lit aussi pbj_selecteur (résultats du sélecteur de raquettes).
   Les boutons [data-carnet] de n'importe quelle page ajoutent un favori (raquette, club, compétition, article). */
(function () {
  var K = 'pbj_carnet';
  function load() {
    try { var d = JSON.parse(localStorage.getItem(K) || 'null'); if (d && d.v === 1) return d; } catch (e) {}
    return { v: 1, profil: { niveau: '', objectifs: '' }, parties: [], obj: {}, tournoi: false, equip: { raquette: '', libre: '', achat: '', satisf: '', balles: '', chaussures: '', acc: '' }, fav: { raquette: [], club: [], competition: [], article: [] }, comparaisons: [] };
  }
  function save(d) { try { localStorage.setItem(K, JSON.stringify(d)); return true; } catch (e) { return false; } }
  function T(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ev(v) { try { window.pbj && pbj('carnet', v); } catch (e) {} }
  function today() { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function fd(s) { return s ? s.split('-').reverse().join('/') : ''; }

  // ---- Boutons favoris sur les autres pages
  function favBtns() {
    document.querySelectorAll('[data-carnet]').forEach(function (b) {
      var f; try { f = JSON.parse(b.getAttribute('data-carnet')); } catch (e) { return; }
      function on() { var d = load(); return (d.fav[f.t] || []).some(function (x) { return x.id === f.id; }); }
      function lab() { b.textContent = on() ? '✓ Dans mon carnet' : '♡ Ajouter à mon carnet'; b.setAttribute('aria-pressed', on()); }
      lab();
      b.addEventListener('click', function () {
        var d = load(); d.fav[f.t] = d.fav[f.t] || [];
        if (on()) d.fav[f.t] = d.fav[f.t].filter(function (x) { return x.id !== f.id; });
        else { d.fav[f.t].unshift({ id: f.id, n: f.n, u: f.u, d: today() }); ev('fav_' + f.t); }
        save(d); lab();
      });
    });
    var c = document.getElementById('cmp-save');
    if (c) c.addEventListener('click', function () {
      var ids = (new URLSearchParams(location.search).get('r') || '').split(',').filter(Boolean);
      if (!ids.length) { c.textContent = 'Choisissez d’abord des raquettes'; return; }
      var d = load(); d.comparaisons = d.comparaisons.filter(function (x) { return x.ids.join() !== ids.join(); });
      d.comparaisons.unshift({ ids: ids, d: today() }); d.comparaisons = d.comparaisons.slice(0, 10); save(d); ev('comparaison');
      c.textContent = '✓ Comparaison enregistrée dans mon carnet';
    });
  }

  // ---- Application du carnet
  var SK = [['service', 'Service'], ['revers', 'Revers'], ['dink', 'Dink'], ['volee', 'Volée'], ['placement', 'Placement'], ['deplacements', 'Déplacements'], ['regularite', 'Régularité'], ['strategie', 'Stratégie']];
  var NV = ['Pas encore travaillé', 'Je débute', 'Ça vient', 'À l’aise', 'Point fort'];
  var CONSEIL = { service: '/conseils/', revers: '/conseils/', dink: '/conseils/', volee: '/conseils/', placement: '/conseils/', deplacements: '/conseils/', regularite: '/seances/', strategie: '/conseils/' };
  function app(root) {
    var R = window.PBJ_RQ || [];
    var d = load(), tab = 'bord';
    function last(k) { var a = d.obj[k] || []; return a.length ? a[a.length - 1].n : 0; }
    function draw() {
      var P = d.parties, mins = P.reduce(function (a, p) { return a + (+p.duree || 0); }, 0), w = P.filter(function (p) { return p.res === 'g'; }).length;
      var sel = null; try { sel = JSON.parse(localStorage.getItem('pbj_selecteur') || 'null'); } catch (e) {}
      var faible = SK.slice().sort(function (a, b) { return last(a[0]) - last(b[0]); })[0];
      var rq = R.filter(function (r) { return r.id === d.equip.raquette; })[0];
      var h = '<div class="ck-tabs" role="tablist">' + [['bord', 'Tableau de bord'], ['partie', '+ Partie'], ['obj', 'Objectifs'], ['equip', 'Équipement'], ['fav', 'Favoris']].map(function (t) {
        return '<button role="tab" aria-selected="' + (tab === t[0]) + '" data-tab="' + t[0] + '">' + t[1] + '</button>'; }).join('') + '</div>';
      if (tab === 'bord') {
        h += '<div class="ck-kpis"><div><b>' + P.length + '</b><span>parties</span></div><div><b>' + (mins >= 60 ? Math.floor(mins / 60) + ' h ' + String(mins % 60).padStart(2, '0') : mins + ' min') + '</b><span>de jeu</span></div><div><b>' + (P.length ? Math.round(w / P.length * 100) + ' %' : '–') + '</b><span>de victoires</span></div></div>';
        h += '<div class="ck-card"><h3>Mon niveau</h3><label>Niveau déclaré <select id="ck-niv">' + ['', 'Découverte', 'Loisir', 'Régulier', 'Compétiteur'].map(function (x) { return '<option' + (d.profil.niveau === x ? ' selected' : '') + '>' + x + '</option>'; }).join('') + '</select></label><p class="note">Indicatif, déclaré par vous : ce n’est pas un classement fédéral. Pour vous situer, faites <a href="/progresser/">le bilan de niveau</a>.</p>'
          + '<label>Mon objectif de saison <input id="ck-objs" maxlength="140" value="' + T(d.profil.objectifs) + '" placeholder="Ex. : jouer mon premier tournoi en mars"></label></div>';
        h += '<div class="ck-card"><h3>Ma progression</h3>' + SK.map(function (s) { var n = last(s[0]); return '<div class="ck-bar"><span>' + s[1] + '</span><i><em style="width:' + (n / 4 * 100) + '%"></em></i><small>' + NV[n] + '</small></div>'; }).join('')
          + (faible ? '<p class="note">À travailler en priorité : <b>' + faible[1].toLowerCase() + '</b>. <a href="' + CONSEIL[faible[0]] + '">Voir les conseils et exercices</a>.</p>' : '') + '</div>';
        if (P.length) h += '<div class="ck-card"><h3>Dernières parties</h3><ul class="ck-list">' + P.slice(0, 5).map(function (p) { return '<li><b>' + fd(p.d) + '</b> · ' + (p.fmt === 's' ? 'Simple' : 'Double') + ' · ' + (p.res === 'g' ? 'Gagnée' : p.res === 'p' ? 'Perdue' : 'Entraînement') + (p.score ? ' (' + T(p.score) + ')' : '') + (p.lieu ? ' · ' + T(p.lieu) : '') + '</li>'; }).join('') + '</ul></div>';
        else h += '<div class="ck-card"><p>Aucune partie pour l’instant. <button class="btn" data-tab="partie">Noter ma première partie</button></p></div>';
        if ((d.fav.competition || []).length) h += '<div class="ck-card"><h3>Mes compétitions</h3><ul class="ck-list">' + d.fav.competition.map(function (x) { return '<li><a href="' + T(x.u) + '">' + T(x.n) + '</a></li>'; }).join('') + '</ul></div>';
        h += '<div class="ck-card"><h3>Mon équipement</h3><p>' + (rq ? '<a href="/materiel/raquettes/' + rq.id + '/">' + T(rq.n) + '</a>' : d.equip.libre ? T(d.equip.libre) : 'Raquette non renseignée. <button class="qlink" data-tab="equip">La renseigner</button>') + '</p>' + (sel ? '<p class="note">Dernier résultat du sélecteur : profil « ' + T({ decouverte: 'Découverte', loisir: 'Loisir', regulier: 'Joueur régulier', competition: 'Compétition' }[sel.c] || sel.c) + ' », le ' + new Date(sel.t).toLocaleDateString('fr-FR') + '. <a href="/materiel/trouver-ma-raquette/">Le refaire</a></p>' : '') + '</div>';
      }
      if (tab === 'partie') {
        h += '<form class="ck-card" id="ck-f"><h3>Noter une partie</h3><p class="note">L’essentiel en 4 touches. Le reste est facultatif.</p>'
          + '<div class="ck-row"><label>Date <input type="date" name="d" value="' + today() + '" required></label><label>Durée <select name="duree"><option value="30">30 min</option><option value="60" selected>1 h</option><option value="90">1 h 30</option><option value="120">2 h</option><option value="180">3 h</option></select></label></div>'
          + '<fieldset class="ck-seg"><legend>Format</legend><label><input type="radio" name="fmt" value="d" checked>Double</label><label><input type="radio" name="fmt" value="s">Simple</label></fieldset>'
          + '<fieldset class="ck-seg"><legend>Résultat</legend><label><input type="radio" name="res" value="g">Gagnée</label><label><input type="radio" name="res" value="p">Perdue</label><label><input type="radio" name="res" value="e" checked>Entraînement</label></fieldset>'
          + '<fieldset class="ck-seg"><legend>Ressenti</legend><label><input type="radio" name="ress" value="1">😕</label><label><input type="radio" name="ress" value="2" checked>🙂</label><label><input type="radio" name="ress" value="3">😄</label></fieldset>'
          + '<button class="btn" type="submit">Enregistrer</button>'
          + '<details><summary>Ajouter des détails</summary><div class="ck-row"><label>Score <input name="score" maxlength="20" placeholder="11-7, 9-11, 11-8"></label><label>Lieu <input name="lieu" maxlength="60"></label></div><label>Partenaires <input name="part" maxlength="80"></label><label>Points forts <input name="forts" maxlength="140"></label><label>Axes de progression <input name="axes" maxlength="140"></label><label>Commentaire <textarea name="com" maxlength="500" rows="3"></textarea></label></details>'
          + '<p id="ck-ok" class="note" aria-live="polite"></p></form>';
        if (P.length) h += '<div class="ck-card"><h3>Toutes mes parties</h3><ul class="ck-list">' + P.map(function (p) { return '<li><b>' + fd(p.d) + '</b> · ' + (p.fmt === 's' ? 'Simple' : 'Double') + ' · ' + (p.res === 'g' ? 'Gagnée' : p.res === 'p' ? 'Perdue' : 'Entraînement') + ' · ' + p.duree + ' min' + (p.score ? ' · ' + T(p.score) : '') + (p.lieu ? ' · ' + T(p.lieu) : '') + (p.axes ? '<br><small>À travailler : ' + T(p.axes) + '</small>' : '') + ' <button class="qlink" data-del="' + p.id + '" aria-label="Supprimer cette partie">Supprimer</button></li>'; }).join('') + '</ul></div>';
      }
      if (tab === 'obj') {
        h += '<div class="ck-card"><h3>Mes objectifs techniques</h3><p class="note">Évaluez-vous de temps en temps : chaque changement est daté, pour voir votre progression.</p>' + SK.map(function (s) { var a = d.obj[s[0]] || [], n = last(s[0]);
          return '<div class="ck-obj"><b>' + s[1] + '</b><div class="ck-seg">' + NV.map(function (l, i) { return '<label><input type="radio" name="o_' + s[0] + '" value="' + i + '"' + (i === n ? ' checked' : '') + '>' + l + '</label>'; }).join('') + '</div>' + (a.length > 1 ? '<small>Évolution : ' + a.slice(-5).map(function (x) { return fd(x.d).slice(0, 5) + ' ' + x.n + '/4'; }).join(' → ') + '</small>' : '') + '</div>'; }).join('')
          + '<label class="ck-check"><input type="checkbox" id="ck-tour"' + (d.tournoi ? ' checked' : '') + '> Mon premier tournoi est fait</label>' + (d.tournoi ? '' : '<p class="note">Pour s’y préparer : <a href="/tournois-pickleball/">trouver un tournoi près de chez vous</a>.</p>') + '</div>';
      }
      if (tab === 'equip') {
        var age = d.equip.achat ? (Date.now() - Date.parse(d.equip.achat)) / 864e5 / 30.4 : 0;
        h += '<form class="ck-card" id="ck-e"><h3>Mon équipement</h3><label>Ma raquette <select name="raquette"><option value="">Autre / non listée</option>' + R.map(function (r) { return '<option value="' + r.id + '"' + (d.equip.raquette === r.id ? ' selected' : '') + '>' + T(r.n) + '</option>'; }).join('') + '</select></label>'
          + '<label>Si autre : marque et modèle <input name="libre" maxlength="80" value="' + T(d.equip.libre) + '"></label><div class="ck-row"><label>Achetée en <input type="month" name="achat" value="' + T(d.equip.achat) + '"></label><label>Satisfaction <select name="satisf">' + ['', 'Très satisfait', 'Satisfait', 'Mitigé', 'Pas satisfait'].map(function (x) { return '<option' + (d.equip.satisf === x ? ' selected' : '') + '>' + x + '</option>'; }).join('') + '</select></label></div>'
          + '<label>Balles <input name="balles" maxlength="80" value="' + T(d.equip.balles) + '"></label><label>Chaussures <input name="chaussures" maxlength="80" value="' + T(d.equip.chaussures) + '"></label><label>Accessoires <input name="acc" maxlength="120" value="' + T(d.equip.acc) + '"></label>'
          + '<button class="btn" type="submit">Enregistrer</button><p id="ck-eok" class="note" aria-live="polite"></p></form>';
        if (/Mitigé|Pas satisfait/.test(d.equip.satisf)) h += '<div class="ck-card"><p>Votre raquette ne vous convient pas ? Avant d’en changer, vérifiez qu’elle correspond à votre jeu : <a href="/materiel/trouver-ma-raquette/">le sélecteur</a> vous dit quoi chercher. Le grip et le poids se corrigent souvent sans racheter (surgrip, bande de plomb).</p></div>';
        else if (age > 18) h += '<div class="ck-card"><p class="note">Votre raquette a plus d’un an et demi. Si elle vous va toujours, gardez-la : une surface lisse et usée, ou un noyau qui sonne creux, sont les vrais signes qu’il faut en changer.</p></div>';
      }
      if (tab === 'fav') {
        var G = [['raquette', 'Raquettes favorites'], ['club', 'Clubs favoris'], ['competition', 'Compétitions enregistrées'], ['article', 'Articles favoris']];
        h += G.map(function (g) { var L = d.fav[g[0]] || []; return '<div class="ck-card"><h3>' + g[1] + '</h3>' + (L.length ? '<ul class="ck-list">' + L.map(function (x) { return '<li><a href="' + T(x.u) + '">' + T(x.n) + '</a> <button class="qlink" data-unfav="' + g[0] + '|' + T(x.id) + '">Retirer</button></li>'; }).join('') + '</ul>' : '<p class="note">Rien pour l’instant : utilisez le bouton « ♡ Ajouter à mon carnet » sur les pages du site.</p>') + '</div>'; }).join('');
        h += '<div class="ck-card"><h3>Comparaisons enregistrées</h3>' + (d.comparaisons.length ? '<ul class="ck-list">' + d.comparaisons.map(function (c) { return '<li><a href="/materiel/comparer/?r=' + c.ids.map(encodeURIComponent).join(',') + '">' + c.ids.map(function (i) { var r = R.filter(function (x) { return x.id === i; })[0]; return T(r ? r.n : i); }).join(' / ') + '</a> <small>(' + fd(c.d) + ')</small></li>'; }).join('') + '</ul>' : '<p class="note">Aucune. Dans le <a href="/materiel/comparer/">comparateur</a>, touchez « Enregistrer dans mon carnet ».</p>') + '</div>';
      }
      h += '<div class="ck-card ck-data"><h3>Mes données</h3><p class="note">Votre carnet reste sur cet appareil : rien n’est envoyé à Pickleball du Jour. Pour le garder ou le passer sur un autre téléphone, exportez-le.</p><p style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn ghost" id="ck-exp">Exporter</button><label class="btn ghost">Importer<input type="file" id="ck-imp" accept="application/json" hidden></label><button class="qlink" id="ck-rst">Tout effacer</button></p></div>';
      root.innerHTML = h; bind();
    }
    function bind() {
      root.querySelectorAll('[data-tab]').forEach(function (b) { b.onclick = function (e) { e.preventDefault(); tab = b.dataset.tab; draw(); root.scrollIntoView({ block: 'start' }); }; });
      var n = document.getElementById('ck-niv'); if (n) n.onchange = function () { d.profil.niveau = n.value; save(d); };
      var o = document.getElementById('ck-objs'); if (o) o.onchange = function () { d.profil.objectifs = o.value; save(d); };
      var f = document.getElementById('ck-f');
      if (f) f.onsubmit = function (e) { e.preventDefault(); var x = new FormData(f), p = { id: Date.now().toString(36) }; x.forEach(function (v, k) { p[k] = String(v).trim(); });
        d.parties.unshift(p); d.parties.sort(function (a, b) { return a.d < b.d ? 1 : -1; }); save(d); ev('partie'); f.reset(); f.d.value = today(); document.getElementById('ck-ok').textContent = '✓ Partie enregistrée (' + d.parties.length + ' au total).'; };
      root.querySelectorAll('[data-del]').forEach(function (b) { b.onclick = function () { if (!confirm('Supprimer cette partie ?')) return; d.parties = d.parties.filter(function (p) { return p.id !== b.dataset.del; }); save(d); draw(); }; });
      root.querySelectorAll('.ck-obj input').forEach(function (i) { i.onchange = function () { var k = i.name.slice(2), a = d.obj[k] = d.obj[k] || [], t = today(); if (a.length && a[a.length - 1].d === t) a.pop(); a.push({ d: t, n: +i.value }); save(d); ev('objectif'); }; });
      var tr = document.getElementById('ck-tour'); if (tr) tr.onchange = function () { d.tournoi = tr.checked; save(d); draw(); };
      var e2 = document.getElementById('ck-e'); if (e2) e2.onsubmit = function (e) { e.preventDefault(); new FormData(e2).forEach(function (v, k) { d.equip[k] = String(v).trim(); }); save(d); ev('equipement'); draw(); var ok = document.getElementById('ck-eok'); if (ok) ok.textContent = '✓ Enregistré'; };
      root.querySelectorAll('[data-unfav]').forEach(function (b) { b.onclick = function () { var p = b.dataset.unfav.split('|'); d.fav[p[0]] = (d.fav[p[0]] || []).filter(function (x) { return x.id !== p[1]; }); save(d); draw(); }; });
      document.getElementById('ck-exp').onclick = function () { var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(d, null, 1)], { type: 'application/json' })); a.download = 'mon-carnet-pickleball-' + today() + '.json'; a.click(); ev('export'); };
      document.getElementById('ck-imp').onchange = function (e) { var fl = e.target.files[0]; if (!fl) return; fl.text().then(function (t) { try { var x = JSON.parse(t); if (x.v !== 1 || !Array.isArray(x.parties)) throw 0; if (!confirm('Remplacer le carnet de cet appareil par ce fichier ?')) return; d = x; save(d); draw(); } catch (er) { alert('Ce fichier n’est pas un carnet Pickleball du Jour.'); } }); };
      document.getElementById('ck-rst').onclick = function () { if (!confirm('Effacer définitivement tout le carnet de cet appareil ?')) return; localStorage.removeItem(K); d = load(); draw(); };
    }
    draw();
  }
  function init() { favBtns(); var r = document.getElementById('carnet'); if (r) app(r); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
