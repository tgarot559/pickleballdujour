"""Coordonnées PUBLIQUES des clubs, profs et tournois, affichées dans le bloc « Contacter » des fiches /fiche/.
Clé : identifiant de la fiche (mapview.club_id). Champs facultatifs :
  tel (club), mail (club), web, resa (réservation ou inscription), fb, insta, adr (adresse du lieu)
Règle : uniquement les coordonnées publiées par le club lui-même ou par un office de tourisme / une fédération
comme contact du club. Jamais de coordonnées personnelles trouvées ailleurs. Toujours noter la source et la date."""

CONTACTS = {
    # Charente-Maritime (17), relevé du 10/12/2026
    "medis-tennis-club-17": dict(tel="07 50 85 72 96", fb="https://www.facebook.com/TC-MEDIS-557600564580271/", adr="58 rue des Sports, 17600 Médis",
                                 src="https://www.royanatlantique.fr/en/commerces-services/medis-tennis-club-medis/", date="2026-12-10"),
    "pickleball-and-co-17": dict(resa="https://www.helloasso.com/associations/pickleball-and-co-vaux-sur-mer", adr="Salle omnisports, 4 avenue du Parc des Sports, 17640 Vaux-sur-Mer",
                                 src="https://www.helloasso.com/associations/pickleball-and-co-vaux-sur-mer", date="2026-12-10"),
    "pickleball-and-co-vaux-sur-mer-17": dict(resa="https://www.helloasso.com/associations/pickleball-and-co-vaux-sur-mer", adr="Salle omnisports, 4 avenue du Parc des Sports, 17640 Vaux-sur-Mer",
                                              src="https://www.helloasso.com/associations/pickleball-and-co-vaux-sur-mer", date="2026-12-10"),
    "tennis-club-angerien-17": dict(tel="05 46 32 49 83", adr="Saint-Eutrope, 17400 Saint-Jean-d'Angély",
                                    src="https://www.guide-charente-maritime.com/en/tourism/entertainment/indoor/sports-halls/saint-jean-d-angely-348/tennis-club-angerien-10238.html", date="2026-12-10"),
    "chatel-tennis-club-17": dict(tel="05 46 56 34 84", fb="https://www.facebook.com/ChatelTc", adr="Allée des tennis, 17340 Châtelaillon-Plage",
                                  src="https://en.chatelaillon-plage-tourisme.com/offers/chatel-tennis-club-chatelaillon-plage-en-2808228", date="2026-12-10"),
    "lagord-tennis-squash-17": dict(tel="05 46 67 26 66", web="https://club.fft.fr/lagord-tennis-club/59170178_a/cms/index_public.php?us_action=show_note_site&login_off=1&ui_id_site=1",
                                    resa="https://club.fft.fr/lagord-tennis-club/59170178_a/cms/index_public.php?us_action=show_note_rubrique&ui_id_site=1&ui_id_rubrique=10005",
                                    fb="https://www.facebook.com/Lagord-Tennis-Squash-322140087943157/", insta="https://www.instagram.com/lagord_tennis_squash/", adr="Fief des Jarries, 17140 Lagord",
                                    src="https://guide-charente-maritime.com/en/tourism/entertainment/indoor/sports-halls/lagord-445/lagord-tennis-squash-10476.html", date="2026-12-10"),
    "tennis-club-saujon-17": dict(tel="05 46 02 96 88", fb="https://www.facebook.com/Padellifesaujon/", adr="Voie du Pied de Talus, 17600 Saujon",
                                  src="https://www.royanatlantique.fr/en/activites/centre-padel-tennis-beach-badminton-saujon/", date="2026-12-10"),
    "tennis-club-du-bassin-17": dict(tel="05 46 85 21 57", adr="22 avenue Beaulieu, 17320 Marennes",
                                     src="https://www.guide-charente-maritime.com/en/tourism/entertainment/indoor/sports-halls/marennes-389/tennis-club-du-bassin-10240.html", date="2026-12-10"),
    "tennis-et-padel-des-pertuis-17": dict(tel="05 46 43 33 15", web="https://www.tennisiledere.fr/clubs/la-couarde-mer/", fb="https://www.facebook.com/tennis.despertuis",
                                           adr="21 avenue d'Antioche, 17670 La Couarde-sur-Mer",
                                           src="https://www.iledere.com/en/organizing-activities-and-leisure/sport-and-sensation/padel-and-pickleball-lessons-and-courses-run-by-tennis-et-padel-des-pertuis-la-couarde-sur-mer-en-5309792/", date="2026-12-10"),
    "loix-tennis-couardais-17": dict(web="https://www.tennisiledere.fr/clubs/la-couarde-mer/", insta="https://www.instagram.com/loixtenniscouardais/",
                                     src="https://www.iledere.com/en/organizing-activities-and-leisure/sport-and-sensation/padel-and-pickleball-lessons-and-courses-run-by-tennis-et-padel-des-pertuis-la-couarde-sur-mer-en-5309792/", date="2026-12-10"),
    "saint-palaisien-tc-17": dict(tel="05 17 25 11 03", web="http://www.saintpalaistennis.fr/", adr="56 bis avenue de la Ganipote, 17420 Saint-Palais-sur-Mer",
                                  src="https://unidivers.fr/event/tournoi-international-de-tennis-feminin-open-17-saint-palais-sur-mer-charente-maritime-2026-08-30/ ; https://padelspeak.com/club-padel/tennis-padel-de-st-palais-sur-mer/", date="2026-12-10"),
    "semussac-tc-17": dict(resa="https://www.helloasso.com/associations/tennis-club-de-semussac", adr="Salle polyvalente, allée des Charmes, 17120 Semussac",
                           src="https://www.helloasso.com/associations/tennis-club-de-semussac", date="2026-12-10"),
    "impact-stadium-17": dict(tel="05 16 19 34 52", web="http://www.impact-stadium.com/", adr="24 avenue Paul Langevin, 17180 Périgny",
                              src="https://padelspeak.com/club-padel/impact-stadium-la-rochelle/", date="2026-12-10"),
    "rochefort-sa-17": dict(tel="05 46 87 18 55", resa="https://www.helloasso.com/associations/sport-athletique-rochefortais-section-tennis", adr="Complexe du Polygone, boulevard Édouard Pouzet, 17300 Rochefort",
                            src="https://www.guide-charente-maritime.com/en/tourism/entertainment/indoor/sports-halls/rochefort-411/tennis-rochefort-10236.html", date="2026-12-10"),
}
