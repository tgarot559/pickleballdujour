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
 {'date': '2026-12-23',
 'en': ('ball-on-the-line',
        'Rules',
        'A ball on the line is in',
        'During a rally, a ball that touches any line is in. One exception: on the serve, the kitchen line counts as a fault.',
        '<p>In pickleball, every line is part of the court during a rally: a ball that touches the baseline or a sideline is in, even if it only just catches it. When in doubt, call it in: the team '
        'on whose side the ball lands makes the call, and only calls it out if they clearly saw it out.</p><p>There is one exception to know: on the serve, the ball must clear the kitchen. If it '
        'touches the kitchen line, the serve is a fault. It is still good if it touches the baseline or the sideline of the correct diagonal.</p>',
        'At your next session, ask a partner to serve ten balls close to the kitchen line while you call "in" or "fault" out loud. Then switch roles. Goal: no hesitation on the kitchen line at the '
        'serve.'),
 'fr': ('balle-sur-la-ligne',
        'Règles',
        'Une balle sur la ligne est bonne',
        "Pendant l'échange, une balle qui touche une ligne est bonne. Une seule exception : au service, la ligne de cuisine compte comme faute.",
        "<p>En pickleball, toutes les lignes font partie du terrain pendant l'échange : une balle qui touche la ligne de fond ou la ligne de côté est bonne, même si elle ne l'effleure qu'à peine. "
        "Dans le doute, on la donne bonne : c'est à l'équipe du côté où tombe la balle de l'annoncer dehors, et seulement si elle l'a vue clairement dehors.</p><p>Il y a une exception à connaître : "
        'au service, la balle doit passer la cuisine. Si elle touche la ligne de cuisine, le service est faute. Elle reste bonne si elle touche la ligne de fond ou la ligne de côté de la bonne '
        'diagonale.</p>',
        'Lors de votre prochaine séance, demandez à un partenaire de servir dix balles près de la ligne de cuisine pendant que vous annoncez à voix haute « bonne » ou « faute ». Puis échangez les '
        'rôles. Objectif : zéro hésitation sur la ligne de cuisine au service.')},
 {'date': '2026-12-24',
 'en': ('gift-pickleball',
        'Gear',
        'Giving pickleball: a simple starter kit',
        "To introduce someone to pickleball this Christmas, you don't need to spend much: two paddles, a few balls, and good shoes if you can.",
        '<p>A first kit is short: two mid-weight paddles (so two people can play right away), three or four balls suited to where they will play (indoor balls for a gym, outdoor balls for an outside '
        'court), and a bag or cover to keep it all together. No need to go high-end: a beginner improves just as fast with an entry-level paddle.</p><p>For a truly useful gift, think of indoor court '
        'or tennis shoes with good lateral support. And the best gift is free: take the person to a beginner session at a club near them.</p>',
        'This week, look up the club closest to the person you are giving the kit to, and note the day of its beginner session or open play. Slip the info in with the gift.'),
 'fr': ('offrir-le-pickleball',
        'Matériel',
        'Offrir le pickleball : le kit simple pour débuter',
        'Pour faire découvrir le pickleball à Noël, pas besoin de dépenser beaucoup : deux raquettes, quelques balles, et de bonnes chaussures si possible.',
        "<p>Un premier kit tient en peu de choses : deux raquettes de poids moyen (pour jouer à deux tout de suite), trois ou quatre balles adaptées au lieu de jeu (balles d'intérieur pour un "
        "gymnase, balles d'extérieur pour un terrain dehors), et un sac ou une housse pour tout ranger. Inutile de viser haut de gamme : un débutant progresse aussi vite avec une raquette d'entrée "
        'de gamme.</p><p>Si vous voulez faire un cadeau vraiment utile, pensez aux chaussures de sport en salle ou de tennis, avec un bon maintien latéral. Et le plus beau cadeau reste gratuit : '
        'emmener la personne à une séance découverte dans un club près de chez elle.</p>',
        'Cette semaine, cherchez sur la carte du site le club le plus proche de la personne à qui vous offrez le kit, et notez le jour de sa séance découverte ou de son créneau loisir. Glissez '
        "l'info avec le cadeau.")},
 {'date': '2026-12-25',
 'en': ('two-bounce-rule',
        'Rules',
        'The two-bounce rule',
        'The return of serve must bounce, and so must the third shot. Only then can you volley.',
        '<p>This is the rule that surprises new players most. At the start of every rally, the ball must bounce once on each side: the receiving team lets the serve bounce, then the serving team '
        "lets the return bounce. Volleys are only allowed from the fourth shot on.</p><p>In practice: when serving, don't rush to the net, because you have to wait for the return to bounce. When "
        'returning, on the other hand, you can move up to the kitchen right away, since your opponents must let your ball bounce.</p>',
        'Play ten rallies counting the shots out loud ("one, two, three..."). It is a fault if anyone volleys on shot two or three. Goal: ten rallies with no bounce fault, and the returner at the '
        'kitchen before the fourth shot.'),
 'fr': ('regle-deux-rebonds',
        'Règles',
        'La règle des deux rebonds',
        'Le retour de service doit rebondir, et le troisième coup aussi. Ensuite seulement, on peut jouer de volée.',
        "<p>C'est la règle qui surprend le plus les nouveaux joueurs. Au début de chaque échange, la balle doit rebondir une fois de chaque côté : l'équipe qui retourne le service laisse rebondir la "
        "balle servie, puis l'équipe au service laisse rebondir le retour. Ce n'est qu'à partir du quatrième coup que l'on peut volleyer.</p><p>Conséquence pratique : au service, ne vous précipitez "
        "pas vers le filet, vous devez attendre le rebond du retour. Au retour, en revanche, vous pouvez monter tout de suite vers la cuisine, puisque l'adversaire, lui, devra laisser rebondir votre "
        'balle.</p>',
        "Jouez dix échanges en comptant les coups à voix haute (« un, deux, trois… »). Faute si quelqu'un volleye au coup deux ou trois. Objectif : dix échanges sans faute de rebond, et le relanceur "
        'à la cuisine avant le quatrième coup.')},
 {'date': '2026-12-26',
 'en': ('cross-court-dink',
        'Strategy',
        'The cross-court dink, safer than straight',
        'Cross-court, the ball has more distance and crosses the lowest part of the net. It is the safest dink.',
        '<p>The net is lower in the middle (34 inches) than at the posts (36 inches), and the diagonal is longer than the straight line. A cross-court dink crosses the low part of the net and has '
        'more court to land in the kitchen, so you can play it with more margin.</p><p>The cross-court dink also forces your opponent to move sideways and sometimes opens the middle. Keep the '
        'straight dink as a surprise, once the cross-court exchange is set.</p>',
        'With a partner, play 30 cross-court dinks in a row, then 30 straight ones. Count the errors in each set. Most players make clearly fewer cross-court: see for yourself.'),
 'fr': ('dink-croise',
        'Stratégie',
        'Le dink croisé, plus sûr que le dink droit',
        "En diagonale, la balle a plus de distance et passe au-dessus de la partie la plus basse du filet. C'est le dink le plus sûr.",
        "<p>Le filet est plus bas au centre (86 cm) qu'aux poteaux (91 cm), et la diagonale est plus longue que la ligne droite. Un dink croisé passe donc au-dessus de la partie basse du filet et "
        "dispose de plus de terrain pour retomber dans la cuisine : on peut le jouer avec plus de marge.</p><p>Le dink croisé oblige aussi l'adversaire à se déplacer latéralement et ouvre parfois le "
        "milieu. Gardez le dink droit pour surprendre, une fois que l'échange croisé est installé.</p>",
        "Avec un partenaire, jouez 30 dinks croisés d'affilée, puis 30 dinks droits. Comptez les fautes dans chaque série. La plupart des joueurs en font nettement moins en croisé : à vous de "
        'vérifier.')},
 {'date': '2026-12-27',
 'en': ('cold-weather',
        'Outdoor',
        'In cold weather, warm up longer',
        'Outdoors in winter, your body and the ball are both stiffer. Ten minutes of warm-up instead of five, and a spare ball in your bag.',
        "<p>When it's cold, muscles take longer to warm up, and that is when small injuries happen, early in the session. Take ten minutes: side steps, high knees, shoulder rolls, then slow dinks "
        'before hitting harder. Keep a layer on until you feel warm.</p><p>The ball changes too: in the cold, the plastic hardens, the ball bounces less and can crack faster. Always carry a spare '
        'ball and swap it as soon as it is cracked.</p>',
        'At your next outdoor session, time your warm-up: at least ten minutes before the first scored point. Note the temperature and how you feel at the end of the session.'),
 'fr': ('froid-exterieur',
        'Extérieur',
        'Par temps froid, échauffez-vous plus longtemps',
        "En hiver dehors, le corps et la balle sont plus raides. Dix minutes d'échauffement au lieu de cinq, et une balle de rechange dans le sac.",
        "<p>Quand il fait froid, les muscles mettent plus de temps à chauffer, et c'est en début de séance que les petites blessures arrivent. Prenez dix minutes : quelques pas chassés, des montées "
        "de genoux, des rotations d'épaules, puis des dinks lents avant de frapper plus fort. Gardez une couche jusqu'à ce que vous ayez chaud.</p><p>La balle aussi change : par temps froid, le "
        "plastique durcit, la balle rebondit moins et peut se fendre plus vite. Ayez toujours une balle de rechange et changez-la dès qu'elle est fêlée.</p>",
        'À votre prochaine séance dehors, chronométrez votre échauffement : au moins dix minutes avant le premier point compté. Notez la température et comment vous vous sentez à la fin de la '
        'séance.')},
 {'date': '2026-12-28',
 'en': ('let-it-go',
        'Strategy',
        'Let high, deep balls go',
        'A ball coming in above your shoulder at the back of the court will often be out. Touching it gives the point away.',
        '<p>Many points are lost by playing a ball that was going out. If you are at or near the baseline and a ball comes in high and fast, at shoulder height or above, there is a good chance it '
        'lands out. If you volley it, the rally goes on, when the point may have been yours.</p><p>In doubles, help your partner: a loud "out!" or "bounce it!" at the right moment saves many errors. '
        'At the net, the same goes for speed-ups coming in above your shoulders.</p>',
        'Ask a partner to send you twenty high, deep balls from the kitchen, some in, some out. Only play the ones you judge in. Count your good decisions. Goal: 15 out of 20.'),
 'fr': ('laisser-sortir',
        'Stratégie',
        'Laissez sortir les balles hautes et longues',
        "Une balle qui arrive au-dessus de l'épaule en fond de terrain sortira souvent. La toucher, c'est donner le point.",
        "<p>Beaucoup de points sont perdus en jouant une balle qui allait dehors. Si vous êtes au fond ou près de la ligne de fond et qu'une balle arrive haute et rapide, à hauteur d'épaule ou "
        "au-dessus, il y a de bonnes chances qu'elle sorte. Si vous la touchez de volée, le point continue, alors qu'il était peut-être gagné.</p><p>En double, aidez votre partenaire : un « dehors ! "
        '» ou « laisse ! » bien fort au bon moment évite bien des fautes. Au filet, la même idée vaut pour les balles accélérées qui arrivent au-dessus de vos épaules.</p>',
        "Demandez à un partenaire de vous envoyer vingt balles hautes et longues depuis la cuisine, certaines dedans, d'autres dehors. Ne jouez que celles que vous jugez bonnes. Comptez vos bonnes "
        'décisions. Objectif : 15 sur 20.')},
 {'date': '2026-12-29',
 'en': ('middle-ball',
        'Doubles',
        'The middle ball: who takes it?',
        'In doubles, the ball down the middle creates hesitation. A simple rule: usually, the forehand takes it, and you call it.',
        '<p>The ball that comes between partners is the most dangerous: each thinks the other will play it. The most common rule: whoever has it on the forehand takes it, because the forehand covers '
        'more ground and is played with more confidence. Another option: whoever hit the previous cross-court shot takes the middle ball, because they see the path better.</p><p>Whichever rule you '
        'pick, the key is to agree on it before the match and to call "mine!" or "yours!" every time.</p>',
        'With your partner, pick your rule before playing. During a match, count the middle balls that nobody played or that you both went for. Goal: zero.'),
 'fr': ('balle-du-milieu',
        'Double',
        'La balle du milieu : qui la prend ?',
        "En double, la balle au centre crée des hésitations. Une règle simple : en général, c'est le coup droit qui la prend, et on l'annonce.",
        "<p>La balle qui arrive entre les deux partenaires est la plus dangereuse : chacun pense que l'autre va la jouer. La règle la plus répandue : celui qui l'a en coup droit la prend, car le "
        "coup droit couvre plus de terrain et se joue avec plus d'assurance. Une autre option : celui qui a joué le coup précédent en diagonale prend la balle du milieu, car il voit mieux la "
        "trajectoire.</p><p>Peu importe la règle choisie, l'essentiel est de la décider avant le match et d'annoncer « à moi ! » ou « à toi ! » à chaque fois.</p>",
        "Avec votre partenaire, choisissez votre règle avant de jouer. Pendant un match, comptez les balles du milieu que personne n'a jouées ou que vous avez jouées à deux. Objectif : zéro.")},
 {'date': '2026-12-30',
 'en': ('hydration',
        'Health',
        'Drink during the session, even indoors',
        'Indoors, you sweat without noticing. A few sips between games help you stay sharp and accurate.',
        '<p>In a gym, the air is often dry and warm, and games follow one another without a break. Thirst comes late: by the time you feel it, you have already lost some water. And mild dehydration '
        'shows at the end of the session, in your focus and the accuracy of your dinks.</p><p>Bring a bottle and take a few sips at every change of game, without waiting to be thirsty. For a long '
        'tournament day, add something to snack on between matches.</p>',
        'At your next session, put your bottle by the court and take a few sips after every game. Note whether you finish it, and how you feel at the end compared with usual.'),
 'fr': ('hydratation',
        'Santé',
        'Buvez pendant la séance, même en salle',
        "En salle, on transpire sans s'en rendre compte. Quelques gorgées entre les matchs aident à garder lucidité et précision.",
        "<p>En gymnase, l'air est souvent sec et chaud, et on enchaîne les matchs sans pause. La soif arrive tard : quand on la ressent, on a déjà perdu un peu d'eau. Or une légère déshydratation se "
        "paie en fin de séance, sur la concentration et la précision des dinks.</p><p>Prenez une gourde et buvez quelques gorgées à chaque changement de match, sans attendre d'avoir soif. Pour une "
        'longue journée de tournoi, ajoutez de quoi grignoter entre deux rencontres.</p>',
        'À votre prochaine séance, posez votre gourde au bord du terrain et buvez quelques gorgées après chaque match. Notez si vous la finissez, et comment vous vous sentez en fin de séance par '
        "rapport à d'habitude.")},
 {'date': '2026-12-31',
 'en': ('one-goal-2027',
        'Mental',
        'For 2027, one goal, but a measurable one',
        '"Play better" is not a goal. "Land 7 third shots out of 10" is. Pick just one to start the year.',
        '<p>Pickleball resolutions often fail because they are vague. A useful goal can be measured: a percentage of deep returns, a number of dinks in a row without an error, a tournament to play '
        'before summer. Just one at a time, so practice stays simple.</p><p>Choose it by looking at what costs you the most points today. For most recreational players, it is the short return of '
        'serve or the missed third shot.</p>',
        'Write down your goal for the first three months of 2027, with a number. Measure it once at your next session to get your starting point.'),
 'fr': ('objectif-2027',
        'Mental',
        'Pour 2027, un seul objectif, mais mesurable',
        "« Mieux jouer » n'est pas un objectif. « Réussir 7 troisièmes coups sur 10 » en est un. Choisissez-en un seul pour commencer l'année.",
        "<p>Les bonnes résolutions de jeu échouent souvent parce qu'elles sont vagues. Un objectif utile se mesure : un pourcentage de retours profonds, un nombre de dinks d'affilée sans faute, un "
        "tournoi à jouer avant l'été. Un seul à la fois, pour que l'entraînement reste simple.</p><p>Choisissez-le en regardant ce qui vous coûte le plus de points aujourd'hui. Pour la plupart des "
        "joueurs loisir, c'est le retour de service trop court ou le troisième coup raté.</p>",
        'Écrivez votre objectif pour les trois premiers mois de 2027, avec un chiffre. Mesurez-le une première fois lors de votre prochaine séance pour avoir votre point de départ.')},
 {'date': '2027-01-01',
 'en': ('play-journal',
        'Mental',
        'Keep a play journal, three lines per session',
        'After each session, note what worked, what cost you points, and one thing to work on. Within a few weeks, your progress becomes visible.',
        '<p>We quickly forget what happened on court. A journal, on paper or on your phone, keeps track: three lines are enough. One thing that went well, one thing that cost you points, one single '
        'thing to work on next time.</p><p>Read it back once a month. You will see the same errors come back, and that is exactly where your practice should go. You will also see what has '
        'disappeared, and that is motivating.</p>',
        'Tonight or after your next session, write your first three lines. Commit to filling it in after every session in January, then read it back on the 31st.'),
 'fr': ('carnet-de-jeu',
        'Mental',
        'Tenez un carnet de jeu, trois lignes par séance',
        'Après chaque séance, notez ce qui a marché, ce qui a coûté des points, et une chose à travailler. En quelques semaines, vos progrès deviennent visibles.',
        "<p>On oublie vite ce qui s'est passé sur le terrain. Un carnet, papier ou téléphone, garde la trace : trois lignes suffisent. Une chose qui a bien marché, une chose qui vous a coûté des "
        "points, une seule chose à travailler la prochaine fois.</p><p>Relisez-le une fois par mois. Vous verrez revenir les mêmes fautes, et c'est précisément là qu'il faut mettre votre "
        "entraînement. Vous verrez aussi ce qui a disparu, et c'est motivant.</p>",
        'Ce soir ou après votre prochaine séance, écrivez vos trois premières lignes. Fixez-vous de remplir le carnet après chaque séance de janvier, puis relisez-le le 31.')},
    {'date': '2027-01-02',
 'en': ('topspin-dink',
        'Advanced',
        'The topspin dink: brush the ball low to high',
        'A topspin dink clears the net with more margin, then dips toward the opponent\'s feet. It is harder to attack than a flat dink.',
        "<p>The usual dink is pushed, with almost no spin. It works well, but if it rises a little too much, your opponent hits it down at you. The topspin dink solves that: you brush the ball from low to high, it crosses the net higher than usual, then drops quickly into the opponent's kitchen, often close to their feet.</p>"
        "<p>The motion is short. Paddle face under the ball, firm wrist, and you lift up while brushing the back of the ball, as if rolling it upward. The movement comes from the shoulder and the legs, not a flick of the wrist. Stay low and finish with the paddle in front of you, pointing up.</p>"
        "<p>Save this dink for balls that reach you at knee height or higher. On a very low ball, just above the ground, topspin is risky: go back to the pushed dink.</p>",
        'With a partner, cross-court in the kitchen, play 3 sets of 20 topspin dinks. Count the ones that land in the opposing kitchen. Aim for 15 out of 20, then alternate one topspin dink and one pushed dink.'),
 'fr': ('dink-lifte',
        'Avancé',
        'Le dink lifté : brossez la balle de bas en haut',
        "Un dink lifté passe le filet avec plus de marge puis plonge vers les pieds adverses. Il est plus difficile à attaquer qu'un dink plat.",
        "<p>Le dink habituel est poussé, presque sans effet. Il marche bien, mais s'il monte un peu trop, l'adversaire le frappe vers le bas sur vous. Le dink lifté règle ce problème : vous brossez la balle de bas en haut, elle passe le filet plus haut que d'habitude puis retombe vite dans la cuisine adverse, souvent près des pieds.</p>"
        "<p>Le geste est court. Face de la raquette sous la balle, poignet ferme, vous remontez en frottant l'arrière de la balle, comme pour la faire rouler vers le haut. Le mouvement vient de l'épaule et des jambes, pas d'un coup de poignet. Restez bas et finissez la raquette devant vous, vers le haut.</p>"
        "<p>Gardez ce dink pour les balles qui vous arrivent à hauteur de genou ou plus haut. Sur une balle très basse, juste au-dessus du sol, le lift est risqué : revenez au dink poussé.</p>",
        "Avec un partenaire, en croisé dans la cuisine, faites 3 séries de 20 dinks liftés. Comptez ceux qui retombent dans la cuisine adverse. Visez 15 sur 20, puis alternez un dink lifté et un dink poussé.")},
    {'date': '2027-01-03',
     'fr': ('smash-balle-haute',
            'Technique',
            'Sur une balle haute, smashez vers le bas sans forcer',
            "Une balle qui monte haut près du filet, c'est l'occasion de finir le point. Visez le sol, entre les adversaires ou à leurs pieds, plutôt que la puissance.",
            "<p>Quand l'adversaire vous renvoie une balle haute près du filet, l'envie est de frapper le plus fort possible. Résultat : la balle part dehors ou finit dans le filet. "
            "La balle de pickleball perd vite sa vitesse, donc c'est l'angle vers le sol qui fait la différence. Placez-vous sous la balle en reculant de côté, pas à reculons, "
            "l'épaule opposée tournée vers le filet et le bras libre pointé vers la balle.</p><p>Frappez devant vous, bras tendu, raquette tournée vers la cible. Visez le milieu entre les deux "
            "adversaires ou les pieds du joueur le plus proche : une balle qui rebondit haut devant eux leur laisse une chance de défendre, une balle plantée près de leurs pieds beaucoup moins. "
            "Attention à l'élan : après un smash de volée, ne posez pas le pied dans la cuisine. Et si le lob vous oblige à reculer jusqu'au fond, laissez rebondir et jouez une balle sûre "
            "plutôt qu'un smash en déséquilibre.</p>",
            "Au filet, un partenaire vous envoie des balles hautes qui retombent à environ un mètre derrière votre ligne de cuisine. Posez deux plots de l'autre côté, à un mètre derrière la "
            "ligne de cuisine adverse : l'un au centre, l'autre près d'une ligne de côté. Smashez 20 balles en visant les plots. Comptez celles qui tombent dans le terrain à moins d'un mètre "
            "d'un plot. Objectif : 12 sur 20."),
     'en': ('overhead-smash',
            'Technique',
            'On a high ball, smash down without forcing it',
            "A ball that pops up high near the net is your chance to end the point. Aim at the ground, between your opponents or at their feet, rather than going for power.",
            "<p>When your opponent sends you a high ball near the net, the temptation is to hit it as hard as you can. The result: the ball sails out or ends up in the net. "
            "A pickleball loses speed quickly, so the downward angle is what makes the difference. Get under the ball by stepping back sideways, not backpedaling, "
            "with your other shoulder turned toward the net and your free arm pointing at the ball.</p><p>Hit out in front, arm extended, paddle face toward the target. Aim between the two "
            "opponents or at the feet of the closest player: a ball that bounces high in front of them gives them a chance to defend, a ball driven down near their feet gives them much less. "
            "Watch your momentum: after smashing out of the air, don't step into the kitchen. And if the lob forces you all the way back, let it bounce and play a safe ball "
            "rather than an off-balance smash.</p>",
            "At the net, a partner feeds you high balls that come down about one meter behind your kitchen line. Place two cones on the other side, one meter behind the opponents' "
            "kitchen line: one in the middle, the other near a sideline. Smash 20 balls aiming at the cones. Count the ones that land in the court within one meter "
            "of a cone. Goal: 12 out of 20.")},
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
    {'date': '2026-12-27', 'objet': 'La lettre du dimanche · La règle des deux rebonds', 'accroche': "Semaine de Noël, semaine de règles : la balle sur la ligne, la règle des deux rebonds, puis le dink croisé, plus sûr qu'il n'y paraît. Et comme il fait froid dehors, on prend dix minutes pour s'échauffer. Joyeuses fêtes à toutes et à tous !"},
    {'date': '2027-01-03', 'objet': 'La lettre du dimanche · Pour 2027, un seul objectif, mais mesurable', 'accroche': "Pour bien commencer 2027 : un objectif mesurable et un carnet de jeu pour le suivre. Côté terrain, on boit pendant la séance, on brosse la balle au dink et on smashe vers le bas sur la balle haute. Bonne année !"},
]
