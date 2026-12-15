"""Catalogue de raquettes : export et import CSV (gestion sans toucher au code).

  python3 tools/raquettes_csv.py export catalogue.csv   # écrit le catalogue actuel (content/materiel.py) en CSV
  python3 tools/raquettes_csv.py import catalogue.csv   # vérifie le CSV et réécrit la liste RAQUETTES de content/materiel.py

Règles du CSV (séparateur « ; », UTF-8) :
- Une ligne par produit. Les colonnes vides restent vides : aucune valeur n'est devinée.
- poids_g : « 220-230 » ou « 230 ». niveaux et orientation : valeurs séparées par « | ».
- dispo : stock, commande, epuise ou precommande. verif : date de vérification AAAA-MM-JJ (obligatoire).
- source : page d'où viennent les caractéristiques (obligatoire).
L'import refuse un fichier incomplet plutôt que de publier une donnée douteuse. Il ne fait aucun appel réseau.
"""
import csv, os, sys, pprint, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from content import materiel  # noqa: E402

COLS = ["id", "marque", "modele", "type", "description", "prix", "prix_promo", "dispo", "poids_g", "epaisseur_mm", "epaisseur_note",
        "longueur_cm", "largeur_cm", "forme", "manche_cm", "grip_cm", "surface", "noyau", "homologation", "niveaux", "orientation",
        "profil", "forts", "limites", "conseil", "url_officielle", "handle", "images", "source", "verif"]
NUM = {"prix", "prix_promo", "epaisseur_mm", "longueur_cm", "largeur_cm", "manche_cm", "grip_cm"}
LISTES = {"niveaux", "orientation", "forts", "limites"}


def to_cell(k, v):
    if v is None:
        return ""
    if k == "poids_g":
        return f"{v[0]}-{v[1]}" if isinstance(v, tuple) else str(v)
    if k in LISTES:
        return "|".join(v)
    if k == "images":
        return "|".join(f"{u} :: {a}" for u, a in v)
    return str(v)


def from_cell(k, s):
    s = (s or "").strip()
    if not s:
        return [] if k in LISTES or k == "images" else None
    if k in NUM:
        x = float(s.replace(",", "."))
        return int(x) if x.is_integer() and k != "prix" and k != "prix_promo" else x
    if k == "poids_g":
        a = [int(x) for x in re.findall(r"\d+", s)]
        return (a[0], a[-1])
    if k in LISTES:
        return [x.strip() for x in s.split("|") if x.strip()]
    if k == "images":
        return [[x.split(" :: ", 1)[0].strip(), (x.split(" :: ", 1) + [""])[1].strip()] for x in s.split("|") if x.strip()]
    return s


def export(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(COLS)
        for r in materiel.RAQUETTES:
            w.writerow([to_cell(k, r.get(k)) for k in COLS])
    print(f"{len(materiel.RAQUETTES)} produits exportés vers {path}")


def importe(path):
    rows, err = [], []
    with open(path, encoding="utf-8-sig") as f:
        for n, line in enumerate(csv.DictReader(f, delimiter=";"), 2):
            r = {k: from_cell(k, line.get(k)) for k in COLS}
            for k in ("id", "marque", "modele", "type", "prix", "dispo", "source", "verif", "handle"):
                if r[k] in (None, []):
                    err.append(f"ligne {n} : « {k} » manquant")
            if r["dispo"] not in ("stock", "commande", "epuise", "precommande"):
                err.append(f"ligne {n} : dispo doit valoir stock, commande, epuise ou precommande")
            if r["verif"] and not re.match(r"^\d{4}-\d{2}-\d{2}$", r["verif"]):
                err.append(f"ligne {n} : verif au format AAAA-MM-JJ")
            bad = set(r["niveaux"]) - set(materiel.NIVEAU_LIB) | set(r["orientation"]) - set(materiel.ORIENT_LIB)
            if bad:
                err.append(f"ligne {n} : valeurs inconnues {sorted(bad)}")
            rows.append(r)
    ids = [r["id"] for r in rows]
    if len(ids) != len(set(ids)):
        err.append("identifiants en double")
    if err:
        print("Import refusé :\n- " + "\n- ".join(err))
        sys.exit(1)
    src = open(os.path.join(ROOT, "content", "materiel.py"), encoding="utf-8").read()
    a, b = src.index("RAQUETTES = ["), src.index("\nNIVEAU_LIB")
    src = src[:a] + "RAQUETTES = " + pprint.pformat(rows, width=160, sort_dicts=False) + "\n" + src[b:]
    open(os.path.join(ROOT, "content", "materiel.py"), "w", encoding="utf-8").write(src)
    print(f"{len(rows)} produits importés dans content/materiel.py. Relancez python3 build.py pour publier.")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("export", "import"):
        print(__doc__)
        sys.exit(1)
    (export if sys.argv[1] == "export" else importe)(sys.argv[2])
