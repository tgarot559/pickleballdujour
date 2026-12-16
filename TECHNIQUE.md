# Pickleball du Jour : la bible technique

Document de référence pour comprendre, maintenir et reprendre le site pickleballdujour.fr, sa console et ses automatisations. Il est versionné avec le code (fichier `TECHNIQUE.md` à la racine du dépôt) et affiché dans la console à l'adresse `/admin/bible/`.

Dernière mise à jour : 15/12/2026. La direction artistique est décrite dans `DESIGN-SYSTEM.md` (verrouillée). À mettre à jour à chaque changement d'architecture, de service ou de tâche automatique.

## 1. Vue d'ensemble

Pickleball du Jour est un site statique, trilingue (français, anglais, espagnol), mobile first, installable comme une application (PWA).

- **Code source** : dépôt GitHub public `tgarot559/pickleballdujour`, branche `main`. Tout l'historique est dans Git depuis le 27/11/2026.
- **Génération** : un seul script Python, `build.py`, lit les contenus (`content/`) et écrit tout le site dans `docs/`.
- **Hébergement** : GitHub Pages sert `docs/` sur le domaine `pickleballdujour.fr` (fichier `docs/CNAME`). Pas de serveur à gérer.
- **Partie dynamique** : deux services Cloudflare Workers avec une base D1 (statistiques, avis, fiches déclarées, file d'e-mails, messagerie).
- **E-mails** : Gmail (bienvenue, plans, clubs, confirmations), TinyPages (inscriptions), Brevo (lettre du dimanche).
- **Automatisations** : des tâches programmées Claude écrivent les contenus, mettent à jour les données et publient directement sur `main`.

Règle de production : tout part en production directe sur `main` (pas de préproduction ni de demande de fusion), à la demande de Thierry.

## 2. Arborescence du dépôt

| Chemin | Rôle |
|---|---|
| `build.py` | Générateur du site (environ 2 000 lignes). Fonction `main()` : toutes les pages, les flux, le plan du site, la console. |
| `content/` | Toutes les données éditoriales, en Python (listes et dictionnaires). |
| `static/` | Fichiers copiés tels quels : CSS, images, polices, jeu, quiz, console, vendor (Leaflet), service worker. |
| `static/root/` | Fichiers copiés à la racine du site (`admin-pubs.json`, `admin-couts.json`, fichiers chiffrés de la console…). |
| `docs/` | Le site généré. Ne jamais l'éditer à la main : il est réécrit à chaque build. |
| `mapview.py` | Carte (Leaflet + OpenStreetMap) : points des clubs, profs et tournois, identifiants de fiche `club_id()`. |
| `finder.py` | Moteur « Trouver un tournoi près de chez vous ». |
| `scenes.py`, `illus.py` | Schémas de terrain et illustrations SVG originales. |
| `tools/` | Scripts annexes : lettre du dimanche, e-mails, livret PDF, exports chiffrés, reels, images de partage. |
| `tools/atelier-video/` | Fabrication des séances vidéo (voix Kokoro via sherpa-onnx, rendu, contrôle `audit.py`). |
| `worker/stats.js` | Worker Cloudflare « statistiques » : mesure d'audience et tous les services dynamiques. |
| `worker/inbox.js` | Worker Cloudflare « messagerie » : LinkedIn, Messenger, Instagram, WhatsApp, agenda. |
| `.github/workflows/indexnow.yml` | Signale à Bing, Copilot et Yandex les pages modifiées après chaque publication. |
| `TECHNIQUE.md` | Ce document. |

### Fichiers de `content/`

| Fichier | Contenu |
|---|---|
| `tips_fr.py`, `tips_en.py`, `tips_es.py` | Conseils publiés (le français et l'anglais ont la même position ; l'espagnol est indexé par le slug français). |
| `a_venir.py` | `QUEUE` (conseils écrits à l'avance) et `LETTRES` (lettres du dimanche), relus dans l'onglet Calendrier. |
| `pages_fr.py`, `pages_en.py`, `pages_es.py` | Guides de fond (règles, débuter, matériel, tournois…). |
| `articles.py` | Articles ciblés (« Où jouer au pickleball à… », questions de débutants). |
| `clubs.py` | Clubs de la carte : nom, type, commune, département, lat, lon, texte FR, texte EN, lien, source, date. |
| `profs.py` | Profs et cours vérifiés. |
| `clubs_ecartes.py` | Clubs examinés et non publiés, avec le motif (évite de les réexaminer). |
| `clubs_contact.py` | Suivi des e-mails aux clubs (statut envoyé, répondu, confirmé, stop). Aucune adresse e-mail. |
| `contacts.py` | Coordonnées publiques affichées dans le bloc « Contacter » des fiches. |
| `local_tourneys.py`, `extra.py` | Tournois locaux et grands rendez-vous. |
| `tournois_contact.py` | Suivi des e-mails aux organisateurs de tournois. |
| `villes.py`, `departements.py`, `regions.py`, `pays.py` | Pages par ville, par département, par région ; pays des fiches (France, Belgique, Suisse, Luxembourg). |
| `seances.py` | Séances vidéo par niveau. |
| `boutiques.py` | Boutiques et avantages lecteurs (le code de réduction n'apparaît jamais sur les pages publiques). |
| `news.py` | Actus de la semaine. |
| `plan_bilan.py` | Plan de progression sur 4 semaines envoyé après le bilan. |
| `clubform.py`, `events.py` | Formulaires « Déclarer un club » et « Déclarer un tournoi ». |
| `fiche_photos.py` | Photos envoyées par les clubs. |
| `seo_suivi.json` | Historique des points Search Console. |

## 3. Construire et publier

```
python3 build.py          # génère docs/ (environ 1 000 pages)
cd docs && python3 -m http.server 8765   # vérifier en local
```

Séquence de publication utilisée par Claude et par les tâches :

```
git add -A
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "<message>"
git pull --rebase -X theirs
python3 build.py
git add -A && git commit -m "Rebuild"
git -c push.negotiate=true push
```

GitHub Pages met le site à jour une à deux minutes après le push. Le workflow IndexNow prévient ensuite Bing.

**Revenir en arrière** : chaque version est un commit. Pour annuler une modification : `git revert <commit>` puis build et push. L'historique complet est consultable sur GitHub (lien dans la console, onglet Coûts).

**Tests avant publication** : build sans erreur, puis Playwright sur le serveur local (aucune erreur JavaScript, captures mobile 390 px et ordinateur). Les séances vidéo passent par `tools/atelier-video/audit.py` (« Total : 0 ») et la grille du formateur.

## 4. Les pages du site

Toutes les pages sont générées par `build.py` à partir de `layout()` (en-tête, pied de page, données structurées, balises hreflang, lien canonique).

- Accueil FR, EN, ES (titre et description gelés jusqu'au 29/12/2026).
- Conseils du jour (`/conseils/<slug>/`), avec schéma, exercice et flux RSS.
- Guides, articles, actus, règles.
- Carte (`/carte/`) et fiches (`/fiche/<id>.html`), pages ville, département et région.
- Tournois (`/tournois-pickleball/`) avec le moteur de recherche.
- Profs, boutiques, séances vidéo, jeu (`/jeu/`), page Progresser (`/progresser/`, fichier `static/quiz.html` : ne pas modifier sans l'accord de Thierry). Depuis le 16/12/2026, elle mène au test de niveau TinyPages (adresses FR, EN, ES dans `TEST_URL`, `build.py`) et garde les conseils par niveau ; l'ancien bilan de 8 questions est dans l'historique Git.
- Newsletter, merci, merci-plan, concours, avis, kit club, entreprises.
- Console (`/admin/`), messagerie (`/admin/messagerie/`), bible (`/admin/bible/`).

### 4 bis. Matériel et Pickle Master (phase 1, 15/12/2026)

- **Données** : `content/materiel.py`.
  - `PARTENAIRE` : nom, site, code PDJ10 confirmé, droits visuels confirmés le 15/12/2026. Rémunération, exclusivité et flux catalogue sont inconnus et restent à `None`.
  - `RAQUETTES` : un dictionnaire par produit, avec la source, la date de vérification et les images (URL du CDN Shopify de Pickle Master, texte alternatif).
  - Une donnée que le fabricant ne publie pas reste à `None` et s'affiche « non communiqué ».
- **Import et export** : `python3 tools/raquettes_csv.py export fichier.csv` ou `import fichier.csv`.
  - Séparateur `;`. Listes séparées par `|`. Images au format `url :: alt|url :: alt`.
  - L'import valide les champs, puis réécrit le bloc `RAQUETTES`. Relancer ensuite `build.py`.
- **Pages** (fonction `materiel_pages()` de `build.py`) :
  - `/materiel/` ;
  - `/materiel/raquettes/<id>/` : JSON-LD Product et Offer, galerie ;
  - `/materiel/trouver-ma-raquette/` : sélecteur en 7 questions, sans compte, profil gardé dans `localStorage` sous `pbj_selecteur` ;
  - `/materiel/comparer/?r=a,b,c` : 3 raquettes au plus, lien partageable ;
  - `/materiel/guides/<slug>/` : Article et FAQPage.
- **Algorithme du sélecteur** :
  - indice sur 100, détaillé à l'écran : niveau 40, priorité 30, préférence 15, expérience 15 ;
  - le budget est un filtre strict, et le prix n'entre pas dans le score ;
  - en dessous de 45, la raquette n'est pas recommandée. Entre 25 et 45, la meilleure s'affiche en « correspondance partielle ». Sinon, le site dit clairement qu'aucune ne correspond.
- **Liens commerciaux** : `https://picklemaster.fr/discount/PDJ10?redirect=/products/<handle>`, avec `rel="sponsored"`. Une mention de transparence figure sur chaque page.
- **Suivi** (`pbj()`, worker de statistiques) :
  - `selecteur` : debut, abandon_qN, fin_<profil> ;
  - `comparateur` ;
  - `clic_partenaire` : `pm-<id>-<emplacement>` ;
  - `materiel` : cta_selecteur.
- **Disponibilité** : relevée dans `https://picklemaster.fr/products.json` (champ `available` des variantes). « commande » veut dire achetable, souvent expédié de Chine ; « epuise » veut dire non achetable.
- **Le joueur d'abord** :
  - le sélecteur recommande d'abord les modèles disponibles. Les modèles adaptés mais épuisés sont signalés à part, avec l'alerte de retour en stock ;
  - une fiche épuisée propose les alternatives disponibles du même niveau ;
  - une raquette non homologuée renvoie vers l'équivalent homologué, et n'est jamais recommandée pour la compétition ;
  - au-delà de 30 jours sans vérification, un message demande de vérifier le prix et la disponibilité chez Pickle Master ;
  - si rien ne convient chez Pickle Master, le site le dit, donne les critères à chercher et renvoie vers les autres boutiques.
- **Photos** : uniquement des photos réelles (produit, en main, en jeu). Pas d'infographies ni de bannières.
- **Guides** : 6 publiés (carbone ou fibre, épaisseur, homologuée, poids, débuter et budget, entretien et changement).
- **Reste à faire** : sous-rubriques balles, filets, chaussures et sacs (pas de données à ce jour).

### 4 ter. Mon Carnet Pickleball (phase 2, 15/12/2026)

- **Page** : `/mon-carnet/`, générée par `carnet_page()` dans `build.py`. Le script est `static/carnet.js`, copié à la racine du site sous `/carnet.js`.
- **Sans compte et sans serveur** : tout est enregistré sur l'appareil du joueur (`localStorage`, clé `pbj_carnet`). Export et import en JSON, et bouton « Tout effacer ». Rien n'est envoyé au site, à part des événements anonymes `carnet` (partie, objectif, equipement, fav_*, comparaison, export).
- **Contenu** :
  - tableau de bord : parties, temps de jeu, victoires, niveau déclaré (indicatif, pas fédéral), objectif de saison, progression, dernière partie, équipement, dernier résultat du sélecteur ;
  - saisie d'une partie : 4 touches (date, durée, format, résultat), puis des détails facultatifs ;
  - objectifs : 8 compétences notées de 0 à 4, avec historique daté, plus « premier tournoi fait » ;
  - équipement : raquette du catalogue ou autre, date d'achat, satisfaction. Le carnet ne pousse jamais à racheter sans raison ;
  - favoris : raquettes, clubs, compétitions, articles, comparaisons.
- **Boutons « ♡ Ajouter à mon carnet »** : attribut `data-carnet` sur les fiches raquettes, les fiches clubs et tournois (`/fiche/…`) et le comparateur (`#cmp-save`). Les pages qui en ont chargent `/carnet.js`.
- **Accès** : page Plus (groupe « Mon espace »), lien depuis les résultats du sélecteur. Pas d'entrée dans le menu principal.
- **Plus tard** : synchronisation entre appareils, seulement avec un compte facultatif (à décider).

### 4 quater. Console : onglet Matériel

- **Contenu** :
  - indicateurs du parcours matériel : visiteurs, fiches vues, sélecteurs démarrés et terminés, comparaisons, clics vers Pickle Master, clics pour 1 000 visiteurs ;
  - classements par raquette, par emplacement, par raquette recommandée, par profil et par question d'abandon ;
  - le catalogue publié, lu dans `/admin/materiel.json` généré par le build.
- **Ventes et commissions** : affichées « non disponible » ou « non communiqué » tant que Pickle Master ne transmet rien.
- **Limite** : le worker de statistiques ne renvoie que les 60 événements et les 60 pages les plus fréquents.

## 5. Les services dynamiques (Cloudflare)

### Worker « statistiques » (`worker/stats.js`)

Adresse : `pickleballdujour-stats.thierry-garot-17.workers.dev`. Base D1 liée sous le nom `DB`.

| Route | Rôle |
|---|---|
| `POST /hit` | Mesure d'audience sans cookie (page, source, pays, ville, appareil). |
| `/stats` | Statistiques pour la console (code d'accès). |
| `/nlvilles` | Villes d'inscription à la lettre (carte des abonnés). |
| `/compteur` | Visiteurs uniques sur 30 jours (public). |
| `/attrib?jour=AAAA-MM-JJ` | Origine des inscrits d'une journée (heure de Paris) : inscrits venus des pubs (utm pubnl, pubconcours, pubsite) et des autres sources. Public, comptes agrégés seulement. Lu chaque soir par la tâche « Suivi coût par inscrit ». |
| `/avis`, `/avis/publics`, `/avis/admin` | Dépôt, affichage et modération des avis. |
| `/profs…`, `/events…` | Fiches et événements déclarés, modération dans la console. |
| `/mailq…` | File des e-mails de confirmation envoyés par la tâche Gmail. |
| `/edito…` | Corrections des conseils et lettres faites dans l'onglet Calendrier. |
| `/push/…` | Notifications de l'application. |
| `/nl/live`, `/nl/…` | Inscriptions faites sur le site. |
| `/geo`, `/cmp`, `/setup` | Position approximative, comparaison de périodes, création des tables. |

Tables : `hits`, `avis`, `profs`, `events`, `mailq`, `edito`, `push_subs`, `meta`, `nl_live`, `nl_queue`.

### Worker « messagerie » (`worker/inbox.js`)

Regroupe LinkedIn (LinkUp), Messenger, Instagram et WhatsApp, avec fiches contacts et agenda iCal. Tables `ib_contacts`, `ib_convs`, `ib_msgs`, `ib_rdv`, `ib_meta`. Relève LinkedIn toutes les 5 minutes.

### Secrets (jamais dans le dépôt)

Les valeurs sont stockées dans Cloudflare (variables du worker) : `ADMIN_HASH` (empreinte du code de la console), clé de la file d'e-mails, `ICS_TOKEN`, `LINKUP_KEY`, `LINKUP_ACCOUNT_ID`, `META_VERIFY`, `META_PAGE_TOKEN`, `WA_TOKEN`, `WA_PHONE_ID`. Le code d'accès de la console n'est jamais écrit dans le dépôt ni affiché.

Les listes sensibles (inscrits, e-mails) sont publiées chiffrées (`admin-nl.enc`) : AES-GCM avec une clé enveloppée en RSA-OAEP (`tools/nl_pub.pem`). Seule la console, avec son code, peut les ouvrir.

Le déploiement des workers se fait dans le tableau de bord Cloudflare (pas automatique depuis GitHub) : le fichier du dépôt est la référence, à recopier dans Cloudflare après chaque changement.

## 6. E-mails et newsletter

| Flux | Outil | Déclencheur |
|---|---|---|
| Inscription à la lettre | TinyPages (compte « Thierry pour pickleballdujour ») | Page d'inscription ; tag « Pickleball du Jour » |
| Inscription au plan du bilan | TinyPages (compte « Thierry Garot ») | Page « Plan de progression » ; tags de niveau |
| Bienvenue + livret | Gmail | Tâche horaire |
| Lettre du dimanche (FR) | Brevo, liste « Lettre du dimanche » | Validation dans l'onglet Calendrier |
| Lettre EN et ES | Gmail | Tâche horaire, le dimanche |
| Plan sur 4 semaines | Gmail | Tâche horaire |
| E-mails aux clubs et organisateurs | Gmail | Tâches de campagne |

Le connecteur Gmail supprime les images hébergées : tout HTML passe par `tools/mail_gmail.py` (images en pièces jointes en ligne).

## 7. Tâches automatiques

La liste à jour, avec horaires, modèles et consommation, est dans la console, onglet **Coûts** (fichier `admin-couts.json`). Les principales :

- Conseil du jour (6 h 47), schémas préparés à l'avance, livret PDF.
- Bienvenue, désinscriptions, liste de la console, confirmations (toutes les heures).
- Plan de progression du bilan et synchro Brevo (toutes les heures).
- Abonnés anglais et espagnols (toutes les heures).
- Carte des clubs à l'étranger (3 fois par jour jusqu'au 31/12).
- Tournois repérés et contact des organisateurs (jours ouvrés), mise à jour hebdo des tournois (lundi).
- Article ciblé (mardi et vendredi), actus (lundi), point Search Console (lundi).
- Chiffres des pubs Facebook (chaque soir), vérification de la lettre (jeudi).

Règles communes à toutes les tâches : production directe sur `main` ; aucun e-mail, téléphone ni profil Facebook personnel dans le dépôt ; ne jamais réécrire à quelqu'un qui a répondu ou dit stop ; ne rien dépenser ; ne jamais toucher au titre et à la description de l'accueil avant le 29/12/2026, ni à `static/quiz.html`.

## 8. Dépendances et versions

| Élément | Version | Usage |
|---|---|---|
| Python | 3.13 | Build et scripts |
| Leaflet | 1.9.4 (copie locale `static/vendor/leaflet/`) | Cartes |
| OpenStreetMap | tuiles publiques | Fonds de carte |
| Playwright + Chromium | 1.63 | Schémas PNG, livret PDF, tests |
| cryptography | 50.0 | Exports chiffrés de la console |
| Pillow | 12.3 | Images de partage, vidéos |
| numpy | 2.5 | Atelier vidéo, musique |
| reportlab | 5.0 | PDF |
| sherpa-onnx | 1.12.40 | Voix des séances vidéo (Kokoro) |
| ffmpeg | système | Vidéos |

Le build lui-même n'utilise que la bibliothèque standard de Python. La liste exacte de la version en ligne (commit, date de build, versions détectées) est publiée à chaque build dans `/admin/versions.json`.

## 9. Coûts

Le détail à jour est dans la console, onglet **Coûts**. En résumé : hébergement, Cloudflare, GitHub, Gmail et Search Console gratuits ; noms de domaine chez Gandi (payés le 27/11/2026) ; TinyPages Pro sur le compte d'inscription après l'essai (16/12/2026) ; Brevo en gratuit tant que la liste reste sous 300 envois par jour ; publicités Facebook (le poste principal) ; abonnement Claude partagé avec les autres activités.

## 10. Points d'attention

- La boîte `contact@pickleballdujour.fr` (Gandi) n'est pas activée : configuration DNS à faire, ou résiliation.
- `content/contacts.py` contient des coordonnées publiques de clubs : à garder limité à ce que les clubs publient eux-mêmes.
- Le quota Claude a été atteint le 07/12 : trois tâches ont échoué. Les tâches horaires pèsent le plus (voir l'onglet Coûts).
- Le dépôt pèse plus de 250 Mo à cause des images et vidéos : éviter d'y ajouter de gros fichiers inutiles.
- Les workers Cloudflare se déploient à la main : vérifier que la version en ligne correspond au fichier du dépôt.

## 11. Comptes et accès

| Service | Compte |
|---|---|
| GitHub | tgarot559 |
| Cloudflare | thierry-garot-17 (workers) |
| Gandi | organisation GAROT |
| TinyPages | « Thierry Garot » et « Thierry pour pickleballdujour » |
| Brevo | compte de Thierry |
| Gmail | compte personnel de Thierry |
| Facebook | profil professionnel thierrygarot.pickleball, compte publicitaire 494101625535424 |
| YouTube | @thierrygarotfr |

Aucun mot de passe ni clé n'est écrit ici.
