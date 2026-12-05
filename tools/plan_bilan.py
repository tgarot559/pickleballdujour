"""Plan de progression sur 4 semaines après le bilan (content/plan_bilan.py).
Aperçu : build.py écrit docs/admin/plan/<niveau>-<semaine>.html et docs/admin/plan/index.html.
Envoi : python3 tools/plan_bilan.py <Niveau> <semaine 1-4> → JSON {objet, html, texte, conseil, image_manquante}."""
import html as H, json, os, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from content.plan_bilan import PLAN
from content.tips_fr import TIPS
SITE = "https://pickleballdujour.fr"
NAVY, BLUE, LIME, GREY = "#0e2a5c", "#1f5fbf", "#d6f03f", "#8896aa"
T = {t[0]: t for t in TIPS}


def e(s):
    return H.escape(str(s or ""), quote=True)


def slug(lv):
    return "".join(c for c in unicodedata.normalize("NFD", lv.lower()) if unicodedata.category(c) != "Mn")


def render(lv, n):
    s, accroche, repere = PLAN[lv][n - 1]
    t = T[s]
    titre, resume, exercice = t[2], t[3], t[5]
    img = f"{SITE}/img/scenes/{s}-fr.png"
    manque = not os.path.exists(os.path.join(ROOT, "static", "img", "scenes", f"{s}-fr.png"))
    u = f"{SITE}/conseils/{s}/?utm_source=plan&utm_medium=email"
    objet = f"Votre plan pickleball · semaine {n} : {titre}"
    p = 'style="margin:0 0 14px;font:16px/1.55 Arial,Helvetica,sans-serif;color:#1c2a3a"'
    if n < 4:
        suite = f"La semaine prochaine : « {T[PLAN[lv][n][0]][2]} »."
        suite_h = f'<p {p}>{e(suite)}</p>'
    else:
        suite = "C'est la fin de votre plan de 4 semaines. Les conseils continuent chaque dimanche dans la lettre, et un nouveau conseil est publié chaque matin sur le site. Si le plan vous a été utile, votre avis m'aiderait beaucoup : " + SITE + "/avis/"
        suite_h = (f'<p {p}>C\'est la fin de votre plan de 4 semaines. Les conseils continuent chaque dimanche dans la lettre, et un nouveau conseil est publié chaque matin sur '
                   f'<a href="{SITE}/" style="color:{BLUE}">pickleballdujour.fr</a>.</p><p {p}>Si le plan vous a été utile, votre avis m\'aiderait beaucoup, le site est tout jeune : '
                   f'<a href="{SITE}/avis/" style="color:{BLUE};font-weight:700">donner mon avis</a>.</p>')
    h = (f'<div style="max-width:600px;margin:0 auto;background:#ffffff">'
         f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{BLUE};border-radius:14px 14px 0 0"><tr><td style="padding:18px 22px">'
         f'<img src="{SITE}/img/icon-192.png" width="40" height="40" alt="" style="vertical-align:middle;border-radius:8px">'
         f'<span style="font:700 20px Arial,Helvetica,sans-serif;color:#ffffff;vertical-align:middle;margin-left:10px">Pickleball <span style="color:{LIME}">du Jour</span></span>'
         f'<div style="font:13px Arial,Helvetica,sans-serif;color:#dfe8f7;margin-top:6px">Votre plan de progression · niveau {e(lv)} · semaine {n} sur 4</div></td></tr></table>'
         f'<div style="padding:22px 22px 8px"><p {p}>Bonjour {{prenom}},</p><p {p}>{e(accroche)}</p>'
         f'<p style="margin:6px 0 10px;font:700 19px/1.3 Arial,Helvetica,sans-serif;color:{NAVY}">{e(titre)}</p>'
         f'<p style="margin:0 0 12px"><img src="{img}" width="300" alt="Schéma : {e(titre)}" style="max-width:100%;height:auto;border-radius:12px"></p>'
         f'<p {p}>{e(resume)}</p>'
         f'<div style="background:#f4f9d9;border-radius:12px;padding:14px 16px;margin:0 0 14px"><p style="margin:0 0 8px;font:700 16px Arial,Helvetica,sans-serif;color:{NAVY}">À faire cette semaine</p><p style="margin:0;font:16px/1.55 Arial,Helvetica,sans-serif;color:#1c2a3a">{e(exercice)}</p></div>'
         f'<p {p}><b>Le repère :</b> {e(repere)}</p>'
         f'<p {p}><a href="{u}" style="color:{BLUE};font-weight:700">Lire le conseil complet</a></p>'
         f'{suite_h}<p {p}>Bon jeu,<br>Thierry · Pickleball du Jour</p></div>'
         f'<p style="margin:0;padding:14px 22px 22px;font:12px/1.5 Arial,Helvetica,sans-serif;color:{GREY}">Vous recevez ce plan parce que vous l\'avez demandé après votre bilan de niveau sur pickleballdujour.fr. Pour ne plus rien recevoir, répondez simplement « stop ».</p></div>')
    txt = "\n".join(["Bonjour {prenom},", "", accroche, "", titre.upper(), resume, "", "À FAIRE CETTE SEMAINE", exercice, "",
                     "Le repère : " + repere, "", "Lire le conseil complet : " + u, "", suite, "", "Bon jeu,", "Thierry · Pickleball du Jour", "",
                     "Vous recevez ce plan parce que vous l'avez demandé après votre bilan de niveau sur pickleballdujour.fr. Pour ne plus rien recevoir, répondez simplement « stop »."])
    return {"objet": objet, "html": h, "texte": txt, "conseil": s, "image_manquante": manque}


if __name__ == "__main__":
    r = render(sys.argv[1], int(sys.argv[2]))
    print(json.dumps(r, ensure_ascii=False))
    sys.exit(2 if r["image_manquante"] else 0)
