# Centre de communication de préproduction

Le Worker sert la console à `/admin/communication-preview/` et le formulaire à `/signup.html`. La console appelle l’API du même Worker. Le formulaire accepte uniquement les adresses fictives en `@example.invalid`. La console utilise un jeton serveur `PREVIEW_TOKEN`, saisi dans le navigateur et conservé en mémoire.

## Recette locale

Depuis ce répertoire, avec Node 22 à jour et Wrangler installé :

```sh
node --test *.test.mjs
node prepare-assets.mjs
npx wrangler d1 execute DB --local --file schema.sql --config preview.toml
npx wrangler dev --config preview.toml --test-scheduled
```

Définir `PREVIEW_TOKEN` dans le fichier local ignoré `.dev.vars`, puis ouvrir l’adresse indiquée par Wrangler. Le job prépare les bienvenues éligibles et les éditions validées dont l’échéance est passée. Les éditions sont prévues le dimanche à 8 h 23, heure de Paris. Les messages restent en file à l’état `held`. La console permet également de déclencher la préparation et de consulter le journal.

Le bouton « Vérifier Brevo en lecture seule » appelle l’API Compte de Brevo. Utiliser le secret Cloudflare `BREVO_API_KEY` avec la permission Compte en lecture seule. La console affiche le résultat de la vérification. La réponse ne contient ni clé API ni données du compte.

## Déploiement de préproduction

Créer une base D1 dédiée au Worker `pickleballdujour-communication-preview`. Dans une copie locale ignorée `preview.remote.toml`, renseigner l’identifiant de cette base et activer l’URL Workers de préproduction. Appliquer `schema.sql` avec `wrangler d1 execute DB --remote --file schema.sql --config preview.remote.toml`. Configurer le secret `PREVIEW_TOKEN` dans Cloudflare avant la recette distante. Le modèle versionné ne contient aucun identifiant D1 distant, aucune route de domaine, ni aucun secret.

## Architecture
- Administration existante : accès au centre par l’onglet Messagerie.
- Gmail OAuth : échanges individuels, lecture et réponses. Aucun jeton dans le navigateur ou GitHub.
- Brevo : diffusion newsletter et bienvenue, avec expéditeur vérifié. Ne pas supposer que Gmail personnel est un expéditeur de campagne valide.
- Cloudflare D1 distinct en préproduction : abonnés, consentements, suppressions, file d'attente et journal.
- Conserver tools/lettre.py et les validations du calendrier existant.
- L'ancien formulaire TinyPages et les campagnes Facebook restent actifs jusqu'à validation.

## Séquence
1. Créer une base de test, appliquer schema.sql uniquement sur celle-ci.
2. Importer un échantillon fictif ; rapprocher ensuite l'export réel, y compris les désinscriptions, sans déclencher de bienvenue.
3. Vérifier les envois historiques : statut inconnu = aucun renvoi automatique.
4. Brancher Gmail OAuth et Brevo par secrets serveur, vérifier l'expéditeur et les limites.
5. Valider l’accès à l’administration de test, son API et son journal sur l’URL distante.
6. Comparer le formulaire isolé avec la lettre TinyPages sur téléphone et ordinateur.
7. Tester désinscription, rebonds, erreurs réseau, doublons, consentements et retour arrière.
8. Avant bascule, neutraliser de façon coordonnée l'ancien expéditeur, confirmer les destinataires et la validation de la lettre.
9. Déployer uniquement après accord explicite.

## Sécurité
Aucun envoi réel dans cette phase. Ne jamais coller de clés API dans le chat ou le dépôt.
Les états de livraison doivent provenir du prestataire, non d'une simple réponse HTTP de soumission.
Un résultat d'envoi ambigu exige rapprochement manuel avant toute relance.

Cloudflare Workers Builds utilise la branche `newsletter-autonome`, le chemin `newsletter-autonome`, `node prepare-assets.mjs` et `npx --yes wrangler@4.172.1 deploy --keep-vars`.
