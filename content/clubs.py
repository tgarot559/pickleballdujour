"""Clubs de pickleball affichés sur la carte (en plus de content/profs.py).
Une entrée par club, vérifiée à la source du club lui-même (son site, sa page Ten'Up, HelloAsso ou fédération) :
(nom, "club" ou "cours", commune, département, lat, lon, détail FR, détail EN, lien public du club, source vérifiée, date de vérification)
JAMAIS d'adresse e-mail ni de téléphone personnel ici (dépôt public).
Clé anti-doublon : département + nom normalisé (minuscules, sans accents, sans « tc », « tennis club », « as », ponctuation)."""

CLUBS = [
]
