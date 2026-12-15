/* Mon Carnet Pickleball : données et favoris (chargé sur toutes les pages qui ont un bouton « Ajouter à mon carnet »).
   Tout reste sur l'appareil (localStorage « pbj_carnet »), sans compte. Schéma version 2, migration douce depuis la version 1.
   L'application du carnet (vues, analyses, démonstration) est dans carnet-app.js, chargé seulement sur /mon-carnet/. */
(function () {
  'use strict';
  var K = 'pbj_carnet2', K1 = 'pbj_carnet', BK = 'pbj_carnet_v1_sauvegarde';
  var AXES = ['service', 'revers', 'dink', 'volee', 'placement', 'deplacements', 'regularite', 'strategie'];
  function today() { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function uid(p) { return p + '_' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }
  function vide() {
    var axes = {}; AXES.forEach(function (a) { axes[a] = []; });
    return { version: 2, majLe: null, profil: { niveau: null, objectifSaison: '', premierTournoi: false }, joueurs: [], parties: [], axes: axes,
      focus: null, rapportsVus: [], equipement: { raquette: '', libre: '', achat: '', satisf: '', balles: '', chaussures: '', acc: '' },
      favoris: { raquette: [], club: [], competition: [], article: [] }, comparaisons: [] };
  }
  // « 11-7, 9-11 11/8 » -> [[11,7],[9,11],[11,8]] ; null si rien de lisible
  function parseSets(s) {
    var m = String(s || '').match(/\d{1,2}\s*[-–\/:]\s*\d{1,2}/g);
    if (!m) return null;
    return m.map(function (x) { return x.split(/[-–\/:]/).map(function (n) { return +n.trim(); }); });
  }
  function gagnantSets(sets) {
    if (!sets || !sets.length) return null;
    var a = 0, b = 0;
    sets.forEach(function (s) { if (s[0] > s[1]) a++; else if (s[1] > s[0]) b++; });
    return a > b ? 'v' : b > a ? 'd' : null;
  }
  function completer(d) {
    var v = vide();
    Object.keys(v).forEach(function (k) { if (d[k] == null) d[k] = v[k]; });
    AXES.forEach(function (a) { if (!Array.isArray(d.axes[a])) d.axes[a] = []; });
    Object.keys(v.favoris).forEach(function (k) { if (!Array.isArray(d.favoris[k])) d.favoris[k] = []; });
    Object.keys(v.equipement).forEach(function (k) { if (d.equipement[k] == null) d.equipement[k] = ''; });
    d.version = 2;
    return d;
  }
  function migrer(d) {
    if (!d || typeof d !== 'object') return vide();
    if (d.version === 2) return completer(d);
    if (d.v !== 1) return vide();
    var n = vide(), parNom = {};
    var pr = d.profil || {};
    n.profil.niveau = { 'Découverte': 'decouverte', 'Loisir': 'loisir', 'Régulier': 'regulier', 'Compétiteur': 'competiteur' }[pr.niveau] || null;
    n.profil.objectifSaison = pr.objectifs || '';
    n.profil.premierTournoi = !!d.tournoi;
    function joueur(nom) {
      var k = nom.toLowerCase();
      if (!parNom[k]) { parNom[k] = { id: uid('j'), prenom: nom, note: '', creeLe: today() }; n.joueurs.push(parNom[k]); }
      return parNom[k].id;
    }
    (d.parties || []).forEach(function (p) {
      var sets = parseSets(p.score), notes = [];
      if (p.score && !sets) notes.push('Score : ' + p.score);
      if (p.com) notes.push(p.com);
      if (p.forts) notes.push('Points forts : ' + p.forts);
      if (p.axes) notes.push('À travailler : ' + p.axes);
      var res = { g: 'v', p: 'd', e: 'e' }[p.res] || 'e';
      if (res !== 'e' && sets && gagnantSets(sets)) res = gagnantSets(sets);
      n.parties.push({ id: 'p_' + (p.id || uid('x')), date: p.d || today(), format: p.fmt === 's' ? 'simple' : 'double', resultat: res, sets: sets || [],
        partenaires: String(p.part || '').split(/,|;|&| et /).map(function (x) { return x.trim(); }).filter(Boolean).map(joueur),
        adversaires: [], lieu: p.lieu || '', dureeMin: +p.duree || null, ressenti: { '1': 'complique', '2': 'correct', '3': 'super' }[p.ress] || null, note: notes.join(' · ') });
    });
    Object.keys(d.obj || {}).forEach(function (k) { if (n.axes[k]) n.axes[k] = (d.obj[k] || []).map(function (x) { return { date: x.d, niveau: +x.n }; }); });
    if (d.equip) Object.keys(n.equipement).forEach(function (k) { if (d.equip[k] != null) n.equipement[k] = d.equip[k]; });
    if (d.fav) Object.keys(n.favoris).forEach(function (k) { n.favoris[k] = d.fav[k] || []; });
    n.comparaisons = d.comparaisons || [];
    return n;
  }
  function load() {
    var raw = null, d;
    try { raw = localStorage.getItem(K); } catch (e) {}
    try { d = JSON.parse(raw || 'null'); } catch (e) { d = null; }
    if (d && d.version === 2) return completer(d);
    // Pas encore de carnet en version 2 : on reprend l'ancien (clé « pbj_carnet », version 1), qui reste intact
    try { raw = localStorage.getItem(K1); } catch (e) { raw = null; }
    try { d = JSON.parse(raw || 'null'); } catch (e) { d = null; }
    if (d && d.v === 1) {
      try { if (!localStorage.getItem(BK)) localStorage.setItem(BK, raw); } catch (e) {}
      d = migrer(d); save(d);
      return d;
    }
    return migrer(d);
  }
  function save(d) {
    if (window.PBJC && window.PBJC.demo) return true;
    d.majLe = new Date().toISOString();
    try { localStorage.setItem(K, JSON.stringify(d)); return true; } catch (e) { return false; }
  }
  function ev(v) { try { if (window.pbj) window.pbj('carnet', v); } catch (e) {} }

  // Boutons « ♡ Ajouter à mon carnet » des autres pages
  function favBtns() {
    document.querySelectorAll('[data-carnet]').forEach(function (b) {
      var f; try { f = JSON.parse(b.getAttribute('data-carnet')); } catch (e) { return; }
      function on() { var d = load(); return (d.favoris[f.t] || []).some(function (x) { return x.id === f.id; }); }
      function lab() { b.textContent = on() ? '✓ Dans mon carnet' : '♡ Ajouter à mon carnet'; b.setAttribute('aria-pressed', on()); }
      lab();
      b.addEventListener('click', function () {
        var d = load(); d.favoris[f.t] = d.favoris[f.t] || [];
        if (on()) d.favoris[f.t] = d.favoris[f.t].filter(function (x) { return x.id !== f.id; });
        else { d.favoris[f.t].unshift({ id: f.id, n: f.n, u: f.u, d: today() }); ev('fav_' + f.t); }
        save(d); lab();
      });
    });
    var c = document.getElementById('cmp-save');
    if (c) c.addEventListener('click', function () {
      var ids = (new URLSearchParams(location.search).get('r') || '').split(',').filter(Boolean);
      if (!ids.length) { c.textContent = 'Choisissez d’abord des raquettes'; return; }
      var d = load();
      d.comparaisons = d.comparaisons.filter(function (x) { return x.ids.join() !== ids.join(); });
      d.comparaisons.unshift({ ids: ids, d: today() }); d.comparaisons = d.comparaisons.slice(0, 10);
      save(d); ev('comparaison'); c.textContent = '✓ Comparaison enregistrée dans mon carnet';
    });
  }
  window.PBJC = { K: K, K1: K1, AXES: AXES, load: load, save: save, migrer: migrer, vide: vide, uid: uid, parseSets: parseSets, gagnantSets: gagnantSets, today: today, ev: ev, demo: false };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', favBtns); else favBtns();
})();
