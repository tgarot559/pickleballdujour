"""La lettre du dimanche : un seul gabarit, utilisé pour l'aperçu de la console ET pour l'envoi.

Aperçu : build.py appelle render() et écrit docs/admin/lettres/<date>.html.
Envoi  : python3 tools/lettre.py <date> [--objet "..."] [--accroche "..."]
         affiche un JSON {"objet", "html", "texte", "conseils"} construit avec l'état du dépôt ce jour-là
         (5 derniers conseils publiés, tournois des 30 jours suivants, avantages lecteurs).
Les images sont hébergées sur le site (aucune pièce jointe).
"""
import datetime, html as H, json, os, sys

SITE = "https://pickleballdujour.fr"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY, BLUE, LIME, GREY = "#0e2a5c", "#1f5fbf", "#d6f03f", "#8896aa"
CODES = {"Pickle Master": ("PDJ10", "https://picklemaster.fr/discount/PDJ10")}
PARTAGE = SITE + "/?utm_source=partage&utm_medium=email&utm_campaign=lettre"
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


def e(s):
    return H.escape(str(s or ""), quote=True)


def jour(d):
    d = datetime.date.fromisoformat(d)
    return f"{d.day} {MOIS[d.month - 1]}"


def render(objet, accroche, conseils, avantages, tournois, premier_avantage=False, date=""):
    """conseils : [{slug, titre, resume, exercice, img (url ou '')}] ; renvoie (html, texte)."""
    p = 'style="margin:0 0 14px;font:16px/1.55 Arial,Helvetica,sans-serif;color:#1c2a3a"'
    out = [f'<div style="max-width:600px;margin:0 auto;background:#ffffff">',
           f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{BLUE};border-radius:14px 14px 0 0"><tr><td style="padding:18px 22px">'
           f'<img src="{SITE}/img/icon-192.png" width="40" height="40" alt="" style="vertical-align:middle;border-radius:8px">'
           f'<span style="font:700 20px Arial,Helvetica,sans-serif;color:#ffffff;vertical-align:middle;margin-left:10px">Pickleball <span style="color:{LIME}">du Jour</span></span>'
           f'<div style="font:13px Arial,Helvetica,sans-serif;color:#dfe8f7;margin-top:6px">La lettre du dimanche · le seul rendez-vous quotidien du pickleball en français</div></td></tr></table>',
           '<div style="padding:22px 22px 8px">',
           f'<p {p}>Bonjour {{prenom}},</p>',
           f'<p {p} data-k="accroche">{e(accroche)}</p>']
    txt = ["Bonjour {prenom},", "", accroche, ""]
    for c in conseils:
        u = f"{SITE}/conseils/{c['slug']}/"
        out.append(f'<div style="border-top:1px solid #e3e8ef;padding-top:16px;margin-top:6px">')
        out.append(f'<p style="margin:0 0 10px;font:700 18px/1.3 Arial,Helvetica,sans-serif;color:{NAVY}" data-k="titre-{e(c["slug"])}">{e(c["titre"])}</p>')
        if c.get("img") == "__attente__":
            out.append('<p style="margin:0 0 12px;padding:30px 12px;background:#eef2f7;border-radius:12px;text-align:center;font:13px Arial,Helvetica,sans-serif;color:#5b6b80">Le schéma de ce conseil sera créé le matin de sa publication.</p>')
        elif c.get("img"):
            out.append(f'<p style="margin:0 0 12px"><img src="{e(c["img"])}" width="300" alt="Schéma : {e(c["titre"])}" style="max-width:100%;height:auto;border-radius:12px"></p>')
        out.append(f'<p {p} data-k="resume-{e(c["slug"])}">{e(c["resume"])}</p>')
        out.append(f'<p {p}><b>À essayer :</b> <span data-k="exercice-{e(c["slug"])}">{e(c["exercice"])}</span></p>')
        out.append(f'<p {p}><a href="{u}" style="color:{BLUE};font-weight:700">Lire le conseil</a></p></div>')
        txt += [c["titre"].upper(), c["resume"], "À essayer : " + c["exercice"], "Lire le conseil : " + u, ""]
    if "2026-12-01" <= date <= "2026-12-11":  # 40e Téléthon, dons ouverts jusqu'au 11/12
        tl = "https://www.telethon.fr/"
        out.append(f'<div style="border-top:1px solid #e3e8ef;padding-top:16px;margin-top:6px">'
                   f'<p style="margin:0 0 12px"><a href="{tl}"><img src="{SITE}/img/telethon-2026.png" width="560" alt="40e Téléthon : je donne sur telethon.fr" style="max-width:100%;height:auto;border-radius:12px"></a></p>'
                   f'<p {p}>Cette semaine, une pensée pour le 40e Téléthon. La recherche sur les maladies rares a besoin de tout le monde, sur le terrain comme ailleurs. Les dons restent ouverts au 3637 jusqu\'au 11 décembre, et sur <a href="{tl}" style="color:{BLUE};font-weight:700">telethon.fr</a>.</p></div>')
        txt += ["40E TÉLÉTHON", "Cette semaine, une pensée pour le 40e Téléthon. La recherche sur les maladies rares a besoin de tout le monde, sur le terrain comme ailleurs. Les dons restent ouverts au 3637 jusqu'au 11 décembre, et sur " + tl, ""]
    if avantages:
        out.append(f'<div style="background:#f4f9d9;border-radius:12px;padding:14px 16px;margin:18px 0 6px">')
        intro = "Pour la première fois, un avantage réservé aux lecteurs de la lettre." if premier_avantage else "Réservé aux lecteurs de la lettre."
        out.append(f'<p style="margin:0 0 8px;font:700 17px Arial,Helvetica,sans-serif;color:{NAVY}">L\'avantage lecteurs</p><p {p}>{intro}</p>')
        txt += ["L'AVANTAGE LECTEURS", intro]
        for a in avantages:
            lien = f' <a href="{e(a["lien"])}" style="color:{BLUE};font-weight:700">{e(a.get("cta", "Voir la boutique"))}</a>' if a.get("lien") else ""
            out.append(f'<p {p}><b>{e(a["boutique"])}</b> : {e(a["texte"])}.{lien}</p>')
            txt.append(f"{a['boutique']} : {a['texte']}. {a.get('lien','')}")
        out.append("</div>")
        txt.append("")
    out.append(f'<p style="margin:18px 0 8px;font:700 17px Arial,Helvetica,sans-serif;color:{NAVY}">Les tournois à venir</p>')
    txt.append("LES TOURNOIS À VENIR")
    if tournois:
        out.append('<ul style="margin:0 0 14px;padding-left:20px;font:15px/1.6 Arial,Helvetica,sans-serif;color:#1c2a3a">')
        for t in tournois:
            out.append(f'<li>{jour(t["debut"])} : {e(t["nom"])}, {e(t["ville"])} ({e(t["dep"])})</li>')
            txt.append(f"- {jour(t['debut'])} : {t['nom']}, {t['ville']} ({t['dep']})")
        out.append("</ul>")
    out.append(f'<p {p}><a href="{SITE}/tournois-pickleball/" style="color:{BLUE}">Trouver un tournoi près de chez vous</a></p>')
    txt += [f"Trouver un tournoi près de chez vous : {SITE}/tournois-pickleball/", ""]
    out.append(f'<p {p}>Le livret d\'exercices, toujours à jour : <a href="{SITE}/livret/exercices-pickleball.pdf" style="color:{BLUE}">télécharger le PDF</a></p>')
    out.append(f'<p style="margin:16px 0;padding:12px 16px;background:#fff7ed;border-left:4px solid #f97316;border-radius:8px;font:15px/1.55 Arial,Helvetica,sans-serif;color:#1c2a3a">Le site vous rend service ? Votre avis, même en une phrase, aide d\'autres joueurs à le découvrir : <a href="{SITE}/avis/#avis" style="color:{BLUE};font-weight:700">donner mon avis</a> (30 secondes).</p>')
    out.append(f'<p {p}>Bon jeu,<br><b>Thierry</b><br><span style="font-size:14px;color:#5b6b80">Fondateur de pickleballdujour.fr</span></p>')
    out.append(f'<p style="margin:16px 0 6px;padding:12px 16px;background:#eef3fb;border-radius:10px;font:15px/1.55 Arial,Helvetica,sans-serif;color:#1c2a3a">Vous voulez partager le site à des amis ? Voici le lien de partage, tout simplement : <a href="{PARTAGE}" style="color:{BLUE};font-weight:700">pickleballdujour.fr</a></p></div>')
    out.append(f'<p style="margin:0;padding:14px 22px 22px;font:12px/1.5 Arial,Helvetica,sans-serif;color:{GREY}">Vous recevez cette lettre parce que vous vous êtes inscrit sur pickleballdujour.fr. Pour ne plus la recevoir, répondez simplement « stop ».</p></div>')
    txt += [f"Le livret d'exercices : {SITE}/livret/exercices-pickleball.pdf", "",
            f"Le site vous rend service ? Votre avis, même en une phrase, aide d'autres joueurs à le découvrir : {SITE}/avis/#avis (30 secondes).", "", "Bon jeu,", "Thierry", "Fondateur de pickleballdujour.fr", "",
            f"Vous voulez partager le site à des amis ? Voici le lien de partage, tout simplement : {PARTAGE}", "",
            "Vous recevez cette lettre parce que vous vous êtes inscrit sur pickleballdujour.fr. Pour ne plus la recevoir, répondez simplement « stop »."]
    return "".join(out), "\n".join(txt)


def donnees(date, extra_conseils=()):
    """Conseils (5 derniers publiés au plus tard à cette date, plus extra_conseils = file d'attente), tournois, avantages."""
    sys.path.insert(0, ROOT)
    from content.tips_fr import TIPS
    from content.local_tourneys import LOCAL
    from content.boutiques import PROMO, LIST
    pool = [{"date": t[6] if len(t) > 6 else "", "slug": t[0], "titre": t[2], "resume": t[3], "exercice": t[5]} for t in TIPS]
    pool += list(extra_conseils)
    pool = [c for c in pool if c["date"] <= date]
    pool.sort(key=lambda c: c["date"], reverse=True)
    conseils = pool[:5]
    for c in conseils:
        f = os.path.join(ROOT, "static", "img", "scenes", c["slug"] + "-fr.png")
        c["img"] = f"{SITE}/img/scenes/{c['slug']}-fr.png" if os.path.exists(f) else ("__attente__" if c.get("a_venir") else "")
    d0 = datetime.date.fromisoformat(date)
    tournois = [{"debut": t[0], "nom": t[2], "ville": t[3], "dep": t[4]} for t in sorted(LOCAL)
                if d0 <= datetime.date.fromisoformat(t[0]) <= d0 + datetime.timedelta(days=30)][:6]
    url = {b[0]: b[8] for b in LIST if len(b) > 8 and str(b[8]).startswith("http")}
    avantages = [{"boutique": k, "texte": v["fr"].replace("Avantage lecteurs : ", ""), "lien": url.get(k, "")} for k, v in PROMO.items()]
    # Code réservé aux lecteurs : il n'apparaît que dans la lettre, jamais sur le site (demande de Thierry du 10/12/2026)
    for a in avantages:
        if a["boutique"] in CODES:
            code, lien = CODES[a["boutique"]]
            a.update(texte=f"-10 % sur toute la boutique avec le code {code}", lien=lien, cta="Profiter de -10 %")
    return conseils, avantages, tournois


# ---------- Versions anglaise et espagnole (demande de Thierry du 05/12/2026) ----------
TXT = {
    "en": {"sub": "The Sunday letter", "hello": "Hi {prenom},", "try": "Try this:", "read": "Read the tip", "diagram": "Diagram",
           "objet": "Pickleball du Jour · this week's tips",
           "accroche": "Here are this week's five tips, each with its court diagram and a drill to try at your next game.",
           "booklet": "The drill booklet, always up to date:", "dl": "download the PDF", "bye": "Have a great game,",
           "more": "A new tip every morning on", "foot": "You are receiving this letter because you signed up on pickleballdujour.fr. To stop receiving it, just reply \u201cstop\u201d.",
           "tips": "/en/tips/", "home": "/en/"},
    "es": {"sub": "La carta del domingo", "hello": "Hola {prenom}:", "try": "Para probar:", "read": "Leer el consejo", "diagram": "Esquema",
           "objet": "Pickleball du Jour · los consejos de la semana",
           "accroche": "Aquí tienes los cinco consejos de la semana, cada uno con su esquema de pista y un ejercicio para probar en tu próximo partido.",
           "booklet": "El cuaderno de ejercicios, siempre al día:", "dl": "descargar el PDF", "bye": "¡Buen juego!",
           "more": "Un consejo nuevo cada mañana en", "foot": "Recibes esta carta porque te apuntaste en pickleballdujour.fr. Para darte de baja, responde simplemente \u00abstop\u00bb.",
           "tips": "/es/consejos/", "home": "/es/"},
}


def donnees_lang(date, lang):
    """Les 5 derniers conseils publiés au plus tard à cette date, dans la langue demandée (en ou es)."""
    sys.path.insert(0, ROOT)
    from content.tips_fr import TIPS
    from content.tips_en import TIPS as TEN
    from content.tips_es import TIPS as TES
    pool = []
    for i, t in enumerate(TIPS):
        d = t[6] if len(t) > 6 else ""
        if not d or d > date:
            continue
        if lang == "en":
            x = TEN[i]
        elif t[0] in TES:
            x = TES[t[0]]
        else:
            continue
        pool.append({"date": d, "slug": t[0], "slug_l": x[0], "titre": x[2], "resume": x[3], "exercice": x[5]})
    pool.sort(key=lambda c: c["date"], reverse=True)
    conseils = pool[:5]
    for c in conseils:
        img = ""
        for l in ([lang, "en"] if lang == "es" else [lang]):
            if os.path.exists(os.path.join(ROOT, "static", "img", "scenes", f"{c['slug']}-{l}.png")):
                img = f"{SITE}/img/scenes/{c['slug']}-{l}.png"
                break
        c["img"] = img
    return conseils


def render_lang(lang, conseils, objet="", accroche=""):
    T = TXT[lang]
    p = 'style="margin:0 0 14px;font:16px/1.55 Arial,Helvetica,sans-serif;color:#1c2a3a"'
    objet = objet or T["objet"]
    accroche = accroche or T["accroche"]
    out = [f'<div style="max-width:600px;margin:0 auto;background:#ffffff">',
           f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{BLUE};border-radius:14px 14px 0 0"><tr><td style="padding:18px 22px">'
           f'<img src="{SITE}/img/icon-192.png" width="40" height="40" alt="" style="vertical-align:middle;border-radius:8px">'
           f'<span style="font:700 20px Arial,Helvetica,sans-serif;color:#ffffff;vertical-align:middle;margin-left:10px">Pickleball <span style="color:{LIME}">du Jour</span></span>'
           f'<div style="font:13px Arial,Helvetica,sans-serif;color:#dfe8f7;margin-top:6px">{T["sub"]}</div></td></tr></table>',
           '<div style="padding:22px 22px 8px">',
           f'<p {p}>{T["hello"]}</p>', f'<p {p}>{e(accroche)}</p>']
    txt = [T["hello"], "", accroche, ""]
    for c in conseils:
        u = f"{SITE}{T['tips']}{c['slug_l']}/"
        out.append('<div style="border-top:1px solid #e3e8ef;padding-top:16px;margin-top:6px">')
        out.append(f'<p style="margin:0 0 10px;font:700 18px/1.3 Arial,Helvetica,sans-serif;color:{NAVY}">{e(c["titre"])}</p>')
        if c.get("img"):
            out.append(f'<p style="margin:0 0 12px"><img src="{e(c["img"])}" width="300" alt="{T["diagram"]}: {e(c["titre"])}" style="max-width:100%;height:auto;border-radius:12px"></p>')
        out.append(f'<p {p}>{e(c["resume"])}</p>')
        out.append(f'<p {p}><b>{T["try"]}</b> {e(c["exercice"])}</p>')
        out.append(f'<p {p}><a href="{u}" style="color:{BLUE};font-weight:700">{T["read"]}</a></p></div>')
        txt += [c["titre"].upper(), c["resume"], T["try"] + " " + c["exercice"], T["read"] + ": " + u, ""]
    out.append(f'<p {p}>{T["more"]} <a href="{SITE}{T["home"]}" style="color:{BLUE}">pickleballdujour.fr</a></p>')
    out.append(f'<p {p}>{T["booklet"]} <a href="{SITE}/livret/pickleball-drills.pdf" style="color:{BLUE}">{T["dl"]}</a></p>')
    out.append(f'<p {p}>{T["bye"]}<br>Thierry · Pickleball du Jour</p></div>')
    out.append(f'<p style="margin:0;padding:14px 22px 22px;font:12px/1.5 Arial,Helvetica,sans-serif;color:{GREY}">{T["foot"]}</p></div>')
    txt += [f"{T['more']} {SITE}{T['home']}", f"{T['booklet']} {SITE}/livret/pickleball-drills.pdf", "", T["bye"], "Thierry · Pickleball du Jour", "", T["foot"]]
    return objet, "".join(out), "\n".join(txt)


if __name__ == "__main__":
    a = sys.argv[1:]
    date = a[0]
    opt = {a[i][2:]: a[i + 1] for i in range(1, len(a) - 1) if a[i].startswith("--")}
    if opt.get("langue") in ("en", "es"):
        lg = opt["langue"]
        conseils = donnees_lang(date, lg)
        objet, h, t = render_lang(lg, conseils, opt.get("objet", ""), opt.get("accroche", ""))
        manquants = [c["slug"] for c in conseils if not c.get("img")]
        print(json.dumps({"objet": objet, "html": h, "texte": t, "conseils": [c["slug_l"] for c in conseils],
                          "images_manquantes": manquants, "bloque": bool(manquants) or not conseils}, ensure_ascii=False))
        sys.exit(2 if (manquants or not conseils) else 0)
    sys.path.insert(0, ROOT)
    from content.a_venir import LETTRES
    L = next((x for x in LETTRES if x["date"] == date), {})
    objet = opt.get("objet") or L.get("objet", "La lettre du dimanche")
    accroche = opt.get("accroche") or L.get("accroche", "")
    conseils, avantages, tournois = donnees(date)
    h, t = render(objet, accroche, conseils, avantages, tournois, premier_avantage=(date == "2026-12-06"), date=date)
    manquants = [c["slug"] for c in conseils if not c.get("img") or c["img"] == "__attente__"]
    print(json.dumps({"objet": objet, "html": h, "texte": t, "conseils": [c["slug"] for c in conseils],
                      "images_manquantes": manquants, "bloque": bool(manquants)}, ensure_ascii=False))
    if manquants:
        sys.exit(2)  # une lettre ne part jamais avec un schéma manquant
