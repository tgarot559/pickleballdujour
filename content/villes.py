"""Pages « Où jouer au pickleball à <ville> » générées à partir des données vérifiées de la carte
(content/clubs.py, content/profs.py, content/local_tourneys.py). Demande de Thierry du 05/12/2026.
Une ville n'est publiée que si au moins MIN_LIEUX lieux de la carte sont dans son rayon : jamais de page creuse.
(slug, nom affiché, « à <ville> » / « au <ville> », lat, lon, rayon en km, zoom de la carte, date de publication)"""
MIN_LIEUX = 3
VILLES = [
    ("paris", "Paris", "à Paris", 48.8566, 2.3522, 20, 11, "2099-01-01"),  # en attente du feu vert de Thierry
]
