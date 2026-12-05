"""Plan de progression sur 4 semaines, envoyé après le bilan de niveau (/progresser/).
Demande de Thierry du 05/12/2026 (« assure-toi de l'hyper qualité ») : chaque semaine repose sur un conseil
déjà publié et vérifié (content/tips_fr.py) ; seuls l'accroche et le repère de la semaine sont propres au plan.
Envoi : tâche programmée « Pickleball du Jour · plan de progression du bilan », seulement après validation par Thierry.
"""
# Étiquettes TinyPages posées par le bouton du bilan (lien d'inscription ?tagIds=...)
TAGS = {
    "Découverte": "c8acc2b5-592c-45eb-9766-e3a450311803",
    "Initié": "422044e1-d531-472c-866f-2711ec0b0302",
    "Confirmé": "40b5cd6d-4ccc-44a6-a9d0-219171359fab",
    "Avancé": "7a3cbac4-9569-4503-baf5-e2e01b59dbaf",
}

# niveau -> 4 semaines : (slug du conseil, accroche de la semaine, repère pour savoir que c'est acquis)
PLAN = {
    "Découverte": [
        ("score-annonce",
         "Cette semaine, on commence par ce qui met tout le monde à l'aise sur un terrain : savoir où l'on en est. Annoncer le score à voix haute, c'est aussi savoir de quel côté servir sans réfléchir.",
         "C'est acquis quand vous annoncez les trois chiffres avant chaque service, sans vous tromper, pendant toute une partie."),
        ("service-profond",
         "Deuxième semaine : le service. Pas besoin de le frapper fort pour gêner l'adversaire. Un service long et régulier vaut bien plus qu'un service puissant qui part une fois sur deux.",
         "C'est acquis quand presque tous vos services passent, et que la plupart finissent au-delà de la serviette posée à un mètre de la ligne de fond."),
        ("pieds-cuisine",
         "Troisième semaine : la cuisine, cette zone devant le filet qui surprend tous les débutants. La règle la plus piégeuse n'est pas d'y entrer, c'est d'y tomber par élan après une volée.",
         "C'est acquis quand vous vous arrêtez net après chaque volée, pieds immobiles et hors de la cuisine, avant le coup suivant."),
        ("raquette-haute",
         "Dernière semaine : une habitude qui change tout au filet. Une raquette déjà prête devant vous, c'est une balle de plus renvoyée à chaque échange rapide.",
         "C'est acquis quand, entre deux coups, votre raquette revient d'elle-même devant la poitrine sans que vous y pensiez."),
    ],
    "Initié": [
        ("retour-et-monter",
         "Cette semaine, le geste qui fait passer un cap : après votre retour de service, montez à la cuisine. C'est là que se gagnent la plupart des points en double.",
         "C'est acquis quand, après chaque retour, vous êtes à la ligne de cuisine avant que la balle repasse le filet."),
        ("troisieme-coup-drop",
         "Deuxième semaine : le troisième coup. Quand vous servez, vos adversaires sont déjà au filet. Le drop vous laisse le temps de les rejoindre.",
         "C'est acquis quand vos drops retombent dans la cuisine adverse assez souvent pour monter avec votre partenaire sans être attaqués."),
        ("communiquer-double",
         "Troisième semaine : la parole. En double, beaucoup de points se perdent entre les deux joueurs, sur une balle que personne n'a appelée.",
         "C'est acquis quand chaque balle du milieu est annoncée, et qu'aucune ne passe plus entre vous deux sans qu'un joueur l'ait prise."),
        ("partenaire-ensemble",
         "Dernière semaine : bouger à deux. Un trou entre les partenaires, c'est un point offert. Imaginez que vous êtes attachés l'un à l'autre.",
         "C'est acquis quand vous restez côte à côte pendant tout un set, jamais l'un devant l'autre, en bouchant le centre dès que votre partenaire est tiré sur le côté."),
    ],
    "Confirmé": [
        ("patience-dink",
         "Cette semaine, la patience au filet. À votre niveau, les échanges de dinks se gagnent rarement sur un coup génial, plus souvent sur la faute de celui qui s'impatiente.",
         "C'est acquis quand vos dinks restent bas dans la cuisine et que vous attendez la balle trop haute pour attaquer, au lieu de forcer."),
        ("revers-dink",
         "Deuxième semaine : où dinker. Viser le revers de l'adversaire rend la patience plus payante : repérez dès l'échauffement qui est droitier et qui est gaucher.",
         "C'est acquis quand la majorité de vos dinks partent vers le revers adverse sans perdre en régularité."),
        ("reset",
         "Troisième semaine : le reset. Sous pression, le réflexe est de frapper fort. Le bon coup est souvent l'inverse : une balle douce qui retombe dans la cuisine et remet le point à zéro.",
         "C'est acquis quand, face à une balle rapide dans la zone de transition, vous renvoyez une balle courte plutôt qu'une contre-attaque."),
        ("speed-up",
         "Dernière semaine : savoir accélérer. Après la patience, le bon moment pour attaquer, c'est la balle trop haute, pas l'impatience.",
         "C'est acquis quand vous n'accélérez plus que les balles qui arrivent à hauteur de hanche ou plus haut, jamais une balle basse."),
    ],
    "Avancé": [
        ("zone-transition-arret",
         "Cette semaine, la zone de transition. À votre niveau, c'est là que les points s'emballent. S'arrêter au bon moment vaut mieux qu'arriver vite.",
         "C'est acquis quand vous marquez un arrêt, appuis écartés, à chaque frappe de l'adversaire pendant votre montée."),
        ("bloquer-acceleration",
         "Deuxième semaine : défendre les accélérations. Un bloc court et bien placé neutralise une attaque mieux qu'une contre-attaque risquée.",
         "C'est acquis quand vous bloquez au moins 12 accélérations sur 20 dans la cuisine adverse, raquette haute avant le coup."),
        ("stacking-double",
         "Troisième semaine : le stacking. Garder chacun son côté préféré permet de jouer le plus souvent possible avec son meilleur coup.",
         "C'est acquis quand vous jouez un match entier en stacking sans aucune faute de position (bon serveur, bonne case, bon receveur)."),
        ("ernes",
         "Dernière semaine : l'erne, le coup qui surprend. Il se prépare, il se tente rarement, et il respecte une règle stricte autour de la cuisine.",
         "C'est acquis quand vous savez reconnaître la balle qui permet l'erne, et que vous le jouez sans jamais toucher la cuisine ni sa ligne."),
    ],
}

VALIDE = False  # passe à True quand Thierry a relu les 16 e-mails (aperçus : /admin/plan/)
