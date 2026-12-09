# Formulaire de la lettre du dimanche

Ce dossier déploie le Worker d’inscription sur lettre.pickleballdujour.fr, avec la base D1 dédiée aux demandes en attente.

- INTAKE_ENABLED=false ferme le formulaire.
- INTAKE_ENABLED=test accepte uniquement les adresses de recette en @example.invalid.
- INTAKE_ENABLED=true ouvre les demandes. Aucun e-mail ne part depuis ce Worker.

Avant l’ouverture, vérifier Turnstile, l’apparition d’une demande de recette dans D1 et son retrait par le lien privé. Le retrait doit supprimer la demande. Les demandes abandonnées expirent au bout de 30 jours.
