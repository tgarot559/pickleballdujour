#!/usr/bin/env python3
"""Import des classements FFT pickleball → content/classements.py.

Destination dans le dépôt : tools/import_classements.py

Principe (validé le 20/12/2026) :
  1. Lire la page officielle FFT « Règles, arbitrage et classement » et y relever
     les liens des 6 PDF de la dernière édition. Les noms de fichiers changent à
     chaque édition (identifiant opaque + mois) : NE JAMAIS coder une URL PDF en dur.
  2. Télécharger les PDF, extraire le texte (pdftotext -layout, outil système),
     analyser les lignes joueurs.
  3. Écrire content/classements.py (top 10 par tableau + volumes) et imprimer un
     rapport de contrôle (volumes + n° 1 par tableau) à valider AVANT tout build.

Ne publie rien. Ne fait que préparer des données locales.

Données publiées : rang, nom, prénom, ligue, club, nombre de tournois, points.
Les numéros de licence présents dans les PDF publics FFT ne sont JAMAIS écrits
dans le fichier généré (décision de Thierry, 20/12/2026).

Source : https://www.fft.fr/nos-sports/pickleball/regle-sarbitrage-et-classement-pickleball
Fréquence FFT : trimestrielle (édition novembre 2026 publiée le 18/11/2026).
"""
import json
import re
import subprocess
import sys
import urllib.request

PAGE_FFT = "https://www.fft.fr/nos-sports/pickleball/regle-sarbitrage-et-classement-pickleball"

# cle -> (motif dans le nom de fichier PDF, libellé affiché)
TABLEAUX = {
    "simple_messieurs": ("ClassementSimpleMessieurs", "Simple Messieurs"),
    "simple_dames": ("ClassementSimpleDames", "Simple Dames"),
    "double_messieurs": ("ClassementDoubleMessieurs", "Double Messieurs"),
    "double_dames": ("ClassementDoubleDames", "Double Dames"),
    "mixte_messieurs": ("ClassementDoubleMixteMessieurs", "Double Mixte Messieurs"),
    "mixte_dames": ("ClassementDoubleMixteDames", "Double Mixte Dames"),
}

LIC = re.compile(r"\d{7}\s[A-Z]\b")
LIGUES = ["AUVERGNE RHONE-ALPES", "BOURGOGNE FRANCHE COMTE", "BRETAGNE",
          "CENTRE VAL DE LOIRE", "CORSE", "GRAND EST", "GUADELOUPE", "GUYANE",
          "HAUTS DE FRANCE", "ILE DE FRANCE", "LA REUNION", "MARTINIQUE",
          "MAYOTTE", "NORMANDIE", "NOUVELLE AQUITAINE", "NOUVELLE CALEDONIE",
          "OCCITANIE", "PAYS DE LA LOIRE", "POLYNESIE FRANCAISE",
          "PROVENCE ALPES COTE D'AZUR", "REUNION - MAYOTTE",
          "SAINT PIERRE ET MIQUELON", "WALLIS ET FUTUNA", "SAINT BARTHELEMY",
          "SAINT MARTIN", "Z-DIVERS FFT"]
# fin de ligne : club, nb tournois, points, puis 0 à 2 colonnes « équivalence »
TAIL = re.compile(r"^(.*?)\s*(\d+)\s+(\d+)(?:\s+\S+)?(?:\s+\S+)?\s*$")
EXCL = ("CLASSEMENT", "SÉRIE", "joueurs surlignés", "licence utilisée",
        "Equivalence", "Pratiques", "MEILLEURS", "RANG", "NAT.")


def liens_pdf():
    """Relève {clé_tableau: (url_pdf, texte_du_lien)} sur la page FFT."""
    req = urllib.request.Request(PAGE_FFT, headers={"User-Agent": "Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    trouves = {}
    for m in re.finditer(r'href="([^"]+\.pdf)"[^>]*>(.*?)</a>', html, re.S):
        url = m.group(1)
        texte = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(2))).strip()
        for cle, (motif, _label) in TABLEAUX.items():
            if motif in url:
                trouves[cle] = (url, texte)
    return trouves


def texte_pdf(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=60).read()
    p = subprocess.run(["pdftotext", "-layout", "-", "-"], input=data,
                       capture_output=True, check=True)
    return p.stdout.decode("utf-8", "replace")


def cote_droit(d):
    for lig in sorted(LIGUES, key=len, reverse=True):
        if d.startswith(lig):
            return lig, d[len(lig):].strip()
    return "", d


def analyser(texte):
    """Extrait les joueurs d'un tableau. Renvoie (joueurs, lignes_ratées).

    Difficultés réelles des PDF FFT (édition nov. 2026, toutes gérées) :
    - nationalité pas toujours FRA (GBR, CHN, BEL…) ;
    - certains joueurs étrangers n'ont pas de rang (rang = None) ;
    - la ligue peut être absente ;
    - le nom du club peut passer à la ligne suivante, et les colonnes
      tournois/points peuvent se retrouver seules sur une 4e ligne physique
      → agrégation des fragments suivants tant que la fin de ligne ne parse pas.
    La licence sert d'ancre de ligne mais n'est jamais conservée.
    """
    raw = texte.splitlines()
    joueurs, serie, rates = [], None, []
    i = 0
    while i < len(raw):
        ligne = raw[i]
        i += 1
        m = LIC.search(ligne)
        if not m:
            continue
        g = re.split(r"\s{2,}", ligne[:m.start()].strip())
        if g and g[0] in ("5.0", "4.0", "3.0"):
            serie = g[0]
            g = g[1:]
        rang, noms = None, None
        if len(g) >= 3 and g[0].isdigit() and re.fullmatch(r"[A-Z]{3}", g[1]):
            rang, noms = int(g[0]), g[2:]
        elif len(g) >= 2 and re.fullmatch(r"[A-Z]{3}", g[0]):
            noms = g[1:]
        if not noms or len(noms) < 2:
            rates.append(ligne.rstrip())
            continue
        ligue, reste = cote_droit(ligne[m.end():].strip())
        t = TAIL.match(reste) if reste else None
        frag = 0
        while not t and frag < 4 and i < len(raw):
            nxt = raw[i]
            if LIC.search(nxt) or not nxt.strip() or any(k in nxt for k in EXCL):
                break
            reste = (reste + " " + nxt.strip()).strip()
            i += 1
            frag += 1
            t = TAIL.match(reste)
        if not t:
            rates.append(ligne.rstrip())
            continue
        joueurs.append({
            "rang": rang,
            "nom": " ".join(noms[:-1]).strip(),
            "prenom": noms[-1].strip(),
            "ligue": ligue,
            "club": t.group(1).strip(),
            "tournois": int(t.group(2)),
            "points": int(t.group(3)),
        })
    return joueurs, rates


def main():
    liens = liens_pdf()
    manquants = [c for c in TABLEAUX if c not in liens]
    if manquants:
        print(f"LIENS INTROUVABLES pour : {manquants} — maquette FFT à re-vérifier.",
              file=sys.stderr)
        sys.exit(1)
    # Édition lue dans le texte du premier lien (« … - Novembre 2026 18 novembre 2026 »)
    texte0 = liens["simple_messieurs"][1]
    m = re.search(r"-\s*([A-ZÀ-Þ][a-zà-ÿ]+ \d{4})", texte0)
    edition = m.group(1) if m else "Édition inconnue"
    tableaux, total = [], 0
    for cle, (_motif, label) in TABLEAUX.items():
        url, _texte = liens[cle]
        joueurs, rates = analyser(texte_pdf(url))
        if rates:
            print(f"ATTENTION {cle} : {len(rates)} lignes non analysées — "
                  "contrôler avant de publier.", file=sys.stderr)
        tete = joueurs[0] if joueurs else None
        print(f"{cle:18s} {len(joueurs):5d} joueurs · n°1 : "
              f"{tete['nom']} {tete['prenom']} — {tete['points']} pts" if tete
              else f"{cle} : VIDE")
        top = [{k: j[k] for k in ("rang", "nom", "prenom", "ligue", "club",
                                  "tournois", "points")} for j in joueurs[:10]]
        tableaux.append({"cle": cle, "label": label, "total": len(joueurs),
                         "pdf": url, "top": top})
        total += len(joueurs)
    sortie = [
        "# Classements FFT pickleball — données générées par tools/import_classements.py",
        "# Source : Fédération Française de Tennis, page « Règles, arbitrage et classement ».",
        "# NE PAS ÉDITER À LA MAIN. Aucun numéro de licence dans ce fichier (décision du 20/12/2026).",
        "",
        f'EDITION = {edition!r}',
        f'PAGE_SOURCE = {PAGE_FFT!r}',
        'SOURCE_NOM = "Fédération Française de Tennis"',
        "",
        "TABLEAUX = " + repr(tableaux).replace("}, {", "},\n    {") ,
        "",
    ]
    with open("content/classements.py", "w", encoding="utf-8") as f:
        f.write("\n".join(sortie))
    print(f"Écrit content/classements.py — {total} joueurs sur 6 tableaux, "
          f"édition « {edition} ». CONTRÔLER les volumes et les n° 1 avant tout build.")


if __name__ == "__main__":
    main()
