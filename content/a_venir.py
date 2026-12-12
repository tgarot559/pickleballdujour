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
    {'date': '2026-12-13',
     'fr': ('routine-apres-faute',
            'Mental',
            'Après une faute, une routine de cinq secondes',
            "Une faute ne coûte qu'un point, sauf si elle vous suit au point suivant. Une petite routine fixe aide à repartir à zéro.",
            "<p>Après une balle ratée, beaucoup de joueurs rejouent le point dans leur tête pendant le suivant. C'est souvent là que les fautes s'enchaînent. Une routine courte, toujours la même, permet "
            'de couper : se retourner, souffler une fois lentement, regarder sa raquette, puis revenir en position.</p><p>Choisissez aussi une seule consigne pour le point suivant, simple et positive : '
            '« balle au fond », « raquette haute », « dink au milieu ». Pas trois consignes, une seule. En double, un regard ou un mot à votre partenaire fait partie de la routine : vous repartez '
            'ensemble.</p>',
            "Pendant votre prochain match, appliquez la routine après chaque faute directe (se retourner, souffler, une consigne). Notez combien de fois vous avez fait deux fautes d'affilée. Comparez "
            'avec un match joué sans routine. Objectif : deux fois moins de fautes enchaînées.'),
     'en': ('routine-after-error',
            'Mental',
            'After an error, a five-second routine',
            'An error only costs one point, unless it follows you into the next one. A short, fixed routine helps you start fresh.',
            '<p>After a missed ball, many players replay the point in their head during the next one. That is often when errors pile up. A short routine, always the same, breaks the chain: turn around, '
            'breathe out slowly once, look at your paddle, then get back into position.</p><p>Also pick a single cue for the next point, simple and positive: "deep ball", "paddle up", "dink to the '
            'middle". Not three cues, just one. In doubles, a look or a word to your partner is part of the routine: you start again together.</p>',
            'During your next match, use the routine after every unforced error (turn around, breathe, one cue). Note how many times you made two errors in a row. Compare with a match played without the '
            'routine. Goal: half as many back-to-back errors.')},
    {'date': '2026-12-14',
     'fr': ('poach-double',
            'Avancé',
            'En double, le poach : traversez sur la bonne balle',
            'Le poach consiste à traverser au filet pour volleyer une balle destinée à votre partenaire. Sur la bonne balle, il surprend. Mal préparé, il ouvre un trou.',
            '<p>Quand vous êtes tous les deux à la cuisine, une balle jouée en diagonale vers votre partenaire passe parfois devant vous, à portée de raquette. Si elle arrive au-dessus de la hauteur du '
            "filet, vous pouvez traverser et la volleyer vers le bas, au milieu ou dans les pieds de l'adversaire le plus proche. C'est le poach. Il prend l'adversaire de vitesse, parce qu'il attendait "
            "la réponse de votre partenaire.</p><p>Ne partez pas sur une balle basse : si vous devez la remonter, la surprise ne sert à rien et votre côté reste ouvert. Partez au moment où l'adversaire "
            "s'engage dans sa frappe, pas avant, sinon il vous voit venir et joue le long de la ligne que vous venez de quitter. Mettez-vous d'accord avant le point : quand vous traversez, votre "
            "partenaire glisse de l'autre côté pour couvrir votre place.</p>",
            "À trois joueurs : votre partenaire dinke en diagonale avec un joueur d'en face, vous êtes à la cuisine à côté de lui. Toutes les 4 ou 5 balles, le joueur d'en face remonte volontairement un "
            'dink un peu haut. Traversez et volleyez-le vers le bas, au milieu. Sur 20 balles hautes, comptez les volées qui retombent dans le terrain adverse. Objectif : 12 sur 20, avec votre '
            'partenaire qui change de côté à chaque fois.'),
     'en': ('doubles-poach',
            'Advanced',
            'In doubles, the poach: cross over on the right ball',
            'Poaching means crossing at the net to volley a ball meant for your partner. On the right ball it catches opponents off guard. Badly prepared, it leaves a hole.',
            '<p>When you are both at the kitchen, a cross-court ball played toward your partner sometimes passes in front of you, within reach of your paddle. If it arrives above net height, you can '
            "cross over and volley it down, to the middle or at the feet of the nearest opponent. That is a poach. It beats your opponent for time, because they were expecting your partner's "
            "reply.</p><p>Don't go on a low ball: if you have to lift it, the surprise is wasted and your side is still open. Leave as your opponent commits to their shot, not before, otherwise they see "
            'you coming and play down the line you just left. Agree on it before the point: when you cross, your partner slides over to cover your spot.</p>',
            'With three players: your partner dinks cross-court with a player on the other side, and you stand at the kitchen next to your partner. Every 4 or 5 balls, the opposing player deliberately '
            "pops a dink up a little. Cross over and volley it down, to the middle. Out of 20 high balls, count the volleys that land in the opponents' court. Goal: 12 out of 20, with your partner "
            'switching sides every time.')},
    {'date': '2026-12-15',
     'fr': ('tour-de-poteau',
            'Avancé',
            'Le tour de poteau : quand la balle contourne le filet',
            "Une balle n'est pas obligée de passer au-dessus du filet. Sur un dink très croisé qui vous sort du terrain, vous pouvez la renvoyer à côté du poteau.",
            "<p>Le règlement l'autorise : quand la balle a rebondi dans votre terrain puis en est sortie par le côté, vous pouvez la renvoyer en la faisant passer à côté du poteau du filet, même plus "
            "bas que le haut du filet. Elle doit simplement retomber dans le terrain adverse. Les joueurs appellent ce coup l'ATP, pour « around the post ». Il apparaît quand l'adversaire joue un dink "
            "très croisé qui vous emmène loin à l'extérieur de la ligne de côté.</p><p>Laissez la balle rebondir et s'éloigner, suivez-la en restant derrière elle, puis frappez-la à plat, presque "
            "parallèle au filet, en coup droit ou en revers. Visez bas, dans le terrain adverse. Ne touchez ni le poteau ni le filet pendant l'échange. Si la balle ne vous a pas assez sorti du terrain, "
            'ne forcez pas : un dink de retour en diagonale reste le choix le plus sûr.</p>',
            'Avec un partenaire placé à la cuisine en face, en diagonale : il vous envoie 20 dinks très croisés et courts, qui sortent par la ligne de côté après le rebond. Allez les chercher à '
            "l'extérieur du terrain et renvoyez-les à côté du poteau, sans le toucher. Comptez les balles qui retombent dans le terrain adverse. Objectif : 6 sur 20."),
     'en': ('around-the-post',
            'Advanced',
            'Around the post: when the ball goes around the net',
            'A ball does not have to go over the net. On a sharp cross-court dink that pulls you off the court, you can send it back around the post.',
            '<p>The rules allow it: when the ball has bounced in your court and then left it over the sideline, you can return it by sending it past the net post, even lower than the top of the net. It '
            'just has to land in your opponents\' court. Players call this shot an ATP, for "around the post". It comes up when your opponent plays a very sharp cross-court dink that takes you well '
            'outside the sideline.</p><p>Let the ball bounce and move away, follow it while staying behind it, then hit it flat, almost parallel to the net, with a forehand or a backhand. Aim low, into '
            "the opponents' court. Don't touch the post or the net during the rally. If the ball has not pulled you far enough off the court, don't force it: a cross-court dink back is still the safer "
            'choice.</p>',
            'With a partner at the kitchen line diagonally across from you: they feed you 20 short, very sharp cross-court dinks that leave over the sideline after the bounce. Chase them outside the '
            "court and send them back around the post, without touching it. Count the balls that land in the opponents' court. Goal: 6 out of 20.")},
    {'date': '2026-12-16',
     'fr': ('simple-centre-profond',
            'Simple',
            'En simple, jouez profond au centre pour fermer les angles',
            "En simple, une balle profonde au milieu du terrain prive l'adversaire d'angles. Il a moins de choix, et vous avez moins de terrain à couvrir.",
            "<p>Quand vous jouez près d'une ligne de côté, vous offrez un angle à l'adversaire : il peut renvoyer la balle de l'autre côté, loin de vous. Une balle profonde au centre fait l'inverse. "
            "Depuis le milieu de sa ligne de fond, l'adversaire n'a pas d'angle marqué, et ses retours possibles partent dans un éventail plus étroit. Quelques pas suffisent alors pour couvrir les deux "
            "côtés.</p><p>C'est le coup à jouer quand vous êtes en difficulté, ou quand vous montez au filet sans être encore bien placé. Visez entre un et deux mètres devant la ligne de fond, au "
            "milieu. La profondeur compte plus que la vitesse : une balle courte au centre laisse à l'adversaire le temps d'avancer et de choisir son côté. Gardez les lignes pour la balle que vous "
            'pouvez vraiment attaquer.</p>',
            'Avec quatre plots, délimitez un carré de 2 m sur 2 m au milieu du terrain adverse, collé à la ligne de fond. Échangez en simple avec un partenaire, en jouant chaque balle vers ce carré. '
            'Faites 3 séries de 20 coups et comptez les balles qui y tombent. Objectif : 8 sur 20, puis 10 sur 20 la semaine suivante.'),
     'en': ('singles-deep-middle',
            'Singles',
            'In singles, play deep to the middle to take away angles',
            'In singles, a deep ball to the middle of the court takes angles away from your opponent. They have fewer options, and you have less court to cover.',
            '<p>When you play near a sideline, you give your opponent an angle: they can send the ball to the other side, far from you. A deep ball to the middle does the opposite. From the middle of '
            'their baseline, your opponent has no sharp angle, and their possible returns go out in a narrower fan. A few steps are then enough to cover both sides.</p><p>This is the shot to play when '
            'you are in trouble, or when you move up to the net before you are well placed. Aim between one and two meters inside the baseline, in the middle. Depth matters more than pace: a short ball '
            'to the middle gives your opponent time to move in and pick a side. Keep the lines for the ball you can really attack.</p>',
            "With four cones, mark a 2 m by 2 m square in the middle of your opponent's court, against the baseline. Rally singles with a partner, playing every ball toward that square. Do 3 sets of 20 "
            'shots and count the balls that land in it. Goal: 8 out of 20, then 10 out of 20 the following week.')},
    {'date': '2026-12-17',
     'fr': ('echauffement-observer-adversaire',
            'Compétition',
            "En tournoi, profitez de l'échauffement pour observer l'adversaire",
            "Les quelques minutes d'échauffement avant un match de tournoi servent aussi à repérer les points faibles de vos adversaires.",
            "<p>Avant un match de tournoi, on dispose en général de quelques minutes pour échanger avec l'équipe d'en face. Beaucoup de joueurs les passent à frapper fort pour se rassurer. Utilisez-les "
            'aussi pour regarder : qui a le revers le moins sûr, qui recule sur une balle haute, qui rate ses dinks quand on les lui joue bas.</p><p>Envoyez à chaque adversaire quelques balles '
            'différentes : un dink sur le revers, une balle profonde, une balle haute, une volée rapide. Retenez une seule faiblesse par joueur, pas plus. Dites-la à votre partenaire avant le premier '
            'point, en une phrase. Au premier changement de côté, vérifiez ensemble si elle se confirme.</p>',
            "Lors de votre prochain match d'entraînement, observez les adversaires pendant l'échauffement et notez une faiblesse par joueur. Après le match, comptez les points gagnés en jouant sur ces "
            'faiblesses. Objectif : au moins 5 points gagnés de cette façon.'),
     'en': ('warmup-scout-opponent',
            'Competition',
            'In tournaments, use the warm-up to scout your opponents',
            "The few minutes of warm-up before a tournament match are also a chance to spot your opponents' weak points.",
            '<p>Before a tournament match, you usually get a few minutes to hit with the team on the other side. Many players spend them hitting hard to feel good. Use them to watch as well: who has the '
            'shakiest backhand, who backs away from a high ball, who misses dinks when you keep them low.</p><p>Send each opponent a few different balls: a dink to the backhand, a deep ball, a high '
            'ball, a fast volley. Keep just one weakness per player, no more. Tell your partner before the first point, in one sentence. At the first change of ends, check together whether it holds '
            'up.</p>',
            'In your next practice match, watch your opponents during the warm-up and note one weakness per player. After the match, count the points you won by playing on those weaknesses. Goal: at '
            'least 5 points won that way.')},
    {'date': '2026-12-18',
     'fr': ('simple-balle-courte-monter',
            'Simple',
            'En simple, sur une balle courte, attaquez et montez',
            "En simple, une balle adverse courte est l'occasion de prendre le filet. Frappez profond en avançant, puis continuez jusqu'à la cuisine.",
            "<p>En simple, l'adversaire cherche à vous garder au fond. Quand il vous laisse une balle qui rebondit au milieu de votre terrain ou plus près du filet, ne l'attendez pas : avancez vers elle "
            "et frappez-la en mouvement. C'est votre chance de passer du fond au filet en un seul coup.</p><p>Jouez cette approche profonde, de préférence le long de la ligne : vous arrivez au filet "
            "bien placé face au passing le plus probable. Continuez à avancer sans vous arrêter au milieu, puis marquez un temps d'arrêt, pieds écartés, au moment où l'adversaire frappe. Une approche "
            'courte ou molle lui offre un passing facile : dans le doute, visez plus profond plutôt que plus fort.</p>',
            "Un partenaire, depuis sa ligne de fond, vous envoie des balles qui rebondissent entre la cuisine et le milieu de votre terrain. Avancez, jouez l'approche le long de la ligne, puis montez "
            "jusqu'à la cuisine. Faites 3 séries de 10. Comptez les approches qui tombent dans les 2 derniers mètres du terrain adverse. Objectif : 5 sur 10."),
     'en': ('singles-short-ball-approach',
            'Singles',
            'In singles, attack the short ball and move in',
            'In singles, a short ball from your opponent is your chance to take the net. Hit deep as you move forward, then keep going to the kitchen.',
            "<p>In singles, your opponent tries to keep you at the back. When they leave you a ball that bounces in the middle of your court or closer to the net, don't wait for it: move toward it and "
            'hit it on the move. It is your chance to get from the baseline to the net in one shot.</p><p>Play this approach deep, ideally down the line: you arrive at the net well placed against the '
            'most likely passing shot. Keep moving without stopping halfway, then pause, feet apart, as your opponent hits. A short or soft approach gives them an easy pass: when in doubt, aim deeper '
            'rather than harder.</p>',
            'A partner on their baseline feeds you balls that bounce between the kitchen and the middle of your court. Move in, play the approach down the line, then go up to the kitchen. Do 3 sets of '
            "10. Count the approaches that land in the last 2 meters of the opponent's court. Goal: 5 out of 10.")},
    {'date': '2026-12-19',
     'fr': ('drive-puis-drop',
            'Avancé',
            'Après un drive au troisième coup, gardez le drop pour le suivant',
            'Un drive au troisième coup ne vous fait pas monter au filet. Il sert à provoquer une balle plus lente, que vous jouez ensuite en drop pour avancer.',
            "<p>Au troisième coup, le drop n'est pas la seule solution. Quand le retour arrive court ou un peu haut, un drive bas et appuyé vers les pieds des adversaires peut les gêner. Mais le drive "
            "revient vite : vous n'avez pas le temps de monter. Après l'avoir frappé, restez au fond, pieds écartés, prêt pour la balle suivante.</p><p>Si l'adversaire bloque votre drive en volée, la "
            "balle revient souvent plus lente et plus basse. C'est celle-là, au cinquième coup, que vous jouez en drop dans la cuisine, avant d'avancer. Le drive prépare, le drop vous fait monter. Si la "
            'volée adverse remonte haute, en revanche, ne la droppez pas : attaquez-la.</p>',
            "Jouez à quatre : l'équipe au service reste au fond, l'autre au filet. Au troisième coup, jouez un drive vers les pieds, puis la balle suivante en drop. Faites 20 séquences et comptez les "
            'drops qui retombent dans la cuisine adverse. Objectif : 10 sur 20.'),
     'en': ('drive-then-drop',
            'Advanced',
            'After a third-shot drive, save the drop for the next ball',
            'A third-shot drive does not get you to the net. Its job is to draw a slower ball, which you then drop so you can move in.',
            "<p>On the third shot, the drop is not your only option. When the return comes back short or a little high, a low, firm drive at your opponents' feet can trouble them. But a drive comes back "
            'fast: you do not have time to move in. After hitting it, stay back, feet apart, ready for the next ball.</p><p>If your opponent blocks your drive out of the air, the ball often comes back '
            'slower and lower. That is the one, on the fifth shot, that you drop into the kitchen before moving forward. The drive sets it up, the drop gets you to the net. If their volley pops up high, '
            'though, do not drop it: attack it.</p>',
            'Play with four: the serving team stays back, the other team at the net. On the third shot, drive at the feet, then play the next ball as a drop. Do 20 sequences and count the drops that '
            "land in the opponents' kitchen. Goal: 10 out of 20.")},
    {'date': '2026-12-20',
     'fr': ('lire-raquette-adverse',
            'Avancé',
            'Au filet, lisez la raquette adverse',
            "La position de la raquette adverse annonce souvent le coup qui arrive. La regarder pendant la préparation vous donne un temps d'avance au filet.",
            "<p>Au filet, les échanges vont vite. Si vous attendez de voir partir la balle pour réagir, vous êtes souvent en retard. Pendant que l'adversaire prépare son coup, regardez sa raquette : "
            'elle dit beaucoup de ce qui va suivre.</p><p>Une raquette basse, sous la balle, annonce le plus souvent un dink ou un lob. Une raquette qui recule derrière une balle prise au-dessus du '
            "filet annonce plutôt une accélération : gardez alors la vôtre haute, devant vous. Ce n'est qu'un indice, pas une certitude, mais il vous fait gagner un peu de temps.</p><p>Ne lâchez pas la "
            'balle des yeux pour autant. Regardez la raquette pendant la préparation, puis revenez sur la balle au moment de la frappe.</p>',
            'À deux, chacun à sa ligne de cuisine, jouez des dinks. Votre partenaire choisit quand il accélère vers vous. Dès que vous voyez sa préparation, annoncez à voix haute « dink » ou « vite », '
            "avant qu'il frappe. Faites 3 séries de 20 balles et comptez les annonces justes. Objectif : 14 sur 20."),
     'en': ('read-opponent-paddle',
            'Advanced',
            "At the net, read your opponent's paddle",
            "Where your opponent's paddle is often tells you which shot is coming. Watching it during their preparation gives you a head start at the net.",
            '<p>At the net, rallies move fast. If you wait to see the ball leave before reacting, you are often late. While your opponent prepares their shot, look at their paddle: it says a lot about '
            'what comes next.</p><p>A low paddle, under the ball, usually means a dink or a lob. A paddle that goes back behind a ball taken above the net more likely means a speed-up: keep yours high, '
            "out in front. It is only a clue, not a certainty, but it buys you a little time.</p><p>Don't take your eyes off the ball, though. Watch the paddle during the preparation, then go back to "
            'the ball at contact.</p>',
            'In pairs, each at your kitchen line, play dinks. Your partner decides when to speed up at you. As soon as you see their preparation, call out “dink” or “fast” before they hit. Do 3 sets of '
            '20 balls and count the correct calls. Goal: 14 out of 20.')},
    {'date': '2026-12-21',
     'fr': ('simple-service-direction',
            'Simple',
            'En simple, variez la direction de votre service',
            "En simple, un receveur qui sait où arrive le service prépare son retour à l'avance. Gardez la profondeur et changez de direction : vers l'extérieur ou vers le centre.",
            "<p>En simple, le receveur se place souvent au milieu de sa zone de service, prêt à jouer un coup droit. Si tous vos services arrivent au même endroit, il s'installe et prépare son retour "
            "avant même votre frappe. Gardez la profondeur, qui reste la priorité, mais changez la direction : tantôt vers l'extérieur de la zone de service, près de la ligne de côté, tantôt vers le "
            "centre, près de la ligne médiane.</p><p>Un service vers l'extérieur fait sortir le receveur du terrain et ouvre l'autre côté pour votre troisième coup. Un service vers le centre lui laisse "
            "moins d'angle pour son retour. Ne cherchez pas la ligne au risque de la faute : un service manqué vous fait perdre le service. Visez un peu à l'intérieur des lignes, et ne laissez pas le "
            'receveur deviner votre choix à votre placement.</p>',
            "Placez deux plots dans la zone de service adverse, à un mètre de la ligne de fond : l'un près de la ligne de côté, l'autre près de la ligne médiane. Servez 20 balles depuis chaque côté en "
            "alternant les deux cibles. Comptez les services qui retombent à moins d'un mètre du plot visé. Objectif : 10 sur 20 de chaque côté."),
     'en': ('singles-serve-direction',
            'Singles',
            'In singles, vary the direction of your serve',
            'In singles, a receiver who knows where the serve is going gets their return ready early. Keep it deep and change direction: out wide or down the middle.',
            '<p>In singles, the receiver often stands in the middle of their service court, ready to play a forehand. If all your serves land in the same spot, they settle in and prepare their return '
            'before you even hit. Keep the depth, which is still the priority, but change the direction: sometimes toward the outside of the service court, near the sideline, sometimes toward the '
            'middle, near the centerline.</p><p>A wide serve pulls the receiver off the court and opens the other side for your third shot. A serve down the middle gives them less angle for their '
            "return. Don't go for the line and risk a fault: a missed serve costs you the serve. Aim a little inside the lines, and don't let the receiver guess your choice from where you stand.</p>",
            "Place two cones in your opponent's service court, one meter from the baseline: one near the sideline, the other near the centerline. Serve 20 balls from each side, alternating between the "
            'two targets. Count the serves that land within one meter of the cone you aimed at. Goal: 10 out of 20 from each side.')},
    {'date': '2026-12-22',
     'fr': ('tournoi-temps-mort',
            'Compétition',
            'En tournoi, prenez votre temps mort au bon moment',
            "Le temps mort sert à casser une série de points perdus. Le garder jusqu'à la fin de la manche par principe, c'est souvent le prendre trop tard.",
            '<p>En tournoi, chaque équipe a droit à des temps morts pendant une manche. Leur nombre et leur durée sont fixés par le règlement : lisez-le avant le premier match, ou demandez au '
            "juge-arbitre. Beaucoup de joueurs les gardent pour la fin de la manche et ne les prennent jamais. Pourtant, leur meilleur usage est de couper l'élan de l'adversaire quand il enchaîne les "
            "points.</p><p>Fixez-vous un repère simple avant le match : par exemple, si l'adversaire marque trois points de suite, on demande un temps mort. Pendant cette pause, ne refaites pas les "
            "points perdus. Mettez-vous d'accord sur une seule chose à changer, comme jouer plus au centre ou ralentir avec un dink, puis reprenez avec votre routine habituelle au service ou au "
            'retour.</p>',
            "Lors de vos trois prochains matchs de tournoi ou d'entraînement compté, demandez un temps mort dès que l'adversaire marque trois points d'affilée. Notez à chaque fois qui marque le premier "
            'point après la reprise. Objectif : gagner ce premier point au moins une fois sur deux.'),
     'en': ('tournament-timeout',
            'Competition',
            'In tournaments, call your timeout at the right moment',
            'A timeout is there to break a run of lost points. Saving it for the end of the game on principle often means calling it too late.',
            '<p>In tournaments, each team is entitled to timeouts during a game. How many and how long are set by the rules: read them before your first match, or ask the tournament director. Many '
            "players save them for the end of the game and never use them. Yet their best use is to break your opponents' momentum when they are piling up points.</p><p>Set yourself a simple trigger "
            "before the match: for example, if the other team wins three points in a row, you call a timeout. During the break, don't replay the lost points. Agree on one thing to change, such as "
            'playing more to the middle or slowing down with a dink, then start again with your usual serve or return routine.</p>',
            'In your next three tournament matches or scored practice games, call a timeout as soon as your opponents win three points in a row. Each time, note who wins the first point after play '
            'resumes. Goal: win that first point at least half the time.')},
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
        "accroche": "Cette semaine, on varie le rythme de ses dinks, on revoit où mettre les pieds au service, et en simple, on se replace après chaque coup. Côté compétition, on voit comment faire monter son DUPR, et on termine avec un peu de mental, parce qu'une faute ne devrait coûter qu'un point.",
    },
    {
        "date": "2026-12-20",
        "objet": 'La lettre du dimanche · Sur une balle courte, montez',
        "accroche": "Cette semaine, on joue profond au centre en simple, on monte sur la balle courte et on garde le drop pour après le drive. Côté tournoi, on observe l'adversaire dès l'échauffement, et au filet, on apprend à lire sa raquette.",
    },
]
