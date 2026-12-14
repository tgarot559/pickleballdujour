"""Publie automatiquement le(s) conseil(s) du jour depuis content/a_venir.py (QUEUE).

Lancé chaque matin par GitHub Actions (.github/workflows/conseil-du-jour.yml), sans Claude :
- applique les corrections françaises saisies par Thierry dans la console (worker /edito) ;
- ajoute en tête de content/tips_fr.py et content/tips_en.py chaque entrée de QUEUE dont la
  date est passée ou égale à aujourd'hui (heure de Paris) et dont le slug n'est pas déjà publié ;
- retire ces entrées de QUEUE.
Code de sortie : 0 = au moins un conseil publié, 3 = rien à publier, 1 = erreur.
La tâche Claude « nouveau conseil quotidien » ne fait plus que garder la réserve pleine,
dessiner les schémas à l'avance et adapter l'anglais quand le français a été corrigé.
"""
import datetime
import json
import os
import re
import sys
import urllib.request
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
EDITO = "https://pickleballdujour-stats.thierry-garot-17.workers.dev/edito"
CHAMPS = {"titre": 2, "resume": 3, "corps": 4, "exercice": 5}


def corrections():
    try:
        with urllib.request.urlopen(EDITO, timeout=20) as r:
            d = json.loads(r.read().decode("utf-8"))
    except Exception as e:  # la publication ne dépend jamais des corrections
        print("corrections illisibles :", e)
        return {}
    items = d if isinstance(d, list) else (d.get("items") or d.get("edito") or d.get("entrees") or [])
    out = {}
    for it in items if isinstance(items, list) else []:
        if isinstance(it, dict) and str(it.get("id", "")).startswith("conseil-"):
            data = it.get("data")
            if isinstance(data, str):
                try:
                    data = json.loads(data)
                except Exception:
                    data = None
            if isinstance(data, dict):
                out[it["id"]] = data
    return out


def ajouter_en_tete(path, ligne):
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    i = txt.index("TIPS = [\n") + len("TIPS = [\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt[:i] + ligne + "\n" + txt[i:])


def retirer_de_queue(dates):
    path = os.path.join(CONTENT, "a_venir.py")
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    q0 = txt.index("QUEUE = [\n")
    q1 = txt.index("\n]\n", q0)
    bloc = txt[q0:q1]
    starts = [m.start() for m in re.finditer(r"^    \{'date': '", bloc, re.M)]
    garder = []
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else len(bloc)
        entree = bloc[s:e]
        d = re.match(r"    \{'date': '([0-9-]+)'", entree).group(1)
        if d not in dates:
            garder.append(entree)
    tete = bloc[:starts[0]] if starts else bloc
    nouveau = tete + "".join(garder).rstrip("\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt[:q0] + nouveau + txt[q1:])


def main():
    today = datetime.datetime.now(ZoneInfo("Europe/Paris")).date().isoformat()
    sys.path.insert(0, CONTENT)
    import a_venir
    import tips_fr
    publies = {t[0] for t in tips_fr.TIPS}
    dus = sorted([q for q in a_venir.QUEUE if q["date"] <= today], key=lambda q: q["date"])
    if not dus:
        print("Rien à publier pour", today)
        return 3
    corr = corrections()
    faits, retirer = [], set()
    for q in dus:
        retirer.add(q["date"])
        fr, en = list(q["fr"]), list(q["en"])
        if fr[0] in publies:
            continue
        c = corr.get("conseil-" + q["date"], {})
        corrige = False
        for champ, idx in CHAMPS.items():
            v = c.get(champ)
            if isinstance(v, str) and v.strip() and v.strip() != fr[idx]:
                fr[idx] = v.strip()
                corrige = True
        # la date de publication est celle du jour, comme le faisait la tâche
        ajouter_en_tete(os.path.join(CONTENT, "tips_fr.py"), repr(tuple(fr) + (today,)) + ",")
        ajouter_en_tete(os.path.join(CONTENT, "tips_en.py"), repr(tuple(en) + (today,)) + ",")
        publies.add(fr[0])
        faits.append((fr[2], fr[1], "corrigé par Thierry" if corrige else "texte prévu"))
    retirer_de_queue(retirer)
    for t in faits:
        print("Publié :", " · ".join(t))
    return 0 if faits else 3


if __name__ == "__main__":
    sys.exit(main())
