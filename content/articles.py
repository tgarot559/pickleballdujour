"""Articles ciblés (FR) : une page par question précise que les joueurs tapent dans Google.
Chaque article : slug unique (jamais celui d'un guide), date de publication ISO, sources citées dans le corps.
Ajouter un article EN TÊTE de la liste, puis python3 build.py."""

ARTICLES = [
 {
  "slug": "regles-pickleball-2027",
  "date": "2026-12-30",
  "kicker": "Règles",
  "title": "Règles 2027 : ce qui change vraiment",
  "h1": "Règles 2027 : ce qui change vraiment",
  "desc": "Le règlement officiel USA Pickleball 2027 entre en vigueur le 1er janvier aux États-Unis et au Canada : les 8 changements qui comptent en jeu libre, ce qui ne change pas, et ce que cela signifie pour les joueurs en France.",
  "answer": "Le règlement officiel 2027 de USA Pickleball s'applique dès le 1er janvier 2027 aux États-Unis et au Canada. En jeu libre, les changements qui comptent : réagir avant le retour de service en cas d'erreur de serveur ou de point non annoncé, faute immédiate si l'on souffle sur la balle, possibilité de redonner sa raquette à son partenaire en plein échange, et les 10 secondes pour servir qui ne sont plus une faute directe. Le pointage traditionnel reste la norme. En France, les compétitions suivent le règlement de la FFT, largement aligné, qui n'a pas encore publié d'adoption point par point de cette édition.",
  "body": """
<p>Le nouveau règlement officiel de USA Pickleball entre en vigueur le 1er janvier 2027 aux États-Unis et au Canada. C'est le règlement de référence mondial, celui dont s'inspire largement le règlement français.</p>
<p>Voici les changements qui comptent vraiment pour vos parties, surtout celles sans arbitre, et ce qui ne change pas.</p>
<img src="/img/photos/regles-1400.jpg" srcset="/img/photos/regles-900.jpg 900w, /img/photos/regles-1400.jpg 1400w" sizes="(max-width: 820px) 100vw, 760px" alt="Jeune joueur en fente basse" width="1400" height="900" loading="lazy" style="width:100%;height:auto;border-radius:12px">

<h2>Si personne n'a annoncé le point avant le service (règle 6.G)</h2>
<p>C'est nouveau, et c'est la situation la plus fréquente en jeu libre.</p>
<p>Si le service part sans que le point ait été annoncé, n'importe quel joueur peut arrêter l'échange pour demander l'annonce, mais seulement avant que le retour de service soit frappé. L'échange est alors rejoué, avec le point annoncé correctement.</p>
<p>Si vous arrêtez l'échange après le retour, c'est faute contre vous. Et si l'échange va jusqu'au bout, son résultat compte.</p>

<h2>Erreur de serveur ou de position : réagir avant le retour (règle 5.C.1)</h2>
<p>Vous réalisez que le mauvais joueur sert, ou que les positions sont inversées ?</p>
<p>Vous devez arrêter le jeu avant le retour de service. Après le retour, même si vous aviez raison, arrêter l'échange devient une faute contre vous, et le point se poursuit normalement.</p>

<h2>Le service caché par le serveur ou son partenaire (règle 7.B.3.a)</h2>
<p>Si le serveur, ou son partenaire, vous masque la sortie de balle au moment du service, vous pouvez demander à ce que le service soit rejoué.</p>
<p>La demande doit partir avant votre retour, et avant que la balle soit morte. En revanche, si c'est votre propre partenaire qui vous bloque la vue, la règle ne s'applique pas.</p>

<h2>Souffler sur la balle ou l'éventer : faute immédiate (règles 10.C et 10.C.6)</h2>
<p>Il est désormais interdit de souffler sur la balle, ou de faire des gestes avec la main, la raquette ou la casquette pour influencer sa trajectoire, par exemple pour l'empêcher de retomber de votre côté du filet ou la pousser dehors.</p>
<p>Le simple fait d'essayer suffit : c'est une faute immédiate, même si la balle ne bouge pas.</p>

<h2>La raquette échappée par votre partenaire</h2>
<p>Si votre partenaire laisse tomber sa raquette pendant un échange, vous avez le droit de la ramasser et de la lui redonner, en plein jeu.</p>
<p>Une limite stricte : vous ne devez jamais frapper la balle pendant que vous tenez ou transportez les deux raquettes en même temps.</p>

<h2>Signaler une gêne : pendant que la balle est encore en jeu</h2>
<p>Une gêne extérieure (balle d'un terrain voisin, objet sur le terrain) doit être signalée pendant que la balle est encore en jeu, avant qu'elle soit morte.</p>
<p>Et si vous voulez demander l'avis de vos adversaires sur un point litigieux, faites-le avant que l'annonce du point suivant commence.</p>

<h2>Ne pas gêner l'adversaire qui traverse le plan du filet</h2>
<p>Quand une balle rebondit de votre côté et repart vers le camp adverse, à cause du vent ou d'un fort effet rétro, votre adversaire a le droit de passer sa raquette au-dessus du filet pour la frapper. Vous ne devez pas bloquer son passage ni le gêner dans son mouvement.</p>
<p>Précision : si une balle qui revient ainsi touche la barre transversale ou le support central à l'intérieur de votre terrain, sans que le joueur l'ait touchée, l'échange est rejoué.</p>

<h2>Les 10 secondes pour servir : ce n'est plus une faute (règle 6.D)</h2>
<p>Le serveur dispose toujours de 10 secondes après l'annonce complète du point pour servir.</p>
<p>La nouveauté : dépasser ce délai n'est plus une faute immédiate. En match arbitré, l'arbitre donne d'abord un avertissement verbal, puis un avertissement technique. En jeu libre, rappelez simplement le délai courtoisement au serveur, et réannoncez le point.</p>
<p>Autre précision : si le serveur échappe la balle après l'annonce et qu'un élément extérieur l'empêche de la récupérer, le point est réannoncé et le compte des 10 secondes repart de zéro.</p>

<h2>Et en tournoi : le coaching entre les échanges devient autorisé (règle 20.G)</h2>
<p>En tournoi officiel, un coach peut désormais donner des consignes à un joueur entre la fin d'un échange et l'annonce du point suivant, à condition de ne pas retarder le jeu. C'est le changement que les observateurs retiennent le plus pour la compétition.</p>
<img src="/img/photos/terrain-900.jpg" alt="Un terrain de pickleball" loading="lazy" style="width:100%;height:auto;border-radius:12px">

<h2>Ce qui ne change pas</h2>
<p>Le pointage traditionnel reste la norme officielle : seule l'équipe au service marque des points. Le pointage continu (un point à chaque échange gagné) reste une option provisoire que certains organisateurs peuvent choisir pour accélérer les matchs. Ce n'est ni une obligation, ni la règle par défaut.</p>
<p>La règle du double rebond ne bouge pas : le retour de service doit rebondir, le troisième coup aussi, avant de pouvoir jouer de volée.</p>
<p>La zone de non-volée, la « cuisine », ne bouge pas : interdiction d'y frapper une volée en touchant la zone ou sa ligne, élan compris. Précision 2027 : si une casquette ou une visière tombe dans la cuisine pendant une volée, c'est faute, même si elle ne vous touche plus.</p>
<p>La ligne de la zone de non-volée au service (règle 8.D) : une balle de service qui la touche est toujours faute (out).</p>
<p>Le service qui touche le filet (let) : s'il retombe dans le bon carré de service, il reste parfaitement légal et le jeu se poursuit, sans rejouer.</p>
<p>Le service après rebond (drop serve) reste autorisé, sans restriction de hauteur de frappe ni d'angle de raquette.</p>
<p>Le jugement des lignes ne change pas : en jeu sans arbitre, le bénéfice du doute va toujours à l'adversaire. Si vous ne voyez pas clairement un espace entre la balle et la ligne, la balle est bonne (in).</p>

<h2>Et en France ?</h2>
<p>Ces changements sont ceux du règlement officiel de USA Pickleball, en vigueur aux États-Unis et au Canada dès le 1er janvier 2027.</p>
<p>En France, les compétitions suivent le règlement de la FFT, largement aligné sur le règlement américain. À ce jour (30 décembre 2026), nous n'avons pas trouvé de publication de la FFT adoptant point par point cette édition 2027. En jeu libre, la plupart des clubs appliquent de toute façon ces règles d'un commun accord entre joueurs : autant les connaître.</p>
<p>Source : USA Pickleball, <a href="https://usapickleball.org/wp-content/uploads/usa-pickleball-official-rulebook-2027.pdf">Official Rulebook 2027 (PDF officiel)</a>.</p>
""",
  "faq": [
   ("Le pointage continu (rally scoring) devient-il obligatoire en 2027 ?", "Non. Le pointage traditionnel, où seule l'équipe au service marque, reste la norme officielle. Le pointage continu reste une option que certains organisateurs de tournois peuvent choisir, rien de plus."),
   ("Ces règles 2027 s'appliquent-elles en France ?", "Elles s'appliquent aux États-Unis et au Canada dès le 1er janvier 2027. En France, les compétitions suivent le règlement de la FFT, largement aligné sur le règlement américain ; la FFT n'a pas encore publié d'adoption point par point de l'édition 2027."),
   ("Prendre plus de 10 secondes pour servir est-il encore une faute ?", "Non, ce n'est plus une faute immédiate en 2027. En match arbitré, le serveur reçoit d'abord un avertissement verbal, puis un avertissement technique. Le délai de 10 secondes, lui, ne change pas."),
   ("Puis-je redonner sa raquette à mon partenaire pendant un échange ?", "Oui, c'est nouveau en 2027 : si votre partenaire échappe sa raquette, vous pouvez la ramasser et la lui redonner en plein jeu. Mais vous ne devez jamais frapper la balle en tenant les deux raquettes."),
  ],
 },
 {
  "slug": "pickleball-et-mal-de-dos",
  "date": "2026-12-18",
  "kicker": "Débuter",
  "title": "Pickleball et mal de dos : peut-on jouer sans se faire mal ?",
  "h1": "Pickleball et mal de dos : peut-on jouer sans se faire mal ?",
  "desc": "Pickleball et mal de dos : ce que disent les études, les gestes qui chargent le dos, comment s'échauffer et quand consulter avant de reprendre.",
  "answer": "Oui, on peut jouer au pickleball avec un dos fragile, à condition de reprendre doucement, de bien s'échauffer et de plier les jambes plutôt que le dos. Le dos reste une zone souvent touchée : dans une grande enquête américaine, environ un joueur sur cinq a signalé un problème de dos sur un an. Si la douleur dure ou s'accompagne d'autres signes, consultez avant de rejouer.",
  "body": """
<h2>Le pickleball est-il mauvais pour le dos ?</h2>
<p>Non, mais il n'est pas sans effort pour lui. Le terrain est petit et la balle lente, ce qui fait du pickleball un sport plus doux que le tennis ou le badminton. Une équipe de l'université Saint Louis le décrit d'ailleurs comme « moins exigeant physiquement » que ces deux sports. Mais les mêmes chercheurs rappellent que le jeu demande des courses courtes, des changements de direction brusques et des rotations, qui sollicitent le corps en compression et en torsion.</p>
<p>Une équipe de l'université Vanderbilt va dans le même sens : le pickleball est « généralement considéré comme un sport à faible impact », mais il implique de tourner, de fendre, de pivoter et de se déplacer, ce qui expose à des blessures. Ces deux équipes insistent aussi sur les bienfaits du jeu, physiques, mentaux et sociaux. Leur message n'est pas d'arrêter, mais de jouer avec un peu de méthode.</p>

<h2>Ce que disent les chiffres</h2>
<p>Deux études publiées en 2025 donnent une idée de la place du dos parmi les blessures de pickleball :</p>
<ul>
<li><strong>L'enquête nationale de Saint Louis</strong> (1 758 joueurs américains, âge moyen 63 ans) : 19,9 % ont signalé une gêne ou une blessure au dos sur les douze derniers mois. Le dos arrive en quatrième position, après le genou (29,1 %), la jambe et le pied (26,9 %) et l'épaule (22,2 %).</li>
<li><strong>L'étude de Vanderbilt</strong>, qui a analysé 618 blessures soignées à l'hôpital entre 2017 et 2022 : 48 concernaient le dos (douleur, contracture ou sciatique), soit 7,8 %. Là encore, le dos se place quatrième, derrière l'épaule et les douleurs d'arthrose.</li>
</ul>
<p>Un point à garder en tête : ces joueurs sont en majorité des seniors, car aux États-Unis le pickleball est très pratiqué après 60 ans. Ces chiffres ne veulent donc pas dire que le pickleball abîme le dos, mais que le dos est une zone à surveiller, surtout si vous reprenez le sport après une longue pause.</p>

<h2>Les gestes qui sollicitent le plus le dos</h2>
<p>Les études ne détaillent pas les gestes en cause, mais sur le terrain, trois situations demandent au dos de travailler fort :</p>
<ul>
<li><strong>Ramasser les balles.</strong> Vous le faites des dizaines de fois par séance. Penché en avant, jambes tendues, c'est le dos qui porte tout le poids du buste.</li>
<li><strong>Les balles basses au filet.</strong> Les amortis et les volées basses se jouent souvent penché. Plier les genoux pour descendre, plutôt que se casser en deux, soulage le bas du dos.</li>
<li><strong>Les rotations rapides.</strong> Un coup droit frappé en tournant le buste d'un coup, sans que les pieds suivent, crée une torsion. Mieux vaut placer les pieds et laisser les hanches tourner avec les épaules.</li>
</ul>
<p>Si vous débutez, ces bons réflexes s'apprennent vite avec un encadrant. La page <a href="/prof-de-pickleball/">trouver un prof de pickleball</a> liste ceux qui donnent des cours en France.</p>

<h2>Bien s'échauffer et renforcer le tronc</h2>
<p>Le manque d'échauffement revient dans toutes les sources. L'équipe de Saint Louis note que les joueurs sous-estiment souvent le risque de blessure et négligent l'échauffement. Elle recommande un échauffement neuromusculaire structuré et un travail sur les muscles du tronc. Le centre médical Cedars-Sinai, à Los Angeles, conseille de s'étirer à l'échauffement et au retour au calme, et cite parmi les causes de blessure une mauvaise technique, l'excès de jeu et un matériel inadapté.</p>
<p>En pratique, avant de jouer : quelques minutes de marche rapide ou de petits pas chassés, des rotations douces du buste, puis des échanges lents au filet avant d'accélérer. Hors du terrain, un travail régulier des abdominaux et des muscles du dos aide à mieux encaisser. Le chiropracteur Alan Bragman rappelle sur le blog de la marque Selkirk que le pickleball, à lui seul, ne renforce pas beaucoup les abdominaux.</p>
<p>Côté matériel, des chaussures qui tiennent bien le pied limitent les appuis hasardeux : voyez notre article sur les <a href="/chaussures-pickleball/">chaussures de pickleball</a>. Une raquette trop lourde fatigue aussi le bras et l'épaule ; le guide <a href="/choisir-raquette-pickleball/">bien choisir sa raquette</a> donne les repères de poids.</p>

<h2>Quand faut-il consulter ?</h2>
<p>Une petite raideur le lendemain d'une séance est courante quand on reprend. En revanche, voyez un médecin :</p>
<ul>
<li>si la douleur ne passe pas après une à deux semaines ;</li>
<li>si elle descend dans la jambe, s'accompagne de fourmillements ou d'une perte de force ;</li>
<li>si elle survient après une chute ou un choc ;</li>
<li>si elle vous réveille la nuit ou s'accompagne de fièvre ou d'une perte de poids.</li>
</ul>
<p>Le même article de Selkirk rappelle que, pour un mal de dos ordinaire, rester actif aide mieux à récupérer que le repos strict au lit. Si vous avez déjà un problème de dos connu, une hernie ou une opération, demandez l'avis de votre médecin ou de votre kinésithérapeute avant de commencer : lui seul connaît votre situation.</p>

<h2>Reprendre en douceur</h2>
<p>Commencez par des séances courtes, d'une heure au plus, plutôt en double : vous couvrez moins de terrain qu'en simple. Faites des pauses entre les matchs et arrêtez dès qu'une douleur apparaît en jouant. Les bases pour vos premières parties sont dans le guide <a href="/debuter-au-pickleball/">débuter au pickleball</a>, et pour trouver un club qui accueille les débutants, ouvrez la <a href="/carte/">carte du pickleball</a>.</p>

<p class="note">Sources : <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC12373573" rel="nofollow">Owoeye et al., « Understanding Injury Patterns and Predictors in Pickleball Players », Sports Medicine - Open, 2025</a> (enquête sur 1 758 joueurs) ; <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11826841" rel="nofollow">Herzberg, Bowman et Hill, « Evaluation of Pickleball-Related Injuries at a Single Institution From 2017 to 2022 », Orthopaedic Journal of Sports Medicine, 2025</a> (618 blessures) ; <a href="https://www.cedars-sinai.org/blog/pickleball-injuries-causes-and-prevention.html" rel="nofollow">Cedars-Sinai, « Pickleball Injuries: Causes and Prevention »</a> ; <a href="https://www.selkirk.com/blogs/pickleball-education/pickleball-and-lower-back-pain" rel="nofollow">Selkirk, « Pickleball and lower back pain »</a>. Cet article ne remplace pas l'avis d'un médecin. Une info à corriger ? Écrivez-moi sur <a href="https://www.linkedin.com/in/thierry-garot">LinkedIn</a>, je mets à jour.</p>
""",
  "faq": [
   ("Peut-on jouer au pickleball avec une hernie discale ?", "Demandez d'abord l'avis de votre médecin ou de votre kinésithérapeute, qui connaît votre dossier. S'il donne son accord, reprenez par des séances courtes en double, en pliant les jambes pour les balles basses."),
   ("Le pickleball est-il moins dur pour le dos que le tennis ?", "Il est en général moins exigeant : terrain plus petit, balle plus lente, moins de course. Mais il comporte des rotations et des balles basses, donc le dos travaille quand même."),
   ("Comment ramasser les balles sans se faire mal au dos ?", "Pliez les genoux au lieu de vous pencher jambes tendues. Vous pouvez aussi faire rouler la balle contre votre pied avec la raquette pour la soulever, ce qui évite de descendre à chaque fois."),
   ("Faut-il arrêter le pickleball si on a mal au dos ?", "Pas forcément. Une raideur passagère n'impose pas d'arrêter. Mais si la douleur dure plus d'une à deux semaines, descend dans la jambe ou suit une chute, consultez avant de rejouer."),
  ],
 },
 {
  "slug": "combien-coute-le-pickleball",
  "date": "2026-12-15",
  "kicker": "Débuter",
  "title": "Combien coûte le pickleball ? Le budget poste par poste",
  "h1": "Combien coûte le pickleball ?",
  "desc": "Adhésion en club, licence FFT, raquette, chaussures, tournois : les prix du pickleball relevés en France en décembre 2026, avec trois budgets types.",
  "answer": "Pour une première année de pickleball en club, comptez environ 125 à 300 € : une adhésion entre 60 et 170 €, la licence FFT à 33 € si elle n'est pas comprise, une raquette de 40 à 85 € et des balles. Pour un simple essai, prévoyez de 0 à 10 €, souvent avec une raquette prêtée.",
  "body": """
<h2>Essayer : de 0 à 10 € la séance</h2>
<p>N'achetez rien avant d'avoir joué une fois. Plusieurs clubs et centres laissent essayer pour presque rien :</p>
<ul>
<li><strong>Pickleball Paris Ouest</strong> propose un premier essai gratuit, puis un ticket visiteur à 10 € la séance. Les raquettes sont fournies si besoin.</li>
<li><strong>Pickleball Time, à Nîmes</strong>, annonce un test gratuit de 45 minutes avec matériel prêté.</li>
<li><strong>Le Tennis Club Prissé</strong> accueille les non-adhérents pour 8 € par personne et par créneau de 1 h 30.</li>
</ul>
<p>Il existe aussi une licence Découverte de la FFT à 4 €. Elle est valable trois mois au plus, une seule fois par saison, et ne permet pas de jouer en tournoi homologué. Demandez au club s'il la propose aux nouveaux. Pour trouver où essayer près de chez vous, ouvrez la <a href="/carte/">carte du pickleball</a>.</p>

<h2>L'adhésion au club : le poste qui varie le plus</h2>
<p>Voici des tarifs adultes publiés par des clubs français pour la saison 2026-2027. Ils ne couvrent pas tous la même chose, la dernière colonne est donc aussi importante que le prix.</p>
<div class="tbl"><table><thead><tr><th>Club</th><th>Prix à l'année</th><th>Ce qui est annoncé</th></tr></thead><tbody>
<tr><td>TC Lèves (près de Chartres)</td><td class="n">60 €</td><td>Pickleball seul ; 90 € avec le tennis</td></tr>
<tr><td>Tennis Club Prissé</td><td class="n">85 €</td><td>Pickleball et badminton, licence comprise</td></tr>
<tr><td>TC Guilers</td><td class="n">90 €</td><td>Tennis et pickleball</td></tr>
<tr><td>ASS de Pick (Six-Fours-les-Plages)</td><td class="n">100 €</td><td>Licence comprise, accès à tous les créneaux ; 80 € pour un enfant</td></tr>
<tr><td>UAS Tennis (Saint-Cloud)</td><td class="n">150 €</td><td>Habitants de la ville, licence comprise ; 250 € plus la licence pour les autres</td></tr>
<tr><td>TC Saint-Julien (Marseille)</td><td class="n">170 €</td><td>Accès illimité à deux courts, sauf le samedi matin</td></tr>
</tbody></table></div>
<p>Trois questions à poser avant de signer : la licence est-elle comprise ? Y a-t-il un tarif pour les habitants de la commune ? L'adhésion donne-t-elle accès à un seul créneau par semaine ou à tous ? À Saint-Cloud, par exemple, elle couvre un créneau du mercredi soir. À Six-Fours, elle ouvre toutes les séances.</p>

<h2>La licence FFT : 33 € pour un adulte</h2>
<p>Depuis le 1er septembre 2026, la licence réservée au pickleball n'existe plus. Une licence unique, appelée « Club FFT », couvre le tennis, le padel, le beach tennis et le pickleball. Elle coûte 33 € pour un adulte et 23 € de 7 à 18 ans. Le comité du Nord indique 13 € pour les 6 ans et moins.</p>
<p>Si vous jouez déjà au tennis ou au padel en club, vous n'avez donc pas de deuxième licence à payer : demandez seulement le prix de l'accès aux créneaux de pickleball. La licence est obligatoire pour les tournois homologués, et beaucoup de clubs la demandent aussi pour l'adhésion.</p>

<h2>Le matériel : de 40 à 180 € selon vos chaussures</h2>
<ul>
<li><strong>La raquette</strong> : de 40 à 85 € pour un bon premier modèle. Les modèles à 140 € et plus sont pensés pour des joueurs confirmés, inutile de commencer par là. Les critères sont dans le guide <a href="/choisir-raquette-pickleball/">bien choisir sa raquette de pickleball</a>.</li>
<li><strong>Les balles</strong> : autour de 13 € les trois. En club, elles sont souvent fournies, renseignez-vous avant d'en acheter.</li>
<li><strong>Les chaussures</strong> : de 30 à 80 € pour une première paire de court. Si vous avez déjà des chaussures de tennis, de padel ou de badminton, ce poste tombe à zéro. Le détail est dans l'article sur les <a href="/chaussures-pickleball/">chaussures de pickleball</a>.</li>
</ul>
<p>À deux, un pack avec deux raquettes et des balles revient moins cher, à partir de 69 €. Vérifiez que les raquettes sont homologuées si vous visez les tournois : le guide <a href="/materiel/guides/debuter-quel-materiel-quel-budget/">quel matériel et quel budget pour débuter</a> compare les options.</p>

<h2>Les cours, les terrains et les tournois</h2>
<p>Ces dépenses sont facultatives, mais ce sont elles qui font grimper la note.</p>
<ul>
<li><strong>Cours collectifs</strong> : au Magny en Vexin Tennis &amp; Padel Club, 25 séances de 1 h 30 coûtent 190 € pour un adulte, licence en plus. À Pickleball Time, la séance collective est à 18 €, ou 45 € par mois pour un cours par semaine.</li>
<li><strong>Cours particuliers</strong> : toujours à Nîmes, 50 € seul, ou 20 € par personne à quatre.</li>
<li><strong>Location d'un terrain dans un centre privé</strong> : 10 € par personne en heures creuses à Pickleball Time. Pour une partie par semaine, une adhésion en club associatif devient vite plus avantageuse.</li>
<li><strong>Tournois</strong> : sur trois K100 de 2026, l'inscription allait de 15 à 20 € par joueur en simple ou en double. À Nîmes, une deuxième épreuve le même week-end ajoutait 15 €. Les dates à venir sont dans la <a href="/tournois-pickleball/#recherche">recherche de tournois par ville</a>.</li>
</ul>
<p>Pour repérer un encadrant, consultez la page <a href="/prof-de-pickleball/">trouver un prof de pickleball</a>.</p>

<h2>Trois budgets types pour la première année</h2>
<p>Ces totaux sont des exemples calculés avec les prix ci-dessus. Remplacez l'adhésion par celle de votre club.</p>
<div class="tbl"><table><thead><tr><th>Profil</th><th>Ce qui est compté</th><th>Total</th></tr></thead><tbody>
<tr><td>Petit budget</td><td>Adhésion licence comprise (85 €), raquette (40 €), chaussures que vous avez déjà, balles du club</td><td class="n">125 €</td></tr>
<tr><td>Loisir régulier</td><td>Adhésion licence comprise (100 €), raquette (60 €), balles (13 €), chaussures (50 €)</td><td class="n">223 €</td></tr>
<tr><td>Avec quatre tournois</td><td>Le budget précédent, plus quatre inscriptions à 20 €, hors déplacements</td><td class="n">303 €</td></tr>
</tbody></table></div>
<p>La deuxième année coûte moins cher, puisque la raquette et les chaussures sont déjà là. Pour vos premiers pas sur le terrain, suivez le guide <a href="/debuter-au-pickleball/">débuter au pickleball</a>.</p>

<p class="note">Sources, consultées le 15 décembre 2026 : licence : <a href="https://www.fft.fr/actualites/tout-savoir-sur-licence-club-fft" rel="nofollow">FFT, la licence Club FFT</a> et <a href="https://www.comitenordtennis.fr/licences/" rel="nofollow">comité Nord de tennis</a> (6 ans et moins, licence Découverte) ; adhésions : <a href="https://tennis-leves.com/inscriptions-et-tarifs/" rel="nofollow">TC Lèves</a>, <a href="https://tennis-club-prisse.com/wp-content/uploads/2026/08/INFORMATION-INSCRIPTION-2027.pdf" rel="nofollow">TC Prissé</a>, <a href="https://tennisclubguilers.wixsite.com/tennisclubguilers/inscriptions-et-tarifs" rel="nofollow">TC Guilers</a>, <a href="https://assdepick.org/les-licences/" rel="nofollow">ASS de Pick</a>, <a href="https://tennis-idf.fr/uas-tennis-saint-cloud/adhesion-pickleball/" rel="nofollow">UAS Tennis Saint-Cloud</a>, <a href="https://www.tc-saint-julien13012.fr/le-pickleball-au-tc-saint-julien-une-activite-deja-en-place/" rel="nofollow">TC Saint-Julien</a> ; essais, cours et terrains : <a href="https://www.helloasso.com/associations/pickleball-paris-ouest" rel="nofollow">Pickleball Paris Ouest</a>, <a href="https://www.pickleballtime.co/tarifs" rel="nofollow">Pickleball Time</a>, <a href="https://tennis-magnyenvexin.fr/pickleball/tarifs" rel="nofollow">Magny en Vexin Tennis &amp; Padel Club</a> ; tournois K100 : <a href="https://pickledeck.com/tournaments/k100-pickleball-time-2026-12-7ltf" rel="nofollow">Nîmes</a>, <a href="https://tcsury.odoo.com/event/k100-pickleball-by-pickblitz-98/register" rel="nofollow">Sury-le-Comtal</a>, <a href="https://pickledeck.com/tournaments/k100-lorient-pickleball-club-2026-10-n97o" rel="nofollow">Lorient</a> ; matériel : prix relevés dans nos guides, dont ceux de Pickle Master, partenaire commercial du site. Les tarifs peuvent changer : vérifiez auprès du club. Une info à corriger ? Écrivez-moi sur <a href="https://www.linkedin.com/in/thierry-garot">LinkedIn</a>, je mets à jour.</p>
""",
  "faq": [
   ("Combien coûte une licence de pickleball ?", "33 € pour un adulte et 23 € de 7 à 18 ans en 2026-2027. C'est la licence unique Club FFT, valable aussi pour le tennis, le padel et le beach tennis."),
   ("Peut-on jouer au pickleball gratuitement ?", "Pour essayer, oui : certains clubs offrent la première séance et prêtent la raquette. Pour jouer toute l'année en club, il faut en général payer une adhésion."),
   ("Combien coûte un cours de pickleball ?", "Cela dépend du lieu. À Nîmes, Pickleball Time affiche 18 € la séance collective et 50 € le cours particulier seul, ou 20 € par personne à quatre."),
   ("Combien coûte l'inscription à un tournoi de pickleball ?", "Sur trois tournois K100 de 2026, entre 15 et 20 € par joueur en simple ou en double. Il faut aussi une licence FFT en cours de validité."),
  ],
 },
 {
  "slug": "chaussures-pickleball",
  "date": "2026-12-11",
  "kicker": "Matériel",
  "title": "Quelles chaussures pour le pickleball ? Le guide simple",
  "h1": "Quelles chaussures pour jouer au pickleball ?",
  "desc": "Chaussures de pickleball : pourquoi éviter les running, tennis ou padel selon la surface, les modèles dédiés et les prix constatés en France (30 à 100 €).",
  "answer": "Pour jouer au pickleball, prenez des chaussures de court : tennis, padel, badminton ou modèle spécial pickleball. Elles tiennent le pied dans les déplacements de côté, ce que ne font pas les chaussures de running. Comptez de 30 à 80 € pour une bonne première paire, choisie selon la surface où vous jouez.",
  "body": """
<h2>Pourquoi pas vos chaussures de running ?</h2>
<p>C'est l'erreur la plus fréquente des débutants. Une chaussure de course est conçue pour avancer tout droit : semelle épaisse et souple sous le talon, peu de maintien sur les côtés. Au pickleball, vous passez votre temps à faire des pas chassés, à vous arrêter net devant la cuisine et à repartir de côté. Le fabricant Selkirk va jusqu'à classer les chaussures de running parmi les pires choix pour ce sport, parce qu'elles ne sont pas faites pour les mouvements latéraux.</p>
<p>Le risque n'est pas théorique. L'hôpital Mass General Brigham, à Boston, rappelle que la cheville et le tendon d'Achille font partie des zones les plus sollicitées au pickleball, et que glisser ou tomber est une cause classique d'entorse. Son conseil tient en une phrase : portez une chaussure dont la semelle accroche bien sur la surface où vous jouez, ni trop serrée ni trop lâche.</p>

<h2>Les chaussures qui conviennent</h2>
<p>Bonne nouvelle, vous n'êtes pas obligé d'acheter une paire « pickleball ». Plusieurs familles de chaussures font très bien l'affaire :</p>
<ul>
<li><strong>Les chaussures de tennis</strong> : pensées pour les déplacements rapides de côté, elles sont le choix le plus courant chez les joueurs venus du tennis.</li>
<li><strong>Les chaussures de padel</strong> : même logique, avec souvent une semelle très accrocheuse. Beaucoup de clubs français ayant ouvert le pickleball à côté du padel, c'est une option pratique.</li>
<li><strong>Les chaussures de badminton ou de salle</strong> : idéales en gymnase, sur parquet ou sol synthétique, grâce à leur semelle en gomme qui ne marque pas.</li>
<li><strong>Les chaussures spéciales pickleball</strong> : Head et Wilson en proposent. Elles ajoutent un maintien renforcé au milieu du pied et une semelle prévue pour toutes les surfaces, mais rien d'indispensable pour débuter.</li>
</ul>
<p>Le point commun : une semelle assez plate et large, un bon maintien latéral et un contrefort qui tient le talon. Si vous hésitez en magasin, posez la chaussure sur la table et appuyez sur le côté : elle ne doit pas se coucher.</p>

<h2>Intérieur ou extérieur : choisir selon la surface</h2>
<p>La surface compte autant que le modèle, exactement comme pour <a href="/balle-pickleball-indoor-ou-outdoor/">les balles indoor et outdoor</a>.</p>
<ul>
<li><strong>En gymnase</strong> (parquet, sol PVC ou résine) : une chaussure de salle ou de badminton à semelle claire, non marquante. Les gymnases demandent souvent des chaussures propres, réservées à la salle.</li>
<li><strong>Dehors sur béton ou résine</strong> : une chaussure de tennis « toutes surfaces » ou « surface dure », avec une gomme épaisse qui résiste à l'abrasion. Une semelle de salle, plus tendre, s'use vite sur le béton.</li>
<li><strong>Sur un court de tennis en terre battue ou en gazon synthétique</strong> : une semelle à chevrons ou à picots, comme au tennis, pour ne pas glisser.</li>
</ul>
<p>Si vous jouez à la fois dedans et dehors, deux paires valent mieux qu'une : gardez la paire de salle propre pour le gymnase, et usez l'autre dehors.</p>

<h2>Combien ça coûte ?</h2>
<p>Voici les prix relevés le 11 décembre 2026 sur les sites des marques et chez Decathlon. Ils bougent souvent avec les promotions.</p>
<table>
<tr><th>Modèle</th><th>Type</th><th class="n">Prix constaté</th></tr>
<tr><td>Kuikma Comfort Lite (Decathlon)</td><td>Tennis, padel et pickleball</td><td class="n">29,99 €</td></tr>
<tr><td>Kuikma PS Dynamic (Decathlon)</td><td>Padel</td><td class="n">54,99 à 64,99 €</td></tr>
<tr><td>Kuikma PS Stab et PS Pro (Decathlon)</td><td>Padel, plus de maintien</td><td class="n">69,99 à 79,99 €</td></tr>
<tr><td>Wilson Pickle Pro femme</td><td>Spéciale pickleball</td><td class="n">65 € en promotion (100 € prix normal)</td></tr>
</table>
<p>Pour vos premiers mois, une paire entre 30 et 80 € suffit largement. Les modèles spécialisés autour de 100 € se justifient quand vous jouez plusieurs fois par semaine. Avec une raquette d'entrée de gamme (voir notre guide pour <a href="/choisir-raquette-pickleball/">choisir sa raquette</a>), l'équipement complet reste sous les 150 €.</p>

<h2>Bien choisir sa paire en magasin</h2>
<ul>
<li>Essayez en fin de journée, quand le pied est un peu gonflé, avec les chaussettes de sport que vous porterez.</li>
<li>Gardez un petit centimètre devant les orteils : au pickleball, on freine souvent vers l'avant en arrivant à la cuisine.</li>
<li>Faites quelques pas chassés dans le magasin. Le talon ne doit pas se soulever, le pied ne doit pas glisser dans la chaussure.</li>
<li>Changez de paire quand la semelle est lisse sous l'avant du pied : c'est là qu'on glisse.</li>
</ul>
<p>Le reste du matériel et les règles de base sont dans le guide <a href="/debuter-au-pickleball/">débuter au pickleball</a>. Et pour essayer avant d'investir, la <a href="/carte/">carte des clubs</a> vous montre où jouer près de chez vous : beaucoup prêtent une raquette pour la première séance, mais pas les chaussures.</p>

<p class="note">Sources : <a href="https://www.selkirk.com/blogs/paddles-and-product-education/athletic-shoes-types-pickleball-shoes" rel="nofollow">Selkirk, types de chaussures pour le pickleball</a> ; <a href="https://www.massgeneralbrigham.org/es/health-wellness/pickleball-injuries" rel="nofollow">Mass General Brigham, blessures au pickleball</a> ; prix constatés le 11 décembre 2026 sur <a href="https://www.decathlon.fr/tous-les-sports/padel/chaussures-de-padel-kuikma" rel="nofollow">Decathlon (gamme Kuikma)</a> et <a href="https://www.wilson.com/fr-fr/products/pickle-pro-womens-pickleball-shoe-wrs00754" rel="nofollow">Wilson France</a> ; gamme <a href="https://www.head.com/fr_FR/sports/pickleball/footwear" rel="nofollow">Head pickleball</a>. Une info à corriger ? Écrivez-moi sur <a href="https://www.linkedin.com/in/thierry-garot">LinkedIn</a>, je mets à jour.</p>
""",
  "faq": [
   ("Peut-on jouer au pickleball avec des chaussures de running ?", "Ce n'est pas conseillé. Elles sont faites pour courir droit devant et tiennent mal le pied dans les déplacements de côté, ce qui augmente le risque d'entorse de la cheville."),
   ("Des chaussures de padel conviennent-elles au pickleball ?", "Oui. Elles sont conçues pour les mêmes déplacements latéraux. Vérifiez seulement que la semelle convient à la surface : non marquante en gymnase, plus résistante dehors sur béton."),
   ("Faut-il acheter des chaussures spéciales pickleball ?", "Non pour débuter. Une bonne chaussure de tennis, de padel ou de badminton suffit. Les modèles dédiés, autour de 100 €, deviennent intéressants si vous jouez plusieurs fois par semaine."),
   ("Quelles chaussures pour jouer au pickleball en gymnase ?", "Des chaussures de salle ou de badminton à semelle non marquante. Les gymnases demandent souvent des chaussures propres, réservées à la salle."),
  ],
 },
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
