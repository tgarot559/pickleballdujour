// Simulateur de points FFT « Combien vaut ton prochain tournoi ? »
// Destination dans le dépôt : static/simulateur.js
// Chargé uniquement par la page /mon-carnet/ (bloc en tête du Carnet).
// 100 % côté client, aucune donnée envoyée.
//
// PROVENANCE DES CHIFFRES (détail : dossier de préparation 3-simulateur/BAREME.md) :
// Barème du Guide de la compétition Pickleball 2026-2027 de la FFT.
// - Tableau Seniors 4.0, tableau de 9 à 16 : reproduit à l'identique par
//   Bonjour Pickleball et PickleDeck, citant le guide FFT 2026-2027.
// - Vainqueurs par niveau (3.0 / 5.0) : corroborés par Univers Pickle et Pickle Master.
// - Tout ce qui n'est pas sourcé renvoie null -> l'interface affiche un message
//   honnête au lieu d'un chiffre. NE JAMAIS interpoler.
// Révision du barème : à chaque nouveau guide FFT (annuel). Version ci-dessous : 2026-2027.

const BAREME_VERSION = "Guide FFT 2026-2027 (vérifié le 20/12/2026)";

const CATEGORIES = ["K25", "K100", "K250", "K500", "K1000"];
const PLACES = ["1", "2", "3", "4", "5-8", "9-12", "13-16"];

// Seniors, niveau 4.0, tableau de 9 à 16 joueurs (simple) ou paires (double).
// Lignes = places, colonnes = catégories K25..K1000.
const TABLE_40 = {
  "1":     [5, 25, 63, 125, 250],
  "2":     [4, 18, 44, 88, 175],
  "3":     [3, 16, 40, 80, 160],
  "4":     [1, 10, 25, 50, 100],
  "5-8":   [1, 5, 13, 25, 50],
  "9-12":  [1, 3, 3, 9, 15],
  "13-16": [1, 1, 1, 3, 5],
};

// Points du vainqueur (place 1) par niveau, Seniors, tableau de 9 à 16.
// K25 : série unique tous niveaux (5.0 interdit), 5 points quel que soit le niveau.
const VAINQUEUR_PAR_NIVEAU = {
  "3.0": { K25: 5, K100: 6,   K250: 16,  K500: 31,  K1000: 63 },
  "4.0": { K25: 5, K100: 25,  K250: 63,  K500: 125, K1000: 250 },
  "5.0": { K25: null, K100: 100, K250: 250, K500: 500, K1000: 1000 }, // K25 interdit aux 5.0
};

/**
 * Estimation des points. Renvoie {points} ou {points: null, raison}.
 * @param {object} choix {age: 'seniors'|'+50'|'u18'|'u14', niveau: '3.0'|'4.0'|'5.0',
 *                        categorie: 'K25'|..., taille: '9-16'|'5-8'|'17+', place: '1'|'2'|...}
 */
function estimerPoints(choix) {
  if (choix.age !== "seniors") {
    return { points: null, raison: "Le barème " + choix.age + " existe dans le guide FFT, mais il n'est pas encore intégré : seuls les Seniors sont couverts pour le moment." };
  }
  if (choix.taille !== "9-16") {
    return { points: null, raison: "Seule la taille de tableau 9 à 16 est couverte pour le moment (c'est la plus fréquente). Les autres tailles seront ajoutées avec le barème officiel complet." };
  }
  if (choix.niveau === "4.0") {
    const col = CATEGORIES.indexOf(choix.categorie);
    return { points: TABLE_40[choix.place][col] };
  }
  // Niveaux 3.0 et 5.0 : seule la victoire est sourcée.
  if (choix.place === "1") {
    const pts = VAINQUEUR_PAR_NIVEAU[choix.niveau][choix.categorie];
    if (pts === null) return { points: null, raison: "Le K25 est interdit aux joueurs 5.0 (série unique sans 5.0)." };
    return { points: pts };
  }
  return { points: null, raison: "Pour le niveau " + choix.niveau + ", seul le barème du vainqueur est publié dans nos sources. Le détail par place figure dans le guide FFT complet, que nous intégrerons dès réception." };
}

// Conditions affichées en permanence sous le résultat (guide FFT 2026-2027).
const CONDITIONS = [
  "Estimation d'après le " + BAREME_VERSION + " — barème Seniors.",
  "Les points dépendent de la place finale dans le tableau, pas du nombre de matchs gagnés.",
  "Le tableau doit réunir au moins 5 joueurs ou paires (4 en K25) pour attribuer ces points.",
  "Votre classement FFT retient vos 10 meilleurs résultats sur 12 mois glissants.",
  "Seul le classement officiel publié par la FFT fait foi.",
];

// Branchement interface (le bloc du Carnet fournit les <select> avec ces ids).
function brancherSimulateur(doc) {
  const ids = ["sim-age", "sim-niveau", "sim-categorie", "sim-taille", "sim-place"];
  if (!doc.getElementById("sim-resultat")) return;
  const lire = () => ({
    age: doc.getElementById("sim-age").value,
    niveau: doc.getElementById("sim-niveau").value,
    categorie: doc.getElementById("sim-categorie").value,
    taille: doc.getElementById("sim-taille").value,
    place: doc.getElementById("sim-place").value,
  });
  const maj = () => {
    const r = estimerPoints(lire());
    const zone = doc.getElementById("sim-resultat");
    zone.innerHTML = r.points !== null && r.points !== undefined
      ? '<p class="sim-pts">' + r.points + ' point' + (r.points > 1 ? "s" : "") + '</p>' +
        '<p class="sim-cond">' + CONDITIONS.join("<br>") + "</p>"
      : '<p class="sim-ko">' + r.raison + '</p>' +
        '<p class="sim-cond">' + CONDITIONS[0] + "<br>" + CONDITIONS[4] + "</p>";
    if (window.pbj) pbj("simulateur", "calcul");
  };
  ids.forEach((id) =>
    doc.getElementById(id).addEventListener("change", maj)
  );
  maj();
}

if (typeof document !== "undefined") {
  document.addEventListener("DOMContentLoaded", () => brancherSimulateur(document));
}
