"""Calendrier du circuit professionnel APP (Association of Pickleball Players), recommandé par la fédération.
Source : le calendrier officiel https://www.theapp.global/tour (aucune API ni flux public : mise à jour à la main,
on ne recopie que des faits — nom, dates, lieu — avec un lien vers la fiche officielle ; pas de logo ni de texte de l'APP).
Les tournois passés disparaissent seuls de la page à la construction du site.
Lieu : salle telle qu'annoncée par l'APP, puis ville/État ou pays déduits du nom de l'étape. Rien n'est inventé :
quand l'APP n'indique pas la salle, le champ reste vide."""

VERIFIE = "2026-12-15"
SOURCE = "https://www.theapp.global/tour"

# (début, fin, nom officiel, salle annoncée, lieu, pays, type, slug de la fiche officielle)
EVENTS = [
    ("2026-12-18", "2026-12-20", "2026 APP Moneyball Series - North Aurora", "Pickleball Kingdom North Aurora", "North Aurora, Illinois", "us", "moneyball", "2026-app-moneyball-series-north-aurora"),
    ("2027-01-13", "2027-01-17", "2027 NPL Australia - Kooyong", "", "Kooyong", "au", "intl", "2027-npl-australia-kooyong"),
    ("2027-01-15", "2027-01-17", "2026 APP Moneyball Series - Mableton", "Pickleball Kingdom South Cobb", "Mableton, Géorgie", "us", "moneyball", "2026-app-moneyball-series-austell"),
    ("2027-01-28", "2027-01-31", "2027 Australian Open", "", "Australie", "au", "intl", "2027-australian-open"),
    ("2027-03-12", "2027-03-14", "2026-27 APP Selkirk U.S. Collegiate Championships", "The Flying Pickle", "Las Vegas, Nevada", "us", "college", "2026-27-app-selkirk-us-collegiate-championships"),
    ("2027-04-01", "2027-04-04", "2027 APP Seattle Open", "Side Out Tsunami Pickleball Center", "Seattle, Washington", "us", "tour", "2027-app-seattle"),
    ("2027-04-29", "2027-05-02", "2027 APP Sacramento Open", "Spare Time Sports Club / Johnson Ranch", "Sacramento, Californie", "us", "tour", "2027-app-sacramento"),
    ("2027-06-03", "2027-06-06", "APP Southern California Open", "Seal Beach Tennis & Pickleball Center", "Seal Beach, Californie", "us", "tour", "2027-app-southern-california"),
    ("2027-07-22", "2027-07-25", "2027 APP Detroit Open", "Vibe Credit Union Showplace", "Détroit, Michigan", "us", "tour", "2027-app-detroit"),
    ("2027-08-05", "2027-08-08", "APP Chicago Open", "Danny Cunniff Park", "Chicago, Illinois", "us", "tour", "2027-app-chicago"),
    ("2027-09-16", "2027-09-19", "2027 APP Overland Park Open", "AdventHealth Sports Park at Bluhawk", "Overland Park, Kansas", "us", "tour", "2027-app-overland-park"),
    ("2027-09-30", "2027-10-03", "2027 APP Columbus Open", "Pickle & Chill", "Columbus, Ohio", "us", "tour", "2027-app-columbus"),
    ("2027-10-14", "2027-10-17", "2027 APP Louisville Open", "Kentucky International Convention Center", "Louisville, Kentucky", "us", "tour", "2027-app-louisville"),
    ("2027-11-11", "2027-11-14", "2027 APP Fort Lauderdale Open", "The Fort", "Fort Lauderdale, Floride", "us", "tour", "2027-app-fort-lauderdale"),
    ("2027-12-09", "2027-12-12", "2027 APP Arizona Open", "", "Arizona", "us", "tour", "2027-app-arizona"),
]
