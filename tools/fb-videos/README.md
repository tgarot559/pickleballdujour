# Vidéos et visuels Facebook de Thierry (Pickleball du Jour)

Direction artistique validée par Thierry le 03/12/2026 : fond blanc, bande crème en bas, titres Montserrat ExtraBold bleu marine #1e3a5f puis orange #f97316, mots qui apparaissent un par un avec un flou, terrain bleu à bordure verte qui monte du bas, joueur vu de dessus en maillot orange n° 7, bandeaux bleu marine en bas, fin avec la photo de profil Facebook de Thierry (photo.jpg) et « Par Thierry, joueur de pickleball » (jamais son nom de famille).

- `videos.js` : une entrée par vidéo (accroche, scènes, joueurs, balle, verdicts, miniature). Coordonnées en mètres : x de -3,05 à 3,05, y = 0 au fond adverse, 13,41 à notre fond ; filet 6,705 ; cuisines 4,575 et 8,835.
- `python3 r2.py shots <id> 1.5 4.2` : images de contrôle ; `python3 r2.py video <id>` : vidéo 1080x1920 ; `python3 r2.py thumb <id>` : miniature. Sorties dans `out/` (non versionné).
- `card.html?k=<étiquette>&t=<titre html>` : visuel carré 1080x1080 pour une publication texte.
- `fest.html?v=noel|an` : vidéos des fêtes.

Chaque règle est vérifiée avec la grille du skill formateur-pickleball-verif avant publication.
