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
        "date": "2026-12-01",
        "fr": (
            "simple-servir-rester-fond",
            "Simple",
            "En simple, servez long et restez au fond",
            "En simple, le retour doit rebondir avant que vous le jouiez. Après votre service, restez donc derrière la ligne de fond, prêt à frapper.",
            "<p>Au service, la règle des deux rebonds s'applique aussi en simple : le retour adverse doit toucher le sol dans votre camp avant que vous puissiez le jouer. Si vous avancez juste après avoir servi, vous risquez de vous retrouver au milieu du terrain avec une balle qui rebondit dans vos pieds.</p><p>Le bon réflexe : servez profond, vers la ligne de fond adverse, puis faites un petit pas en arrière et attendez. Un service long oblige l'adversaire à retourner depuis le fond, et son retour arrive moins vite et moins bas. Vous jouez ensuite votre troisième coup posé, en avançant seulement si la balle vous le permet.</p>",
            "Servez 20 balles en visant le dernier tiers de la zone de service adverse (posez un plot ou une serviette à environ un mètre de la ligne de fond). Comptez les services qui tombent dans cette zone. Objectif : 12 sur 20, puis 15 sur 20 la semaine suivante.",
        ),
        "en": (
            "singles-serve-stay-back",
            "Singles",
            "In singles, serve deep and stay back",
            "In singles, the return must bounce before you play it. So after your serve, stay behind the baseline, ready to hit.",
            "<p>The two-bounce rule applies in singles too: the return has to land in your court before you can play it. If you move forward right after serving, you may end up mid-court with a ball bouncing at your feet.</p><p>The right habit: serve deep toward your opponent's baseline, take a small step back and wait. A deep serve forces your opponent to return from the back, so the return comes slower and higher. You then play a controlled third shot and only move in when the ball lets you.</p>",
            "Serve 20 balls aiming at the last third of your opponent's service box (put a cone or a towel about one meter from the baseline). Count the serves that land in that zone. Goal: 12 out of 20, then 15 out of 20 the following week.",
        ),
    },
    {
        "date": "2026-12-02",
        "fr": (
            "zone-transition-arret",
            "Avancé",
            "Dans la zone de transition, arrêtez-vous avant de frapper",
            "Entre le fond et la cuisine, la zone de transition piège ceux qui frappent en courant. Marquez un temps d'arrêt quand l'adversaire touche la balle.",
            "<p>Quand vous montez vers la cuisine, vous traversez la zone de transition, cette partie du terrain où les balles arrivent souvent dans les pieds. L'erreur fréquente, c'est de continuer à avancer au moment où l'adversaire frappe : vous êtes déséquilibré et le coup part trop haut ou dans le filet.</p><p>Prenez l'habitude d'un petit sautillement d'arrêt, pieds écartés, au moment exact où l'adversaire touche la balle. Vous voyez ainsi où elle part, vous jouez un reset propre, puis vous reprenez votre avancée. Mieux vaut trois avancées courtes et maîtrisées qu'une seule course qui se termine par une faute.</p>",
            "Avec un partenaire au filet qui vous renvoie des balles dans les pieds, partez du fond et montez vers la cuisine en marquant un arrêt à chacune de ses frappes. Jouez 10 montées. Comptez celles où vous atteignez la cuisine sans faute. Objectif : 7 sur 10.",
        ),
        "en": (
            "transition-zone-split-step",
            "Advanced",
            "In the transition zone, stop before you hit",
            "Between the baseline and the kitchen, the transition zone punishes players who hit on the run. Pause as your opponent makes contact.",
            "<p>On your way to the kitchen, you cross the transition zone, the part of the court where balls often land at your feet. The common mistake is to keep moving forward while your opponent hits: you are off balance, and the shot goes too high or into the net.</p><p>Get used to a small split step, feet apart, at the exact moment your opponent contacts the ball. You see where it is going, you play a clean reset, then you move in again. Three short, controlled steps forward beat one long run that ends in an error.</p>",
            "With a partner at the net feeding balls at your feet, start at the baseline and work your way to the kitchen, split-stepping on each of their hits. Do 10 runs. Count the ones where you reach the kitchen without an error. Goal: 7 out of 10.",
        ),
    },
    {
        "date": "2026-12-03",
        "fr": (
            "premier-tournoi-preparer",
            "Compétition",
            "Votre premier tournoi : préparez-le une semaine avant",
            "Un premier tournoi se joue aussi avant d'arriver au club. Une semaine de préparation simple évite la plupart des mauvaises surprises.",
            "<p>Commencez par lire la fiche du tournoi en entier : catégorie, format (poules puis tableau, ou élimination directe), balle utilisée, horaires de convocation et conditions d'inscription, comme une licence si elle est demandée. Si la balle n'est pas celle de votre club, essayez de vous entraîner avec au moins une fois avant.</p><p>Calez ensuite deux séances de matchs complets avec votre partenaire, en comptant les points à voix haute comme en compétition. Décidez à l'avance qui prend les balles du milieu et sur quel côté chacun joue. La veille, préparez votre sac : deux raquettes si possible, de l'eau, de quoi manger, un sweat. Le jour J, arrivez en avance pour vous échauffer sur place.</p>",
            "Cette semaine, jouez deux matchs complets à 11 points avec votre partenaire de tournoi, score annoncé à chaque service. Notez qui a pris les balles du milieu et combien sont passées entre vous deux. Objectif : 2 balles du milieu perdues au maximum par match.",
        ),
        "en": (
            "first-tournament-prepare",
            "Competition",
            "Your first tournament: start preparing a week ahead",
            "A first tournament is also won before you get to the venue. One week of simple preparation avoids most bad surprises.",
            "<p>Start by reading the tournament page in full: category, format (pool play then a bracket, or straight elimination), the ball used, check-in times and entry requirements, such as a membership if one is required. If the ball is not the one your club uses, try to practice with it at least once beforehand.</p><p>Then book two sessions of full games with your partner, calling the score out loud as in competition. Decide in advance who takes the balls down the middle and which side each of you plays. The day before, pack your bag: two paddles if possible, water, food and a sweatshirt. On the day, arrive early to warm up on site.</p>",
            "This week, play two full games to 11 with your tournament partner, calling the score before every serve. Note who took the balls down the middle and how many went between you. Goal: no more than 2 middle balls lost per game.",
        ),
    },
    {
        "date": "2026-12-04",
        "fr": (
            "bloquer-acceleration",
            "Avancé",
            "Contre une accélération, bloquez sans frapper",
            "Face à une balle accélérée au filet, le réflexe de frapper fort fait souvent la faute. Un petit bloc, raquette devant soi, suffit.",
            "<p>Quand l'adversaire accélère depuis la cuisine, vous avez très peu de temps. Si vous essayez de répondre par un grand geste, la balle part dans le filet ou très loin. Gardez la raquette devant la poitrine, face de raquette légèrement ouverte, et contentez-vous d'opposer la raquette à la balle, sans armer.</p><p>Le bloc absorbe la vitesse et renvoie une balle courte et basse, souvent dans la cuisine adverse. C'est ce qui remet l'échange à zéro. Pour y arriver, il faut des genoux un peu fléchis et la raquette déjà haute avant l'accélération, pas une fois la balle partie.</p>",
            "Face à un partenaire qui accélère vers votre poitrine depuis la cuisine, à vitesse moyenne, bloquez 20 balles en visant sa cuisine. Comptez les blocs qui retombent dans la cuisine. Objectif : 12 sur 20, puis augmentez la vitesse.",
        ),
        "en": (
            "block-the-speed-up",
            "Advanced",
            "Against a speed-up, block instead of swinging",
            "When a ball is sped up at you at the net, the reflex to hit hard often ends in an error. A small block, paddle in front, is enough.",
            "<p>When your opponent speeds the ball up from the kitchen, you have very little time. If you try to answer with a big swing, the ball goes into the net or long. Keep your paddle in front of your chest, face slightly open, and simply put the paddle in the ball's path without a backswing.</p><p>The block absorbs the pace and sends back a short, low ball, often into the opponent's kitchen. That resets the rally. To make it work, your knees need to be slightly bent and your paddle already up before the speed-up, not after the ball has left.</p>",
            "With a partner speeding balls at your chest from the kitchen at medium pace, block 20 balls aiming at their kitchen. Count the blocks that land in the kitchen. Goal: 12 out of 20, then increase the pace.",
        ),
    },
    {
        "date": "2026-12-05",
        "fr": (
            "flechir-jambes-dink",
            "Technique",
            "Au dink, pliez les jambes, pas le dos",
            "Pour aller chercher une balle basse au dink, descendez avec les jambes. Le dos reste droit et la balle part plus juste.",
            "<p>Le dink se joue souvent sur des balles qui rebondissent bas, juste devant vous. Le réflexe naturel, c'est de se pencher en avant en pliant le dos. Résultat : la tête bouge, la raquette arrive en retard et la balle monte trop ou finit dans le filet.</p><p>Fléchissez plutôt les genoux pour amener vos yeux et votre raquette plus près de la balle. Gardez le buste à peu près droit et le geste court, poussé depuis l'épaule. Vous gagnez en précision, et votre dos vous dira merci après deux heures de jeu.</p>",
            "Faites 3 séries de 20 dinks en diagonale avec un partenaire en vous imposant de toucher la balle genoux fléchis, buste droit (demandez-lui de vous le signaler). Comptez les dinks qui retombent dans la cuisine. Objectif : 15 sur 20 par série.",
        ),
        "en": (
            "bend-knees-dink",
            "Technique",
            "When dinking, bend your knees, not your back",
            "To reach a low ball when dinking, go down with your legs. Your back stays straight and the ball goes where you want.",
            "<p>Dinks are often played on balls that bounce low, just in front of you. The natural reflex is to lean forward and bend at the waist. As a result, your head moves, the paddle arrives late and the ball pops up or ends in the net.</p><p>Bend your knees instead, to bring your eyes and paddle closer to the ball. Keep your upper body roughly upright and the stroke short, pushed from the shoulder. You gain accuracy, and your back will thank you after two hours of play.</p>",
            "Do 3 sets of 20 cross-court dinks with a partner, making sure you hit with bent knees and an upright upper body (ask them to tell you when you don't). Count the dinks that land in the kitchen. Goal: 15 out of 20 per set.",
        ),
    },
    {
        "date": "2026-12-06",
        "fr": (
            "simple-passing-ligne",
            "Simple",
            "En simple, le passing le long de la ligne",
            "Quand l'adversaire monte au filet en simple, le passing le long de la ligne est souvent le coup le plus sûr pour le déborder.",
            "<p>En simple, un seul joueur doit couvrir toute la largeur du terrain au filet. S'il monte au centre, les deux couloirs sont ouverts. Le passing le long de la ligne prend le chemin le plus court : l'adversaire a moins de temps pour réagir. En revanche, le filet y est un peu plus haut qu'au centre (91 cm près des poteaux, 86 cm au milieu), donc la marge est plus faible : ce coup demande de la précision.</p><p>Visez un mètre à l'intérieur de la ligne de côté, pas la ligne elle-même, et frappez à hauteur de hanche, une balle qui descend en passant le filet. Si l'adversaire couvre bien la ligne, la diagonale s'ouvre au coup suivant. Variez, mais gardez le long de la ligne comme coup de base.</p>",
            "Placez un plot à un mètre de la ligne de côté, près de la ligne de fond adverse. Un partenaire au filet, au centre, vous envoie 20 balles moyennes. Jouez le long de la ligne. Comptez les balles qui passent le partenaire et restent dans le terrain. Objectif : 10 sur 20.",
        ),
        "en": (
            "singles-down-the-line-pass",
            "Singles",
            "In singles, the down-the-line passing shot",
            "When your opponent comes to the net in singles, a down-the-line pass is often the safest way to get past them.",
            "<p>In singles, one player has to cover the whole width of the court at the net. If they come in through the middle, both lines are open. The down-the-line pass takes the shortest path, so your opponent has less time to react. On the other hand, the net is slightly higher there than in the middle (36 inches near the posts, 34 in the center), so the margin is smaller: this shot requires accuracy.</p><p>Aim one meter inside the sideline, not at the line itself, and hit at hip height with a ball that dips as it crosses the net. If your opponent covers the line well, the cross-court opens on the next shot. Mix it up, but keep down the line as your base shot.</p>",
            "Put a cone one meter inside the sideline, near your opponent's baseline. A partner at the net, in the middle, feeds you 20 medium balls. Play them down the line. Count the balls that get past your partner and land in. Goal: 10 out of 20.",
        ),
    },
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
        "accroche": "Semaine chargée au filet : varier ses dinks, contre-attaquer devant soi, et en simple, se replacer après chaque coup. On termine avec un peu de mental, parce qu'une faute ne devrait coûter qu'un point.",
    },
]
