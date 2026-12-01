"""Pages d'accueil régionales « Bienvenue aux joueurs de… » pour les visiteurs qui arrivent des groupes Facebook.
Chaque page : la carte centrée sur la région, les clubs de la région (liens vers leur point sur la carte), les guides pour débuter."""

# slug : (nom affiché, départements, (lat, lon, zoom), phrase d'accroche)
REGIONS = {
    "chatelaillon": ("Châtelaillon et La Rochelle", ["17"], (46.1, -1.05, 10), "Le site est né ici, entre Châtelaillon et La Rochelle : bienvenue chez vous !"),
    "nouvelle-aquitaine": ("Nouvelle-Aquitaine", ["16", "17", "19", "23", "24", "33", "40", "47", "64", "79", "86", "87"], (45.6, 0.2, 7), "De La Rochelle à Bordeaux, de Limoges à Pau : tous les clubs de Nouvelle-Aquitaine sur une carte."),
    "loire-atlantique": ("Loire-Atlantique", ["44"], (47.3, -1.65, 9), "Nantes, Saint-Nazaire, la côte : le pickleball en Loire-Atlantique."),
    "cote-d-azur": ("la Côte d'Azur", ["06", "83"], (43.6, 6.9, 9), "Nice, Cannes, Antibes, le Var : le pickleball au soleil."),
    "drome-ardeche": ("Drôme et Ardèche", ["26", "07"], (44.75, 4.7, 8), "Valence, Montélimar, Privas : le pickleball entre Drôme et Ardèche."),
    "toulouse": ("Toulouse et l'Occitanie", ["31", "81", "82", "32", "09", "11", "34", "30", "12", "46", "65", "66", "48"], (43.65, 1.9, 7), "Toulouse et toute l'Occitanie : clubs, cours et tournois."),
    "pyrenees": ("les Pyrénées", ["64", "65", "09", "66", "31", "11"], (43.15, 0.6, 8), "Pau, Tarbes, Perpignan et tout le piémont pyrénéen."),
    "ile-de-france": ("Paris et l'Île-de-France", ["75", "77", "78", "91", "92", "93", "94", "95"], (48.85, 2.35, 9), "Paris intra-muros et toute l'Île-de-France : où jouer, où progresser."),
    "grand-est-bourgogne": ("Bourgogne-Franche-Comté et Grand Est", ["21", "58", "71", "89", "25", "39", "70", "90", "08", "10", "51", "52", "54", "55", "57", "67", "68", "88"], (47.9, 5.4, 7), "Dijon, Besançon, Strasbourg, Reims, Nancy : le pickleball dans l'Est."),
}
