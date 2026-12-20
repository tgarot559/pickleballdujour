# Règles pour les IA qui interviennent sur pickleballdujour.fr

Lis ce fichier en entier avant chaque intervention. Il s'applique à toute IA (Claude, Muse…) qui modifie ce dépôt pour Thierry Garot, propriétaire du site. La documentation complète est dans `TECHNIQUE.md` (la « bible », aussi en ligne sur /admin/bible/).

## Comment publier

- Le site est statique : `python3 build.py` génère `docs/` (servi par GitHub Pages). Les contenus sont dans `content/*.py`, les fichiers copiés à la racine dans `static/root/`.
- Production directe sur `main`, sans branche ni pull request (choix de Thierry).
- Toujours dans cet ordre, pour ne jamais écraser le travail d'une autre IA ou d'une tâche automatique :
  1. `git pull --rebase -X theirs origin main` avant de commencer ;
  2. tes modifications, puis `python3 build.py` sans erreur ;
  3. `git add -A && git commit -m "<ce que tu as fait, en français>"` ;
  4. `git pull --rebase -X theirs origin main`, puis `python3 build.py` à nouveau, `git add -A`, commit « Rebuild » s'il y a des changements ;
  5. `git push origin main`.
- En cas de conflit sur des fichiers de `docs/` (générés) : `git rebase --skip` puis rebuild. Ne résous jamais un conflit en supprimant le travail de l'autre sur `content/` ou `static/`.
- Signe tes commits avec ton propre nom (par exemple `git -c user.name=Muse -c user.email=noreply@pickleballdujour.fr commit …`) pour que Thierry sache qui a fait quoi.

## Ce qu'on ne touche jamais

- Le titre et la description de la page d'accueil (gelés jusqu'au 29/12/2026).
- `static/quiz.html` et la page `/progresser/` sans l'accord de Thierry.
- `.github/workflows/conseil-du-jour.yml` et `tools/publier_conseil.py` (publication automatique du conseil du jour chaque matin).
- Le code de la console, les clés, jetons et secrets : jamais dans le dépôt, jamais dans un message. Les fichiers `admin-nl.enc` et `admin-nl.key` sont chiffrés : ne les modifie pas à la main.
- Aucune adresse e-mail, aucun numéro de téléphone de particulier ni aucune URL de profil Facebook personnel dans le dépôt (il est public).
- Le code promo des abonnés n'apparaît sur aucune page publique (il est réservé à la lettre du dimanche).
- Un seul lien sortant vers Pickle Master, dans le pied de page partenaires, plus la page /partenaires/ ; tout lien commercial porte `rel="sponsored"`.

## Ce qu'on ne fait jamais sans l'accord explicite de Thierry

- Dépenser de l'argent, souscrire un abonnement, saisir des coordonnées bancaires.
- Envoyer un e-mail, publier sur un réseau social, répondre à quelqu'un à sa place.
- Écrire à un club ou à une personne qui a déjà répondu ou qui a dit « stop ».
- Modifier, désactiver ou créer une tâche programmée.

## Écriture

- Français naturel, ton humain d'un joueur régulier, phrases simples, vouvoiement des lecteurs.
- Pas de tirets cadratins, pas de formules creuses, aucun chiffre, fait ou anecdote inventé.
- Tout fait de règles ou de dimensions est vérifié (cuisine 2,13 m ; filet 86 cm au centre, 91 cm aux poteaux ; une raquette de pickleball n'a pas de cordage).
- Les versions anglaise et espagnole suivent le français.

## Données personnelles

La liste des abonnés et les messages restent dans la console et chez les prestataires (TinyPages, Brevo). Une IA n'en a pas besoin pour intervenir sur le site et ne doit ni les copier ni les transmettre.
