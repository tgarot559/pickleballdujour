"""Conseils et lettres écrits à l'avance, visibles et corrigeables dans la console admin (onglet Calendrier).

QUEUE : un conseil par jour, publié le matin même par la tâche « nouveau conseil quotidien »
(qui applique d'abord les corrections saisies dans la console), puis retiré d'ici.
Chaque entrée : date ISO, fr = (slug, catégorie, titre, résumé, corps HTML, exercice),
en = même chose en anglais.

LETTRES : la lettre du dimanche. Elle ne part que si Thierry l'a validée dans la console.
objet et accroche sont modifiables ; les conseils (les 5 derniers publiés), l'avantage lecteurs
et les tournois sont ajoutés automatiquement au moment de l'envoi.
"""

QUEUE = [
    {
        "date": "2026-12-07",
        "fr": (
            "tournoi-poules-tableau",
            "Compétition",
            "Poules puis tableau : jouez chaque point de poule",
            "Dans beaucoup de tournois, les poules décident de votre place dans le tableau. Chaque point marqué ou perdu peut compter.",
            "<p>Un format courant consiste à jouer d'abord des poules, puis un tableau à élimination pour les mieux classés. En cas d'égalité de victoires, le classement de la poule se fait souvent au résultat du match entre les équipes à égalité, puis à la différence de points. Un match perdu 11-9 ne vaut donc pas un match perdu 11-2. Regardez sur la fiche du tournoi comment les égalités sont départagées.</p><p>Concrètement, ne lâchez jamais un match de poule, même mal engagé : revenir de 3-10 à 9-11 peut vous qualifier. Et quand vous menez largement, restez concentrés jusqu'au dernier point. Une fois dans le tableau, en revanche, seule la victoire compte : jouez le score, pas l'écart.</p>",
            "Lors de votre prochaine séance, jouez trois matchs à 11 points et notez le score exact de chacun. À la fin, calculez votre différence de points totale. Refaites l'exercice la semaine suivante avec le même partenaire. Objectif : améliorer votre différence d'au moins 4 points.",
        ),
        "en": (
            "tournament-pools-bracket",
            "Competition",
            "Pool play then bracket: play every pool point",
            "In many tournaments, pool results decide your place in the bracket. Every point won or lost can count.",
            "<p>A common format is pool play first, then an elimination bracket for the top finishers. When teams have the same number of wins, the pool ranking is often decided by their head-to-head result, then by point differential. A game lost 11-9 is not worth the same as a game lost 11-2. Check the tournament page to see how ties are broken.</p><p>In practice, never give up on a pool game, even when it is going badly: coming back from 3-10 to 9-11 may get you through. And when you lead by a lot, stay focused until the last point. Once you are in the bracket, only winning matters: play the score, not the margin.</p>",
            "At your next session, play three games to 11 and note the exact score of each. At the end, work out your total point differential. Repeat the next week with the same partner. Goal: improve your differential by at least 4 points.",
        ),
    },
    {
        "date": "2026-12-08",
        "fr": (
            "contre-attaque-filet",
            "Avancé",
            "Au filet, contre-attaquez devant vous",
            "Quand les échanges s'accélèrent au filet, la contre-attaque gagnante se joue devant le corps, avec un geste très court.",
            "<p>Dans un échange rapide entre quatre joueurs au filet, celui qui gagne est souvent celui qui frappe la balle le plus tôt. Si vous laissez la balle arriver à hauteur de votre corps, vous ne pouvez que défendre. Tendez la raquette vers l'avant pour la prendre devant vous, à hauteur de poitrine ou plus haut.</p><p>Le geste est un petit coup sec, comme une poussée, sans armer. Visez les pieds ou la hanche de l'adversaire côté raquette, là où il est le plus gêné. Si la balle arrive sous la hauteur du filet, ne contre-attaquez pas : bloquez ou remettez-la dans la cuisine.</p>",
            "Face à un partenaire au filet, échangez des volées rapides à hauteur de poitrine pendant 30 secondes, en cherchant à prendre la balle devant vous. Faites 5 séries. Comptez les échanges où vous tenez 30 secondes sans faute. Objectif : 3 sur 5.",
        ),
        "en": (
            "counter-attack-net",
            "Advanced",
            "At the net, counter-attack in front of you",
            "When rallies speed up at the net, the winning counter is played in front of your body, with a very short motion.",
            "<p>In a fast exchange between four players at the net, the winner is often the one who contacts the ball earliest. If you let the ball come level with your body, you can only defend. Reach forward with the paddle to take it out in front, at chest height or higher.</p><p>The motion is a short, firm punch, with no backswing. Aim at your opponent's feet or paddle-side hip, where they are most uncomfortable. If the ball comes below net height, do not counter: block it or reset it into the kitchen.</p>",
            "With a partner at the net, trade fast volleys at chest height for 30 seconds, trying to take the ball in front of you. Do 5 sets. Count the sets where you last 30 seconds without an error. Goal: 3 out of 5.",
        ),
    },
    {
        "date": "2026-12-09",
        "fr": (
            "varier-rythme-dink",
            "Avancé",
            "Variez le rythme de vos dinks",
            "Des dinks tous identiques laissent l'adversaire s'installer. Changer de hauteur, de longueur et de tempo crée l'erreur ou la balle haute.",
            "<p>Un adversaire qui reçoit dix fois la même balle finit par trouver son rythme. Pour le déranger, jouez avec trois choses : la longueur (un dink juste derrière le filet, puis un dink au fond de la cuisine), la direction (diagonale, puis au milieu) et le tempo (une balle prise tôt, en demi-volée, puis une balle laissée monter).</p><p>Ne changez pas tout à chaque coup. Installez un rythme sur trois ou quatre dinks, puis cassez-le une fois. C'est souvent sur ce changement que l'adversaire remonte une balle un peu trop haute, celle que vous attendiez pour attaquer.</p>",
            "Jouez 3 séries de 20 dinks avec un partenaire : 3 dinks identiques, puis un dink différent (plus court, plus long ou pris plus tôt), et ainsi de suite. Comptez les fautes de votre côté. Objectif : 3 fautes au maximum par série.",
        ),
        "en": (
            "vary-dink-rhythm",
            "Advanced",
            "Vary the rhythm of your dinks",
            "Identical dinks let your opponent settle in. Changing height, depth and tempo creates errors or a high ball.",
            "<p>An opponent who gets the same ball ten times will find their rhythm. To unsettle them, play with three things: depth (a dink just over the net, then one to the back of the kitchen), direction (cross-court, then down the middle) and tempo (a ball taken early as a half-volley, then one you let rise).</p><p>Don't change everything on every shot. Set a rhythm over three or four dinks, then break it once. That change is often when your opponent pops up a ball slightly too high, the one you were waiting to attack.</p>",
            "Play 3 sets of 20 dinks with a partner: 3 identical dinks, then one different (shorter, deeper or taken earlier), and so on. Count the errors on your side. Goal: 3 errors at most per set.",
        ),
    },
    {
        "date": "2026-12-10",
        "fr": (
            "service-position-pieds",
            "Règles",
            "Au service, où mettre les pieds",
            "Au moment de frapper le service, vos pieds doivent être derrière la ligne de fond et dans le bon couloir. Une faute de pied coûte le service.",
            "<p>Au moment où la raquette touche la balle, au moins un pied doit toucher le sol derrière la ligne de fond, et aucun pied ne doit toucher la ligne de fond ni le terrain. Vos pieds doivent aussi rester entre le prolongement imaginaire de la ligne centrale et celui de la ligne de côté, du côté où vous servez.</p><p>Le piège fréquent, c'est de poser le pied sur la ligne en avançant pendant le geste. Placez-vous une demi-semelle derrière la ligne avant de servir, et gardez les pieds immobiles jusqu'à la frappe. Vous pouvez avancer juste après, mais attention, en double, votre partenaire et vous devez de toute façon laisser rebondir le retour.</p>",
            "Servez 20 balles en demandant à quelqu'un de regarder uniquement vos pieds au moment de la frappe. Comptez les services sans faute de pied et qui tombent dans la bonne zone de service. Objectif : 20 sur 20 pour les pieds, 16 sur 20 dans la zone.",
        ),
        "en": (
            "serve-foot-position",
            "Rules",
            "On the serve, where to put your feet",
            "When you strike the serve, your feet must be behind the baseline and within the right area. A foot fault costs you the serve.",
            "<p>At the moment the paddle contacts the ball, at least one foot must be on the ground behind the baseline, and neither foot may touch the baseline or the court. Your feet must also stay between the imaginary extensions of the centerline and the sideline, on the side you are serving from.</p><p>The common trap is stepping onto the line as you move into the stroke. Stand half a shoe behind the line before serving and keep your feet still until contact. You can move forward right after, but remember that in doubles you and your partner must let the return bounce anyway.</p>",
            "Serve 20 balls while someone watches only your feet at contact. Count the serves with no foot fault that land in the correct box. Goal: 20 out of 20 for the feet, 16 out of 20 in the box.",
        ),
    },
    {
        "date": "2026-12-11",
        "fr": (
            "simple-replacement",
            "Simple",
            "En simple, replacez-vous après chaque coup",
            "En simple, vous couvrez seul tout le terrain. Après chaque frappe, revenez vers le milieu de la zone où la balle adverse peut arriver.",
            "<p>En double, votre partenaire couvre la moitié du terrain. En simple, personne ne le fait à votre place. Après un coup joué près d'une ligne de côté, rester sur place laisse tout l'autre côté ouvert. Le réflexe à prendre : frapper, puis revenir aussitôt de deux ou trois pas.</p><p>Ne revenez pas forcément au centre exact du terrain. Placez-vous au milieu des retours possibles : si vous avez joué le long de la ligne, l'adversaire a plus d'angle vers la diagonale, alors décalez-vous légèrement de ce côté. Puis arrêtez-vous, pieds écartés, au moment où il frappe.</p>",
            "Jouez des échanges en simple, sur tout le terrain, avec un partenaire. Après chaque coup, revenez toucher du pied un plot posé au centre de votre ligne de fond avant la frappe adverse. Faites 5 séries de 10 coups. Objectif : toucher le plot à chaque coup sur 3 séries.",
        ),
        "en": (
            "singles-recovery",
            "Singles",
            "In singles, recover after every shot",
            "In singles, you cover the whole court on your own. After each shot, move back to the middle of where your opponent's ball can go.",
            "<p>In doubles, your partner covers half the court. In singles, nobody does it for you. After a shot near a sideline, staying where you are leaves the other side wide open. The habit to build: hit, then immediately take two or three steps back toward the middle.</p><p>Don't necessarily go back to the exact center of the court. Stand in the middle of the possible returns: if you played down the line, your opponent has more angle cross-court, so shift slightly that way. Then stop, feet apart, as they hit.</p>",
            "Rally singles on the full court with a partner. After each shot, go back and touch a cone placed at the middle of your baseline with your foot before your partner hits. Do 5 sets of 10 shots. Goal: touch the cone on every shot in 3 sets.",
        ),
    },
    {
        "date": "2026-12-12",
        "fr": (
            "dupr-progresser",
            "Compétition",
            "Faire monter son DUPR : jouez des matchs serrés",
            "Le DUPR tient compte du score des matchs, pas seulement de la victoire. Pour le faire monter, cherchez des matchs où vous êtes poussé.",
            "<p>Le DUPR est un système de niveau utilisé dans de nombreux clubs et tournois. Il se calcule à partir des résultats de matchs enregistrés, en tenant compte du score et du niveau des adversaires. Gagner largement contre des joueurs bien plus faibles le fait peu bouger. Perdre de peu contre plus fort peut au contraire être une bonne nouvelle.</p><p>Pour progresser vraiment, et pas seulement sur le papier, jouez régulièrement contre des joueurs de votre niveau ou un peu au-dessus, en matchs complets. Après chaque match, notez les trois points perdus qui vous ont le plus coûté et le coup en cause. C'est cette liste, semaine après semaine, qui dit quoi travailler.</p>",
            "Pendant deux semaines, jouez au moins trois matchs contre des joueurs un peu plus forts que vous. Après chaque match, notez les trois points perdus les plus coûteux et le coup en cause. Objectif : repérer le coup qui revient le plus souvent et lui consacrer votre prochaine séance.",
        ),
        "en": (
            "improve-dupr",
            "Competition",
            "Raising your DUPR: play close matches",
            "DUPR takes the score of your matches into account, not just whether you won. To raise it, look for matches where you are pushed.",
            "<p>DUPR is a rating system used by many clubs and tournaments. It is calculated from recorded match results, taking into account the score and the level of your opponents. Beating much weaker players by a lot barely moves it. Losing narrowly to stronger players can actually be good news.</p><p>To really improve, not just on paper, play regularly against players at your level or slightly above, in full games. After each match, write down the three lost points that hurt most and the shot involved. That list, week after week, tells you what to work on.</p>",
            "For two weeks, play at least three matches against players slightly stronger than you. After each match, write down the three most costly lost points and the shot involved. Goal: spot the shot that comes up most often and devote your next session to it.",
        ),
    },
    {
        "date": "2026-12-13",
        "fr": (
            "routine-apres-faute",
            "Mental",
            "Après une faute, une routine de cinq secondes",
            "Une faute ne coûte qu'un point, sauf si elle vous suit au point suivant. Une petite routine fixe aide à repartir à zéro.",
            "<p>Après une balle ratée, beaucoup de joueurs rejouent le point dans leur tête pendant le suivant. C'est souvent là que les fautes s'enchaînent. Une routine courte, toujours la même, permet de couper : se retourner, souffler une fois lentement, regarder sa raquette, puis revenir en position.</p><p>Choisissez aussi une seule consigne pour le point suivant, simple et positive : « balle au fond », « raquette haute », « dink au milieu ». Pas trois consignes, une seule. En double, un regard ou un mot à votre partenaire fait partie de la routine : vous repartez ensemble.</p>",
            "Pendant votre prochain match, appliquez la routine après chaque faute directe (se retourner, souffler, une consigne). Notez combien de fois vous avez fait deux fautes d'affilée. Comparez avec un match joué sans routine. Objectif : deux fois moins de fautes enchaînées.",
        ),
        "en": (
            "routine-after-error",
            "Mental",
            "After an error, a five-second routine",
            "An error only costs one point, unless it follows you into the next one. A short, fixed routine helps you start fresh.",
            "<p>After a missed ball, many players replay the point in their head during the next one. That is often when errors pile up. A short routine, always the same, breaks the chain: turn around, breathe out slowly once, look at your paddle, then get back into position.</p><p>Also pick a single cue for the next point, simple and positive: \"deep ball\", \"paddle up\", \"dink to the middle\". Not three cues, just one. In doubles, a look or a word to your partner is part of the routine: you start again together.</p>",
            "During your next match, use the routine after every unforced error (turn around, breathe, one cue). Note how many times you made two errors in a row. Compare with a match played without the routine. Goal: half as many back-to-back errors.",
        ),
    },
    {
        "date": "2026-12-14",
        "fr": (
            "poach-double",
            "Avancé",
            "En double, le poach : traversez sur la bonne balle",
            "Le poach consiste à traverser au filet pour volleyer une balle destinée à votre partenaire. Sur la bonne balle, il surprend. Mal préparé, il ouvre un trou.",
            "<p>Quand vous êtes tous les deux à la cuisine, une balle jouée en diagonale vers votre partenaire passe parfois devant vous, à portée de raquette. Si elle arrive au-dessus de la hauteur du filet, vous pouvez traverser et la volleyer vers le bas, au milieu ou dans les pieds de l'adversaire le plus proche. C'est le poach. Il prend l'adversaire de vitesse, parce qu'il attendait la réponse de votre partenaire.</p><p>Ne partez pas sur une balle basse : si vous devez la remonter, la surprise ne sert à rien et votre côté reste ouvert. Partez au moment où l'adversaire s'engage dans sa frappe, pas avant, sinon il vous voit venir et joue le long de la ligne que vous venez de quitter. Mettez-vous d'accord avant le point : quand vous traversez, votre partenaire glisse de l'autre côté pour couvrir votre place.</p>",
            "À trois joueurs : votre partenaire dinke en diagonale avec un joueur d'en face, vous êtes à la cuisine à côté de lui. Toutes les 4 ou 5 balles, le joueur d'en face remonte volontairement un dink un peu haut. Traversez et volleyez-le vers le bas, au milieu. Sur 20 balles hautes, comptez les volées qui retombent dans le terrain adverse. Objectif : 12 sur 20, avec votre partenaire qui change de côté à chaque fois.",
        ),
        "en": (
            "doubles-poach",
            "Advanced",
            "In doubles, the poach: cross over on the right ball",
            "Poaching means crossing at the net to volley a ball meant for your partner. On the right ball it catches opponents off guard. Badly prepared, it leaves a hole.",
            "<p>When you are both at the kitchen, a cross-court ball played toward your partner sometimes passes in front of you, within reach of your paddle. If it arrives above net height, you can cross over and volley it down, to the middle or at the feet of the nearest opponent. That is a poach. It beats your opponent for time, because they were expecting your partner's reply.</p><p>Don't go on a low ball: if you have to lift it, the surprise is wasted and your side is still open. Leave as your opponent commits to their shot, not before, otherwise they see you coming and play down the line you just left. Agree on it before the point: when you cross, your partner slides over to cover your spot.</p>",
            "With three players: your partner dinks cross-court with a player on the other side, and you stand at the kitchen next to your partner. Every 4 or 5 balls, the opposing player deliberately pops a dink up a little. Cross over and volley it down, to the middle. Out of 20 high balls, count the volleys that land in the opponents' court. Goal: 12 out of 20, with your partner switching sides every time.",
        ),
    },
    {
        "date": "2026-12-15",
        "fr": (
            'tour-de-poteau',
            'Avancé',
            'Le tour de poteau : quand la balle contourne le filet',
            "Une balle n'est pas obligée de passer au-dessus du filet. Sur un dink très croisé qui vous sort du terrain, vous pouvez la renvoyer à côté du poteau.",
            "<p>Le règlement l'autorise : quand la balle a rebondi dans votre terrain puis en est sortie par le côté, vous pouvez la renvoyer en la faisant passer à côté du poteau du filet, même plus bas que le haut du filet. Elle doit simplement retomber dans le terrain adverse. Les joueurs appellent ce coup l'ATP, pour « around the post ». Il apparaît quand l'adversaire joue un dink très croisé qui vous emmène loin à l'extérieur de la ligne de côté.</p><p>Laissez la balle rebondir et s'éloigner, suivez-la en restant derrière elle, puis frappez-la à plat, presque parallèle au filet, en coup droit ou en revers. Visez bas, dans le terrain adverse. Ne touchez ni le poteau ni le filet pendant l'échange. Si la balle ne vous a pas assez sorti du terrain, ne forcez pas : un dink de retour en diagonale reste le choix le plus sûr.</p>",
            "Avec un partenaire placé à la cuisine en face, en diagonale : il vous envoie 20 dinks très croisés et courts, qui sortent par la ligne de côté après le rebond. Allez les chercher à l'extérieur du terrain et renvoyez-les à côté du poteau, sans le toucher. Comptez les balles qui retombent dans le terrain adverse. Objectif : 6 sur 20.",
        ),
        "en": (
            'around-the-post',
            'Advanced',
            'Around the post: when the ball goes around the net',
            'A ball does not have to go over the net. On a sharp cross-court dink that pulls you off the court, you can send it back around the post.',
            '<p>The rules allow it: when the ball has bounced in your court and then left it over the sideline, you can return it by sending it past the net post, even lower than the top of the net. It just has to land in your opponents\' court. Players call this shot an ATP, for "around the post". It comes up when your opponent plays a very sharp cross-court dink that takes you well outside the sideline.</p><p>Let the ball bounce and move away, follow it while staying behind it, then hit it flat, almost parallel to the net, with a forehand or a backhand. Aim low, into the opponents\' court. Don\'t touch the post or the net during the rally. If the ball has not pulled you far enough off the court, don\'t force it: a cross-court dink back is still the safer choice.</p>',
            "With a partner at the kitchen line diagonally across from you: they feed you 20 short, very sharp cross-court dinks that leave over the sideline after the bounce. Chase them outside the court and send them back around the post, without touching it. Count the balls that land in the opponents' court. Goal: 6 out of 20.",
        ),
    },
    {
        "date": "2026-12-16",
        "fr": (
            "simple-centre-profond",
            "Simple",
            "En simple, jouez profond au centre pour fermer les angles",
            "En simple, une balle profonde au milieu du terrain prive l'adversaire d'angles. Il a moins de choix, et vous avez moins de terrain à couvrir.",
            "<p>Quand vous jouez près d'une ligne de côté, vous offrez un angle à l'adversaire : il peut renvoyer la balle de l'autre côté, loin de vous. Une balle profonde au centre fait l'inverse. Depuis le milieu de sa ligne de fond, l'adversaire n'a pas d'angle marqué, et ses retours possibles partent dans un éventail plus étroit. Quelques pas suffisent alors pour couvrir les deux côtés.</p><p>C'est le coup à jouer quand vous êtes en difficulté, ou quand vous montez au filet sans être encore bien placé. Visez entre un et deux mètres devant la ligne de fond, au milieu. La profondeur compte plus que la vitesse : une balle courte au centre laisse à l'adversaire le temps d'avancer et de choisir son côté. Gardez les lignes pour la balle que vous pouvez vraiment attaquer.</p>",
            "Avec quatre plots, délimitez un carré de 2 m sur 2 m au milieu du terrain adverse, collé à la ligne de fond. Échangez en simple avec un partenaire, en jouant chaque balle vers ce carré. Faites 3 séries de 20 coups et comptez les balles qui y tombent. Objectif : 8 sur 20, puis 10 sur 20 la semaine suivante.",
        ),
        "en": (
            "singles-deep-middle",
            "Singles",
            "In singles, play deep to the middle to take away angles",
            "In singles, a deep ball to the middle of the court takes angles away from your opponent. They have fewer options, and you have less court to cover.",
            "<p>When you play near a sideline, you give your opponent an angle: they can send the ball to the other side, far from you. A deep ball to the middle does the opposite. From the middle of their baseline, your opponent has no sharp angle, and their possible returns go out in a narrower fan. A few steps are then enough to cover both sides.</p><p>This is the shot to play when you are in trouble, or when you move up to the net before you are well placed. Aim between one and two meters inside the baseline, in the middle. Depth matters more than pace: a short ball to the middle gives your opponent time to move in and pick a side. Keep the lines for the ball you can really attack.</p>",
            "With four cones, mark a 2 m by 2 m square in the middle of your opponent's court, against the baseline. Rally singles with a partner, playing every ball toward that square. Do 3 sets of 20 shots and count the balls that land in it. Goal: 8 out of 20, then 10 out of 20 the following week.",
        ),
    },
]

LETTRES = [
    {
        "date": "2026-12-06",
        "objet": "La lettre du dimanche · Contre une accélération, bloquez",
        "accroche": "Cette semaine, on a beaucoup parlé de ce qui se passe entre le fond et la cuisine : la zone de transition, le bloc face à une balle accélérée, et une première préparation de tournoi. Et pour la première fois, un avantage réservé aux lecteurs de la lettre.",
    },
    {
        "date": "2026-12-13",
        "objet": "La lettre du dimanche · Variez le rythme de vos dinks",
        "accroche": "Cette semaine, on varie le rythme de ses dinks, on revoit où mettre les pieds au service, et en simple, on se replace après chaque coup. On termine avec un peu de mental, parce qu'une faute ne devrait coûter qu'un point.",
    },
]
