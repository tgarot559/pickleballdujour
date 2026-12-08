"""Articles ciblés (FR) : une page par question précise que les joueurs tapent dans Google.
Chaque article : slug unique (jamais celui d'un guide), date de publication ISO, sources citées dans le corps.
Ajouter un article EN TÊTE de la liste, puis python3 build.py."""

ARTICLES = [
 {
  "slug": "pickleball-a-partir-de-quel-age",
  "date": "2026-12-08",
  "kicker": "Débuter",
  "title": "Pickleball : à partir de quel âge peut-on jouer ?",
  "h1": "Pickleball : à partir de quel âge peut-on jouer ?",
  "desc": "Pickleball et âge : dès quel âge un enfant peut jouer, à partir de quand la compétition FFT est possible (U14, U18), et le pickleball après 60 ans.",
  "answer": "Il n'y a pas d'âge minimum pour jouer au pickleball en loisir : un enfant qui sait tenir une raquette et suivre une balle peut s'y mettre, souvent vers 6 ou 7 ans. En compétition FFT, il faut avoir au moins 9 ans. Et il n'y a pas d'âge maximum : beaucoup de joueurs commencent après 50 ans.",
  "body": """
<h2>En loisir, pas d'âge minimum</h2>
<p>Aucune règle n'interdit à un enfant de jouer au pickleball pour le plaisir. Le terrain est petit, la balle est lente et la raquette est courte : c'est justement ce qui rend le sport accessible très tôt. Le vrai critère n'est pas l'âge mais la coordination. Si l'enfant arrive à renvoyer une balle qu'on lui lance doucement, il peut faire des échanges.</p>
<p>Le cadre de développement du joueur publié par Pickleball Canada va dans ce sens. Il décrit une première étape « S'amuser grâce au sport » entre 6 et 9 ans, avec des jeux sans compétition et sans élimination, puis une étape « Apprendre à s'entraîner » vers 8 à 12 ans, où l'on passe au terrain et au matériel standard. Le même document note que l'on peut entrer dans le sport à tout âge, mais que la plupart des joueurs le découvrent à l'âge adulte.</p>

<h2>Quel matériel pour un enfant ?</h2>
<p>Pour un jeune enfant, l'important est que la raquette ne soit pas trop lourde : une raquette d'entrée de gamme légère suffit largement, inutile d'acheter un modèle haut de gamme. Une balle indoor, plus lente et plus molle, est aussi plus facile à contrôler pour apprendre. Vous trouverez les repères pour choisir dans le guide <a href="/choisir-raquette-pickleball/">bien choisir sa raquette de pickleball</a>.</p>
<p>Pour les premières séances, rien n'oblige à utiliser tout le terrain. Jouer dans la zone près du filet, en petits échanges doux, permet à l'enfant de toucher beaucoup de balles et de garder le plaisir. C'est aussi un bon moyen de jouer en famille, parents et enfants ensemble.</p>

<h2>À partir de quel âge en compétition ?</h2>
<p>En France, les tournois homologués dépendent de la Fédération française de tennis. Son guide de la compétition pickleball 2025-2026 prévoit cinq catégories d'âge : U14, U18, Séniors, +50 ans et +70 ans. Les points à retenir pour un jeune :</p>
<ul>
<li>un joueur de 8 ans ou moins ne peut pas jouer en compétition ;</li>
<li>de 9 à 14 ans, on joue en U14, et l'on peut entrer dans un tableau séniors avec un certificat médical de non-contre-indication délivré par un médecin du sport ;</li>
<li>à partir de 15 ans, un jeune peut jouer en séniors sans condition particulière ;</li>
<li>dans tous les cas, il faut une licence FFT de l'année en cours, et présenter une pièce d'identité et l'attestation de licence le jour du tournoi.</li>
</ul>
<p>En U14 et en U18, tous les joueurs sont dans le même tableau, sans séries de niveau. Les tableaux jeunes restent rares : la plupart des tournois du calendrier sont réservés aux adultes. Pour voir ce qui se joue près de chez vous, utilisez la <a href="/tournois-pickleball/#recherche">recherche de tournois par ville</a>.</p>
<p>Aux États-Unis, la fédération USA Pickleball propose des tableaux juniors pour les moins de 18 ans dans certains tournois, avec trois groupes d'âge : 12 ans et moins, 13-14 ans et 15-16 ans.</p>

<h2>Et quand on est senior ?</h2>
<p>C'est l'autre force du pickleball : on peut commencer tard. Les échanges se jouent beaucoup près du filet, avec des balles lentes, et le terrain est bien plus petit qu'un court de tennis. Le club Pickleball Nice Trinité, par exemple, annonce des adhérents de 18 à 83 ans.</p>
<p>La compétition suit le même esprit, avec des catégories +50 ans et +70 ans à la FFT. Un joueur de 55 ans peut choisir de jouer en séniors ou en +50, selon ce qui lui convient. Si vous reprenez une activité physique après une longue pause, ou si vous avez un souci de santé, demandez l'avis de votre médecin avant de vous lancer : c'est lui qui connaît votre situation.</p>

<h2>Comment débuter, quel que soit l'âge</h2>
<p>Le plus simple est d'aller essayer dans un club. Beaucoup prêtent une raquette pour une séance découverte, et certains proposent des créneaux pour les jeunes ou des cours encadrés. Pour trouver un club, ouvrez la <a href="/carte/">carte du pickleball</a> ; pour un encadrant, la page <a href="/prof-de-pickleball/">trouver un prof de pickleball</a>. Les bases à connaître avant la première partie sont dans le guide <a href="/debuter-au-pickleball/">débuter au pickleball</a>, et les <a href="/regles-du-pickleball/">règles du pickleball</a> s'apprennent en une séance.</p>

<p class="note">Sources : <a href="https://www.liguetennis-caledonie.com/wp-content/uploads/2025/09/Guide-de-la-competition-pickleball-2025-2026.pdf" rel="nofollow">Guide de la compétition pickleball FFT 2025-2026</a> (catégories d'âge, licence, certificat médical) ; <a href="https://guidedudirigeant.fft.fr/wp-content/uploads/2026/01/Guide-organisation-tournoi-de-pickleball-FFT-2025-2026-Janvier-2026.pdf" rel="nofollow">Guide d'organisation d'un tournoi de pickleball FFT, janvier 2026</a> (catégories U14, U18, Séniors, +50, +70) ; <a href="https://pickleballcanada.org/wp-content/uploads/2026/05/2022-02-11-Pickleball-DLTJ-2019-FR.pdf" rel="nofollow">Pickleball Canada, Développement à long terme du joueur</a> (étapes par âge) ; <a href="https://usapickleball.org/juniors" rel="nofollow">USA Pickleball, Juniors</a> (groupes d'âge juniors). Les règles d'âge peuvent évoluer d'une saison à l'autre : vérifiez auprès de votre club ou de la FFT avant un tournoi.</p>
""",
  "faq": [
   ("À quel âge un enfant peut-il commencer le pickleball ?", "En loisir, il n'y a pas d'âge minimum. Dès que l'enfant sait renvoyer une balle lancée doucement, souvent vers 6 ou 7 ans, il peut faire des échanges avec une raquette légère."),
   ("Quel est l'âge minimum pour un tournoi FFT de pickleball ?", "9 ans. Selon le guide de la compétition FFT 2025-2026, un joueur de 8 ans ou moins ne peut pas jouer en compétition. De 9 à 14 ans, on joue en U14."),
   ("Peut-on commencer le pickleball à 60 ou 70 ans ?", "Oui. Le terrain est petit, la balle lente, et beaucoup de joueurs débutent après 50 ans. La FFT a même des catégories +50 et +70. Demandez l'avis de votre médecin si vous reprenez le sport après une longue pause."),
   ("Faut-il une licence pour qu'un enfant joue au pickleball ?", "En club, cela dépend : beaucoup demandent une licence FFT avec l'adhésion, renseignez-vous. Pour un tournoi homologué, une licence FFT de l'année en cours est obligatoire, quel que soit l'âge."),
  ],
 },
 {
  "slug": "jouer-au-pickleball-seul",
  "date": "2026-12-04",
  "kicker": "Débuter",
  "title": "Peut-on jouer au pickleball seul ? Simple et entraînement",
  "h1": "Peut-on jouer au pickleball seul ?",
  "desc": "Jouer en simple, s'entraîner contre un mur, travailler son service, trouver des partenaires : comment pratiquer le pickleball quand on est seul.",
  "answer": "Pour un match, il faut au moins deux joueurs : le pickleball se joue en simple (un contre un) ou en double. Seul, vous pouvez en revanche très bien vous entraîner : contre un mur, au service avec un panier de balles ou avec une machine lance-balles. Et pour trouver un adversaire, le jeu libre des clubs est fait pour ça.",
  "body": """
<h2>Un match demande au moins deux joueurs</h2>
<p>Le pickleball n'a pas de version en solitaire comme le squash contre un mur. Le règlement officiel prévoit deux formats : le <strong>double</strong>, de loin le plus joué en club, et le <strong>simple</strong>, un contre un. Si vous êtes seul, la vraie question est donc double : comment progresser sans partenaire, et comment en trouver un rapidement.</p>
<p>La bonne nouvelle, c'est que le pickleball est l'un des sports de raquette où l'on trouve le plus facilement avec qui jouer. La plupart des clubs organisent des créneaux de jeu libre où l'on arrive seul et où l'on tourne entre les terrains, avec des partenaires différents à chaque partie.</p>

<h2>Le simple : un contre un, mêmes règles</h2>
<p>Le simple se joue sur le même terrain que le double, 13,41 m sur 6,10 m, avec le même filet et la même cuisine. Les grandes règles ne changent pas : service à la cuillère en diagonale, rebond obligatoire de chaque côté avant de volleyer, interdiction de volleyer dans la cuisine, partie en 11 points avec 2 points d'écart.</p>
<p>Deux différences à connaître :</p>
<ul>
<li><strong>Le score n'a que deux chiffres</strong> : vos points, puis ceux de l'adversaire. Il n'y a pas de deuxième serveur.</li>
<li><strong>Le côté du service dépend de votre score</strong> : vous servez du côté droit quand votre score est pair (0, 2, 4…), du côté gauche quand il est impair.</li>
</ul>
<p>Sur le terrain, le simple est beaucoup plus physique. Vous couvrez seul toute la largeur, les échanges de fond comptent plus et le jeu au filet moins. Deux réflexes aident beaucoup : <a href="/conseils/simple-retour-profond/">retourner profond pour monter</a> et <a href="/conseils/simple-servir-rester-fond/">rester au fond après le service</a>. Le simple est aussi une bonne option quand vous n'êtes que deux, par exemple avec un ami ou en famille.</p>

<h2>S'entraîner seul contre un mur</h2>
<p>Un mur lisse, un sol plat et une balle suffisent pour un vrai entraînement. Le mur renvoie vite, ce qui oblige à préparer la raquette tôt et à frapper au bon moment. Quelques idées simples :</p>
<ul>
<li><strong>Tracez un repère à la hauteur du filet</strong>, environ 86 cm, avec du ruban adhésif ou de la craie. Visez juste au-dessus pour travailler des balles basses.</li>
<li><strong>Les dinks</strong> : placez-vous à environ 2 m du mur, la distance de la ligne de cuisine au filet, et enchaînez des petites balles douces qui touchent le mur juste au-dessus du repère.</li>
<li><strong>Les volées</strong> : rapprochez-vous et enchaînez sans laisser rebondir, raquette haute devant vous. C'est l'exercice le plus efficace pour les réflexes au filet.</li>
<li><strong>Coup droit et revers</strong> : reculez de quelques mètres, laissez rebondir et alternez les deux côtés pour ne pas négliger le revers.</li>
</ul>
<p>Prenez une balle outdoor si vous jouez dehors contre un mur en béton : elle résiste mieux à l'usure et au vent. La différence entre les deux balles est expliquée dans l'article <a href="/balle-pickleball-indoor-ou-outdoor/">balle indoor ou outdoor</a>.</p>

<h2>Sur un terrain, sans partenaire</h2>
<p>Si vous avez accès à un terrain libre, le service est le coup idéal à travailler seul. C'est le seul coup du jeu que vous contrôlez entièrement. Prenez un panier de balles, posez des cibles au fond du carré de service adverse (un cône, une serviette, un plot) et servez en visant la profondeur. Changez de côté régulièrement, comme en match. Le conseil <a href="/conseils/service-profond/">servir profond</a> détaille pourquoi la longueur compte plus que la vitesse.</p>
<p>Vous pouvez aussi travailler le troisième coup en vous lançant la balle à la main depuis le fond, puis en jouant un amorti qui doit retomber dans la cuisine adverse. C'est un exercice répétitif, mais c'est le coup qui fait le plus progresser en double : voir le conseil sur le <a href="/conseils/troisieme-coup-drop/">troisième coup amorti</a>.</p>
<p>Certains clubs et complexes disposent de machines lance-balles, qui envoient des balles à la vitesse et à l'endroit voulus. Renseignez-vous auprès de votre club avant d'en acheter une : c'est un investissement important pour un usage personnel.</p>

<h2>Trouver des partenaires quand on est seul</h2>
<p>Pour jouer de vrais matchs, le plus simple est de rejoindre un club. Arriver seul est la norme : les créneaux de jeu libre fonctionnent par rotation, et les joueurs habitués accueillent volontiers les nouveaux. Beaucoup de clubs prêtent une raquette pour une première séance.</p>
<ul>
<li>Repérez les clubs près de chez vous sur la <a href="/carte/">carte du pickleball</a>.</li>
<li>Pour progresser vite avec un encadrant, consultez la liste des clubs qui donnent des cours sur la page <a href="/prof-de-pickleball/">trouver un prof de pickleball</a>.</li>
<li>Les tournois sont aussi un bon moyen de rencontrer des joueurs de votre niveau : voir la <a href="/tournois-pickleball/#recherche">recherche de tournois par ville</a>.</li>
</ul>
<p>Si vous découvrez tout juste le sport, le guide <a href="/debuter-au-pickleball/">débuter au pickleball</a> récapitule le matériel, les règles de base et les formats à deux, à trois ou à quatre.</p>

<p class="note">Sources : <a href="https://usapickleball.org/what-is-pickleball/official-rules/" rel="nofollow">règlement officiel USA Pickleball</a>, repris par la FFT pour le pickleball en France (formats simple et double, dimensions du terrain et du filet, règles de service et de score en simple). Une info à corriger ? Écrivez-moi sur <a href="https://www.linkedin.com/in/thierry-garot">LinkedIn</a>, je mets à jour.</p>
""",
  "faq": [
   ("Peut-on jouer au pickleball à deux ?", "Oui, c'est le simple : un joueur de chaque côté, sur le même terrain qu'en double. C'est plus physique, car chacun couvre toute la largeur."),
   ("Comment compte-t-on les points en simple ?", "Avec deux chiffres : le score du serveur, puis celui du receveur. Le serveur sert à droite quand son score est pair et à gauche quand il est impair."),
   ("Comment s'entraîner au pickleball sans partenaire ?", "Contre un mur avec un repère à 86 cm pour les dinks et les volées, ou sur un terrain avec un panier de balles pour travailler le service et le troisième coup."),
   ("Peut-on aller dans un club sans partenaire ?", "Oui. Les créneaux de jeu libre fonctionnent par rotation : on arrive seul et on change de partenaire à chaque partie."),
  ],
 },
 {
  "slug": "balle-pickleball-indoor-ou-outdoor",
  "date": "2026-12-01",
  "kicker": "Matériel",
  "title": "Balle de pickleball indoor ou outdoor : laquelle choisir ?",
  "h1": "Balle de pickleball indoor ou outdoor : laquelle choisir ?",
  "desc": "Trous, poids, dureté, rebond : ce qui distingue une balle de pickleball indoor d'une balle outdoor, et laquelle prendre selon votre salle ou votre terrain.",
  "answer": "Prenez une balle indoor (environ 26 gros trous, plus légère et plus souple) pour jouer en gymnase, et une balle outdoor (environ 40 petits trous, plus lourde et plus dure) pour jouer dehors. Les deux respectent les mêmes règles officielles : la différence tient au sol, au vent et à la sensation de frappe.",
  "body": """
<h2>Ce que disent les règles</h2>
<p>Le règlement officiel, celui de USA Pickleball repris par la Fédération française de tennis, ne fait pas deux catégories de balles. Il fixe un seul cadre : une balle ronde en matière plastique moulée, lisse, d'un diamètre compris entre 7,29 et 7,54 cm, d'un poids entre 22,1 et 26,5 g, percée de 26 à 40 trous ronds. Lâchée de 78 pouces (environ 2 m) sur une dalle de granit, elle doit rebondir entre 30 et 34 pouces (76 à 86 cm).</p>
<p>« Indoor » et « outdoor » sont donc des choix de fabrication à l'intérieur de ces limites. Les fabricants placent la balle d'intérieur près d'un bout de la fourchette, la balle d'extérieur près de l'autre.</p>

<h2>La balle indoor : légère, souple, plus lente</h2>
<p>Une balle indoor a en général autour de 26 trous, plus gros. Elle est plus légère et son plastique est plus tendre. Résultat sur le terrain :</p>
<ul>
<li>elle va moins vite et rebondit un peu moins haut, ce qui laisse plus de temps pour se placer ;</li>
<li>elle se contrôle facilement, ce qui aide les débutants et rallonge les échanges ;</li>
<li>elle accroche bien les sols de gymnase lisses (parquet, revêtement synthétique) sans glisser.</li>
</ul>
<p>Dehors, ses défauts apparaissent vite : le moindre vent la dévie, et un sol rugueux comme le béton ou la résine extérieure l'use rapidement.</p>

<h2>La balle outdoor : lourde, dure, plus rapide</h2>
<p>Une balle outdoor a en général autour de 40 trous, plus petits, des parois plus épaisses et un plastique plus dur. Elle pèse plus lourd. Ce qui change :</p>
<ul>
<li>elle tient sa trajectoire par vent léger, ce qui est indispensable sur un terrain ouvert ;</li>
<li>elle va plus vite et rebondit plus franchement : les échanges sont plus courts et plus punchy ;</li>
<li>elle résiste mieux à l'abrasion des surfaces extérieures.</li>
</ul>
<p>Son point faible est la casse. Plus le plastique est dur, plus il devient cassant quand il fait froid. En hiver, une balle outdoor peut se fendre après quelques parties : surveillez-la et changez-la dès qu'elle n'est plus ronde ou qu'elle fait un bruit différent.</p>

<h2>Laquelle choisir selon votre situation</h2>
<p>Le plus simple est de vous caler sur le lieu où vous jouez le plus souvent.</p>
<ul>
<li><strong>Vous jouez en gymnase ou en salle de club</strong> : balle indoor. C'est ce que la plupart des clubs utilisent l'hiver en France.</li>
<li><strong>Vous jouez dehors</strong> (court de tennis tracé ou terrain extérieur) : balle outdoor, sans hésiter, surtout en bord de mer.</li>
<li><strong>Vous jouez sous une halle couverte mais ouverte au vent</strong>, ou sur un sol de court de tennis en salle, assez rugueux : la balle outdoor est souvent le meilleur compromis.</li>
<li><strong>Vous débutez et ne savez pas encore</strong> : demandez au club quelle balle il utilise. Mieux vaut vous habituer à celle de vos futures parties.</li>
</ul>
<p>Dans le doute, avoir un tube de chaque n'est pas un luxe : les balles s'achètent par lots et ne coûtent pas cher comparées à une raquette. Pour la raquette justement, le guide <a href="/choisir-raquette-pickleball/">choisir sa raquette de pickleball</a> vous aide à ne pas vous tromper, et les boutiques spécialisées sont listées sur la page <a href="/boutique-pickleball/">où acheter son matériel</a>.</p>

<h2>Et en tournoi ?</h2>
<p>En tournoi, vous n'avez pas le choix : l'organisateur impose une balle précise et l'annonce en général dans le règlement de l'épreuve. Pour les compétitions sanctionnées, la balle doit figurer sur la liste des balles approuvées par la fédération organisatrice. Si vous préparez un tournoi, entraînez-vous quelques semaines avec la balle annoncée : le passage d'une balle souple à une balle dure change le timing des volées et des amortis. Les prochaines dates près de chez vous sont dans la <a href="/tournois-pickleball/#recherche">recherche de tournois par ville</a>.</p>

<h2>Faire durer vos balles</h2>
<p>Quelques réflexes simples allongent leur vie : gardez-les à température ambiante plutôt que dans un coffre de voiture en plein été ou en plein hiver, ne jouez pas avec une balle fendue (elle rebondit mal et fausse l'échange), et réservez les balles neuves aux matchs, les anciennes aux exercices. Pour vos premières séances, le guide <a href="/debuter-au-pickleball/">débuter au pickleball</a> récapitule tout le matériel utile, et la <a href="/carte/">carte des clubs</a> vous indique où jouer près de chez vous.</p>

<p class="note">Sources : <a href="https://usapickleball.org/what-is-pickleball/official-rules/" rel="nofollow">règlement officiel USA Pickleball</a>, chapitre sur les caractéristiques de la balle (dimensions, poids, nombre de trous, rebond), repris par la FFT pour le pickleball en France ; <a href="https://www.selkirk.com/blogs/paddles-and-product-education/the-difference-between-indoor-and-outdoor-pickleballs" rel="nofollow">fiche Selkirk sur les balles indoor et outdoor</a>. Une info à corriger ? Écrivez-moi sur <a href="https://www.linkedin.com/in/thierry-garot">LinkedIn</a>, je mets à jour.</p>
""",
  "faq": [
   ("Peut-on jouer dehors avec une balle indoor ?", "Oui, mais elle sera déviée par le moindre vent et s'usera vite sur un sol rugueux. Pour jouer dehors régulièrement, une balle outdoor est bien plus adaptée."),
   ("Combien de trous a une balle de pickleball ?", "Le règlement autorise de 26 à 40 trous ronds. Les balles indoor en ont en général autour de 26, plus gros, et les balles outdoor autour de 40, plus petits."),
   ("Pourquoi ma balle outdoor casse-t-elle en hiver ?", "Le plastique dur des balles d'extérieur devient plus cassant au froid. C'est normal : changez la balle dès qu'elle est fendue ou n'est plus ronde."),
   ("Quelle balle pour un débutant ?", "Celle du lieu où vous jouez : indoor en gymnase, outdoor dehors. La balle indoor, plus lente, est un peu plus facile à contrôler pour apprendre."),
  ],
 },
 {
  "slug": "ou-jouer-au-pickleball-la-rochelle",
  "date": "2026-11-30",
  "kicker": "Où jouer",
  "title": "Pickleball à La Rochelle : où jouer, clubs, cours et tournois",
  "h1": "Où jouer au pickleball à La Rochelle ?",
  "desc": "Pickleball à La Rochelle : les clubs autour de la ville (Lagord, Périgny, Châtelaillon, île de Ré, Rochefort), les cours et les prochains tournois en Charente-Maritime.",
  "answer": "À La Rochelle même, il n'y a pas encore de club de pickleball recensé. Les plus proches sont à Lagord et à Périgny, à 10 minutes du centre, puis à Châtelaillon-Plage, sur l'île de Ré et à Rochefort. La Charente-Maritime compte une trentaine de clubs.",
  "body": """
<h2>Les clubs les plus proches de La Rochelle</h2>
<p>Autour de La Rochelle, le pickleball se joue surtout dans des clubs de tennis qui ont ouvert une section. Voici ceux recensés dans l'agglomération et juste à côté, du plus proche au plus éloigné du centre-ville.</p>
<ul>
<li><strong>Lagord Tennis Squash</strong>, avenue du Fief des Jarries à Lagord. Le club le plus proche du centre, au nord de la ville. <a href="https://lagordtennissquash.com/" rel="nofollow">Site du club</a>.</li>
<li><strong>Impact Stadium</strong>, 24 avenue Paul Langevin à Périgny. Un complexe sportif à l'est de l'agglomération, pratique si vous habitez Aytré, Puilboreau ou Dompierre.</li>
<li><strong>Tennis Club de Châtelaillon</strong>, rue des Tennis à Châtelaillon-Plage, à 15 minutes au sud. L'<strong>Amicale Pickleball Châtelaillon</strong>, créée en 2026, y joue plusieurs fois par semaine, avec des rencontres amicales contre les clubs voisins. <a href="https://pickledeck.com/c/pickleballchatel" rel="nofollow">Page de l'amicale</a>.</li>
<li><strong>Tennis et Padel des Pertuis</strong>, à La Couarde-sur-Mer, sur l'île de Ré. Cours et stages de pickleball toute l'année, en français et en anglais.</li>
<li><strong>Rochefort SA Tennis</strong>, complexe du Polygone à Rochefort, à 30 minutes au sud.</li>
</ul>
<p>Les horaires changent souvent d'une saison à l'autre : appelez ou écrivez au club avant de venir. Beaucoup prêtent une raquette pour une première séance.</p>

<h2>Où prendre des cours ?</h2>
<p>Pour apprendre avec un encadrant, deux adresses annoncent publiquement des cours dans le département : <strong>Tennis et Padel des Pertuis</strong> sur l'île de Ré, et l'<strong>Aulnay Loulay Tennis Club</strong>, dont les initiateurs encadrent des séances à Aulnay et à Loulay. Les autres clubs proposent surtout du jeu libre et des séances découverte. La liste complète est sur la page <a href="/prof-de-pickleball/">trouver un prof de pickleball</a>.</p>

<h2>Le niveau en Charente-Maritime</h2>
<p>Au classement FFT de novembre 2026, deux clubs du département sortent du lot en compétition : le Tennis Club de Châtelaillon, avec 37 joueurs classés, et le club de Port-d'Envaux, près de Saintes, avec 36. Si vous cherchez des partenaires qui jouent des tournois, c'est par là qu'il faut regarder. Le pays royannais est le secteur le plus fourni en clubs (Vaux-sur-Mer, Saint-Georges-de-Didonne, Médis, Saujon, Breuillet, Étaules).</p>

<h2>Les prochains tournois près de La Rochelle</h2>
<p>Le prochain tournoi homologué dans le département est l'<strong>Open K100 de Noël d'Aulnay</strong>, les 12 et 13 décembre 2026. Pour voir tous les tournois à venir autour de chez vous, avec la distance, utilisez la <a href="/tournois-pickleball/#recherche">recherche de tournois par ville</a>.</p>

<h2>Débuter sans se ruiner</h2>
<p>Pour essayer, une raquette d'entrée de gamme et quelques balles outdoor suffisent : elles résistent mieux au vent, ce qui compte sur la côte. Tout ce qu'il faut savoir pour vos premières parties est dans le guide <a href="/debuter-au-pickleball/">débuter au pickleball</a>, et les clubs du reste de la France sont sur la <a href="/carte/">carte du pickleball</a>.</p>

<p class="note">Sources : annuaire des clubs de pickleball-store.fr (Charente-Maritime) et classement FFT de novembre 2026 qu'il cite, calendrier des tournois de Pickleball du Jour, pages publiques des clubs. Vous gérez un club du secteur et une info est à corriger ? Écrivez-moi sur <a href="https://www.linkedin.com/in/thierry-garot">LinkedIn</a>, je mets à jour.</p>
""",
  "faq": [
   ("Y a-t-il un club de pickleball à La Rochelle même ?", "Pas encore de club recensé dans la commune. Les plus proches sont Lagord Tennis Squash à Lagord et Impact Stadium à Périgny, à une dizaine de minutes du centre."),
   ("Où prendre des cours de pickleball en Charente-Maritime ?", "Tennis et Padel des Pertuis, à La Couarde-sur-Mer sur l'île de Ré, et l'Aulnay Loulay Tennis Club annoncent des cours ou des séances encadrées."),
   ("Faut-il avoir sa raquette pour essayer ?", "Non. La plupart des clubs prêtent une raquette pour une séance découverte. Demandez-le au club avant de venir."),
   ("Quel est le prochain tournoi de pickleball près de La Rochelle ?", "L'Open K100 de Noël d'Aulnay, les 12 et 13 décembre 2026. Le calendrier complet est sur la page des tournois de Pickleball du Jour."),
  ],
 },
]
