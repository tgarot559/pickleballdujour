#!/usr/bin/env python3
"""Alertes tournois — tâche quotidienne d'envoi.

Destination dans le dépôt : tools/alertes_envoi.py
À lancer chaque matin (avant le conseil du jour), depuis la racine du dépôt.

Principe :
  1. Lit les alertes actives via la route admin du worker stats
     (GET /alertes/admin?k=CODE — le code vient de la variable
     d'environnement PBJ_ALERTES_CODE, jamais écrit dans le dépôt).
  2. Pour chaque alerte, retrouve le tournoi dans content/local_tourneys.py
     par son identifiant stable (motif annonces_json() :
     t-<début>-<club_id(nom, département)>). Si le tournoi a disparu,
     l'alerte est marquée « tournoi_disparu » côté worker.
  3. Calcule les alertes dues (décision validée le 20/12/2026) :
       - ouverture des inscriptions, si la date est connue et atteinte ;
       - rappel à J-7 et à J-2 avant le début du tournoi.
  4. Pour chaque envoi : POST /alertes/admin {action: "envoyer", id, champ,
     to, su, body} — le worker insère l'e-mail dans la file mailq (envoyée
     par la tâche Gmail horaire existante) et horodate le champ sent_*.
  5. Plafond de sécurité : 200 e-mails d'alerte par jour maximum ; au-delà,
     la tâche s'arrête et le signale (ne jamais brûler le quota Gmail).

Usage : PBJ_ALERTES_CODE=… python3 tools/alertes_envoi.py [--dry-run]
"""
import datetime
import json
import os
import sys
import urllib.request
from zoneinfo import ZoneInfo

API = "https://pickleballdujour-stats.thierry-garot-17.workers.dev"
PLAFOND = 200
PARIS = ZoneInfo("Europe/Paris")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.local_tourneys import LOCAL          # noqa: E402
from mapview import club_id                        # noqa: E402


def tid_de(t):
    return "t-" + t[0] + "-" + club_id(t[2], t[4])


def champs(t):
    """(début, fin, nom, ville, dép, lien_inscription, ouverture) d'un tuple LOCAL."""
    r = list(t[10:]) + ["", "", ""]
    lien = r[2] or (t[9] if t[9].startswith("http") else "")
    return t[0], t[1], t[2], t[3], t[4], lien, r[0] or ""


def appel(chemin, code, corps=None):
    req = urllib.request.Request(
        API + chemin + "?k=" + code,
        data=json.dumps(corps).encode() if corps is not None else None,
        headers={"Content-Type": "application/json"},
        method="POST" if corps is not None else "GET")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def date_fr(iso):
    return datetime.date.fromisoformat(iso).strftime("%d/%m/%Y")


def main():
    dry = "--dry-run" in sys.argv
    code = os.environ.get("PBJ_ALERTES_CODE", "")
    if not code:
        print("PBJ_ALERTES_CODE manquant : tâche non exécutée.", file=sys.stderr)
        sys.exit(2)
    auj = datetime.datetime.now(PARIS).date()
    tournois = {tid_de(t): champs(t) for t in LOCAL}
    alertes = appel("/alertes/admin", code).get("alertes", [])
    envoyes = 0
    for a in alertes:
        t = tournois.get(a["tournoi_id"])
        if t is None:
            if not dry:
                appel("/alertes/admin", code,
                      {"action": "disparu", "id": a["id"]})
            print(f"tournoi disparu, alerte {a['id']} clôturée ({a['tournoi_nom']})")
            continue
        debut, fin, nom, ville, dep, lien, ouverture = t
        d_debut = datetime.date.fromisoformat(debut)
        desabo = f"{API}/alertes/desabo?token={a['token']}"
        pied = ("\n\n—\nPickleball du Jour — les tournois près de chez vous : "
                "https://pickleballdujour.fr/tournois-pickleball/\n"
                f"Ne plus recevoir d'alerte pour ce tournoi : {desabo}")
        a_faire = []
        if a["type_alerte"] in ("ouverture", "les-deux") \
                and not a["sent_ouverture"] and ouverture \
                and datetime.date.fromisoformat(ouverture) <= auj <= d_debut:
            a_faire.append(("sent_ouverture",
                            f"Inscriptions ouvertes : {nom} ({ville})",
                            f"Bonjour,\n\nLes inscriptions sont ouvertes pour le tournoi "
                            f"« {nom} », du {date_fr(debut)} au {date_fr(fin)} à {ville} ({dep})."
                            + (f"\nS'inscrire : {lien}" if lien else "")
                            + pied))
        for champ, delta, etiquette in (("sent_rappel_j7", 7, "dans 7 jours"),
                                        ("sent_rappel_j2", 2, "dans 2 jours")):
            if a["type_alerte"] in ("rappel", "les-deux") \
                    and not a[champ] and (d_debut - auj).days == delta:
                a_faire.append((champ,
                                f"C'est bientôt : {nom} ({ville}) commence {etiquette}",
                                f"Bonjour,\n\nLe tournoi « {nom} » commence {etiquette}, "
                                f"le {date_fr(debut)} à {ville} ({dep})."
                                + (f"\nInscriptions et infos : {lien}" if lien else "")
                                + pied))
        for champ, su, body in a_faire:
            if envoyes >= PLAFOND:
                print(f"PLAFOND {PLAFOND} atteint : envois stoppés, à signaler.",
                      file=sys.stderr)
                sys.exit(3)
            if dry:
                print(f"[dry-run] alerte {a['id']} {champ} -> {a['email']} : {su}")
            else:
                appel("/alertes/admin", code,
                      {"action": "envoyer", "id": a["id"], "champ": champ,
                       "to": a["email"], "su": su, "body": body})
                print(f"alerte {a['id']} {champ} -> file mailq ({su})")
            envoyes += 1
    print(f"Terminé : {envoyes} e-mail(s) d'alerte mis en file.")


if __name__ == "__main__":
    main()
