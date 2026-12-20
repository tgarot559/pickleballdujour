/* Mon Carnet Pickleball : vues, analyses, rapport du mois et mode démonstration. Nécessite carnet.js (window.PBJC).
   Une seule vue est affichée à la fois ; rien n'est redessiné pendant la saisie. */
(function () {
  'use strict';
  var C = window.PBJC, root = document.getElementById('carnet');
  if (!C || !root) return;
  var D = C.load(), VUE = 'accueil', JSEL = null, RMOIS = null, REEL = null, APRES = null, EDIT = null, RECU = null, MSG = null, EXPRESS = false;
  // Réglages d'affichage (bandeaux vus, dernière sauvegarde) : à part, pour ne jamais toucher au carnet lui-même
  var UK = 'pbj_carnet_ui', UI = (function () { try { return JSON.parse(localStorage.getItem(UK)) || {}; } catch (e) { return {}; } })();
  function uiSave() { try { localStorage.setItem(UK, JSON.stringify(UI)); } catch (e) {} }
  var APPLI = (function () { try { return matchMedia('(display-mode: standalone)').matches || navigator.standalone === true; } catch (e) { return false; } })();
  var TACTILE = (function () { try { return matchMedia('(pointer: coarse)').matches; } catch (e) { return false; } })();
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
  function hier() { var d = new Date(Date.now() - 864e5); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function fdr(s) { return s === C.today() ? 'Aujourd’hui' : s === hier() ? 'Hier' : fd(s); }
  function dateLong(s) { var x = s.split('-'); return (+x[2] === 1 ? '1er' : +x[2]) + ' ' + MO[+x[1] - 1] + ' ' + x[0]; }
  function moisLab(m) { return MO[+m.slice(5, 7) - 1] + ' ' + m.slice(0, 4); }
  function sauver() {
    C.save(D);
    if (!C.demo && !UI.persist && navigator.storage && navigator.storage.persist) { UI.persist = 1; uiSave(); try { navigator.storage.persist().catch(function () {}); } catch (e) {} }
  }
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
    var nb = nouveauxBadges();
    return '<div class="ck-card ck-hl ck-apres" tabindex="-1" id="ck-apres"><h3>' + msg + '</h3>' +
      (nb.length ? '<p class="ck-newb">' + nb.map(function (b) { return '<span>' + b[1] + ' Nouveau badge : <b>' + T(b[2]) + '</b></span>'; }).join('') + '</p>' : '') +
      (a ? '<p>' + (p.resultat === 'd' && axeNote(p.note) === a ? 'Votre note parle de <b>' + AX[a].toLowerCase() + '</b>. ' : 'Pour votre prochaine séance, travaillez <b>' + AX[a].toLowerCase() + '</b>. ') + 'Le conseil à lire : ' + conseilLien(a) + '.</p>' : '<p>Évaluez vos axes dans « Progression » pour recevoir le bon conseil après chaque partie.</p>') +
      '<p class="ck-row-b"><button type="button" class="btn" data-imgp="' + p.id + '">Partager en image</button>' + (p.partenaires.length || p.adversaires.length ? '<button type="button" class="ck-btn2" data-lienp="' + p.id + '">L’envoyer à mes partenaires</button>' : '') + '</p>' +
      '<p class="ck-row-b">' + (!p.sets.length ? '<button type="button" class="ck-link" data-editp="' + p.id + '">Compléter (score, adversaires…)</button>' : '') + '<button type="button" class="ck-link" data-vue="partie">Noter une autre partie</button></p></div>';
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
    var w = 320, h = 160, pad = 8, bw = (w - pad * 2) / M.length, pts = [];
    var s = '<svg class="ck-svg" viewBox="0 0 ' + w + ' ' + (h + 24) + '" role="img" aria-labelledby="ckg-t ckg-d"><title id="ckg-t">Victoires et ressenti par mois</title><desc id="ckg-d">' +
      M.map(function (x) { return moisLab(x.m) + ' : ' + (x.b.n ? x.b.pct + ' % de victoires sur ' + x.b.n + ' parties' : 'aucune partie comptée') + (x.res ? ', ressenti ' + x.res.toFixed(1).replace('.', ',') + ' sur 3' : ''); }).join(' ; ') + '</desc>';
    s += '<line x1="' + pad + '" y1="' + h + '" x2="' + (w - pad) + '" y2="' + h + '" stroke="currentColor" stroke-opacity=".25"/>';
    M.forEach(function (x, i) {
      var cx = pad + i * bw + bw / 2;
      if (x.b.n) { var bh = Math.max(2, (h - 20) * x.b.pct / 100); s += '<rect x="' + (cx - bw * 0.34) + '" y="' + (h - bh) + '" width="' + bw * 0.68 + '" height="' + bh + '" rx="4" class="ck-bar-v"/>'; s += bh > 24 ? '<text x="' + cx + '" y="' + (h - 8) + '" class="ck-tx ck-tx-in" text-anchor="middle">' + x.b.pct + '%</text>' : '<text x="' + cx + '" y="' + (h - bh - 5) + '" class="ck-tx" text-anchor="middle">' + x.b.pct + '%</text>'; }
      if (x.res) pts.push([cx, h - (h - 20) * (x.res - 1) / 2]);
      s += '<text x="' + cx + '" y="' + (h + 16) + '" class="ck-tx" text-anchor="middle">' + ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'][+x.m.slice(5, 7) - 1] + '</text>';
    });
    if (pts.length > 1) s += '<polyline points="' + pts.map(function (p) { return p.join(','); }).join(' ') + '" class="ck-line" fill="none"/>';
    pts.forEach(function (p) { s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="4.5" class="ck-dot"/>'; });
    return s + '</svg><p class="ck-leg"><span><i class="ck-lv"></i>Victoires (%)</span><span><i class="ck-ll"></i>Ressenti moyen (de 😕 à 😄)</span></p>';
  }

  // ---------- Morceaux d'interface
  function ligneP(p, del) {
    return '<li><b>' + fdr(p.date) + '</b> · ' + FMT[p.format] + ' · <span class="ck-r ck-r-' + p.resultat + '">' + RES[p.resultat] + '</span>' + (score(p) ? ' (' + score(p) + ')' : '') +
      (p.ressenti ? ' ' + RS[p.ressenti][0] : '') + (p.partenaires && p.partenaires.length ? '<br><small>Avec ' + T(noms(p.partenaires)) + '</small>' : '') +
      (p.adversaires && p.adversaires.length ? '<br><small>Contre ' + T(noms(p.adversaires)) + '</small>' : '') + (p.lieu ? '<br><small>' + T(p.lieu) + '</small>' : '') +
      (p.note ? '<br><small>« ' + T(p.note) + ' »</small>' : '') + (del ? '<br><button type="button" class="ck-link" data-editp="' + p.id + '">Modifier</button> · <button type="button" class="ck-link" data-imgp="' + p.id + '">Image</button> · <button type="button" class="ck-link" data-delp="' + p.id + '">Supprimer</button>' : '') + '</li>';
  }
  function conseilLien(a) { var c = CONSEIL[a]; return '<a href="' + c[0] + '">' + T(c[1]) + '</a>'; }
  function chips(name, list, sel) {
    return list.map(function (j) { return '<label class="ck-chip"><input type="checkbox" name="' + name + '" value="' + j.id + '"' + (sel && sel.indexOf(j.id) >= 0 ? ' checked' : '') + '><span>' + T(j.prenom) + '</span></label>'; }).join('');
  }

  // ---------- Bandeau « Annuler » (5 s), à la place des fenêtres de confirmation
  var TOAST = null;
  function bandeau(msg, annuler) {
    var old = document.getElementById('ck-toast'); if (old) old.remove(); clearTimeout(TOAST);
    var t = document.createElement('div'); t.id = 'ck-toast'; t.className = 'ck-toast'; t.setAttribute('role', 'status');
    t.innerHTML = '<span>' + msg + '</span>' + (annuler ? '<button type="button">Annuler</button>' : '');
    document.body.appendChild(t);
    if (annuler) t.querySelector('button').addEventListener('click', function () { clearTimeout(TOAST); t.remove(); annuler(); C.ev('annuler'); });
    TOAST = setTimeout(function () { t.remove(); }, 5000);
  }

  // ---------- Badges (calculés à partir du carnet, rien de stocké sauf ceux déjà vus)
  var BADGES = [
    ['premiere', '🎾', 'Première partie', 'Noter une première partie'],
    ['dix', '🔟', '10 parties', 'Noter 10 parties'],
    ['cinquante', '🏟️', '50 parties', 'Noter 50 parties'],
    ['serie3', '🔥', 'Série de 3', 'Gagner 3 parties d’affilée'],
    ['serie5', '⚡', 'Série de 5', 'Gagner 5 parties d’affilée'],
    ['remontada', '🔄', 'Remontada', 'Gagner après avoir perdu le premier set'],
    ['sangfroid', '🧊', 'Sang-froid', 'Gagner un set à 2 points d’écart ou moins'],
    ['regulier', '📅', 'Régulier', 'Jouer 4 semaines d’affilée'],
    ['reseau', '🤝', 'Bon réseau', 'Jouer avec ou contre 8 joueurs différents'],
    ['partage', '📣', 'Ambassadeur', 'Partager une partie ou une image']
  ];
  function semaine(dt) { var d = new Date(dt + 'T12:00:00'), j = (d.getDay() + 6) % 7; d.setDate(d.getDate() - j); return d.toISOString().slice(0, 10); }
  function badgesGagnes() {
    var P = D.parties, s = series(), g = {};
    if (P.length >= 1) g.premiere = 1; if (P.length >= 10) g.dix = 1; if (P.length >= 50) g.cinquante = 1;
    if (s.best >= 3) g.serie3 = 1; if (s.best >= 5) g.serie5 = 1;
    P.forEach(function (p) {
      if (p.resultat !== 'v' || !p.sets || !p.sets.length) return;
      if (p.sets.length > 1 && p.sets[0][0] < p.sets[0][1]) g.remontada = 1;
      if (p.sets.some(function (x) { return x[0] > x[1] && x[0] - x[1] <= 2; })) g.sangfroid = 1;
    });
    var W = {}; P.forEach(function (p) { W[semaine(p.date)] = 1; });
    var ws = Object.keys(W).sort(), run = 0, best = 0;
    ws.forEach(function (w, i) { run = i && (Date.parse(w) - Date.parse(ws[i - 1])) / 864e5 === 7 ? run + 1 : 1; best = Math.max(best, run); });
    if (best >= 4) g.regulier = 1;
    var J = {}; P.forEach(function (p) { (p.partenaires || []).concat(p.adversaires || []).forEach(function (id) { J[id] = 1; }); });
    if (Object.keys(J).length >= 8) g.reseau = 1;
    if (UI.partage) g.partage = 1;
    return g;
  }
  function nouveauxBadges() {
    if (REEL) return [];
    var g = badgesGagnes(), vus = UI.badges || [], n = BADGES.filter(function (b) { return g[b[0]] && vus.indexOf(b[0]) < 0; });
    if (n.length) { UI.badges = vus.concat(n.map(function (b) { return b[0]; })); uiSave(); n.forEach(function (b) { C.ev('badge_' + b[0]); }); }
    return n;
  }
  function badgesCarte() {
    if (!D.parties.length) return '';
    var g = badgesGagnes(), nb = BADGES.filter(function (b) { return g[b[0]]; }).length;
    var li = function (b) { return '<li class="' + (g[b[0]] ? 'ok' : '') + '"><span aria-hidden="true">' + b[1] + '</span><b>' + T(b[2]) + '</b><small>' + (g[b[0]] ? 'Obtenu' : T(b[3])) + '</small></li>'; };
    var A = BADGES.filter(function (b) { return g[b[0]]; }), R = BADGES.filter(function (b) { return !g[b[0]]; });
    return '<div class="ck-card"><h3>Mes badges <small class="ck-muted">' + nb + ' sur ' + BADGES.length + '</small></h3><ul class="ck-badges">' + A.map(li).join('') + R.slice(0, A.length ? 1 : 3).map(li).join('') + '</ul>' +
      (R.length > (A.length ? 1 : 3) ? '<details><summary>Les ' + (R.length - (A.length ? 1 : 3)) + ' autres badges à gagner</summary><ul class="ck-badges">' + R.slice(A.length ? 1 : 3).map(li).join('') + '</ul></details>' : '') + '</div>';
  }
  function marquerPartage() { if (!UI.partage) { UI.partage = 1; uiSave(); } }

  // ---------- Protection des données
  function protection() {
    if (REEL || RECU) return '';
    var n = D.parties.length;
    if (!APPLI && n >= 3 && !(UI.raccPlusTard && Date.now() - UI.raccPlusTard < 14 * 864e5))
      return '<div class="ck-card ck-hl ck-prot"><h3>Protégez votre carnet</h3><p>Votre carnet est enregistré dans le navigateur. Sur iPhone notamment, Safari peut effacer les données d’un site que vous n’ouvrez pas pendant une semaine. Avec le raccourci Pickleball du Jour sur votre écran d’accueil, le carnet est conservé et s’ouvre en un geste.</p><p class="ck-row-b"><a class="btn" href="/installer-pickleball-du-jour-telephone/">Ajouter le raccourci (1 min)</a><button type="button" class="ck-link" data-racc="1">Plus tard</button></p></div>';
    if (n >= 5 && (!UI.sauveLe || Date.now() - UI.sauveLe > 30 * 864e5)) {
      var j = UI.sauveLe ? Math.floor((Date.now() - UI.sauveLe) / 864e5) : null;
      return '<div class="ck-card ck-hl ck-prot"><h3>Sauvegardez votre carnet</h3><p>' + (j == null ? 'Vous ne l’avez encore jamais sauvegardé.' : 'Dernière sauvegarde il y a ' + j + ' jours.') + ' Un fichier à vous envoyer par e-mail ou WhatsApp : en cas de changement de téléphone, vous ne perdez rien.</p><p><button type="button" class="btn" data-sauv="1">Sauvegarder maintenant</button></p></div>';
    }
    return '';
  }
  function telecharger(blob, nom) { var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = nom; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000); }
  function sauvegarder(btn) {
    var nom = 'mon-carnet-pickleball-' + C.today() + '.json', blob = new Blob([JSON.stringify(D, null, 1)], { type: 'application/json' }), f = null;
    function ok() { UI.sauveLe = Date.now(); uiSave(); C.ev('sauvegarde'); if (btn) btn.textContent = '✓ Sauvegardé'; setTimeout(function () { if (VUE === 'accueil' || VUE === 'donnees') draw(); }, 1200); }
    try { f = new File([blob], nom, { type: 'application/json' }); } catch (e) {}
    if (f && navigator.canShare && navigator.canShare({ files: [f] })) {
      navigator.share({ files: [f], title: 'Sauvegarde de mon carnet de pickleball' }).then(ok, function (er) { if (er && er.name !== 'AbortError') { telecharger(blob, nom); ok(); } });
    } else { telecharger(blob, nom); ok(); }
  }

  // ---------- Images à partager (1080 × 1350, couleurs de Pickleball du Jour)
  function ajuster(x, txt, poids, taille, max, famille) { do { x.font = poids + ' ' + taille + 'px ' + famille; taille -= 4; } while (x.measureText(txt).width > max && taille > 20); }
  function carte(o) {
    var c = document.createElement('canvas'); c.width = 1080; c.height = 1350; var x = c.getContext('2d'), AR = 'Archivo, Inter, sans-serif', IN = 'Inter, sans-serif';
    x.fillStyle = '#1F5FBF'; x.fillRect(0, 0, 1080, 1350);
    [[930, 150, 120, .9], [1010, 330, 50, .55], [990, 900, 64, .3]].forEach(function (b) {
      x.globalAlpha = b[3]; x.fillStyle = '#D6F03F'; x.beginPath(); x.arc(b[0], b[1], b[2], 0, 7); x.fill();
      x.fillStyle = '#1F5FBF'; [[-.35, -.3], [.3, -.25], [0, .1], [-.3, .38], [.35, .35]].forEach(function (t) { x.beginPath(); x.arc(b[0] + t[0] * b[2], b[1] + t[1] * b[2], b[2] * .1, 0, 7); x.fill(); });
    }); x.globalAlpha = 1;
    x.font = '800 38px ' + AR; var pw = x.measureText(o.pill).width + 64;
    x.fillStyle = '#D6F03F'; x.beginPath(); x.roundRect ? x.roundRect(80, 110, pw, 74, 37) : x.rect(80, 110, pw, 74); x.fill();
    x.fillStyle = '#142A4C'; x.textBaseline = 'middle'; x.fillText(o.pill, 112, 149);
    x.textBaseline = 'alphabetic'; x.fillStyle = '#D6F03F'; ajuster(x, o.big, 800, 230, 920, AR); x.fillText(o.big, 76, 520);
    x.fillStyle = '#fff'; ajuster(x, o.titre, 800, 84, 920, AR); x.fillText(o.titre, 80, 640);
    x.font = '600 46px ' + IN; var y = 760;
    (o.lignes || []).forEach(function (l) { if (!l) return; ajuster(x, l, 600, 46, 920, IN); x.fillStyle = 'rgba(255,255,255,.92)'; x.fillText(l, 80, y); y += 76; });
    if (o.bas) { x.fillStyle = 'rgba(255,255,255,.18)'; x.fillRect(80, 1040, 920, 2); x.fillStyle = '#fff'; ajuster(x, o.bas, 700, 40, 920, IN); x.fillText(o.bas, 80, 1105); }
    x.fillStyle = '#142A4C'; x.fillRect(0, 1160, 1080, 190);
    if (LOGO.complete && LOGO.naturalWidth) x.drawImage(LOGO, 72, 1200, 110, 110);
    x.fillStyle = '#fff'; x.font = '800 50px ' + AR; x.fillText('Pickleball du Jour', 210, 1250);
    x.fillStyle = '#D6F03F'; x.font = '600 32px ' + IN; x.fillText('Mon carnet gratuit : pickleballdujour.fr/mon-carnet', 210, 1300);
    return c;
  }
  function imagePartie(p) {
    var s = series(), dern = chrono().filter(function (q) { return q.resultat !== 'e'; }).pop(), serie = dern && dern.id === p.id && s.typ === 'v' && s.cur > 1 ? s.cur + 'e victoire d’affilée' : '';
    return carte({ pill: 'MON CARNET PICKLEBALL', big: RES[p.resultat], titre: score(p) ? score(p).replace(/, /g, ' · ') : 'en ' + FMT[p.format].toLowerCase(),
      lignes: [(score(p) ? 'En ' + FMT[p.format].toLowerCase() : '') + (p.partenaires.length ? (score(p) ? ' avec ' : 'Avec ') + noms(p.partenaires) : ''), dateLong(p.date), serie],
      bas: (function () { var b = bilan(joues()), g = badgesGagnes(), nb = BADGES.filter(function (x) { return g[x[0]]; }).length; return b.n >= 3 ? 'Mon bilan : ' + b.n + ' parties, ' + b.pct + ' % de victoires' + (nb ? ' · ' + nb + ' badge' + (nb > 1 ? 's' : '') : '') : ''; })() });
  }
  function imageMois(m) {
    var r = rapport(m), s = series();
    return carte({ pill: 'MON MOIS DE ' + MO[+m.slice(5, 7) - 1].toUpperCase(), big: r.b.n ? r.b.pct + ' %' : String(r.L.length), titre: r.b.n ? 'de victoires' : 'parties jouées',
      lignes: [r.L.length + ' partie' + (r.L.length > 1 ? 's' : '') + (r.b.n ? ' · ' + r.b.v + ' victoire' + (r.b.v > 1 ? 's' : '') : ''), s.best > 1 ? 'Meilleure série : ' + s.best + ' victoires' : '', r.axe ? 'Axe de travail : ' + AX[r.axe].toLowerCase() : ''], bas: 'Le rapport du mois de Mon Carnet Pickleball' });
  }
  function versFichier(c) { var u = c.toDataURL('image/png'), bin = atob(u.split(',')[1]), arr = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i); return { url: u, file: new File([arr], 'mon-carnet-pickleball.png', { type: 'image/png' }) }; }
  function fermerApercu() { var o = document.getElementById('ck-ov'); if (o) o.remove(); document.documentElement.classList.remove('ck-noscroll'); }
  function apercu(c, type) {
    var F = versFichier(c), o = document.createElement('div'); fermerApercu();
    o.id = 'ck-ov'; o.className = 'ck-ov'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true'); o.setAttribute('aria-label', 'Image à partager');
    o.innerHTML = '<div class="ck-ov-in"><img src="' + F.url + '" alt="Image de votre ' + (type === 'mois' ? 'mois' : 'partie') + ' à partager"><p class="ck-row-b"><button type="button" class="btn" id="ck-ov-go">Partager</button><button type="button" class="ck-btn2" id="ck-ov-dl">Enregistrer l’image</button><button type="button" class="ck-link" id="ck-ov-x">Fermer</button></p></div>';
    document.body.appendChild(o); document.documentElement.classList.add('ck-noscroll');
    var go2 = document.getElementById('ck-ov-go');
    if (!(navigator.canShare && navigator.canShare({ files: [F.file] }))) go2.remove();
    else go2.addEventListener('click', function () { navigator.share({ files: [F.file], text: 'Noté dans Mon Carnet Pickleball, gratuit : https://pickleballdujour.fr/mon-carnet/?utm_source=partage&utm_medium=image' }).then(function () { C.ev('partage_image_' + type); marquerPartage(); fermerApercu(); }, function () {}); });
    document.getElementById('ck-ov-dl').addEventListener('click', function () { var a = document.createElement('a'); a.href = F.url; a.download = 'mon-carnet-pickleball.png'; document.body.appendChild(a); a.click(); a.remove(); C.ev('image_enregistree_' + type); marquerPartage(); });
    document.getElementById('ck-ov-x').addEventListener('click', fermerApercu);
    o.addEventListener('click', function (e) { if (e.target === o) fermerApercu(); });
    o.addEventListener('keydown', function (e) { if (e.key === 'Escape') fermerApercu(); });
    (go2.isConnected ? go2 : document.getElementById('ck-ov-dl')).focus();
    C.ev('apercu_image_' + type);
  }

  // ---------- Envoyer une partie à ses partenaires : tout est dans le lien (après #), rien ne passe par un serveur
  function encoder(o) { var b = new TextEncoder().encode(JSON.stringify(o)), s = ''; b.forEach(function (c) { s += String.fromCharCode(c); }); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function decoder(t) {
    try { var s = atob(t.replace(/-/g, '+').replace(/_/g, '/')), a = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) a[i] = s.charCodeAt(i);
      var o = JSON.parse(new TextDecoder().decode(a));
      if (o.v !== 1 || !/^\d{4}-\d{2}-\d{2}$/.test(o.d) || !FMT[o.f] || !RES[o.r] || typeof o.de !== 'string') return null;
      o.de = o.de.slice(0, 30); o.i = String(o.i || '').slice(0, 20); o.pa = (o.pa || []).slice(0, 3).map(function (x) { return String(x).slice(0, 30); }); o.ad = (o.ad || []).slice(0, 3).map(function (x) { return String(x).slice(0, 30); });
      o.s = (o.s || []).slice(0, 5).filter(function (x) { return Array.isArray(x) && x.length === 2; }).map(function (x) { return [Math.min(30, Math.max(0, +x[0] || 0)), Math.min(30, Math.max(0, +x[1] || 0))]; });
      return o; } catch (e) { return null; }
  }
  function envoyerLien(id, prenom) {
    var p = D.parties.filter(function (x) { return x.id === id; })[0]; if (!p) return;
    if (prenom) { D.profil.prenom = prenom; sauver(); }
    if (!D.profil.prenom) {
      fermerApercu(); var o = document.createElement('div'); o.id = 'ck-ov'; o.className = 'ck-ov'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true'); o.setAttribute('aria-label', 'Votre prénom');
      o.innerHTML = '<form class="ck-ov-in ck-card" id="ck-pf"><h3>Votre prénom</h3><p>Pour que vos partenaires sachent qui leur envoie la partie. Il est gardé sur ce téléphone.</p><input name="pr" maxlength="30" required autocomplete="given-name" autocapitalize="words"><p class="ck-row-b"><button class="btn" type="submit">Continuer</button><button type="button" class="ck-link" id="ck-ov-x">Annuler</button></p></form>';
      document.body.appendChild(o); document.documentElement.classList.add('ck-noscroll');
      document.getElementById('ck-ov-x').addEventListener('click', fermerApercu);
      document.getElementById('ck-pf').addEventListener('submit', function (e) { e.preventDefault(); var v = String(new FormData(e.target).get('pr') || '').trim(); if (!v) return; fermerApercu(); envoyerLien(id, v); });
      o.querySelector('input').focus(); return;
    }
    var o2 = { v: 1, i: p.id.slice(-8), d: p.date, f: p.format, r: p.resultat, s: p.sets, de: D.profil.prenom, pa: p.partenaires.map(jn), ad: p.adversaires.map(jn) };
    var url = 'https://pickleballdujour.fr/mon-carnet/#recevoir=' + encoder(o2);
    var txt = 'Notre partie ' + (p.date === C.today() ? 'd’aujourd’hui' : 'du ' + fd(p.date)) + (score(p) ? ' (' + score(p) + ')' : '') + ' : ajoute-la à ton carnet de pickleball en un geste, c’est gratuit et sans inscription.';
    if (navigator.share) navigator.share({ title: 'Notre partie de pickleball', text: txt, url: url }).then(function () { C.ev('lien_envoye'); marquerPartage(); }, function () {});
    else if (navigator.clipboard) navigator.clipboard.writeText(txt + ' ' + url).then(function () { var b = root.querySelector('[data-lienp="' + id + '"]'); if (b) b.textContent = '✓ Lien copié : collez-le dans WhatsApp ou par SMS'; C.ev('lien_copie'); marquerPartage(); });
    else prompt('Copiez ce lien et envoyez-le à vos partenaires :', url);
  }
  function equipe(L) { return L.length ? L.join(' et ') : ''; }
  function recuCarte() {
    if (!RECU) return '';
    var o = RECU, src = o.de + '|' + o.i + '|' + o.d;
    if (!REEL && D.parties.some(function (p) { return p.src === src; })) return '<div class="ck-card ck-hl"><h3>Cette partie est déjà dans votre carnet</h3><p><button type="button" class="ck-link" data-recuno="1">OK</button></p></div>';
    var eq1 = [o.de].concat(o.pa), sc = o.s.map(function (x) { return x[0] + '-' + x[1]; }).join(', ');
    var opts = o.pa.map(function (n, i) { return ['pa', i, n]; }).concat(o.ad.map(function (n, i) { return ['ad', i, n]; }));
    if (!o.pa.length && o.f !== 'simple') opts.push(['pa', -1, 'Son ou sa partenaire']);
    if (!o.ad.length) opts.push(['ad', -1, o.f === 'simple' ? 'Son adversaire' : 'Un de ses adversaires']);
    return '<div class="ck-card ck-hl ck-recu"><h3>' + T(o.de) + ' vous envoie une partie</h3><p>' + fd(o.d) + ' · ' + FMT[o.f] + ' · ' + (o.r === 'e' ? 'entraînement' : (o.r === 'v' ? 'victoire' : 'défaite') + ' de ' + T(equipe(eq1))) + (o.ad.length ? ' contre ' + T(equipe(o.ad)) : '') + (sc ? ' (' + sc + ')' : '') + '.</p>' +
      '<fieldset class="ck-seg"><legend>Qui êtes-vous dans cette partie ?</legend>' + opts.map(function (x, k) { return '<label><input type="radio" name="recu_moi" value="' + x[0] + ':' + x[1] + '"' + (k === 0 ? ' checked' : '') + '><span>' + T(x[2]) + '</span></label>'; }).join('') + '</fieldset>' +
      '<p class="ck-row-b"><button type="button" class="btn" data-recu="1">Ajouter à mon carnet</button><button type="button" class="ck-link" data-recuno="1">Non merci</button></p><p class="note">Rien n’est envoyé : la partie était dans le lien, elle s’enregistre seulement sur ce téléphone.</p></div>';
  }
  function joueurNom(n) {
    var k = n.trim().toLowerCase(), j = D.joueurs.filter(function (x) { return x.prenom.trim().toLowerCase() === k; })[0];
    if (!j) { j = { id: C.uid('j'), prenom: n.trim(), note: '', creeLe: C.today() }; D.joueurs.push(j); }
    return j.id;
  }
  function importerRecu() {
    var o = RECU; if (!o) return;
    if (REEL) demo(false);
    var ch = root.querySelector('input[name=recu_moi]:checked'), v = ch ? ch.value.split(':') : ['ad', '-1'], role = v[0], idx = +v[1];
    var moi = idx >= 0 ? o[role][idx] : null, eq1 = [o.de].concat(o.pa), eq2 = o.ad.slice();
    var mien = role === 'pa' ? eq1 : eq2, eux = role === 'pa' ? eq2 : eq1;
    mien = mien.filter(function (n) { return n !== moi; });
    var p = { id: C.uid('p'), date: o.d, format: o.f, resultat: role === 'pa' || o.r === 'e' ? o.r : (o.r === 'v' ? 'd' : 'v'), sets: role === 'pa' ? o.s : o.s.map(function (x) { return [x[1], x[0]]; }),
      partenaires: mien.map(joueurNom), adversaires: eux.map(joueurNom), lieu: '', dureeMin: null, ressenti: null, note: '', src: o.de + '|' + o.i + '|' + o.d };
    D.parties.push(p); sauver(); C.ev('lien_importe');
    RECU = null; try { history.replaceState(null, '', location.pathname); } catch (e) {}
    MSG = '<div class="ck-card ck-hl" tabindex="-1" id="ck-msg"><h3>✓ Partie ajoutée à votre carnet</h3><p class="ck-row-b"><button type="button" class="ck-link" data-editp="' + p.id + '">Compléter (ressenti, note…)</button>' + (D.parties.length === 1 ? '<span class="note">Bienvenue dans votre carnet : notez vos prochaines parties avec le bouton « + ».</span>' : '') + '</p></div>';
    VUE = 'accueil'; draw(); remonter();
  }

  // ---------- Vues
  var V = {};
  V.accueil = function () {
    var J = joues(), b = bilan(J), mins = D.parties.reduce(function (a, p) { return a + (+p.dureeMin || 0); }, 0), s = series(), rp = rapportPret();
    var h = (MSG || '') + recuCarte() + protection() + (!D.parties.length ? '' : '<div class="ck-kpis"><div><b>' + D.parties.length + '</b><span>parties</span></div><div><b>' + (mins >= 60 ? Math.round(mins / 60) + ' h' : mins + ' min') + '</b><span>de jeu</span></div><div><b>' + pct(b) + '</b><span>de victoires</span></div></div>');
    if (rp) h += '<div class="ck-card ck-hl"><h3>Votre rapport de ' + moisLab(rp) + ' est prêt</h3><p>Meilleure victoire, match le plus serré, axe à travailler et joueurs à rejouer.</p><button type="button" class="btn" data-vue="rapport" data-mois="' + rp + '">Voir mon rapport</button></div>';
    if (D.focus && D.focus.axe) h += '<div class="ck-card"><h3>Votre focus : ' + AX[D.focus.axe].toLowerCase() + '</h3><p>Le conseil à relire : ' + conseilLien(D.focus.axe) + '.</p><p><button type="button" class="ck-link" data-finfocus="1">Terminer ce focus</button></p></div>';
    if (s.cur) h += '<p class="ck-serie">' + (s.typ === 'v' ? 'Série en cours : <b>' + s.cur + ' victoire' + (s.cur > 1 ? 's' : '') + '</b> d’affilée.' : 'Série en cours : ' + s.cur + ' défaite' + (s.cur > 1 ? 's' : '') + '. Une partie suffit pour l’arrêter.') + (s.best > 1 ? ' Meilleure série : ' + s.best + ' victoires.' : '') + '</p>';
    if (D.profil.objectifSaison) h += '<p class="note">Objectif de saison : ' + T(D.profil.objectifSaison) + '</p>';
    if (D.parties.length) h += '<div class="ck-card"><h3>Dernières parties</h3><ul class="ck-list">' + chrono().reverse().slice(0, 5).map(function (p) { return ligneP(p); }).join('') + '</ul></div>' + badgesCarte();
    else h += '<div class="ck-card"><h3>Votre carnet est vide</h3><p>Notez votre première partie : il faut moins de 30 secondes.</p><p class="ck-row-b"><button type="button" class="btn" data-vue="partie">Noter une partie</button>' + (REEL ? '' : '<button type="button" class="ck-link" data-demo="1">Voir un exemple</button>') + '</p></div>';
    return h;
  };
  V.partie = function () {
    var P0 = EDIT ? D.parties.filter(function (x) { return x.id === EDIT; })[0] : null; if (!P0) EDIT = null;
    var dern = chrono().reverse()[0] || {}, base = P0 || {}, ref = P0 || dern, prio = (ref.partenaires || []).concat(ref.adversaires || []), lieux = [];
    var nb = D.joueurs.length <= 10 ? D.joueurs.length : 8;
    var F = D.joueurs.filter(function (j) { return prio.indexOf(j.id) >= 0; }).concat(freq().filter(function (j) { return prio.indexOf(j.id) < 0; })).slice(0, Math.max(nb, prio.length));
    D.parties.forEach(function (p) { if (p.lieu && lieux.indexOf(p.lieu) < 0) lieux.push(p.lieu); });
    var fmt0 = base.format || dern.format || 'double', res0 = base.resultat || 'e';
    var h = (APRES || '') + '<form class="ck-card" id="ck-f" novalidate><h3>' + (P0 ? 'Modifier la partie du ' + fd(P0.date) : 'Noter une partie') + '</h3>' +
      (P0 ? '' : '<div class="ck-express"><p class="ck-lab">Pressé ? Un geste suffit :</p><div class="ck-xp"><button type="button" class="ck-xp-v" data-express="v">Victoire</button><button type="button" class="ck-xp-d" data-express="d">Défaite</button></div><p class="note">Le format et les joueurs cochés plus bas sont repris. Vous compléterez le score plus tard si vous voulez.</p></div>') +
      (!P0 && dern.id ? '<div class="ck-meme"><button type="button" class="ck-btn2" id="ck-meme">↺ Comme la dernière fois</button><small class="ck-muted">' + FMT[dern.format] + (dern.partenaires && dern.partenaires.length ? ' avec ' + T(noms(dern.partenaires)) : '') + (dern.adversaires && dern.adversaires.length ? ' contre ' + T(noms(dern.adversaires)) : '') + '</small></div>' : '') +
      '<fieldset class="ck-seg"><legend>Format</legend>' + ['double', 'simple', 'mixte'].map(function (f) { return '<label><input type="radio" name="format" value="' + f + '"' + (fmt0 === f ? ' checked' : '') + '><span>' + FMT[f] + '</span></label>'; }).join('') + '</fieldset>' +
      '<fieldset><legend>Score <small>(vous d’abord)</small></legend><div id="ck-sets"></div><button type="button" class="ck-link" id="ck-addset">+ Ajouter un set</button></fieldset>' +
      '<fieldset class="ck-seg"><legend>Résultat <small>(déduit du score)</small></legend>' + ['v', 'd', 'e'].map(function (r) { return '<label><input type="radio" name="resultat" value="' + r + '"' + (r === res0 ? ' checked' : '') + '><span>' + RES[r] + '</span></label>'; }).join('') + '</fieldset>' +
      '<fieldset><legend>Partenaire</legend>' + (D.joueurs.length ? '' : '<p class="note">Première partie ? Ajoutez les prénoms dans « Nouveau joueur » juste en dessous : ils seront proposés automatiquement les prochaines fois.</p>') + '<div class="ck-chips" id="ck-cp">' + chips('partenaires', F, base.partenaires) + '</div></fieldset>' +
      '<fieldset><legend>Adversaires</legend><div class="ck-chips" id="ck-ca">' + chips('adversaires', F, base.adversaires) + '</div></fieldset>' +
      '<div class="ck-new"><label for="ck-nj">Nouveau joueur</label><div class="ck-inl"><input id="ck-nj" maxlength="30" autocomplete="off" autocapitalize="words" placeholder="Prénom"><button type="button" class="ck-btn2" data-nj="partenaires">Partenaire</button><button type="button" class="ck-btn2" data-nj="adversaires">Adversaire</button></div></div>' +
      (D.joueurs.length > F.length ? (function () { var R = freq().filter(function (j) { return F.indexOf(j) < 0; }); return '<details><summary>Tous mes joueurs (' + D.joueurs.length + ')</summary><p class="note">Partenaires</p><div class="ck-chips">' + chips('partenaires', R, base.partenaires) + '</div><p class="note">Adversaires</p><div class="ck-chips">' + chips('adversaires', R, base.adversaires) + '</div></details>'; })() : '') +
      '<fieldset class="ck-seg ck-emo"><legend>Ressenti</legend>' + ['super', 'correct', 'complique'].map(function (r) { return '<label><input type="radio" name="ressenti" value="' + r + '"' + (base.ressenti === r ? ' checked' : '') + '><span><span aria-hidden="true">' + RS[r][0] + '</span> ' + RS[r][1] + '</span></label>'; }).join('') + '</fieldset>' +
      '<label for="ck-note">Note d’une ligne</label><input id="ck-note" name="note" maxlength="120" value="' + T(base.note || '') + '" placeholder="Ex. : trop de fautes en revers">' +
      '<details' + (P0 ? ' open' : '') + '><summary>Date, lieu et durée</summary><div class="ck-row"><label>Date<input type="date" name="date" value="' + (base.date || C.today()) + '"></label><label>Durée<select name="dureeMin"><option value="">—</option>' + [[30, '30 min'], [60, '1 h'], [90, '1 h 30'], [120, '2 h'], [180, '3 h']].map(function (o) { return '<option value="' + o[0] + '"' + ((P0 ? P0.dureeMin : null) === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select></label></div><label>Lieu<input name="lieu" maxlength="60" list="ck-lieux" value="' + T((P0 ? P0.lieu : dern.lieu) || '') + '"></label><datalist id="ck-lieux">' + lieux.map(function (l) { return '<option value="' + T(l) + '">'; }).join('') + '</datalist></details>' +
      '<div class="ck-save"><button class="btn" type="submit">' + (P0 ? 'Enregistrer les modifications' : 'Enregistrer la partie') + '</button>' + (P0 ? '<button type="button" class="ck-link" data-annuledit="1">Annuler</button>' : '') + '</div><p id="ck-ok" class="note" role="status"></p></form>';
    if (D.parties.length && !P0) h += '<div class="ck-card"><details><summary>Toutes mes parties (' + D.parties.length + ')</summary><ul class="ck-list">' + chrono().reverse().map(function (p) { return ligneP(p, true); }).join('') + '</ul></details></div>';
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
    return '<div class="ck-card"><h3>Mes joueurs</h3><p class="note">Vos bilans avec et contre chacun, du plus fréquent au plus rare. Touchez un joueur pour voir sa fiche.</p>' +
      (D.joueurs.length ? '<ul class="ck-jcards">' + freq().map(function (j) { var a = pa[j.id], c = ad[j.id], st = [];
        if (a && a.n) st.push('Ensemble ' + a.v + '–' + a.d); if (c && c.n) st.push('Contre ' + c.v + '–' + c.d);
        return '<li><button type="button" class="ck-jc" data-j="' + j.id + '"><span class="ck-av ck-av' + (j.prenom.charCodeAt(0) % 3) + '" aria-hidden="true">' + T(j.prenom.charAt(0).toUpperCase()) + '</span><span class="ck-jt"><b>' + T(j.prenom) + '</b>' + (j.note ? '<small>' + T(j.note) + '</small>' : '') + '<small class="ck-js">' + (st.length ? st.join(' · ') : 'Pas encore de partie comptée') + '</small></span><span class="ck-chev" aria-hidden="true">›</span></button></li>'; }).join('') + '</ul>' : '<p>Aucun joueur pour l’instant. Ajoutez-en un ici ou pendant la saisie d’une partie.</p>') +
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
      '<p class="ck-row-b">' + (r.b.n ? '<button type="button" class="btn" data-imgmois="' + m + '">Partager mon mois en image</button>' : '') + (r.axe && (!D.focus || D.focus.axe !== r.axe) ? '<button type="button" class="ck-btn2" data-focus="' + r.axe + '">Travailler cet axe</button>' : '') + '</p></div>';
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
    return '<div class="ck-card"><h3>Mes données</h3><p>Votre carnet reste sur cet appareil : rien n’est envoyé à Pickleball du Jour. Pour ne rien perdre, sauvegardez-le de temps en temps : vous recevez un fichier à vous envoyer par e-mail ou WhatsApp. Sur un nouveau téléphone, il suffit de l’importer.</p><p class="ck-row-b"><button type="button" class="btn" id="ck-exp">Sauvegarder mon carnet</button><label class="ck-btn2">Importer une sauvegarde<input type="file" id="ck-imp" accept="application/json,.json" class="ck-sr"></label></p>' +
      '<p class="note">Dernière sauvegarde : ' + (UI.sauveLe ? new Date(UI.sauveLe).toLocaleDateString('fr-FR') : 'jamais') + '.' + (APPLI ? '' : ' Ajouter le raccourci sur votre écran d’accueil protège aussi le carnet : <a href="/installer-pickleball-du-jour-telephone/">voir comment</a>.') + '</p>' +
      (D.majLe ? '<p class="note">Dernière modification : ' + new Date(D.majLe).toLocaleString('fr-FR') + '.</p>' : '') + '<p><button type="button" class="ck-link ck-danger" id="ck-rst">Tout effacer</button></p></div>' +
      (REEL ? '' : '<div class="ck-card"><h3>Découvrir le carnet</h3><p>Un exemple rempli avec des données fictives, sans toucher aux vôtres.</p><button type="button" class="btn ghost" data-demo="1">Voir un exemple</button></div>');
  };

  // Navigation : 5 onglets sur une ligne ; Stats et Profil ont des sous-rubriques
  var TABS = [['accueil', 'Accueil'], ['partie', '+ Partie'], ['joueurs', 'Joueurs'], ['stats', 'Stats'], ['profil', 'Profil']];
  var SOUS = { stats: [['analyses', 'Analyses'], ['rapport', 'Rapport du mois']], profil: [['progression', 'Progrès'], ['equipement', 'Matériel'], ['donnees', 'Sauvegarde']] };
  var PARENT = { analyses: 'stats', rapport: 'stats', progression: 'profil', equipement: 'profil', donnees: 'profil' };
  var ORDRE = ['accueil', 'partie', 'joueurs', 'analyses', 'rapport', 'progression', 'equipement', 'donnees'];
  function haut(v) { return PARENT[v] || v; }
  function feuille(v) { return SOUS[v] ? (UI['s_' + v] && PARENT[UI['s_' + v]] === v ? UI['s_' + v] : SOUS[v][0][0]) : v; }
  function draw(focusTab) {
    var H = haut(VUE), wrap = root.closest('.ck');
    if (wrap) wrap.classList.toggle('ck-has', D.parties.length > 0);
    root.innerHTML = (REEL ? '<div class="ck-demo" role="status"><span><b>Exemple fictif</b> : vos données ne sont pas touchées.</span><button type="button" class="ck-link" data-quitdemo="1">Quitter l’exemple</button></div>' : '') +
      '<div class="ck-tabs" role="tablist" aria-label="Rubriques du carnet">' + TABS.map(function (t) { return '<button type="button" role="tab" id="ckt-' + t[0] + '" aria-controls="ck-view" aria-selected="' + (H === t[0]) + '" tabindex="' + (H === t[0] ? 0 : -1) + '" data-vue="' + t[0] + '">' + t[1] + '</button>'; }).join('') + '</div>' +
      (TACTILE && !UI.swipe ? '<p class="ck-astuce"><span>Astuce : glissez vers la gauche ou la droite pour changer de rubrique.</span><button type="button" class="ck-link" data-astuce="1" aria-label="Fermer l’astuce">OK</button></p>' : '') +
      '<div id="ck-view" role="tabpanel" aria-labelledby="ckt-' + H + '">' +
      (SOUS[H] ? '<div class="ck-sous" role="group" aria-label="Sous-rubriques">' + SOUS[H].map(function (t) { return '<button type="button" data-vue="' + t[0] + '" aria-pressed="' + (VUE === t[0]) + '">' + t[1] + '</button>'; }).join('') + '</div>' : '') +
      V[VUE]() + '</div>' +
      (VUE !== 'partie' && (VUE !== 'accueil' || D.parties.length) ? '<button type="button" class="ck-fab" data-vue="partie" aria-label="Noter une partie"><span aria-hidden="true">+</span> Partie</button>' : '');
    if (VUE === 'partie') {
      var P0 = EDIT ? D.parties.filter(function (x) { return x.id === EDIT; })[0] : null, n = Math.max(1, P0 ? P0.sets.length : 0);
      for (var i = 0; i < n; i++) addSet();
      if (P0) P0.sets.forEach(function (st, k) { var a = document.getElementById('ck-s' + (k + 1) + 'a'), b = document.getElementById('ck-s' + (k + 1) + 'b'); if (a) a.value = st[0]; if (b) b.value = st[1]; });
    }
    try { history.replaceState(null, '', location.pathname + location.search + (VUE === 'accueil' ? '' : '#' + VUE)); } catch (e) {}
    if (focusTab) { var b2 = document.getElementById('ckt-' + H); if (b2) b2.focus({ preventScroll: true }); }
  }
  function remonter() { var r = root.getBoundingClientRect(); if (r.top < 0) root.scrollIntoView({ block: 'start' }); }
  function go(v, keep) {
    v = feuille(v); if (v !== 'partie') { APRES = null; EDIT = null; } if (v !== 'accueil') MSG = null;
    if (PARENT[v]) { UI['s_' + PARENT[v]] = v; uiSave(); }
    VUE = v; draw(!keep); C.ev('vue_' + v); remonter();
  }
  function addSet() {
    var box = document.getElementById('ck-sets'); if (!box) return;
    var n = box.children.length + 1; if (n > 5) return;
    var d = document.createElement('div'); d.className = 'ck-set';
    var cote = function (k, lab) { return '<span class="ck-step"><button type="button" class="ck-pm" data-pm="-1" aria-label="Set ' + n + ', ' + lab + ' : moins un">−</button><label class="ck-sr" for="ck-s' + n + k + '">Set ' + n + ', ' + lab + '</label><input id="ck-s' + n + k + '" type="number" inputmode="numeric" min="0" max="30" data-s="' + k + '" placeholder="–"><button type="button" class="ck-pm" data-pm="1" aria-label="Set ' + n + ', ' + lab + ' : plus un">+</button></span>'; };
    d.innerHTML = '<span class="ck-setn">Set ' + n + '</span>' + cote('a', 'vos points') + '<span aria-hidden="true">–</span>' + cote('b', 'points adverses');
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
    if (ds.j !== undefined) { JSEL = ds.j || null; VUE = 'joueurs'; draw(); remonter(); return; }
    if (ds.express) { var fx = document.getElementById('ck-f'), rx = fx && fx.querySelector('input[name=resultat][value=' + ds.express + ']'); if (rx) { rx.checked = true; EXPRESS = true; fx.requestSubmit ? fx.requestSubmit() : fx.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true })); } return; }
    if (ds.editp) { EDIT = ds.editp; APRES = null; VUE = 'partie'; draw(); remonter(); return; }
    if (ds.annuledit) { EDIT = null; draw(); return; }
    if (ds.imgp) { var pi = D.parties.filter(function (x) { return x.id === ds.imgp; })[0]; if (pi) apercu(imagePartie(pi), 'partie'); return; }
    if (ds.imgmois) { apercu(imageMois(ds.imgmois), 'mois'); return; }
    if (ds.lienp) { envoyerLien(ds.lienp); return; }
    if (ds.astuce) { UI.swipe = 1; uiSave(); var as = root.querySelector('.ck-astuce'); if (as) as.remove(); return; }
    if (ds.racc) { UI.raccPlusTard = Date.now(); uiSave(); draw(); return; }
    if (ds.sauv) { sauvegarder(b); return; }
    if (ds.recu) { importerRecu(ds.recu); return; }
    if (ds.recuno) { RECU = null; draw(); return; }
    if (ds.demo) { demo(true); return; }
    if (ds.quitdemo) { demo(false); return; }
    if (b.id === 'ck-addset') { addSet(); return; }
    if (ds.pm) {
      // Case vide : + propose 11 (le score gagnant le plus courant), − propose 9 ; sinon ± 1
      var ip = b.parentNode.querySelector('input'), v0 = ip.value === '' ? null : +ip.value;
      ip.value = v0 == null ? (ds.pm === '1' ? 11 : 9) : Math.max(0, Math.min(30, v0 + (+ds.pm)));
      ip.dispatchEvent(new Event('input', { bubbles: true }));
      try { if (navigator.vibrate) navigator.vibrate(5); } catch (er) {}
      return;
    }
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
      var cle = nom.toLowerCase(), j = D.joueurs.filter(function (x) { return x.prenom.trim().toLowerCase() === cle; })[0], existait = !!j;
      if (!j) { j = { id: C.uid('j'), prenom: nom, note: '', creeLe: C.today() }; D.joueurs.push(j); sauver(); }
      ['partenaires', 'adversaires'].forEach(function (role) {
        var box = document.getElementById(role === 'partenaires' ? 'ck-cp' : 'ck-ca'); if (!box) return;
        var ex = box.querySelector('input[value="' + j.id + '"]');
        if (!ex) { var l = document.createElement('label'); l.className = 'ck-chip'; l.innerHTML = '<input type="checkbox" name="' + role + '" value="' + j.id + '"><span>' + T(j.prenom) + '</span>'; box.appendChild(l); ex = l.querySelector('input'); }
        if (role === ds.nj) ex.checked = true;
      });
      inp.value = ''; if (existait) bandeau('« ' + j.prenom + ' » était déjà dans vos joueurs : il est coché.'); return;
    }
    if (ds.delp) {
      var avant = D.parties.slice(); D.parties = D.parties.filter(function (p) { return p.id !== ds.delp; }); sauver(); draw();
      bandeau('Partie supprimée.', function () { D.parties = avant; sauver(); draw(); }); return;
    }
    if (ds.delj) {
      { var sauvJ = JSON.stringify({ j: D.joueurs, p: D.parties });
        D.joueurs = D.joueurs.filter(function (x) { return x.id !== ds.delj; });
        D.parties.forEach(function (p) { p.partenaires = (p.partenaires || []).filter(function (i) { return i !== ds.delj; }); p.adversaires = (p.adversaires || []).filter(function (i) { return i !== ds.delj; }); });
        sauver(); JSEL = null; draw();
        bandeau('Joueur supprimé (ses parties restent).', function () { var o = JSON.parse(sauvJ); D.joueurs = o.j; D.parties = o.p; sauver(); draw(); });
      } return;
    }
    if (ds.focus) { D.focus = { axe: ds.focus, depuis: C.today(), source: 'notes' }; sauver(); C.ev('focus_' + ds.focus); VUE = 'accueil'; draw(true); return; }
    if (ds.finfocus) { D.focus = null; sauver(); draw(); return; }
    if (ds.unfav) { var p = ds.unfav.split('|'); D.favoris[p[0]] = (D.favoris[p[0]] || []).filter(function (x) { return x.id !== p[1]; }); sauver(); draw(); return; }
    if (b.id === 'ck-exp') { sauvegarder(b); return; }
    if (b.id === 'ck-rst') { if (confirm('Effacer définitivement tout le carnet de cet appareil ?')) { try { localStorage.removeItem(C.K); localStorage.removeItem(C.K1); } catch (er) {} D = C.vide(); VUE = 'accueil'; draw(); } return; }
  });
  var sx = null, sy = 0;
  root.addEventListener('touchstart', function (e) {
    var t = e.target; sx = null;
    if (VUE === 'partie' || e.touches.length !== 1 || t.closest('input,select,textarea,.ck-tabs,.ck-scroll,.ck-chips,.ck-seg,.ck-svg')) return;
    sx = e.touches[0].clientX; sy = e.touches[0].clientY;
  }, { passive: true });
  root.addEventListener('touchend', function (e) {
    if (sx == null) return;
    var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
    if (Math.abs(dx) < 70 || Math.abs(dy) > Math.abs(dx) * 0.6) return;
    var i = ORDRE.indexOf(VUE), n = i + (dx < 0 ? 1 : -1);
    if (n < 0 || n >= ORDRE.length) return;
    if (!UI.swipe) { UI.swipe = 1; uiSave(); }
    JSEL = null; go(ORDRE[n], true); C.ev('swipe');
  }, { passive: true });
  root.addEventListener('keydown', function (e) {
    if (!e.target.matches('.ck-tabs [role=tab]') || (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft')) return;
    var i = TABS.findIndex(function (t) { return t[0] === haut(VUE); }); i = (i + (e.key === 'ArrowRight' ? 1 : TABS.length - 1)) % TABS.length; e.preventDefault(); go(TABS[i][0]);
  });
  root.addEventListener('input', function (e) {
    if (!e.target.matches('.ck-set input')) return;
    if (e.isTrusted && e.target.value.length >= 2) { var all = [].slice.call(root.querySelectorAll('.ck-set input')), k = all.indexOf(e.target); if (all[k + 1] && all[k + 1].value === '') all[k + 1].focus(); }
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
      var P0 = EDIT ? D.parties.filter(function (x) { return x.id === EDIT; })[0] : null;
      if (!P0 && res === 'e' && !sets.length && !fd2.getAll('partenaires').length && !fd2.getAll('adversaires').length && !fd2.get('ressenti') && !String(fd2.get('note') || '').trim()) {
        var okm = document.getElementById('ck-ok');
        if (okm) { okm.textContent = 'Rien à enregistrer pour l’instant : touchez « Victoire » ou « Défaite » en haut du formulaire, ou remplissez au moins un score, un joueur, un ressenti ou une note. Un entraînement se note de la même façon, dès qu’un élément est rempli.'; okm.scrollIntoView({ block: 'center' }); }
        return;
      }
      var p = { id: P0 ? P0.id : C.uid('p'), date: fd2.get('date') || C.today(), format: fd2.get('format') || 'double', resultat: res, sets: sets, partenaires: fd2.getAll('partenaires'), adversaires: fd2.getAll('adversaires'),
        lieu: String(fd2.get('lieu') || '').trim(), dureeMin: +fd2.get('dureeMin') || null, ressenti: fd2.get('ressenti') || null, note: String(fd2.get('note') || '').trim() };
      p.partenaires = p.partenaires.filter(function (x, i, a) { return a.indexOf(x) === i; }); p.adversaires = p.adversaires.filter(function (x, i, a) { return a.indexOf(x) === i && p.partenaires.indexOf(x) < 0; });
      if (P0) { if (P0.src) p.src = P0.src; D.parties[D.parties.indexOf(P0)] = p; EDIT = null; C.ev('partie_modif'); }
      else { D.parties.push(p); C.ev(EXPRESS ? 'partie_express' : 'partie'); setTimeout(function () { bandeau('Partie enregistrée.', function () { D.parties = D.parties.filter(function (x) { return x.id !== p.id; }); sauver(); APRES = null; draw(); }); }, 0); }
      EXPRESS = false; sauver();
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
    if (on) { REEL = D; C.demo = true; D = donneesDemo(); VUE = 'accueil'; C.ev('demo'); }
    else { C.demo = false; D = REEL || C.load(); REEL = null; VUE = 'accueil'; if (/[?&]demo/.test(location.search)) history.replaceState(null, '', location.pathname); }
    draw(); root.scrollIntoView({ block: 'start' });
  }

  function lireHash() { var h = location.hash.slice(1); if (h.indexOf('recevoir=') === 0) { RECU = decoder(h.slice(9)); VUE = 'accueil'; C.ev(RECU ? 'lien_recu' : 'lien_illisible'); return true; } if (V[h] || SOUS[h]) { VUE = feuille(h); } return false; }
  lireHash();
  if (/[?&]demo\b/.test(location.search)) demo(true); else { draw(); if (!RECU && location.hash.length > 1 && (V[location.hash.slice(1)] || SOUS[location.hash.slice(1)])) root.scrollIntoView({ block: 'start' }); }
  if (RECU) remonter();
  window.addEventListener('hashchange', function () { var h = location.hash.slice(1); if (h.indexOf('recevoir=') === 0) { lireHash(); draw(); remonter(); } else if ((V[h] || SOUS[h]) && h !== VUE) go(h, true); });
  // En-tête collant : la barre d'onglets se cale juste dessous
  function calerHaut() { var hd = document.querySelector('header.top'); if (hd) document.documentElement.style.setProperty('--ck-top', Math.round(hd.getBoundingClientRect().height) + 'px'); }
  calerHaut(); window.addEventListener('resize', calerHaut);
  // Préchargement pour les images à partager (pour que le partage parte au premier geste)
  var LOGO = new Image(); LOGO.src = '/img/icon-192.png';
  try { document.fonts && document.fonts.load('800 80px Archivo'); document.fonts && document.fonts.load('700 40px Inter'); } catch (e) {}
  var bd = document.getElementById('ck-demo-btn'); if (bd) bd.addEventListener('click', function () { demo(true); });
})();
