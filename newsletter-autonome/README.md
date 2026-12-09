# Centre de communication — phase 1
Branche isolée, aucun déploiement. Identité provisoire : thierrygarot1@gmail.com.
Le programme de progression, les pages et les tâches existantes restent inchangés.

## Architecture
- Administration existante : futur onglet messagerie, sans refonte.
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
5. Intégrer l'administration avec authentification serveur, CSRF, contrôle d'accès, audit et limitation de débit.
6. Reproduire la page TinyPages après obtention de la référence visuelle.
7. Tester désinscription, rebonds, erreurs réseau, doublons, consentements et retour arrière.
8. Avant bascule, neutraliser de façon coordonnée l'ancien expéditeur, confirmer les destinataires et la validation de la lettre.
9. Déployer uniquement après accord explicite.

## Sécurité
Aucun envoi réel dans cette phase. Ne jamais coller de clés API dans le chat ou le dépôt.
Les états de livraison doivent provenir du prestataire, non d'une simple réponse HTTP de soumission.
Un résultat d'envoi ambigu exige rapprochement manuel avant toute relance.
