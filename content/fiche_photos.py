"""Photos envoyées par les clubs, profs et boutiques eux-mêmes, affichées sur leur fiche et sur la carte.
Clé : le nom exact de la fiche (comme dans profs.py, clubs.py ou boutiques.py).
Valeur : (fichier dans static/img/fiches/, crédit affiché sur la page Crédits photos).
Photo à 900 px de large maximum, JPEG ; uniquement avec l'accord écrit de l'expéditeur (réponse à l'e-mail de fiche)."""

FICHE_PHOTOS = {
    # "Anizy Sports Loisirs": ("anizy.jpg", "Anizy Sports Loisirs"),
}


def ph(name):
    v = FICHE_PHOTOS.get(name)
    return v[0] if v else ""
