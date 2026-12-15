# DESIGN SYSTEM — PICKLEBALL DU JOUR

Ce document décrit la direction artistique **telle qu'elle existe** sur pickleballdujour.fr au 15/12/2026. Il n'invente rien : chaque valeur est relevée dans `static/style.css` et `build.py`. La DA est verrouillée. Toute nouvelle page ou tout nouveau composant doit réutiliser ce qui suit. Un changement visible de l'existant demande l'accord de Thierry Garot.

Philosophie : plus de puissance fonctionnelle, toujours la même simplicité visuelle.

## 1. Couleurs (variables CSS)

Les valeurs de référence sont dans le second bloc `:root` de `static/style.css` (ligne 324 environ) : c'est lui qui s'applique. Le mode sombre utilise `light-dark()`.

| Variable | Clair | Sombre | Usage |
|---|---|---|---|
| `--bg` | `#F3F5F8` | `#0b1626` | Fond de page |
| `--card` | `#ffffff` | `#0f1d31` | Cartes, encadrés |
| `--ink` | `#142A4C` | `#e9eef6` | Texte principal, titres |
| `--soft` | `#4A5B76` | `#a9b6c8` | Texte secondaire, notes, crédits |
| `--court` | `#1F5FBF` | identique | Bleu terrain : liens, surtitres, survol des cartes |
| `--deep` | `#142A4C` | identique | Bleu nuit : blocs profil, pied de page |
| `--ball` | `#D6F03F` | identique | Jaune balle : bouton principal uniquement |
| `--kitchen` | `#2F7D57` | identique | Vert : états positifs (disponible, réussite) |
| `--line` | `#DCE3EC` | `#22324a` | Bordures |
| `--tint` | `#E8EEF6` | `#122339` | Fonds légers, encadrés d'information |
| `--r` | `22px` | | Arrondi des grands blocs |

Règle : un partenaire n'apporte jamais ses couleurs. Pickle Master apparaît avec les composants du site.

## 2. Typographies

Les polices sont hébergées par le site dans `static/fonts/`.

- **Archivo** (700, 800), et sa variante « Archivo DA » : titres H1/H2, noms de produits, prix.
- **Inter** (400, 600, 700) : interface, boutons, tableaux.
- **Atkinson Hyperlegible** : texte courant, choisie pour sa lisibilité.

Hiérarchie : H1 en Archivo 800, très gros sur ordinateur. Les surtitres (`.kicker`, `.k`, `.qkick`) sont en bleu `--court` et en gras. Le texte courant est en `--ink`, les notes en `--soft` et plus petites.

## 3. Formes, espacements, ombres

- Rayons :
  - boutons et pastilles en pilule (`999px`) ;
  - cartes à 16–18 px ;
  - vignettes et images à 12 px ;
  - grands blocs à `--r` (22 px).
- Bordures : 1 px `--line`. Au survol d'une carte, la bordure passe en `--court`.
- Ombres : quasi absentes, le relief vient des bordures.
- Largeur de lecture : `.wrap` pour la page, `.read` pour le texte long.
- Points de rupture principaux : 820 px (navigation mobile), 640 px, 1100 px.

## 4. Composants réutilisables

| Composant | Classe | Règle |
|---|---|---|
| Bouton principal | `.btn` | Fond `--ball`, texte bleu nuit, pilule, 48 px de haut minimum. Un seul par zone. |
| Bouton secondaire | `.btn.ghost` | Fond transparent, bordure 2 px de la couleur du texte. |
| Carte | `.card`, `.mcard` | Fond `--card`, bordure `--line`, rayon 16 px. |
| Fil d'Ariane | `crumbs()` dans `build.py` | Présent sur toutes les pages internes, avec un JSON-LD BreadcrumbList. |
| Questionnaire | `static/quiz.html` (`.qz`, `.qopt`, `.qbar`, `.qprofile`) | Utilisé par le quiz et par le sélecteur de raquettes. |
| Note / transparence | `.note` | Petit texte `--soft`, pour les sources, les méthodes et les liens commerciaux. |
| Navigation mobile | barre fixe du bas (Aujourd'hui, Progresser, Carte, Jeu, Plus) | Ne pas y ajouter d'entrée sans accord. |

## 5. Navigation

- **Ordinateur** : menu à plat dans l'en-tête, avec « Entreprises » en pilule et « Newsletter » en gras.
- **Mobile** : barre du bas à 5 entrées, et le reste dans « Plus ».
- Une nouvelle rubrique remplace une entrée existante qui la couvre (ex. « Raquettes » est devenu « Matériel ») ou passe par une page porte d'entrée. On n'ajoute pas d'entrée au premier niveau.

## 6. Images

- Illustrations SVG originales (`scenes.py`, `illus.py`) pour la pédagogie.
- Photos produits Pickle Master :
  - autorisation confirmée par Thierry Garot le 15/12/2026 ;
  - sur fond blanc, format carré, `object-fit: contain`, rayon 12 px ;
  - crédit affiché sous la galerie.
- Pas de photos de personnes réelles sans droits.

## 7. Ton rédactionnel

Le ton est direct, en vouvoiement, avec des phrases courtes et sans jargon commercial. Aucun superlatif sans preuve, aucune fausse urgence, aucune fausse note ni faux avis. Les données du fabricant sont toujours séparées de l'analyse de Pickleball du Jour.

## 8. Contrôle avant mise en production

Pour chaque évolution :

1. Construire le site (`python3 build.py`) et le servir en local (`python3 -m http.server` dans `docs/`).
2. Faire des captures avec Playwright, sur ordinateur (1366 px) et mobile (390 px), de la page modifiée et de l'accueil.
3. Comparer avec la version en ligne : couleurs, polices, en-tête, pied de page, boutons, cartes, espacements.
4. Vérifier qu'il n'y a aucune erreur JavaScript dans la console.
