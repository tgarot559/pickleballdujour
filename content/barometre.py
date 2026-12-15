"""Baromètre du pickleball français (phase 5, 15/12/2026).
Chiffres officiels : uniquement avec leur source et leur date. Données Pickleball du Jour : calculées à chaque build
à partir de la carte (mapview.points). Historique : un relevé par mois, ajouté automatiquement dans barometre_historique.json."""

OFFICIELS = [
    {"chiffre": "Délégation officielle", "texte": "L'État a confié la délégation du pickleball à la Fédération Française de Tennis (FFT).",
     "source": "Communiqué de la FFT du 02/01/2026, relayé par SportBusiness.Club", "url": "https://www.sportbusiness.club/?p=190169", "date": "2026-01-02", "nature": "officiel"},
    {"chiffre": "≈ 30 000", "texte": "pratiquants en France, dont environ 3 500 licenciés, près de la moitié étant des femmes.",
     "source": "Communiqué de la FFT du 02/01/2026, relayé par SportBusiness.Club", "url": "https://www.sportbusiness.club/?p=190169", "date": "2026-01-02", "nature": "estimation fédérale"},
    {"chiffre": "14 %", "texte": "des clubs FFT proposent du pickleball, et 36 % envisagent de s'y mettre dans les prochaines années.",
     "source": "Étude FFT-CDES sur la filière tennis, padel et pickleball (2025), relayée par Padel Magazine", "url": "https://padel-magazine.co.uk/tennis-padel-pickleball-la-filiere-fft-pese-15-milliard-deuros-et-renforce-son-ancrage-territorial/", "date": "2025-11-01", "nature": "étude"},
]

# Départements -> régions administratives (2016)
REGIONS_ADM = {
    "Auvergne-Rhône-Alpes": "01 03 07 15 26 38 42 43 63 69 73 74",
    "Bourgogne-Franche-Comté": "21 25 39 58 70 71 89 90",
    "Bretagne": "22 29 35 56",
    "Centre-Val de Loire": "18 28 36 37 41 45",
    "Corse": "2A 2B 20",
    "Grand Est": "08 10 51 52 54 55 57 67 68 88",
    "Hauts-de-France": "02 59 60 62 80",
    "Île-de-France": "75 77 78 91 92 93 94 95",
    "Normandie": "14 27 50 61 76",
    "Nouvelle-Aquitaine": "16 17 19 23 24 33 40 47 64 79 86 87",
    "Occitanie": "09 11 12 30 31 32 34 46 48 65 66 81 82",
    "Pays de la Loire": "44 49 53 72 85",
    "Provence-Alpes-Côte d'Azur": "04 05 06 13 83 84",
    "Outre-mer": "971 972 973 974 976",
}
DEP_REGION = {d: r for r, ds in REGIONS_ADM.items() for d in ds.split()}
