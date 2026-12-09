"""Pays des fiches. Le champ « dep » des clubs et tournois est un numéro de département français,
ou, à l'étranger, un code pays (« BE », « CH », « LU », « ES ») éventuellement suivi d'un tiret et de la province (« BE-Hainaut »)."""
NOMS = {
    "FR": {"fr": "France", "en": "France", "es": "Francia"},
    "BE": {"fr": "Belgique", "en": "Belgium", "es": "Bélgica"},
    "CH": {"fr": "Suisse", "en": "Switzerland", "es": "Suiza"},
    "LU": {"fr": "Luxembourg", "en": "Luxembourg", "es": "Luxemburgo"},
    "ES": {"fr": "Espagne", "en": "Spain", "es": "España"},
}
# centre et zoom de la vue de chaque pays sur la carte
VUE = {"FR": (46.6, 2.4, 5), "BE": (50.6, 4.6, 8), "CH": (46.8, 8.2, 8), "LU": (49.77, 6.1, 10), "ES": (40.2, -3.7, 6)}


def pays(dep):
    d = str(dep or "").strip().upper()
    c = d[:2]
    return c if c in NOMS and c != "FR" and (len(d) == 2 or d[2] in "-_ ") else "FR"


def est_france(dep):
    return pays(dep) == "FR"
