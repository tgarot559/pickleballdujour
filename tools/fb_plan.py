"""Plan Facebook groupes sur 30 jours (13/12/2026 -> 11/01/2027).

Demande de Thierry du 12/12/2026 : publier avec bienveillance dans ses groupes
pickleball, exécution sans validation, suivi dans la console (onglet Facebook).
Génère static/root/admin-fb.json (servi sur /admin-fb.json). Ne contient aucune
donnée personnelle : seulement des groupes publics et des compteurs.

Usage : python3 tools/fb_plan.py  (n'écrase pas un plan déjà commencé sans --force)
"""
import json, os, sys, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "static", "root", "admin-fb.json")

# id Facebook | nom | langue | zone
G = """amicalepickleballchatel|Pickleball Châtel|fr|France
1764070553955119|Pickleball France|fr|France
pickleballcoachkarl|Pickleball On Joue|fr|France
267668883692477|Blog Pickleball Québec|fr|Québec
pickleballcotedazur|Les Amis du Pickleball de la Côte d'Azur|fr|France
1775789737035305|Pickleball Bourgogne - Franche-Comté & Grand Est|fr|France
383387572332707|Pickleball Infos² XTRA|fr|France
315147621275194|Senior Pickleball TIPS|en|International
2099559567187435|Seniors 50+ PickleBall Group|en|International
699852014209519|Fort Myers Pickleball|en|États-Unis
1951255062222049|Pickleball Marketplace Ph|en|Asie
816024238527896|Pickleball in Naples|en|États-Unis
voyagesdepickleball|Voyages de Pickleball|fr|Québec
1277390919573683|Travel Pickleball Club|en|International
506434120375071|PickleBall|en|International
1001967931183445|Pickleball Life Community|en|International
184369232192372|Pickleball Marketplace|en|International
1268560213299452|Pickleball Asia|en|Asie
351166188668614|Pickleball Instructor Forum|en|International
1096270254651558|Pickleball World|en|International
829688498770184|Pickle ball|en|International
pickleballoutreachnetwork|PickleBall Outreach|en|International
pbcoachesnetwork|Pickleball Coaches Network|en|International
pickleball9|Pickleball Market|en|International
pklball|Pickleball|en|International
421237950699765|Pickleball Centerline|en|International
694459236061786|Pickleball Life|en|International
738719581617265|MARSALA PICKLEBALL TEAM|en|Europe
1266182578646196|UK Senior Pickleball Association|en|Royaume-Uni
pickleballforbeginners101|Pickleball for Beginners|en|International
8121839367857504|PICKLEBALL|en|International
6328065970616984|Pickleball Advanced Player|en|International
3793412824315454|Pickleball Changes Lives|en|International
new2pickleball|Beginner Pickleball Community|en|International
westmidlandspickleball|West Midlands Pickleball|en|Royaume-Uni
houstonpickleballassociation|Houston Pickleball Association|en|États-Unis
1632978771070795|Pickleball Bilbao|es|Espagne
3501257833422240|Pickleball Algarve Portugal|en|Europe
1047387309630443|Pickleball Players|en|International
3249930625122406|London Pickleball (England)|en|Royaume-Uni
901803207335529|South Florida Pickleball Group|en|États-Unis
arizonapickleball|Arizona Pickleball Players Group|en|États-Unis
1838963449980183|Pickleball UK Tournaments and Tour|en|Royaume-Uni
324325151686406|Pickleball U.S.A.!!!|en|États-Unis
pickleballconnections|Pickleball Connections|en|International
bitesizepickleball|How to Play Better Pickleball|en|International
1545457862928722|Planet Pickleball Liège|fr|Belgique
230730335298027|Pickleball Forum Europe|en|Europe
9292002320831705|Espace Pickleball Québec|fr|Québec
thepickleballclinic|The Pickleball Clinic|en|International
pickleballbst|Pickleball Buy, Sell, Trade|en|International
usseniorpickleball|US Senior Pickleball|en|États-Unis
27610152248|Pickleball|en|International
3343506059285380|Pickleball for Seniors|en|International
pickleballforall|Pickleball Tips & Drills For All|en|International
137411529400430|Pickleball Player Zone|en|International
501883583840365|World Pickleball Lounge|en|International
1427183029048123|Pickleball Playbook|en|International
1271560537179923|Europe Pickleball Tournament|en|Europe
pickleballrules|Pickleball Rules|en|International
827656482527072|CPX Pickleball Members Club|en|International
1005207207790643|Pickleball Discounts & Codes|en|International
thekitchenPB|The Kitchen - A Pickleball Community|en|International
1709619796012230|Pickleball Market Place|en|International
fppqc|L'ABC du Pickleball Québec|fr|Québec
332061772721225|Pickleball Lovers France|fr|France
2391758907631348|PickleBall For Beginners|en|International
930297261444914|Pickleball for All|en|International
1340630926008388|Pickleball Forum|en|International
welovepickleball|We Love Pickleball|en|International
club.pickleball.bromont.groupe|Club Pickleball Bromont - Groupe|fr|Québec
384215011172121|PARLONS PICKLEBALL AU QUÉBEC ET AILLEURS|fr|Québec
109998327907040|Tennis 13 Fitness - Pickleball|fr|Québec
324496291090692|Pickleball|en|International
pickleballquebec|Les amis du pickleball|fr|Québec
310579809416762|Pickleball 44|fr|France
1159354129447556|Pickleball Drôme Ardèche|fr|France
1884553622497741|Smash Pickleball Communauté|fr|France
1107566924132849|Pickleball Nouvelle Aquitaine|fr|France
209340007383277|PICKLEBALL PYRENEES|fr|France
943920780829965|Pickleball - Paris - Région Parisienne|fr|France
3526366531014230|Pickleball Paris Ile-de-France|fr|France"""

# Groupes d'achat-vente : pas de publication (hors sujet, mal vu), commentaires utiles seulement.
VENTE = {"1951255062222049", "184369232192372", "pickleball9", "pickleballbst",
         "1005207207790643", "1709619796012230"}
# Publications refusées par les admins le 08/12/2026 : on ne republie pas.
REFUSE = {"pickleballrules", "3343506059285380"}
# Groupes où Thierry a déjà publié entre le 01/12 et le 08/12 (relevé du journal d'activité) :
# ils passent après les groupes jamais touchés.
DEJA = {"Pickleball On Joue", "Fort Myers Pickleball", "Pickleball Players", "Seniors 50+ PickleBall Group",
        "South Florida Pickleball Group", "London Pickleball (England)", "Pickleball U.S.A.!!!",
        "Pickleball UK Tournaments and Tour", "Pickleball Connections", "How to Play Better Pickleball",
        "Senior Pickleball TIPS", "Pickleball for Seniors", "Pickleball Rules", "Pickleball Forum Europe",
        "Planet Pickleball Liège", "Espace Pickleball Québec", "Pickleball Market Place", "Pickleball for All",
        "Club Pickleball Bromont - Groupe", "L'ABC du Pickleball Québec", "Pickleball Infos² XTRA",
        "PARLONS PICKLEBALL AU QUÉBEC ET AILLEURS", "We Love Pickleball", "Tennis 13 Fitness - Pickleball",
        "Blog Pickleball Québec", "Pickleball France", "Pickleball Paris Ile-de-France",
        "Pickleball - Paris - Région Parisienne", "PICKLEBALL PYRENEES", "Pickleball Nouvelle Aquitaine",
        "Smash Pickleball Communauté"}

DEBUT = dt.date(2026, 12, 13)
JOURS = 30
# Jours de fête : rythme allégé.
LEGER = {dt.date(2026, 12, 24), dt.date(2026, 12, 25), dt.date(2026, 12, 31), dt.date(2027, 1, 1)}
# Sur 4 publications, 3 conseils sans lien, 1 qui présente le site (lien seulement si le règlement le permet).
TYPES = ["conseil", "question", "conseil", "site"]


def build():
    groupes = []
    for line in G.splitlines():
        gid, nom, lang, zone = line.split("|")
        statut = "vente" if gid in VENTE else "refuse" if gid in REFUSE else "actif"
        groupes.append({"id": gid, "nom": nom, "url": f"https://www.facebook.com/groups/{gid}/",
                        "langue": lang, "zone": zone, "statut": statut,
                        "deja_publie_avant_plan": nom in DEJA, "liens": None, "note": ""})
    actifs = [g for g in groupes if g["statut"] == "actif"]
    # Ordre de rotation : jamais publiés d'abord, en mélangeant les zones (FR / EN alternés).
    neufs = [g for g in actifs if not g["deja_publie_avant_plan"]]
    vus = [g for g in actifs if g["deja_publie_avant_plan"]]

    def mix(L):
        fr = [g for g in L if g["langue"] == "fr"]
        ot = [g for g in L if g["langue"] != "fr"]
        out = []
        while fr or ot:
            if ot: out.append(ot.pop(0))
            if fr: out.append(fr.pop(0))
            if ot: out.append(ot.pop(0))
        return out

    ordre = mix(neufs) + mix(vus)
    plan, k, t = [], 0, 0
    for d in range(JOURS):
        jour = DEBUT + dt.timedelta(days=d)
        n = 3 if jour in LEGER else 5
        pris = set()
        for _ in range(n):
            # jamais deux fois le même groupe le même jour
            while ordre[k % len(ordre)]["id"] in pris:
                k += 1
            g = ordre[k % len(ordre)]
            k += 1
            pris.add(g["id"])
            plan.append({"date": jour.isoformat(), "groupe": g["id"], "nom": g["nom"], "langue": g["langue"],
                         "type": TYPES[t % 4], "statut": "prevu", "url_pub": None, "lien": None,
                         "reactions": None, "commentaires": None, "releve": None})
            t += 1
    return {
        "maj": dt.datetime.now().astimezone().isoformat(timespec="minutes"),
        "debut": DEBUT.isoformat(), "fin": (DEBUT + dt.timedelta(days=JOURS - 1)).isoformat(),
        "note": "Plan de présence dans les groupes Facebook pickleball, 30 jours. Mis à jour par la tâche automatique Facebook (matin et soir). Aucune donnée personnelle.",
        "utm": "fbgroupes",
        "regles": [
            "5 publications par jour au plus (3 les jours de fête), au moins 4 minutes entre deux.",
            "Jamais deux publications dans le même groupe à moins de 10 jours.",
            "Sur 4 publications : 3 conseils ou questions sans lien, 1 qui présente le site, avec le lien seulement si le règlement du groupe l'autorise.",
            "Langue du groupe (français, anglais, espagnol) ; texte différent à chaque fois.",
            "Pas de publication dans les groupes d'achat-vente, ni là où une publication a déjà été refusée.",
            "Arrêt immédiat au moindre avertissement, limite ou vérification de Facebook.",
        ],
        "groupes": groupes, "plan": plan, "journal": [], "alertes": [],
    }


if __name__ == "__main__":
    if os.path.exists(OUT) and "--force" not in sys.argv:
        sys.exit("admin-fb.json existe déjà (plan en cours) : --force pour le recréer")
    data = build()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    a = [g for g in data["groupes"] if g["statut"] == "actif"]
    print(len(data["groupes"]), "groupes,", len(a), "actifs,", len(data["plan"]), "publications prévues")
