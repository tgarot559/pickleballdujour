"""Articles ciblés (FR) : une page par question précise que les joueurs tapent dans Google.
Chaque article : slug unique (jamais celui d'un guide), date de publication ISO, sources citées dans le corps.
Ajouter un article EN TÊTE de la liste, puis python3 build.py."""

ARTICLES = [
 {
  "slug": "ou-jouer-au-pickleball-la-rochelle",
  "date": "2026-11-30",
  "kicker": "Où jouer",
  "title": "Où jouer au pickleball à La Rochelle : clubs et tournois",
  "h1": "Où jouer au pickleball à La Rochelle ?",
  "desc": "Les clubs de pickleball autour de La Rochelle (Lagord, Périgny, Châtelaillon, île de Ré, Rochefort), où prendre des cours et les prochains tournois en Charente-Maritime.",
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
