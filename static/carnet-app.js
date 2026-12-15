/* Mon Carnet Pickleball : vues, analyses, rapport du mois et mode démonstration. Nécessite carnet.js (window.PBJC).
   Une seule vue est affichée à la fois ; rien n'est redessiné pendant la saisie. */
(function () {
  'use strict';
  var C = window.PBJC, root = document.getElementById('carnet');
  if (!C || !root) return;
  var D = C.load(), VUE = 'accueil', JSEL = null, RMOIS = null, REEL = null, APRES = null;
  var AX = { service: 'Service', revers: 'Revers', dink: 'Dink', volee: 'Volée', placement: 'Placement', deplacements: 'Déplacements', regularite: 'Régularité', strategie: 'Stratégie' };
  var CONSEIL = { service: ['/conseils/service-profond/', 'Servez profond, pas fort'], revers: ['/conseils/grip-continental/', 'Une seule prise pour tout jouer'],
    dink: ['/conseils/patience-dink/', 'Le dink, c’est de la patience'], volee: ['/conseils/raquette-haute/', 'Raquette haute, toujours'],
    placement: ['/conseils/viser-pieds/', 'Visez les pieds, pas la tête'], deplacements: ['/conseils/zone-transition-arret/', 'Dans la zone de transition, arrêtez-vous avant de frapper'],
    regularite: ['/conseils/reset/', 'Apprenez le reset'], strategie: ['/conseils/troisieme-coup-drop/', 'Le troisième coup, c’est le drop'] };
  var MOTS = { service: ['service', 'servir', 'double faute', 'mise en jeu'], revers: ['revers'], dink: ['dink', 'cuisine', 'amorti', 'jeu court'],
    volee: ['volée', 'volee', 'volées', 'au filet'], placement: ['placement', 'trop long', 'trop court', 'dans le filet', 'milieu', 'centre'],
    deplacements: ['déplac', 'deplac', 'jambes', 'pieds', 'replac', 'lent', 'en retard'], regularite: ['faute directe', 'fautes directes', 'régul', 'regul', 'trop de fautes', 'irrégul'],
    strategie: ['stratég', 'strateg', 'troisième', '3e coup', 'drop', 'lob', 'tactique'] };
  var NV = ['Pas encore travaillé', 'Je débute', 'Ça vient', 'À l’aise', 'Point fort'];
  var FMT = { simple: 'Simple', double: 'Double', mixte: 'Mixte' }, RES = { v: 'Victoire', d: 'Défaite', e: 'Entraînement' };
  var RS = { super: ['😄', 'Super'], correct: ['🙂', 'Correct'], complique: ['😕', 'Compliqué'] };
  var MO = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];

  function T(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function fd(s) { return s ? s.split('-').reverse().join('/') : ''; }
  function moisLab(m) { return MO[+m.slice(5, 7) - 1] + ' ' + m.slice(0, 4); }
  function sauver() { C.save(D); }
  function jn(id) { var j = D.joueurs.filter(function (x) { return x.id === id; })[0]; return j ? j.prenom : '?'; }
  function noms(ids) { return (ids || []).map(jn).join(', '); }
  function score(p) { return (p.sets || []).map(function (s) { return s[0] + '-' + s[1]; }).join(', '); }
  function ecart(p) { var a = 0, b = 0; (p.sets || []).forEach(function (s) { a += s[0]; b += s[1]; }); return p.sets && p.sets.length ? Math.abs(a - b) : null; }
  function joues() { return D.parties.filter(function (p) { return p.resultat === 'v' || p.resultat === 'd'; }); }
  function chrono() { return D.parties.slice().sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : (a.id < b.id ? -1 : 1); }); }
  function bilan(list) { var v = 0, d = 0; list.forEach(function (p) { if (p.resultat === 'v') v++; else if (p.resultat === 'd') d++; }); return { v: v, d: d, n: v + d, pct: v + d ? Math.round(v / (v + d) * 100) : null }; }
  function pct(b, min) { return b.n >= (min || 1) ? b.pct + ' %' : '–'; }
  function freq() { var c = {}; D.parties.forEach(function (p) { (p.partenaires || []).concat(p.adversaires || []).forEach(function (id) { c[id] = (c[id] || 0) + 1; }); });
    return D.joueurs.slice().sort(function (a, b) { return (c[b.id] || 0) - (c[a.id] || 0) || a.prenom.localeCompare(b.prenom); }); }

  // ---------- Analyses
  function series() {
    var L = chrono().filter(function (p) { return p.resultat !== 'e'; }), best = 0, run = 0;
    L.forEach(function (p) { if (p.resultat === 'v') { run++; best = Math.max(best, run); } else run = 0; });
    var cur = 0, typ = L.length ? L[L.length - 1].resultat : null;
    for (var i = L.length - 1; i >= 0 && L[i].resultat === typ; i--) cur++;
    return { cur: cur, typ: typ, best: best };
  }
  function plusSerree(list, res) {
    var c = list.filter(function (p) { return (!res || p.resultat === res) && ecart(p) != null; });
    c.sort(function (a, b) { return ecart(a) - ecart(b); });
    return c[0] || null;
  }
  function parJoueur(role) {
    var m = {};
    joues().forEach(function (p) { (p[role] || []).forEach(function (id) { (m[id] = m[id] || []).push(p); }); });
    return Object.keys(m).map(function (id) { return { id: id, b: bilan(m[id]) }; }).sort(function (a, b) { return b.b.n - a.b.n; });
  }
  function parMois(n) {
    var out = [], d = new Date();
    for (var i = n - 1; i >= 0; i--) {
      var x = new Date(d.getFullYear(), d.getMonth() - i, 1), m = x.getFullYear() + '-' + String(x.getMonth() + 1).padStart(2, '0');
      var L = D.parties.filter(function (p) { return p.date.slice(0, 7) === m; }), b = bilan(L);
      var rs = L.filter(function (p) { return p.ressenti; }).map(function (p) { return { complique: 1, correct: 2, super: 3 }[p.ressenti]; });
      out.push({ m: m, b: b, n: L.length, res: rs.length ? rs.reduce(function (a, c) { return a + c; }, 0) / rs.length : null });
    }
    return out;
  }
  function motifs(m) {
    var def = D.parties.filter(function (p) { return p.resultat === 'd' && p.date.slice(0, 7) === m; }), cpt = {};
    def.forEach(function (p) {
      var t = (p.note || '').toLowerCase();
      Object.keys(MOTS).forEach(function (a) { if (MOTS[a].some(function (w) { return t.indexOf(w) >= 0; })) cpt[a] = (cpt[a] || 0) + 1; });
    });
    var best = Object.keys(cpt).filter(function (a) { return cpt[a] >= 2 && cpt[a] / def.length >= 0.3; }).sort(function (a, b) { return cpt[b] - cpt[a]; })[0];
    return best ? { axe: best, n: cpt[best], total: def.length } : null;
  }
  function axeNote(t) { t = (t || '').toLowerCase(); return Object.keys(MOTS).filter(function (a) { return MOTS[a].some(function (w) { return t.indexOf(w) >= 0; }); })[0] || null; }
  function apresPartie(p) {
    var s = series(), a = (p.resultat === 'd' && axeNote(p.note)) || (D.focus && D.focus.axe) || axeNote(p.note) || axeFaible(), msg;
    if (p.resultat === 'v') msg = s.typ === 'v' && s.cur > 1 ? 'Victoire : ' + s.cur + ' d’affilée.' + (s.cur >= s.best ? ' C’est votre meilleure série.' : '') : 'Victoire enregistrée.';
    else if (p.resultat === 'd') msg = ecart(p) != null && ecart(p) <= 4 ? 'Défaite à ' + ecart(p) + ' point' + (ecart(p) > 1 ? 's' : '') + ' près : c’était serré.' : 'Défaite enregistrée. On en tire quelque chose ?';
    else msg = 'Entraînement enregistré.';
    var txt = (p.resultat === 'v' ? 'Victoire' : p.resultat === 'd' ? 'Défaite' : 'Entraînement') + ' en ' + FMT[p.format].toLowerCase() + (score(p) ? ' (' + score(p) + ')' : '') + ', notée dans Mon Carnet Pickleball.';
    return '<div class="ck-card ck-hl ck-apres" tabindex="-1" id="ck-apres"><h3>' + msg + '</h3>' +
      (a ? '<p>' + (p.resultat === 'd' && axeNote(p.note) === a ? 'Votre note parle de <b>' + AX[a].toLowerCase() + '</b>. ' : 'Pour votre prochaine séance, travaillez <b>' + AX[a].toLowerCase() + '</b>. ') + 'Le conseil à lire : ' + conseilLien(a) + '.</p>' : '<p>Évaluez vos axes dans « Progression » pour recevoir le bon conseil après chaque partie.</p>') +
      '<p class="ck-row-b"><button type="button" class="ck-btn2" data-partager="' + T(txt) + '">Partager</button><button type="button" class="ck-link" data-vue="partie">Noter une autre partie</button></p></div>';
  }
  function axeFaible() {
    var s = Object.keys(AX).map(function (a) { var h = D.axes[a] || []; return { a: a, n: h.length ? h[h.length - 1].niveau : null }; }).filter(function (x) { return x.n != null; });
    s.sort(function (x, y) { return x.n - y.n; });
    return s.length ? s[0].a : null;
  }
  function rapport(m) {
    var L = D.parties.filter(function (p) { return p.date.slice(0, 7) === m; }), b = bilan(L);
    var adv = parJoueur('adversaires'), resist = {};
    adv.forEach(function (x) { resist[x.id] = x.b.n ? x.b.v / x.b.n : 1; });
    var vic = L.filter(function (p) { return p.resultat === 'v'; }).sort(function (a, c) {
      var ra = Math.min.apply(null, (a.adversaires || []).map(function (id) { return resist[id]; }).concat([1])), rc = Math.min.apply(null, (c.adversaires || []).map(function (id) { return resist[id]; }).concat([1]));
      return ra - rc || (ecart(c) || 0) - (ecart(a) || 0);
    });
    var mo = motifs(m), axe = mo ? mo.axe : (D.focus && D.focus.axe) || axeFaible();
    var depuis = new Date(Date.now() - 90 * 864e5).toISOString().slice(0, 10), ar = {};
    D.parties.filter(function (p) { return p.date >= depuis && p.resultat !== 'e'; }).forEach(function (p) {
      (p.adversaires || []).forEach(function (id) { var o = ar[id] = ar[id] || { id: id, d: 0, serre: 99, last: '' }; if (p.resultat === 'd') o.d++; var e = ecart(p); if (e != null) o.serre = Math.min(o.serre, e); if (p.date > o.last) o.last = p.date; });
    });
    var rejouer = Object.keys(ar).map(function (k) { return ar[k]; }).sort(function (a, c) { return c.d - a.d || a.serre - c.serre || (a.last < c.last ? 1 : -1); }).slice(0, 3);
    return { m: m, L: L, b: b, vic: vic[0] || null, serre: plusSerree(L), mo: mo, axe: axe, rejouer: rejouer };
  }
  function moisCourant() { return C.today().slice(0, 7); }
  function rapportPret() {
    var now = new Date(), m = moisCourant();
    if (now.getDate() >= 28 && D.parties.some(function (p) { return p.date.slice(0, 7) === m; }) && D.rapportsVus.indexOf(m) < 0) return m;
    var p = new Date(now.getFullYear(), now.getMonth() - 1, 1), pm = p.getFullYear() + '-' + String(p.getMonth() + 1).padStart(2, '0');
    if (D.parties.some(function (x) { return x.date.slice(0, 7) === pm; }) && D.rapportsVus.indexOf(pm) < 0) return pm;
    return null;
  }

  // ---------- Graphique mensuel (SVG à plat, sans animation)
  function graphe(M) {
    var w = 320, h = 150, pad = 24, bw = (w - pad * 2) / M.length, pts = [];
    var s = '<svg class="ck-svg" viewBox="0 0 ' + w + ' ' + (h + 24) + '" role="img" aria-labelledby="ckg-t ckg-d"><title id="ckg-t">Victoires et ressenti par mois</title><desc id="ckg-d">' +
      M.map(function (x) { return moisLab(x.m) + ' : ' + (x.b.n ? x.b.pct + ' % de victoires sur ' + x.b.n + ' parties' : 'aucune partie comptée') + (x.res ? ', ressenti ' + x.res.toFixed(1).replace('.', ',') + ' sur 3' : ''); }).join(' ; ') + '</desc>';
    s += '<line x1="' + pad + '" y1="' + h + '" x2="' + (w - pad) + '" y2="' + h + '" stroke="currentColor" stroke-opacity=".25"/>';
    M.forEach(function (x, i) {
      var cx = pad + i * bw + bw / 2;
      if (x.b.n) { var bh = (h - 20) * x.b.pct / 100; s += '<rect x="' + (cx - bw * 0.3) + '" y="' + (h - bh) + '" width="' + bw * 0.6 + '" height="' + bh + '" rx="3" class="ck-bar-v"/>'; s += '<text x="' + cx + '" y="' + (h - bh - 4) + '" class="ck-tx" text-anchor="middle">' + x.b.pct + '%</text>'; }
      if (x.res) pts.push([cx, h - (h - 20) * (x.res - 1) / 2]);
      s += '<text x="' + cx + '" y="' + (h + 16) + '" class="ck-tx" text-anchor="middle">' + ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'][+x.m.slice(5, 7) - 1] + '</text>';
    });
    if (pts.length > 1) s += '<polyline points="' + pts.map(function (p) { return p.join(','); }).join(' ') + '" class="ck-line" fill="none"/>';
    pts.forEach(function (p) { s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="3.5" class="ck-dot"/>'; });
    return s + '</svg><p class="ck-leg"><span><i class="ck-lv"></i>Victoires (%)</span><span><i class="ck-ll"></i>Ressenti moyen (de 😕 à 😄)</span></p>';
  }

  // ---------- Morceaux d'interface
  function ligneP(p, del) {
    return '<li><b>' + fd(p.date) + '</b> · ' + FMT[p.format] + ' · <span class="ck-r ck-r-' + p.resultat + '">' + RES[p.resultat] + '</span>' + (score(p) ? ' (' + score(p) + ')' : '') +
      (p.ressenti ? ' ' + RS[p.ressenti][0] : '') + (p.partenaires && p.partenaires.length ? '<br><small>Avec ' + T(noms(p.partenaires)) + '</small>' : '') +
      (p.adversaires && p.adversaires.length ? '<br><small>Contre ' + T(noms(p.adversaires)) + '</small>' : '') + (p.lieu ? '<br><small>' + T(p.lieu) + '</small>' : '') +
      (p.note ? '<br><small>« ' + T(p.note) + ' »</small>' : '') + (del ? ' <button type="button" class="ck-link" data-delp="' + p.id + '">Supprimer</button>' : '') + '</li>';
  }
  function conseilLien(a) { var c = CONSEIL[a]; return '<a href="' + c[0] + '">' + T(c[1]) + '</a>'; }
  function chips(name, list, sel) {
    return list.map(function (j) { return '<label class="ck-chip"><input type="checkbox" name="' + name + '" value="' + j.id + '"' + (sel && sel.indexOf(j.id) >= 0 ? ' checked' : '') + '><span>' + T(j.prenom) + '</span></label>'; }).join('');
  }

  // ---------- Vues
  var V = {};
  V.accueil = function () {
    var J = joues(), b = bilan(J), mins = D.parties.reduce(function (a, p) { return a + (+p.dureeMin || 0); }, 0), s = series(), rp = rapportPret();
    var h = '<div class="ck-kpis"><div><b>' + D.parties.length + '</b><span>parties</span></div><div><b>' + (mins >= 60 ? Math.floor(mins / 60) + ' h ' + String(mins % 60).padStart(2, '0') : mins + ' min') + '</b><span>de jeu</span></div><div><b>' + pct(b) + '</b><span>de victoires</span></div></div>';
    if (rp) h += '<div class="ck-card ck-hl"><h3>Votre rapport de ' + moisLab(rp) + ' est prêt</h3><p>Meilleure victoire, match le plus serré, axe à travailler et joueurs à rejouer.</p><button type="button" class="btn" data-vue="rapport" data-mois="' + rp + '">Voir mon rapport</button></div>';
    if (D.focus && D.focus.axe) h += '<div class="ck-card"><h3>Votre focus : ' + AX[D.focus.axe].toLowerCase() + '</h3><p>Le conseil à relire : ' + conseilLien(D.focus.axe) + '.</p><p><button type="button" class="ck-link" data-finfocus="1">Terminer ce focus</button></p></div>';
    if (s.cur) h += '<p class="ck-serie">' + (s.typ === 'v' ? 'Série en cours : <b>' + s.cur + ' victoire' + (s.cur > 1 ? 's' : '') + '</b> d’affilée.' : 'Série en cours : ' + s.cur + ' défaite' + (s.cur > 1 ? 's' : '') + '. Une partie suffit pour l’arrêter.') + (s.best > 1 ? ' Meilleure série : ' + s.best + ' victoires.' : '') + '</p>';
    if (D.profil.objectifSaison) h += '<p class="note">Objectif de saison : ' + T(D.profil.objectifSaison) + '</p>';
    if (D.parties.length) h += '<div class="ck-card"><h3>Dernières parties</h3><ul class="ck-list">' + chrono().reverse().slice(0, 5).map(function (p) { return ligneP(p); }).join('') + '</ul></div>';
    else h += '<div class="ck-card"><h3>Votre carnet est vide</h3><p>Notez votre première partie : il faut moins de 30 secondes.</p><p class="ck-row-b"><button type="button" class="btn" data-vue="partie">Noter une partie</button>' + (REEL ? '' : '<button type="button" class="btn ghost" data-demo="1">Voir un exemple</button>') + '</p></div>';
    return h;
  };
  V.partie = function () {
    var dern = chrono().reverse()[0] || {}, prio = (dern.partenaires || []).concat(dern.adversaires || []), lieux = [];
    var F = D.joueurs.filter(function (j) { return prio.indexOf(j.id) >= 0; }).concat(freq().filter(function (j) { return prio.indexOf(j.id) < 0; })).slice(0, Math.max(6, prio.length));
    D.parties.forEach(function (p) { if (p.lieu && lieux.indexOf(p.lieu) < 0) lieux.push(p.lieu); });
    var h = (APRES || '') + '<form class="ck-card" id="ck-f" novalidate><h3>Noter une partie</h3><p class="note">Tout est facultatif sauf le format. Le résultat se déduit du score.</p>' +
      (dern.id ? '<p><button type="button" class="ck-btn2" id="ck-meme">↺ Comme la dernière fois</button> <small class="ck-muted">' + FMT[dern.format] + (dern.partenaires && dern.partenaires.length ? ' avec ' + T(noms(dern.partenaires)) : '') + (dern.adversaires && dern.adversaires.length ? ' contre ' + T(noms(dern.adversaires)) : '') + '</small></p>' : '') +
      '<fieldset class="ck-seg"><legend>Format</legend>' + ['double', 'simple', 'mixte'].map(function (f) { return '<label><input type="radio" name="format" value="' + f + '"' + ((dern.format || 'double') === f ? ' checked' : '') + '><span>' + FMT[f] + '</span></label>'; }).join('') + '</fieldset>' +
      '<fieldset><legend>Score <small>(vous d’abord)</small></legend><div id="ck-sets"></div><button type="button" class="ck-link" id="ck-addset">+ Ajouter un set</button></fieldset>' +
      '<fieldset class="ck-seg"><legend>Résultat</legend>' + ['v', 'd', 'e'].map(function (r) { return '<label><input type="radio" name="resultat" value="' + r + '"' + (r === 'e' ? ' checked' : '') + '><span>' + RES[r] + '</span></label>'; }).join('') + '</fieldset>' +
      '<fieldset><legend>Partenaire</legend><div class="ck-chips" id="ck-cp">' + chips('partenaires', F) + '</div></fieldset>' +
      '<fieldset><legend>Adversaires</legend><div class="ck-chips" id="ck-ca">' + chips('adversaires', F) + '</div></fieldset>' +
      '<div class="ck-new"><label for="ck-nj">Nouveau joueur</label><div class="ck-inl"><input id="ck-nj" maxlength="30" autocomplete="off" placeholder="Prénom"><button type="button" class="ck-btn2" data-nj="partenaires">Partenaire</button><button type="button" class="ck-btn2" data-nj="adversaires">Adversaire</button></div></div>' +
      (D.joueurs.length > F.length ? (function () { var R = freq().filter(function (j) { return F.indexOf(j) < 0; }); return '<details><summary>Tous mes joueurs (' + D.joueurs.length + ')</summary><p class="note">Partenaires</p><div class="ck-chips">' + chips('partenaires', R) + '</div><p class="note">Adversaires</p><div class="ck-chips">' + chips('adversaires', R) + '</div></details>'; })() : '') +
      '<fieldset class="ck-seg ck-emo"><legend>Ressenti</legend>' + ['super', 'correct', 'complique'].map(function (r) { return '<label><input type="radio" name="ressenti" value="' + r + '"><span><span aria-hidden="true">' + RS[r][0] + '</span> ' + RS[r][1] + '</span></label>'; }).join('') + '</fieldset>' +
      '<label for="ck-note">Note d’une ligne</label><input id="ck-note" name="note" maxlength="120" placeholder="Ex. : trop de fautes en revers">' +
      '<details><summary>Date, lieu et durée</summary><div class="ck-row"><label>Date<input type="date" name="date" value="' + C.today() + '"></label><label>Durée<select name="dureeMin"><option value="">—</option><option value="30">30 min</option><option value="60" selected>1 h</option><option value="90">1 h 30</option><option value="120">2 h</option><option value="180">3 h</option></select></label></div><label>Lieu<input name="lieu" maxlength="60" list="ck-lieux" value="' + T(dern.lieu || '') + '"></label><datalist id="ck-lieux">' + lieux.map(function (l) { return '<option value="' + T(l) + '">'; }).join('') + '</datalist></details>' +
      '<p><button class="btn" type="submit">Enregistrer la partie</button></p><p id="ck-ok" class="note" role="status"></p></form>';
    if (D.parties.length) h += '<div class="ck-card"><h3>Toutes mes parties</h3><ul class="ck-list">' + chrono().reverse().map(function (p) { return ligneP(p, true); }).join('') + '</ul></div>';
    return h;
  };
  V.joueurs = function () {
    if (JSEL) {
      var j = D.joueurs.filter(function (x) { return x.id === JSEL; })[0];
      if (j) {
        var avec = joues().filter(function (p) { return (p.partenaires || []).indexOf(j.id) >= 0; }), contre = joues().filter(function (p) { return (p.adversaires || []).indexOf(j.id) >= 0; });
        var tout = chrono().reverse().filter(function (p) { return (p.partenaires || []).concat(p.adversaires || []).indexOf(j.id) >= 0; }), ba = bilan(avec), bc = bilan(contre);
        return '<p><button type="button" class="ck-link" data-j="">← Tous mes joueurs</button></p><form class="ck-card" id="ck-jf"><h3>' + T(j.prenom) + '</h3><div class="ck-row"><label>Prénom<input name="prenom" maxlength="30" value="' + T(j.prenom) + '" required></label><label>Note<input name="note" maxlength="80" value="' + T(j.note) + '" placeholder="Ex. : droitier, banger, joue court"></label></div><p><button class="ck-btn2" type="submit">Enregistrer</button> <button type="button" class="ck-link" data-delj="' + j.id + '">Supprimer ce joueur</button></p></form>' +
          '<div class="ck-kpis"><div><b>' + ba.v + '–' + ba.d + '</b><span>ensemble</span></div><div><b>' + bc.v + '–' + bc.d + '</b><span>contre</span></div><div><b>' + tout.length + '</b><span>parties en commun</span></div></div>' +
          (tout.length ? '<div class="ck-card"><h3>Historique commun</h3><ul class="ck-list">' + tout.map(function (p) { return ligneP(p); }).join('') + '</ul></div>' : '<p class="note">Aucune partie en commun pour l’instant.</p>');
      }
      JSEL = null;
    }
    var pa = {}, ad = {};
    parJoueur('partenaires').forEach(function (x) { pa[x.id] = x.b; }); parJoueur('adversaires').forEach(function (x) { ad[x.id] = x.b; });
    return '<div class="ck-card"><h3>Mes joueurs</h3><p class="note">Bilan victoires–défaites, avec et contre chaque joueur. Touchez un nom pour voir sa fiche.</p>' +
      (D.joueurs.length ? '<ul class="ck-list ck-jl">' + freq().map(function (j) { var a = pa[j.id] || { v: 0, d: 0 }, c = ad[j.id] || { v: 0, d: 0 }; return '<li><button type="button" class="ck-link ck-jn" data-j="' + j.id + '">' + T(j.prenom) + '</button>' + (j.note ? ' <small>' + T(j.note) + '</small>' : '') + '<br><small>Avec : ' + a.v + '–' + a.d + ' · Contre : ' + c.v + '–' + c.d + '</small></li>'; }).join('') + '</ul>' : '<p>Aucun joueur pour l’instant. Ajoutez-en un ici ou pendant la saisie d’une partie.</p>') +
      '</div><form class="ck-card" id="ck-jadd"><h3>Ajouter un joueur</h3><div class="ck-row"><label>Prénom<input name="prenom" maxlength="30" required></label><label>Note (facultatif)<input name="note" maxlength="80" placeholder="Ex. : gaucher, aime le lob"></label></div><p><button class="ck-btn2" type="submit">Ajouter</button></p></form>';
  };
  V.analyses = function () {
    var J = joues();
    if (J.length < 3) return '<div class="ck-card"><h3>Analyses</h3><p>Les analyses s’affichent à partir de 3 parties gagnées ou perdues. Les entraînements ne comptent pas.</p></div>' + (REEL ? '' : '<p><button type="button" class="btn ghost" data-demo="1">Voir un exemple</button></p>');
    var s = series(), ds = plusSerree(J, 'd'), mo = motifs(moisCourant());
    var tab = function (rows) { return '<div class="ck-scroll"><table class="ck-t"><thead><tr><th scope="col"></th><th scope="col">V–D</th><th scope="col">Victoires</th></tr></thead><tbody>' + rows.join('') + '</tbody></table></div>'; };
    var h = '<div class="ck-card"><h3>Victoires et ressenti, mois par mois</h3>' + graphe(parMois(6)) + '</div>';
    h += '<div class="ck-card"><h3>Séries</h3><ul class="ck-list"><li>Série en cours : ' + (s.cur ? s.cur + ' ' + (s.typ === 'v' ? 'victoire' : 'défaite') + (s.cur > 1 ? 's' : '') : '–') + '</li><li>Meilleure série de victoires : ' + s.best + '</li>' +
      (ds ? '<li>Défaite la plus serrée : ' + fd(ds.date) + ', ' + score(ds) + ' (' + ecart(ds) + ' point' + (ecart(ds) > 1 ? 's' : '') + ' d’écart)' + (ds.adversaires.length ? ' contre ' + T(noms(ds.adversaires)) : '') + '</li>' : '') + '</ul></div>';
    h += '<div class="ck-card"><h3>Par format</h3>' + tab(['simple', 'double', 'mixte'].map(function (f) { var b = bilan(J.filter(function (p) { return p.format === f; })); return b.n ? '<tr><th scope="row">' + FMT[f] + '</th><td>' + b.v + '–' + b.d + '</td><td>' + pct(b) + '</td></tr>' : ''; })) + '</div>';
    var pj = function (role, titre) { var L = parJoueur(role); return L.length ? '<div class="ck-card"><h3>' + titre + '</h3>' + tab(L.slice(0, 10).map(function (x) { return '<tr><th scope="row"><button type="button" class="ck-link" data-j="' + x.id + '">' + T(jn(x.id)) + '</button></th><td>' + x.b.v + '–' + x.b.d + '</td><td>' + pct(x.b, 3) + '</td></tr>'; })) + '<p class="note">Pourcentage affiché à partir de 3 parties.</p></div>' : ''; };
    h += pj('partenaires', 'Avec mes partenaires') + pj('adversaires', 'Contre mes adversaires');
    if (mo) h += '<div class="ck-card ck-hl"><h3>Un motif revient ce mois-ci : ' + AX[mo.axe].toLowerCase() + '</h3><p>Il apparaît dans ' + mo.n + ' de vos ' + mo.total + ' défaites. À relire : ' + conseilLien(mo.axe) + '.</p><p><button type="button" class="btn" data-focus="' + mo.axe + '">Travailler cet axe</button></p></div>';
    return h;
  };
  V.rapport = function () {
    var ms = []; D.parties.forEach(function (p) { var m = p.date.slice(0, 7); if (ms.indexOf(m) < 0) ms.push(m); }); ms.sort().reverse();
    if (!ms.length) return '<div class="ck-card"><h3>Rapport du mois</h3><p>Il sera prêt dès que vous aurez noté des parties. Il est proposé à partir du 28 de chaque mois.</p></div>';
    var m = RMOIS && ms.indexOf(RMOIS) >= 0 ? RMOIS : ms[0], r = rapport(m);
    if (D.rapportsVus.indexOf(m) < 0 && (m < moisCourant() || new Date().getDate() >= 28)) { D.rapportsVus.push(m); sauver(); }
    var h = '<div class="ck-card"><label for="ck-rm">Mois</label><select id="ck-rm">' + ms.map(function (x) { return '<option value="' + x + '"' + (x === m ? ' selected' : '') + '>' + moisLab(x) + '</option>'; }).join('') + '</select></div>';
    h += '<div class="ck-card"><h3>Rapport de ' + moisLab(m) + '</h3><p>' + r.L.length + ' partie' + (r.L.length > 1 ? 's' : '') + (r.b.n ? ', ' + r.b.v + ' victoire' + (r.b.v > 1 ? 's' : '') + ' et ' + r.b.d + ' défaite' + (r.b.d > 1 ? 's' : '') + ' (' + r.b.pct + ' %)' : '') + '.</p><dl class="ck-dl">' +
      '<dt>Meilleure victoire</dt><dd>' + (r.vic ? fd(r.vic.date) + (score(r.vic) ? ', ' + score(r.vic) : '') + (r.vic.adversaires.length ? ' contre ' + T(noms(r.vic.adversaires)) : '') + '<br><small>Contre les adversaires qui vous résistent le plus.</small>' : 'Pas de victoire ce mois-ci.') + '</dd>' +
      '<dt>Match le plus serré</dt><dd>' + (r.serre ? fd(r.serre.date) + ', ' + score(r.serre) + ' : ' + RES[r.serre.resultat].toLowerCase() + ' à ' + ecart(r.serre) + ' point' + (ecart(r.serre) > 1 ? 's' : '') + ' près' : 'Aucun score noté.') + '</dd>' +
      '<dt>Axe prioritaire</dt><dd>' + (r.axe ? AX[r.axe] + (r.mo ? ' : il revient dans ' + r.mo.n + ' défaites sur ' + r.mo.total + '.' : D.focus && D.focus.axe === r.axe ? ' : votre focus en cours.' : ' : votre axe le moins avancé.') : 'Notez vos sensations dans les défaites, ou évaluez vos axes dans « Progression ».') + '</dd>' +
      '<dt>Conseil recommandé</dt><dd>' + (r.axe ? conseilLien(r.axe) : '<a href="/conseils/">Tous les conseils</a>') + '</dd>' +
      '<dt>3 joueurs à rejouer</dt><dd>' + (r.rejouer.length ? r.rejouer.map(function (x) { return '<button type="button" class="ck-link" data-j="' + x.id + '">' + T(jn(x.id)) + '</button>' + (x.d ? ' (' + x.d + ' défaite' + (x.d > 1 ? 's' : '') + ')' : ''); }).join(', ') : 'Notez vos adversaires pour avoir cette suggestion.') + '</dd></dl>' +
      (r.axe && (!D.focus || D.focus.axe !== r.axe) ? '<p><button type="button" class="btn" data-focus="' + r.axe + '">Travailler cet axe</button></p>' : '') + '</div>';
    return h;
  };
  V.progression = function () {
    return '<div class="ck-card"><h3>Mon niveau et mon objectif</h3><label for="ck-niv">Niveau déclaré</label><select id="ck-niv">' + [['', '—'], ['decouverte', 'Découverte'], ['loisir', 'Loisir'], ['regulier', 'Régulier'], ['competiteur', 'Compétiteur']].map(function (x) { return '<option value="' + x[0] + '"' + ((D.profil.niveau || '') === x[0] ? ' selected' : '') + '>' + x[1] + '</option>'; }).join('') + '</select><p class="note">Indicatif, déclaré par vous : ce n’est pas un classement fédéral. Pour vous situer, faites <a href="/progresser/">le bilan de niveau</a>.</p><label for="ck-obj">Objectif de saison</label><input id="ck-obj" maxlength="140" value="' + T(D.profil.objectifSaison) + '" placeholder="Ex. : jouer mon premier tournoi en mars"></div>' +
      '<div class="ck-card"><h3>Mes 8 axes</h3><p class="note">Évaluez-vous de temps en temps. Chaque changement est daté.</p>' + Object.keys(AX).map(function (a) {
        var hst = D.axes[a] || [], n = hst.length ? hst[hst.length - 1].niveau : 0;
        return '<fieldset class="ck-seg ck-ax"><legend>' + AX[a] + ' <a class="ck-small" href="' + CONSEIL[a][0] + '">le conseil</a></legend>' + NV.map(function (l, i) { return '<label><input type="radio" name="ax_' + a + '" value="' + i + '"' + (i === n ? ' checked' : '') + '><span>' + l + '</span></label>'; }).join('') + (hst.length > 1 ? '<small class="ck-hist">' + hst.slice(-4).map(function (x) { return fd(x.date).slice(0, 5) + ' : ' + x.niveau + '/4'; }).join(' → ') + '</small>' : '') + '</fieldset>';
      }).join('') + '<label class="ck-check"><input type="checkbox" id="ck-tour"' + (D.profil.premierTournoi ? ' checked' : '') + '> Mon premier tournoi est fait</label>' + (D.profil.premierTournoi ? '' : '<p class="note">Pour vous y préparer : <a href="/tournois-pickleball/">trouver un tournoi près de chez vous</a>.</p>') + '</div>';
  };
  V.equipement = function () {
    var R = window.PBJ_RQ || [], E = D.equipement, age = E.achat ? (Date.now() - Date.parse(E.achat + '-01')) / 864e5 / 30.4 : 0;
    var h = '<form class="ck-card" id="ck-e"><h3>Mon équipement</h3><label>Ma raquette<select name="raquette"><option value="">Autre ou non listée</option>' + R.map(function (r) { return '<option value="' + r.id + '"' + (E.raquette === r.id ? ' selected' : '') + '>' + T(r.n) + '</option>'; }).join('') + '</select></label>' +
      '<label>Si autre : marque et modèle<input name="libre" maxlength="80" value="' + T(E.libre) + '"></label><div class="ck-row"><label>Achetée en<input type="month" name="achat" value="' + T(E.achat) + '"></label><label>Satisfaction<select name="satisf">' + ['', 'Très satisfait', 'Satisfait', 'Mitigé', 'Pas satisfait'].map(function (x) { return '<option' + (E.satisf === x ? ' selected' : '') + '>' + x + '</option>'; }).join('') + '</select></label></div>' +
      '<label>Balles<input name="balles" maxlength="80" value="' + T(E.balles) + '"></label><label>Chaussures<input name="chaussures" maxlength="80" value="' + T(E.chaussures) + '"></label><label>Accessoires<input name="acc" maxlength="120" value="' + T(E.acc) + '"></label><p><button class="ck-btn2" type="submit">Enregistrer</button> <span id="ck-eok" class="note" role="status"></span></p></form>';
    if (/Mitigé|Pas satisfait/.test(E.satisf)) h += '<div class="ck-card"><p>Votre raquette ne vous convient pas ? Avant d’en changer, vérifiez ce qui ne va pas : <a href="/materiel/trouver-ma-raquette/">le sélecteur</a> vous dit quoi chercher. Le grip et le poids se corrigent souvent sans racheter.</p></div>';
    else if (age > 18) h += '<div class="ck-card"><p class="note">Votre raquette a plus d’un an et demi. Si elle vous va toujours, gardez-la : <a href="/materiel/guides/entretenir-changer-raquette/">les vrais signes d’usure</a>.</p></div>';
    var G = [['raquette', 'Raquettes favorites'], ['club', 'Clubs favoris'], ['competition', 'Compétitions enregistrées'], ['article', 'Articles favoris']];
    h += G.map(function (g) { var L = D.favoris[g[0]] || []; return L.length ? '<div class="ck-card"><h3>' + g[1] + '</h3><ul class="ck-list">' + L.map(function (x) { return '<li><a href="' + T(x.u) + '">' + T(x.n) + '</a> <button type="button" class="ck-link" data-unfav="' + g[0] + '|' + T(x.id) + '">Retirer</button></li>'; }).join('') + '</ul></div>' : ''; }).join('');
    if (D.comparaisons.length) h += '<div class="ck-card"><h3>Comparaisons enregistrées</h3><ul class="ck-list">' + D.comparaisons.map(function (c) { return '<li><a href="/materiel/comparer/?r=' + c.ids.map(encodeURIComponent).join(',') + '">' + c.ids.map(function (i) { var r = R.filter(function (x) { return x.id === i; })[0]; return T(r ? r.n : i); }).join(' / ') + '</a></li>'; }).join('') + '</ul></div>';
    if (!G.some(function (g) { return (D.favoris[g[0]] || []).length; }) && !D.comparaisons.length) h += '<p class="note">Ajoutez des raquettes, des clubs ou des tournois avec le bouton « ♡ Ajouter à mon carnet » sur les pages du site.</p>';
    return h;
  };
  V.donnees = function () {
    return '<div class="ck-card"><h3>Mes données</h3><p>Votre carnet reste sur cet appareil : rien n’est envoyé à Pickleball du Jour. Pour le garder ou le passer sur un autre téléphone, exportez-le, puis importez le fichier.</p><p class="ck-row-b"><button type="button" class="ck-btn2" id="ck-exp">Exporter</button><label class="ck-btn2">Importer<input type="file" id="ck-imp" accept="application/json,.json" class="ck-sr"></label></p>' +
      (D.majLe ? '<p class="note">Dernière modification : ' + new Date(D.majLe).toLocaleString('fr-FR') + '.</p>' : '') + '<p><button type="button" class="ck-link ck-danger" id="ck-rst">Tout effacer</button></p></div>' +
      (REEL ? '' : '<div class="ck-card"><h3>Découvrir le carnet</h3><p>Un exemple rempli avec des données fictives, sans toucher aux vôtres.</p><button type="button" class="btn ghost" data-demo="1">Voir un exemple</button></div>');
  };

  var TABS = [['accueil', 'Accueil'], ['partie', '+ Partie'], ['joueurs', 'Joueurs'], ['analyses', 'Analyses'], ['rapport', 'Rapport du mois'], ['progression', 'Progression'], ['equipement', 'Équipement'], ['donnees', 'Données']];
  function draw(focusTab) {
    root.innerHTML = (REEL ? '<div class="ck-demo" role="status"><span><b>Exemple</b> : données fictives, vos données ne sont pas modifiées.</span><button type="button" class="ck-btn2" data-quitdemo="1">Revenir à mon carnet</button></div>' : '') +
      '<div class="ck-tabs" role="tablist" aria-label="Rubriques du carnet">' + TABS.map(function (t) { return '<button type="button" role="tab" id="ckt-' + t[0] + '" aria-controls="ck-view" aria-selected="' + (VUE === t[0]) + '" tabindex="' + (VUE === t[0] ? 0 : -1) + '" data-vue="' + t[0] + '">' + t[1] + '</button>'; }).join('') + '</div>' +
      '<div id="ck-view" role="tabpanel" aria-labelledby="ckt-' + VUE + '">' + V[VUE]() + '</div>' +
      (VUE !== 'partie' ? '<button type="button" class="ck-fab" data-vue="partie" aria-label="Noter une partie"><span aria-hidden="true">+</span> Partie</button>' : '');
    if (VUE === 'partie') { addSet(); addSet(); }
    try { history.replaceState(null, '', location.pathname + location.search + (VUE === 'accueil' ? '' : '#' + VUE)); } catch (e) {}
    if (focusTab) { var b = document.getElementById('ckt-' + VUE); if (b) b.focus(); }
  }
  function go(v, keep) { if (v !== 'partie') APRES = null; VUE = v; draw(!keep); C.ev('vue_' + v); var t = root.querySelector('.ck-tabs [aria-selected=true]'); if (t && t.scrollIntoView) t.scrollIntoView({ block: 'nearest', inline: 'center' }); }
  function addSet() {
    var box = document.getElementById('ck-sets'); if (!box) return;
    var n = box.children.length + 1; if (n > 5) return;
    var d = document.createElement('div'); d.className = 'ck-set';
    d.innerHTML = '<span>Set ' + n + '</span><label class="ck-sr" for="ck-s' + n + 'a">Set ' + n + ', vos points</label><input id="ck-s' + n + 'a" type="number" inputmode="numeric" min="0" max="30" data-s="a"><span aria-hidden="true">–</span><label class="ck-sr" for="ck-s' + n + 'b">Set ' + n + ', points adverses</label><input id="ck-s' + n + 'b" type="number" inputmode="numeric" min="0" max="30" data-s="b">';
    box.appendChild(d);
  }
  function lireSets() {
    var out = [];
    root.querySelectorAll('.ck-set').forEach(function (r) { var a = r.querySelector('[data-s=a]').value, b = r.querySelector('[data-s=b]').value; if (a !== '' && b !== '') out.push([+a, +b]); });
    return out;
  }

  // ---------- Événements (délégués, une seule fois)
  root.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b || !root.contains(b)) return;
    var ds = b.dataset;
    if (ds.vue) { if (ds.mois) RMOIS = ds.mois; go(ds.vue); return; }
    if (ds.j !== undefined) { JSEL = ds.j || null; VUE = 'joueurs'; draw(); root.scrollIntoView({ block: 'start' }); return; }
    if (ds.demo) { demo(true); return; }
    if (ds.quitdemo) { demo(false); return; }
    if (b.id === 'ck-addset') { addSet(); return; }
    if (b.id === 'ck-meme') {
      var dn = chrono().reverse()[0]; if (!dn) return;
      var fr = root.querySelector('input[name=format][value=' + dn.format + ']'); if (fr) fr.checked = true;
      root.querySelectorAll('input[name=partenaires]').forEach(function (i) { i.checked = (dn.partenaires || []).indexOf(i.value) >= 0; });
      root.querySelectorAll('input[name=adversaires]').forEach(function (i) { i.checked = (dn.adversaires || []).indexOf(i.value) >= 0; });
      var li = root.querySelector('input[name=lieu]'); if (li && dn.lieu) li.value = dn.lieu;
      b.textContent = '✓ Repris : il reste le score'; var s1 = document.getElementById('ck-s1a'); if (s1) s1.focus(); return;
    }
    if (ds.partager) {
      var u = 'https://pickleballdujour.fr/mon-carnet/', t2 = ds.partager;
      if (navigator.share) navigator.share({ title: 'Mon Carnet Pickleball', text: t2, url: u }).then(function () { C.ev('partage'); }).catch(function () {});
      else { (navigator.clipboard ? navigator.clipboard.writeText(t2 + ' ' + u) : Promise.reject()).then(function () { b.textContent = '✓ Copié'; }, function () {}); }
      return;
    }
    if (ds.nj) {
      var inp = document.getElementById('ck-nj'), nom = inp.value.trim(); if (!nom) { inp.focus(); return; }
      var j = { id: C.uid('j'), prenom: nom, note: '', creeLe: C.today() }; D.joueurs.push(j); sauver();
      ['partenaires', 'adversaires'].forEach(function (role) {
        var box = document.getElementById(role === 'partenaires' ? 'ck-cp' : 'ck-ca'), l = document.createElement('label'); l.className = 'ck-chip';
        l.innerHTML = '<input type="checkbox" name="' + role + '" value="' + j.id + '"' + (role === ds.nj ? ' checked' : '') + '><span>' + T(nom) + '</span>'; box.appendChild(l);
      });
      inp.value = ''; return;
    }
    if (ds.delp) { if (confirm('Supprimer cette partie ?')) { D.parties = D.parties.filter(function (p) { return p.id !== ds.delp; }); sauver(); draw(); } return; }
    if (ds.delj) {
      if (confirm('Supprimer ce joueur ? Il sera retiré de vos parties, qui restent enregistrées.')) {
        D.joueurs = D.joueurs.filter(function (x) { return x.id !== ds.delj; });
        D.parties.forEach(function (p) { p.partenaires = (p.partenaires || []).filter(function (i) { return i !== ds.delj; }); p.adversaires = (p.adversaires || []).filter(function (i) { return i !== ds.delj; }); });
        sauver(); JSEL = null; draw();
      } return;
    }
    if (ds.focus) { D.focus = { axe: ds.focus, depuis: C.today(), source: 'notes' }; sauver(); C.ev('focus_' + ds.focus); VUE = 'accueil'; draw(true); return; }
    if (ds.finfocus) { D.focus = null; sauver(); draw(); return; }
    if (ds.unfav) { var p = ds.unfav.split('|'); D.favoris[p[0]] = (D.favoris[p[0]] || []).filter(function (x) { return x.id !== p[1]; }); sauver(); draw(); return; }
    if (b.id === 'ck-exp') { var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(D, null, 1)], { type: 'application/json' })); a.download = 'mon-carnet-pickleball-' + C.today() + '.json'; document.body.appendChild(a); a.click(); a.remove(); C.ev('export'); return; }
    if (b.id === 'ck-rst') { if (confirm('Effacer définitivement tout le carnet de cet appareil ?')) { try { localStorage.removeItem(C.K); localStorage.removeItem(C.K1); } catch (er) {} D = C.vide(); VUE = 'accueil'; draw(); } return; }
  });
  var sx = null, sy = 0;
  root.addEventListener('touchstart', function (e) {
    var t = e.target; sx = null;
    if (e.touches.length !== 1 || t.closest('input,select,textarea,.ck-tabs,.ck-scroll,.ck-chips,.ck-seg,.ck-svg')) return;
    sx = e.touches[0].clientX; sy = e.touches[0].clientY;
  }, { passive: true });
  root.addEventListener('touchend', function (e) {
    if (sx == null) return;
    var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
    if (Math.abs(dx) < 70 || Math.abs(dy) > Math.abs(dx) * 0.6) return;
    var i = TABS.findIndex(function (t) { return t[0] === VUE; }), n = i + (dx < 0 ? 1 : -1);
    if (n < 0 || n >= TABS.length) return;
    JSEL = null; go(TABS[n][0], true); C.ev('swipe'); root.scrollIntoView({ block: 'start' });
  }, { passive: true });
  root.addEventListener('keydown', function (e) {
    if (!e.target.matches('.ck-tabs [role=tab]') || (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft')) return;
    var i = TABS.findIndex(function (t) { return t[0] === VUE; }); i = (i + (e.key === 'ArrowRight' ? 1 : TABS.length - 1)) % TABS.length; e.preventDefault(); go(TABS[i][0]);
  });
  root.addEventListener('input', function (e) {
    if (!e.target.matches('.ck-set input')) return;
    if (e.target.value.length >= 2) { var all = [].slice.call(root.querySelectorAll('.ck-set input')), k = all.indexOf(e.target); if (all[k + 1] && all[k + 1].value === '') all[k + 1].focus(); }
    var g = C.gagnantSets(lireSets()); if (!g) return;
    var r = root.querySelector('input[name=resultat][value=' + g + ']'); if (r) r.checked = true;
  });
  root.addEventListener('change', function (e) {
    var t = e.target;
    if (t.id === 'ck-niv') { D.profil.niveau = t.value || null; sauver(); }
    else if (t.id === 'ck-obj') { D.profil.objectifSaison = t.value.trim(); sauver(); }
    else if (t.id === 'ck-tour') { D.profil.premierTournoi = t.checked; sauver(); draw(); }
    else if (t.id === 'ck-rm') { RMOIS = t.value; draw(); }
    else if (t.name && t.name.indexOf('ax_') === 0) { var a = t.name.slice(3), h = D.axes[a], d = C.today(); if (h.length && h[h.length - 1].date === d) h.pop(); h.push({ date: d, niveau: +t.value }); sauver(); C.ev('axe'); }
    else if (t.id === 'ck-imp' && t.files[0]) {
      t.files[0].text().then(function (txt) {
        var x; try { x = JSON.parse(txt); } catch (er) { x = null; }
        if (!x || (x.version !== 2 && x.v !== 1)) { alert('Ce fichier n’est pas un carnet Pickleball du Jour.'); return; }
        if (!confirm('Remplacer le carnet de cet appareil par ce fichier ?')) return;
        D = C.migrer(x); sauver(); VUE = 'accueil'; draw(); C.ev('import');
      });
    }
  });
  root.addEventListener('submit', function (e) {
    e.preventDefault(); var f = e.target;
    if (f.id === 'ck-f') {
      var fd2 = new FormData(f), sets = lireSets(), res = fd2.get('resultat') || 'e', g = C.gagnantSets(sets);
      if (g && res !== 'e') res = g;
      var p = { id: C.uid('p'), date: fd2.get('date') || C.today(), format: fd2.get('format') || 'double', resultat: res, sets: sets, partenaires: fd2.getAll('partenaires'), adversaires: fd2.getAll('adversaires'),
        lieu: String(fd2.get('lieu') || '').trim(), dureeMin: +fd2.get('dureeMin') || null, ressenti: fd2.get('ressenti') || null, note: String(fd2.get('note') || '').trim() };
      p.partenaires = p.partenaires.filter(function (x, i, a) { return a.indexOf(x) === i; }); p.adversaires = p.adversaires.filter(function (x, i, a) { return a.indexOf(x) === i && p.partenaires.indexOf(x) < 0; });
      D.parties.push(p); sauver(); C.ev('partie');
      try { if (navigator.vibrate) navigator.vibrate(15); } catch (er) {}
      APRES = apresPartie(p); draw(); var ap = document.getElementById('ck-apres'); if (ap) { ap.focus({ preventScroll: true }); ap.scrollIntoView({ block: 'start' }); }
    } else if (f.id === 'ck-jadd' || f.id === 'ck-jf') {
      var x = new FormData(f), nom = String(x.get('prenom') || '').trim(); if (!nom) return;
      if (f.id === 'ck-jadd') D.joueurs.push({ id: C.uid('j'), prenom: nom, note: String(x.get('note') || '').trim(), creeLe: C.today() });
      else { var j = D.joueurs.filter(function (y) { return y.id === root.querySelector('[data-delj]').dataset.delj; })[0]; if (j) { j.prenom = nom; j.note = String(x.get('note') || '').trim(); JSEL = j.id; } }
      sauver(); draw();
    } else if (f.id === 'ck-e') {
      new FormData(f).forEach(function (v, k) { D.equipement[k] = String(v).trim(); }); sauver(); C.ev('equipement'); draw(); var o = document.getElementById('ck-eok'); if (o) o.textContent = '✓ Enregistré';
    }
  });

  // ---------- Mode démonstration : données fictives en mémoire, rien n'est écrit sur l'appareil
  function donneesDemo() {
    var d = C.vide(), J = [['Marc', 'droitier, banger, joue court'], ['Sophie', 'gauchère, très régulière au dink'], ['Karim', 'lobe souvent'], ['Julie', 'partenaire habituelle'], ['Paul', 'service puissant'], ['Léa', 'joue au centre']];
    J.forEach(function (x, i) { d.joueurs.push({ id: 'j_demo' + i, prenom: x[0], note: x[1], creeLe: '2026-09-01' }); });
    var now = new Date(), seed = 7, rnd = function () { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; };
    var notesD = ['Trop de fautes en revers', 'Revers dans le filet', 'Retour de service trop court', 'Pas assez patient au dink', 'En retard sur les déplacements', 'Revers encore fragile'];
    var notesV = ['Bons dinks', 'Troisième coup en drop réussi', 'Bonne communication', ''];
    for (var i = 0; i < 38; i++) {
      var dt = new Date(now.getFullYear(), now.getMonth(), now.getDate() - Math.floor(i * 2.4)), win = rnd() > (i < 12 ? 0.55 : 0.42);
      var fmt = rnd() > 0.8 ? 'simple' : rnd() > 0.75 ? 'mixte' : 'double', a = 11, b = Math.floor(rnd() * 9) + 2, sets = win ? [[a, b]] : [[b, a]];
      if (rnd() > 0.6) sets = win ? [[11, 9 + Math.floor(rnd() * 2)], [8, 11], [11, 7]] : [[11, 8], [9, 11], [10, 12]];
      var O = [0, 1, 2, 4, 5], adv = ['j_demo' + O[i % 5]];
      if (fmt !== 'simple') adv.push('j_demo' + O[(i + 2) % 5]);
      d.parties.push({ id: 'p_demo' + i, date: dt.toISOString().slice(0, 10), format: fmt, resultat: win ? 'v' : 'd', sets: sets, partenaires: fmt === 'simple' ? [] : ['j_demo3'],
        adversaires: adv.filter(function (x, k, arr) { return arr.indexOf(x) === k && x !== 'j_demo3'; }), lieu: rnd() > 0.5 ? 'Salle des Boucholeurs' : 'Club de La Rochelle', dureeMin: [60, 90, 60, 120][i % 4],
        ressenti: win ? (rnd() > 0.3 ? 'super' : 'correct') : (rnd() > 0.5 ? 'complique' : 'correct'), note: win ? notesV[i % 4] : notesD[i % 6] });
    }
    d.parties.push({ id: 'p_demo_e', date: C.today(), format: 'double', resultat: 'e', sets: [], partenaires: ['j_demo3'], adversaires: [], lieu: 'Salle des Boucholeurs', dureeMin: 60, ressenti: 'correct', note: 'Exercices de dink' });
    [['service', [2, 3]], ['revers', [1, 1]], ['dink', [2, 3]], ['volee', [2]], ['placement', [1, 2]], ['deplacements', [2]], ['regularite', [1, 2]], ['strategie', [1]]].forEach(function (x) {
      d.axes[x[0]] = x[1].map(function (n, k) { return { date: new Date(now.getTime() - (x[1].length - k) * 30 * 864e5).toISOString().slice(0, 10), niveau: n }; });
    });
    d.profil = { niveau: 'regulier', objectifSaison: 'Jouer mon premier tournoi au printemps', premierTournoi: false };
    d.equipement.raquette = 'joysent-halo-x5'; d.equipement.achat = '2026-09'; d.equipement.satisf = 'Satisfait';
    return d;
  }
  function demo(on) {
    if (on) { REEL = D; C.demo = true; D = donneesDemo(); VUE = 'analyses'; C.ev('demo'); }
    else { C.demo = false; D = REEL || C.load(); REEL = null; VUE = 'accueil'; if (/[?&]demo/.test(location.search)) history.replaceState(null, '', location.pathname); }
    draw(); root.scrollIntoView({ block: 'start' });
  }

  var h0 = location.hash.slice(1); if (V[h0]) VUE = h0;
  if (/[?&]demo\b/.test(location.search)) demo(true); else draw();
  window.addEventListener('hashchange', function () { var h = location.hash.slice(1); if (V[h] && h !== VUE) go(h, true); });
  var bd = document.getElementById('ck-demo-btn'); if (bd) bd.addEventListener('click', function () { demo(true); });
})();
