#!/usr/bin/env python3
"""Static site generator for pickleballdujour.fr (FR + EN + ES)."""
import json, os, shutil, html, datetime, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from illus import court_svg, hero_svg, paddle_svg, serve_svg
from content.pages_fr import PAGES as PFR
from content.tips_fr import TIPS as TFR
from content.pages_en import PAGES as PEN
from content.tips_en import TIPS as TEN
from content.pages_es import PAGES as PES
from content.tips_es import TIPS as TES_BY_FR
from content.extra import EXTRA, TOURNEYS
from content.articles import ARTICLES
from content.seances import SESSIONS
from content.news import NEWS, UPDATED as NEWS_UPDATED
from finder import finder_html, data as tdata
from content.profs import profs_html
from content.boutiques import boutiques_html
import scenes
from mapview import map_html

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
SITE = "https://pickleballdujour.fr"
OG_IMG = {"fr": "/img/og.jpg?v=2", "en": "/img/og-en.jpg", "es": "/img/og-es.jpg"}  # images de partage : tools/og_image.py
LAUNCH = datetime.date(2026, 11, 27)
TODAY = datetime.date.today()
import hashlib as _h
PUSH_READY = True
CSSV = _h.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "style.css"), "rb").read()).hexdigest()[:8]
AUTHOR = {"@type": "Person", "@id": "https://thierrygarot.fr/#person", "name": "Thierry Garot", "url": "https://thierrygarot.fr/", "sameAs": ["https://thierrygarot.fr/", "https://www.linkedin.com/in/thierry-garot", "https://www.instagram.com/thierrygarot.fr/", "https://www.facebook.com/profile.php?id=100079488213913", "https://www.youtube.com/@thierrygarotfr"]}

T = {
 "fr": {"name": "Pickleball du Jour", "lang": "fr", "home": "/", "tips": "conseils", "tips_t": "Conseils", "tip_of_day": "Le conseil du jour",
        "nav": [("Progresser", "/progresser/"), ("Séances", "/seances/"), ("Débuter", "/debuter-au-pickleball/"), ("Règles", "/regles-du-pickleball/"), ("Matériel", "/materiel/"), ("Tournois", "/tournois-pickleball/"), ("Trouver un prof", "/prof-de-pickleball/"), ("Boutiques", "/boutique-pickleball/"), ("Monde", "/pickleball-dans-le-monde/"), ("Conseils", "/conseils/"), ("Carte", "/carte/"), ("Actus", "/actus/"), ("Jeu", "/jeu/"), ("Avis", "/avis/")],
        "news": "/newsletter/", "news_t": "Newsletter", "other": "EN", "faq": "Questions fréquentes", "short": "En bref", "try": "À essayer",
        "read": "Lire le conseil", "all_tips": "Tous les conseils", "guides": "Les guides de fond", "updated": "Mis à jour le",
        "by": "Par <a href=\"/a-propos/\" rel=\"author\">Thierry Garot</a>, joueur de pickleball", "tip_n": "Conseil n°", "home_crumb": "Accueil",
        "hero_h": "Un conseil de pickleball par jour.",
        "hero_p": "Simple, concret, à essayer dès votre prochaine partie. Et des guides complets sur les règles, le matériel et les tournois en France et dans le monde.",
        "cta": "Recevoir les conseils", "about": "/a-propos/", "about_t": "À propos", "legal": "/mentions-legales/", "legal_t": "Mentions légales",
        "foot_p": "Le média indépendant du pickleball en français. Un conseil chaque jour, des guides complets, le calendrier des tournois.",
        "cats": "Thèmes", "newsband_h": "La lettre du dimanche", "newsband_p": "Les conseils de la semaine et les tournois près de chez vous, gratuitement, une fois par semaine.",
        "date_fmt": lambda d: f"{d.day} {['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'][d.month-1]} {d.year}",
        "events": "Les prochains grands rendez-vous", "see_cal": "Voir tout le calendrier", "world": "Dans le monde"},
 "en": {"name": "Pickleball du Jour", "lang": "en", "home": "/en/", "tips": "tips", "tips_t": "Tips", "tip_of_day": "Tip of the day",
        "nav": [("Get started", "/en/how-to-start-pickleball/"), ("Rules", "/en/pickleball-rules/"), ("Paddles", "/en/choosing-a-pickleball-paddle/"), ("Tournaments", "/en/pickleball-tournaments/"), ("Coaches", "/en/find-a-pickleball-coach/"), ("Shops", "/en/pickleball-shops-france/"), ("World", "/en/pickleball-around-the-world/"), ("Map", "/en/map/"), ("Tips", "/en/tips/"), ("Game", "/en/game/"), ("News", "/en/news/")],
        "news": "/en/newsletter/", "news_t": "Newsletter", "other": "FR", "faq": "Frequently asked questions", "short": "In short", "try": "Try this",
        "read": "Read the tip", "all_tips": "All tips", "guides": "In-depth guides", "updated": "Updated",
        "by": "By <a href=\"/en/about/\" rel=\"author\">Thierry Garot</a>, pickleball player", "tip_n": "Tip #", "home_crumb": "Home",
        "hero_h": "One pickleball tip a day.",
        "hero_p": "Simple, practical, ready for your next game. Plus complete guides to the rules, gear and tournaments in France and worldwide.",
        "cta": "Get the tips", "about": "/en/about/", "about_t": "About", "legal": "/en/legal/", "legal_t": "Legal notice",
        "foot_p": "An independent pickleball site from France. A tip every day, complete guides, the tournament calendar.",
        "cats": "Topics", "newsband_h": "The Pickleball du Jour letter", "newsband_p": "The week's tips and upcoming tournaments, free, once a week.",
        "date_fmt": lambda d: d.strftime("%B %-d, %Y"),
        "events": "Coming up", "see_cal": "Full calendar", "world": "Worldwide"},
 "es": {"name": "Pickleball du Jour", "lang": "es", "home": "/es/", "tips": "consejos", "tips_t": "Consejos", "tip_of_day": "El consejo del día",
        "nav": [("Empezar", "/es/como-empezar-pickleball/"), ("Reglas", "/es/reglas-del-pickleball/"), ("Palas", "/es/elegir-pala-pickleball/"), ("Torneos", "/es/torneos-pickleball/"), ("Profesores", "/es/profesor-de-pickleball/"), ("Tiendas", "/es/tiendas-pickleball-francia/"), ("Mundo", "/es/pickleball-en-el-mundo/"), ("Mapa", "/es/mapa/"), ("Consejos", "/es/consejos/"), ("Juego", "/es/juego/")],
        "news": "/es/newsletter/", "news_t": "Newsletter", "other": "ES", "faq": "Preguntas frecuentes", "short": "En resumen", "try": "Para probar",
        "read": "Leer el consejo", "all_tips": "Todos los consejos", "guides": "Las guías completas", "updated": "Actualizado el",
        "by": "Por <a href=\"/es/acerca-de/\" rel=\"author\">Thierry Garot</a>, jugador de pickleball", "tip_n": "Consejo n.º ", "home_crumb": "Inicio",
        "hero_h": "Un consejo de pickleball al día.",
        "hero_p": "Sencillo, concreto y listo para tu próximo partido. Y guías completas sobre las reglas, el material y los torneos en Francia y en el mundo.",
        "cta": "Recibir los consejos", "about": "/es/acerca-de/", "about_t": "Quiénes somos", "legal": "/es/aviso-legal/", "legal_t": "Aviso legal",
        "foot_p": "Un sitio independiente de pickleball hecho en Francia. Un consejo cada día, guías completas y el calendario de torneos.",
        "cats": "Temas", "newsband_h": "La carta de Pickleball du Jour", "newsband_p": "Los consejos de la semana y los próximos torneos, gratis, una vez por semana.",
        "date_fmt": lambda d: f"{d.day} de {['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'][d.month-1]} de {d.year}",
        "events": "Próximas citas", "see_cal": "Ver todo el calendario", "world": "En el mundo"},
}
LANGS = ("fr", "en", "es")
PRE = {"fr": "", "en": "/en", "es": "/es"}
LANG_NAME = {"fr": "Français", "en": "English", "es": "Español"}
REG = {}  # chemin -> (langue, chemin de la page équivalente : FR ou ES -> EN, EN -> FR)


def tr(lang, fr, en, es=None):
    return fr if lang == "fr" else (es if (lang == "es" and es is not None) else en)


FONTS = '<link rel="preload" href="/fonts/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/archivo-latin-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>'
ICON = '<svg viewBox="0 0 512 512" width="36" height="36" aria-hidden="true"><defs><radialGradient id="pdjb" cx="40%" cy="35%" r="80%"><stop offset="0" stop-color="#ecff7a"/><stop offset=".6" stop-color="#d6f03f"/><stop offset="1" stop-color="#b8d026"/></radialGradient><linearGradient id="pdjg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a6fd6"/><stop offset="1" stop-color="#1854ae"/></linearGradient></defs><rect width="512" height="512" rx="114" fill="url(#pdjg)"/><path class="ray" d="M406.6 273.3L456.5 252.0Q479.7 261.3 466.4 282.5L413.5 294.6Z" fill="#d6f03f"/><path class="ray" d="M342.2 196.4L370.0 149.8Q394.2 143.7 395.9 168.7L360.3 209.5Z" fill="#d6f03f"/><path class="ray" d="M244.8 172.0L240.0 118.0Q256.0 98.8 272.0 118.0L267.2 172.0Z" fill="#d6f03f"/><path class="ray" d="M151.7 209.5L116.1 168.7Q117.8 143.7 142.0 149.8L169.8 196.4Z" fill="#d6f03f"/><path class="ray" d="M98.5 294.6L45.6 282.5Q32.3 261.3 55.5 252.0L105.4 273.3Z" fill="#d6f03f"/><clipPath id="pdjh"><rect width="512" height="334"/></clipPath><g class="ball" clip-path="url(#pdjh)"><circle cx="256" cy="334" r="136" fill="url(#pdjb)"/><circle cx="256.0" cy="252.4" r="15.0" fill="#9fb81a"/><circle cx="326.7" cy="293.2" r="15.0" fill="#9fb81a"/><circle cx="185.3" cy="293.2" r="15.0" fill="#9fb81a"/></g><rect x="86" y="342" width="340" height="20" rx="10" fill="#fff"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def write(path, content):
    if "<html" in content[:200]:
        content = content.replace(" →</a>", "</a>").replace(" →</span>", "</span>").replace(" →<", "<")
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def redir_page(path, titre="Pickleball du Jour"):
    """Page de redirection pour la variante d'adresse AVEC barre finale (audit 19/12/2026).
    GitHub Pages est statique : les fiches, pages villes et pages départements vivent à l'adresse sans barre
    (fichier .html) ; la variante avec barre reçoit cette page, meta-refresh + lien canonique vers la forme canonique."""
    return ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
            f'<link rel="canonical" href="{SITE}{path}"><meta http-equiv="refresh" content="0;url={path}">'
            f'<title>{esc(titre)}</title></head><body><a href="{path}">{esc(titre)}</a></body></html>')


_REDIRS = []  # redirections barre finale en attente d'écriture (voir flush_redirs)


def redir_write(path, titre="Pickleball du Jour"):
    """Enregistre une redirection barre finale au lieu de l'écrire tout de suite : elle n'est matérialisée
    qu'à la fin du build par flush_redirs(), quand toutes les vraies pages existent déjà."""
    _REDIRS.append((path, titre))


def flush_redirs():
    """Écrit les redirections barre finale enregistrées pendant la génération (correctif 19/12/2026).
    Une redirection n'écrase JAMAIS une vraie page : si le fichier de destination existe déjà et n'est pas
    lui-même une page de redirection (meta-refresh), on le laisse intact. Dédoublonné par destination."""
    seen = set()
    for path, titre in _REDIRS:
        dest = os.path.join(OUT, (path + "/").lstrip("/"), "index.html")
        if dest in seen:
            continue
        seen.add(dest)
        if os.path.exists(dest):
            try:
                with open(dest, encoding="utf-8") as f:
                    head = f.read(600)
            except OSError:
                continue
            if 'http-equiv="refresh"' not in head or "canonical" not in head:
                continue  # une vraie page occupe déjà cette adresse : on ne touche à rien
        write(path + "/", redir_page(path, titre))
    _REDIRS.clear()


def tabbar(lang, path):
    pre = PRE[lang]
    prog = ("/progresser/", "Progresser") if lang == "fr" else (pre + "/" + T[lang]["tips"] + "/", tr(lang, "", "Learn", "Aprender"))
    items = [(pre + "/", tr(lang, "Aujourd'hui", "Today", "Hoy"), '<path d="M4 6h16v14H4zM4 10h16M9 3v4M15 3v4"/>'),
             (prog[0], prog[1], '<path d="M4 20V14M10 20V9M16 20V4M2 20h20"/>'),
             (MAP_PATH[lang], tr(lang, "Carte", "Map", "Mapa"), '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
             (("/mon-carnet/", "Carnet", '<path d="M6 3h11a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6zM6 3v18M9.5 8h6M9.5 12h6"/>') if lang == "fr" else
              (tr(lang, "/jeu/", "/en/game/", "/es/juego/"), tr(lang, "Jeu", "Game", "Juego"), '<path d="M9 3h6a4 4 0 0 1 4 4v5a4 4 0 0 1-4 4H9a4 4 0 0 1-4-4V7a4 4 0 0 1 4-4zM12 16v5"/>')),
             (PLUS_PATH[lang], tr(lang, "Plus", "More", "Más"), '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/>')]
    out = []
    for href, lab, ic in items:
        on = (path == href) if href in ("/", "/en/", "/es/") else (path.startswith(href) or (href == "/progresser/" and path.startswith("/seances/")))
        out.append(f'<a href="{href}"{' class="on" aria-current="page"' if on else ''}><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg><span>{lab}</span></a>')
    return '<nav class="tabbar" aria-label="' + tr(lang, "Navigation principale", "Main navigation", "Navegación principal") + '">' + "".join(out) + "</nav>"


PLUS_PATH = {"fr": "/plus/", "en": "/en/more/", "es": "/es/mas/"}
CONTACT_PATH = {"fr": "/contact/", "en": "/en/contact/", "es": "/es/contacto/"}
CONTACT_MAIL = "contact@pickleballdujour.fr"
# Formulation unique de désinscription (audit 19/12/2026) : la même partout sur le site.
DESINSCRIPTION = {"fr": "Pour vous désinscrire de la lettre du dimanche : le lien de désinscription en bas de chaque lettre, ou répondez « stop » à n'importe lequel de nos e-mails. Votre adresse n'est jamais vendue.",
                  "en": "To unsubscribe from the Sunday letter: use the unsubscribe link at the bottom of each letter, or reply “stop” to any of our e-mails. Your address is never sold.",
                  "es": "Para darte de baja de la carta del domingo: el enlace de baja al final de cada carta, o responde «stop» a cualquiera de nuestros e-mails. Tu dirección nunca se vende."}


def contact_page(lang):
    """Page Contact (audit 19/12/2026) : une adresse e-mail publique, les bons formulaires selon la demande,
    et la formulation unique de désinscription. Liée depuis le pied de page de toutes les pages."""
    t = T[lang]
    path = CONTACT_PATH[lang]
    alt = "/en/contact/" if lang != "en" else "/contact/"
    if lang == "fr":
        title, desc = "Contact · Pickleball du Jour", "Écrire à Pickleball du Jour : contact@pickleballdujour.fr. Clubs, tournois, corrections de fiches, partenariats et désinscription de la lettre du dimanche."
        body = f'''<div class="wrap page"><div class="read">
<h1>Nous contacter</h1>
<p class="lead">Une question, une erreur sur une fiche, un club ou un tournoi à annoncer : écrivez-nous, on lit tout et on répond.</p>
<p style="margin:18px 0"><a class="btn" href="mailto:{CONTACT_MAIL}">{CONTACT_MAIL}</a></p>
<h2>Le plus rapide selon votre demande</h2>
<ul>
<li><b>Votre club n'est pas sur la carte, ou sa fiche est à corriger :</b> le <a href="/declarer-un-club/">formulaire « Déclarer un club »</a>, deux minutes, gratuit.</li>
<li><b>Vous organisez un tournoi ou une initiation :</b> le <a href="/declarer-un-tournoi/">formulaire « Déclarer un tournoi »</a>, gratuit aussi.</li>
<li><b>Un partenariat, la presse, une question sur la lettre du dimanche :</b> directement par e-mail à <a href="mailto:{CONTACT_MAIL}">{CONTACT_MAIL}</a>.</li>
<li><b>Votre avis sur le site :</b> la page <a href="/avis/">Avis des joueurs</a>.</li>
</ul>
<h2>Ne plus recevoir nos e-mails</h2>
<p>{DESINSCRIPTION["fr"]}</p>
</div></div>'''
    elif lang == "en":
        title, desc = "Contact · Pickleball du Jour", "Write to Pickleball du Jour: contact@pickleballdujour.fr. Clubs, tournaments, listing corrections, partnerships and unsubscribing from the Sunday letter."
        body = f'''<div class="wrap page"><div class="read">
<h1>Contact us</h1>
<p class="lead">A question, a mistake on a listing, a club or a tournament to announce: write to us, we read everything and we reply.</p>
<p style="margin:18px 0"><a class="btn" href="mailto:{CONTACT_MAIL}">{CONTACT_MAIL}</a></p>
<h2>The fastest route for your request</h2>
<ul>
<li><b>Your club is not on the map, or its listing needs fixing:</b> the <a href="/en/list-your-club/">“Submit a club” form</a>, two minutes, free.</li>
<li><b>You run a tournament or an intro session:</b> the <a href="/en/submit-an-event/">“Submit an event” form</a>, free as well.</li>
<li><b>A partnership, press, or a question about the Sunday letter:</b> e-mail us at <a href="mailto:{CONTACT_MAIL}">{CONTACT_MAIL}</a>.</li>
<li><b>Your opinion on the site:</b> the <a href="/en/reviews/">Player reviews</a> page.</li>
</ul>
<h2>Stop receiving our e-mails</h2>
<p>{DESINSCRIPTION["en"]}</p>
</div></div>'''
    else:
        title, desc = "Contacto · Pickleball du Jour", "Escribe a Pickleball du Jour: contact@pickleballdujour.fr. Clubes, torneos, correcciones de fichas, colaboraciones y baja de la carta del domingo."
        body = f'''<div class="wrap page"><div class="read">
<h1>Contacto</h1>
<p class="lead">Una pregunta, un error en una ficha, un club o un torneo que anunciar: escríbenos, lo leemos todo y respondemos.</p>
<p style="margin:18px 0"><a class="btn" href="mailto:{CONTACT_MAIL}">{CONTACT_MAIL}</a></p>
<h2>La vía más rápida según tu petición</h2>
<ul>
<li><b>Tu club no está en el mapa, o su ficha hay que corregirla:</b> el <a href="/es/declarar-un-club/">formulario «Declarar un club»</a>, dos minutos, gratis.</li>
<li><b>Organizas un torneo o una iniciación:</b> el <a href="/es/declarar-un-torneo/">formulario «Declarar un torneo»</a>, gratis también.</li>
<li><b>Una colaboración, prensa o una pregunta sobre la carta del domingo:</b> por e-mail a <a href="mailto:{CONTACT_MAIL}">{CONTACT_MAIL}</a>.</li>
</ul>
<h2>Dejar de recibir nuestros e-mails</h2>
<p>{DESINSCRIPTION["es"]}</p>
</div></div>'''
    write(path, layout(lang, path, title, desc, body, alt))
    return path


def plus_page(lang):
    t = T[lang]
    pre = PRE[lang]
    ico = {"book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 19V5"/>', "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/>',
           "mail": '<path d="M3 6h18v12H3zM3 7l9 6 9-6"/>', "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>', "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>'}
    near = {"/tournois-pickleball/", "/prof-de-pickleball/", "/boutique-pickleball/", "/en/pickleball-tournaments/", "/en/find-a-pickleball-coach/", "/en/pickleball-shops-france/", "/es/torneos-pickleball/", "/es/profesor-de-pickleball/", "/es/tiendas-pickleball-francia/"}
    skip = {"/carte/", "/en/map/", "/es/mapa/", "/en/game/", "/es/juego/", "/progresser/", "/avis/", "/mon-carnet/"} | (set() if lang == "fr" else {"/jeu/"})
    learn = [(n, h) for n, h in t["nav"] if h not in near and h not in skip]
    if lang == "fr":
        learn.append(("Programme 8 semaines", PROG_URL + "menu"))
    nearl = [(n, h) for n, h in t["nav"] if h in near]
    comm = [(t["news_t"] if lang != "fr" else "La lettre du dimanche", t["news"])]
    if lang == "fr":
        comm.append(("Les avis des joueurs", "/avis/"))
    elif lang == "en":
        comm.append(("Player reviews", "/en/reviews/"))
    site = [(t["about_t"], t["about"]), (tr(lang, "Widget pour les clubs", "Widget for clubs", "Widget para clubes"), pre + "/widget/")]
    def group(title, rows, color, icon):
        li = "".join(f'<li><a href="{h}"><span class="pchip" style="background:{color}"><svg viewBox="0 0 24 24" aria-hidden="true">{ico[icon]}</svg></span><span class="plab">{esc(n)}</span><svg class="pchev" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></a></li>' for n, h in rows)
        return f'<section class="pgrp"><h2>{title}</h2><ul>{li}</ul></section>'
    body = (f'<div class="wrap page plus"><h1>{tr(lang, "Plus", "More", "Más")}</h1>'
            + (group("Mon espace", [("Mon Carnet Pickleball", "/mon-carnet/"), ("Mes alertes tournois", "/tournois-pickleball/#recherche")], "#142A4C", "book") if lang == "fr" else "")
            + (group("Compétition", [("Classements FFT", "/classements/")], "#1F5FBF", "book") if lang == "fr" else "")
            + group(tr(lang, "Apprendre", "Learn", "Aprender"), learn, "#1F5FBF", "book")
            + group(tr(lang, "Près de chez moi", "Near me", "Cerca de mí"), nearl, "#2F7D57", "pin")
            + group(tr(lang, "La communauté", "Community", "Comunidad"), comm, "#142A4C", "mail")
            + group(tr(lang, "Le site", "About the site", "El sitio"), site, "#5B6B84", "info")
            + group(tr(lang, "Langue", "Language", "Idioma"), [(LANG_NAME[l], PLUS_PATH[l]) for l in LANGS if l != lang], "#1F5FBF", "globe")
            + '</div>')
    path = PLUS_PATH[lang]
    alt = "/en/more/" if lang != "en" else "/plus/"
    write(path, layout(lang, path, tr(lang, "Plus : toutes les rubriques · Pickleball du Jour", "More: every section · Pickleball du Jour", "Más: todas las secciones · Pickleball du Jour"),
                       tr(lang, "Toutes les rubriques de Pickleball du Jour : guides, tournois, profs, boutiques, lettre du dimanche et avis des joueurs.", "Every section of Pickleball du Jour: guides, tournaments, coaches, shops and the weekly letter.", "Todas las secciones de Pickleball du Jour: guías, torneos, profesores, tiendas y la carta semanal."), body, alt).replace('<meta name="description"', '<meta name="robots" content="noindex,follow"><meta name="description"', 1))
    return path


# En-tête ordinateur « startup » : menus déroulants groupés (FR, écrans larges uniquement ; le menu classique reste en dessous de 1080 px et sur mobile)
SNAV_GROUPS = [["Apprendre", [["Débuter", "/debuter-au-pickleball/", "🚀", "Les bases en 10 minutes"], ["Règles", "/regles-du-pickleball/", "📘", "Le règlement, simplement"], ["Progresser", "/progresser/", "📈", "Votre parcours par niveau"], ["Séances", "/seances/", "🏋️", "Entraînements prêts à jouer"], ["Conseils", "/conseils/", "💡", "Un conseil chaque jour"], ["Programme 8 semaines", "https://thierry-garot-qfr5x.tinypages.co/pickleball-8-semaines-pour-progresser?utm_source=site&amp;utm_medium=menu", "🎯", "12 leçons pour progresser, 19 €"]]], ["Jouer", [["Carte", "/carte/", "📍", "Clubs et terrains près de chez vous"], ["Tournois", "/tournois-pickleball/", "🏆", "Le calendrier en France"], ["Classements FFT", "/classements/", "🏅", "Les meilleurs joueurs de France"], ["Trouver un prof", "/prof-de-pickleball/", "🎓", "Cours et coachs"], ["Jeu", "/jeu/", "🎮", "Le défi du jour"]]], ["Équipement", [["Matériel", "/materiel/", "🏓", "Raquettes comparées, sélecteur"], ["Boutiques", "/boutique-pickleball/", "🛍️", "Où acheter en France"]]], ["Communauté", [["Actus", "/actus/", "📰", "L'actualité du pickleball"], ["Pickleball dans le monde", "/pickleball-dans-le-monde/", "🌍", "Le sport partout ailleurs"], ["Baromètre", "/barometre-pickleball-france/", "📊", "Les chiffres en France"], ["Avis des joueurs", "/avis/", "⭐", "Ce qu'ils en pensent"], ["Newsletter", "/newsletter/", "✉️", "Le dimanche dans votre boîte"]]]]
def _snav():
    out = []
    for k, (titre, items) in enumerate(SNAV_GROUPS):
        lis = "".join(f'<a href="{h}" class="sg-i"><span class="sg-ic" aria-hidden="true">{ic}</span><span><b>{html.escape(n)}</b><small>{html.escape(d)}</small></span></a>' for n, h, ic, d in items)
        out.append(f'<div class="sg"><button type="button" class="sg-b" aria-expanded="false" aria-controls="sg{k}">{titre}<svg viewBox="0 0 12 12" width="10" height="10" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button><div class="sg-p" id="sg{k}">{lis}</div></div>')
    return ('<nav class="snav" aria-label="Menu principal">' + "".join(out) + '</nav>'
            '<script>(function(){var G=document.querySelectorAll(".sg");function fermer(x){G.forEach(function(g){if(g!==x){g.classList.remove("open");g.querySelector(".sg-b").setAttribute("aria-expanded","false")}})}'
            'G.forEach(function(g){var b=g.querySelector(".sg-b");b.addEventListener("click",function(e){e.stopPropagation();var o=!g.classList.contains("open");fermer(g);g.classList.toggle("open",o);b.setAttribute("aria-expanded",o)});'
            'g.addEventListener("mouseenter",function(){if(matchMedia("(hover:hover)").matches){fermer(g)}})});'
            'document.addEventListener("click",function(){fermer()});document.addEventListener("keydown",function(e){if(e.key==="Escape")fermer()})})();</script>')
SNAV = _snav() + ('<a class="sg-nl" href="/newsletter/" onclick="window.pbj&&pbj(\'clic_header\',\'newsletter\')">'
                  '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>Newsletter</a>')


# Bouton « Mon carnet » de l'en-tête (ordinateur uniquement ; sur mobile, le carnet est dans la barre du bas)
HCARNET = ('<a class="hcarnet" href="/mon-carnet/" onclick="window.pbj&&pbj(\'clic_header\',\'carnet\')">'
           '<span class="hc-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h11a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6z"/><path d="M6 3v18M10 8h5M10 12h5"/></svg><i class="hc-ball"></i></span>'
           '<span class="hc-txt"><b>Mon carnet</b><small>Notez votre partie</small></span><span class="hc-new">gratuit</span></a>')


def layout(lang, path, title, desc, body, alt_path, ld=None, og_type="website", og_img=None):
    t = T[lang]
    og_img = og_img or OG_IMG[lang]
    solo = alt_path is None
    REG[path] = (lang, None if solo else alt_path)
    if solo:
        alt_path = "/en/" if lang != "en" else "/"
    url = SITE + path
    alt_url = SITE + alt_path
    nav = "".join(f'<a href="{h}">{esc(n)}</a>' for n, h in t["nav"])
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    fr_url, en_url = (url, alt_url) if lang == "fr" else (alt_url, url)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<script>if(new Date()>=new Date(2027,0,2))document.documentElement.classList.add("nonoel")</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<!--HREFLANG-->
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="Pickleball du Jour"><meta property="og:locale" content="{dict(fr='fr_FR', en='en_GB', es='es_ES')[lang]}">
<meta name="theme-color" content="#1f5fbf">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<meta property="og:image" content="{og_img if og_img.startswith('http') else SITE + og_img}"><meta name="twitter:card" content="summary_large_image">
{FONTS}
<link rel="stylesheet" href="/style.css?v={CSSV}">
<style>.instbtn{{display:none}}
@media(max-width:820px){{.instbtn.on{{display:inline-flex;align-items:center;gap:6px;background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:999px;padding:7px 12px;font:700 13px Inter,system-ui,sans-serif;cursor:pointer;flex:none}}.instbtn svg{{width:16px;height:16px;flex:none}}}}
@media(max-width:370px){{.instbtn.on span{{display:none}}}}
@media(display-mode:standalone){{.instbtn{{display:none!important}}}}
.instmodal{{position:fixed;inset:0;z-index:90;background:rgba(10,22,40,.55);display:flex;align-items:flex-end;justify-content:center}}
.instmodal[hidden]{{display:none}}
.instcard{{position:relative;background:var(--card);color:var(--ink);width:100%;max-width:440px;max-height:88vh;overflow:auto;border-radius:20px 20px 0 0;padding:22px 20px calc(20px + env(safe-area-inset-bottom));box-shadow:0 -8px 40px rgba(14,58,120,.25)}}
@media(min-width:560px){{.instmodal{{align-items:center;padding:20px}}.instcard{{border-radius:20px}}}}
.instcard h3{{margin:0 44px 10px 0;font:800 19px Archivo,Inter,sans-serif}}
.instcard p{{margin:0 0 10px;font-size:15px;line-height:1.55}}
.instcard ol{{margin:0 0 6px;padding-left:20px;font-size:15px;line-height:1.55}}
.instcard ol li{{margin:6px 0}}
.instx{{position:absolute;top:8px;right:8px;width:40px;height:40px;border:0;background:none;font-size:26px;line-height:1;color:var(--soft);cursor:pointer}}
.instgo2{{width:100%;margin-top:4px}}
.instnotif{{margin-top:16px;border-top:1px solid var(--line);padding-top:14px}}
.instnotif p{{font-weight:700}}
.instnf{{width:100%}}</style>
<link rel="alternate" type="application/rss+xml" title="Pickleball du Jour" href="{t['home'].rstrip('/')}/{t['tips']}/feed.xml">
{lds}
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="{t['home']}">{ICON}<span>Pickleball <b>du Jour</b></span></a>
{SNAV if lang == "fr" else ""}{HCARNET if lang == "fr" else ""}<!--LANGTOP-->
<button class="instbtn" id="instbtn" type="button" aria-haspopup="dialog"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg><span>{tr(lang, "Installer", "Install", "Instalar")}</span></button>
<button class="menubtn" id="mb" aria-expanded="false" aria-controls="nv"><span></span><span></span><span></span><b>Menu</b></button>
<nav class="nav" id="nv" aria-label="Menu">{nav}<a href="{t['news']}"><strong>{t['news_t']}</strong></a><!--LANGNAV--></nav>
</div></header>
<main>{body}</main>
<footer class="foot"><div class="wrap cols">
<div><h4>Pickleball du Jour</h4>{'<p class="baseline-f">Le seul rendez-vous quotidien du pickleball en français.</p>' if lang == "fr" else ''}<p>{t['foot_p']}</p></div>
<div><h4>{t['guides']}</h4><ul>{''.join(f'<li><a href="{h}">{esc(n)}</a></li>' for n,h in [x for x in t['nav'] if x[1] not in ('/progresser/', '/seances/')][:5])}</ul></div>
<div><h4>{t['name']}</h4><ul><li><a href="{t['news']}">{t['news_t']}</a></li><li><a href="{t['about']}">{t['about_t']}</a></li><li><a href="https://thierrygarot.fr/{'' if lang == 'fr' else 'en/'}">{tr(lang, 'Le site de Thierry Garot', 'Thierry Garot’s website', 'La web de Thierry Garot')}</a></li>{'<li><a href="/avis/">Avis des joueurs</a></li>' if lang == "fr" else ('<li><a href="/en/reviews/">Player reviews</a></li>' if lang == "en" else "")}<li><a href="{PRE[lang]}/{tr(lang, 'installer-pickleball-du-jour-telephone', 'install-pickleball-du-jour-phone', 'instalar-pickleball-du-jour-movil')}/">{tr(lang, 'Installer l’appli sur son téléphone', 'Install the app on your phone', 'Instalar la app en el móvil')}</a></li><li><a href="{PRE[lang]}/widget/">{tr(lang, 'Widget pour les clubs', 'Widget for clubs', 'Widget para clubes')}</a></li><li><a href="{t['legal']}">{t['legal_t']}</a></li><li><a href="{CONTACT_PATH[lang]}">Contact</a></li><li><a href="{CREDIT_PATH[lang]}">{tr(lang, 'Crédits photos', 'Photo credits', 'Créditos fotográficos')}</a></li><!--LANGFOOT--></ul></div>
<div><h4>{tr(lang, 'Partenaires', 'Partners', 'Socios')}</h4><ul><li><a href="https://picklemaster.fr/discount/PDJ10" rel="sponsored noopener" target="_blank" onclick="window.pbj&&pbj('clic_partenaire','pickle-master-footer')">Pickle Master</a> · {tr(lang, '-10 % pour les abonnés de la lettre', '10% off for newsletter subscribers', '-10 % para los suscriptores')}</li><li><a href="https://spinlab.fr" rel="sponsored noopener" target="_blank" onclick="window.pbj&&pbj('clic_partenaire','spinlab-footer')">SpinLab</a> · {tr(lang, 'le réseau des coachs de pickleball', 'the pickleball coaching network', 'la red de entrenadores de pickleball')}</li><li><a href="{PART_PATH[lang]}">{tr(lang, 'Nos partenaires · devenir partenaire', 'Our partners · become a partner', 'Nuestros socios · hazte socio')}</a></li></ul></div>
</div><div class="wrap"><p class="note" style="color:#a9bcd8;margin-top:24px">© {TODAY.year} Pickleball du Jour</p></div></footer>
<div class="instmodal" id="instmodal" hidden role="dialog" aria-modal="true" aria-label="{tr(lang, "Installer l’appli", "Install the app", "Instalar la app")}">
<div class="instcard">
<button class="instx" id="instx" type="button" aria-label="{tr(lang, "Fermer", "Close", "Cerrar")}">×</button>
<h3>{tr(lang, "Installer Pickleball du Jour", "Install Pickleball du Jour", "Instalar Pickleball du Jour")}</h3>
<div class="instcase" data-case="inapp" hidden>
<p id="instinapp">{tr(lang, "Vous êtes dans le navigateur intégré à une application : l’installation n’y est pas possible. Ouvrez cette page dans votre navigateur (Chrome, Safari…), puis touchez le bouton « Installer » en haut de la page.", "You are in an app’s built-in browser: installing is not possible there. Open this page in your browser (Chrome, Safari…), then tap the “Install” button at the top of the page.", "Estás en el navegador integrado en una aplicación: ahí no se puede instalar. Abre esta página en tu navegador (Chrome, Safari…) y luego toca el botón «Instalar» en la parte superior.")}</p>
<ol>
<li>{tr(lang, "Touchez le menu ⋯ (ou •••), en haut ou en bas de l’écran.", "Tap the ⋯ (or •••) menu, at the top or bottom of the screen.", "Toca el menú ⋯ (o •••), en la parte superior o inferior de la pantalla.")}</li>
<li>{tr(lang, "Choisissez « Ouvrir dans le navigateur ».", "Choose “Open in browser”.", "Elige «Abrir en el navegador».")}</li>
<li>{tr(lang, "Une fois dans le navigateur, touchez « Installer » en haut de la page.", "Once in the browser, tap “Install” at the top of the page.", "Ya en el navegador, toca «Instalar» en la parte superior de la página.")}</li>
</ol>
</div>
<div class="instcase" data-case="ios" hidden>
<p>{tr(lang, "Sur iPhone, l’installation se fait depuis le bouton Partager :", "On iPhone, you install from the Share button:", "En iPhone, la instalación se hace desde el botón Compartir:")}</p>
<ol>
<li>{tr(lang, "Touchez le bouton Partager (le carré avec une flèche vers le haut), en bas de l’écran.", "Tap the Share button (the square with an arrow pointing up), at the bottom of the screen.", "Toca el botón Compartir (el cuadrado con una flecha hacia arriba), en la parte inferior de la pantalla.")}</li>
<li>{tr(lang, "Faites défiler, puis touchez « Sur l’écran d’accueil ».", "Scroll down, then tap “Add to Home Screen”.", "Desplázate y toca «Añadir a pantalla de inicio».")}</li>
<li>{tr(lang, "Touchez « Ajouter » en haut à droite.", "Tap “Add” in the top right corner.", "Toca «Añadir» arriba a la derecha.")}</li>
</ol>
</div>
<div class="instcase" data-case="prompt" hidden>
<p>{tr(lang, "Un seul toucher suffit :", "Just one tap:", "Con un solo toque:")}</p>
<button class="btn instgo2" id="instgo" type="button">{tr(lang, "Installer l’application", "Install the app", "Instalar la aplicación")}</button>
</div>
<div class="instcase" data-case="generic" hidden>
<p>{tr(lang, "Depuis le menu de votre navigateur :", "From your browser menu:", "Desde el menú de tu navegador:")}</p>
<ol>
<li>{tr(lang, "Touchez le menu ⋮ en haut à droite.", "Tap the ⋮ menu in the top right.", "Toca el menú ⋮ arriba a la derecha.")}</li>
<li>{tr(lang, "Touchez « Installer l’application » ou « Ajouter à l’écran d’accueil ».", "Tap “Install app” or “Add to Home screen”.", "Toca «Instalar aplicación» o «Añadir a pantalla de inicio».")}</li>
</ol>
</div>
<div class="instnotif">
<p>{tr(lang, "Et pour ne rien manquer :", "And so you never miss a tip:", "Y para no perderte ningún consejo:")}</p>
<button class="btn ghost instnf" id="instnf" type="button">{tr(lang, "Recevoir le conseil chaque matin", "Get the tip every morning", "Recibir el consejo cada mañana")}</button>
</div>
</div>
</div>
{tabbar(lang, path)}
<script>{{const b=document.getElementById('mb'),n=document.getElementById('nv');b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}})}}</script>
<script>{{const A='https://pickleballdujour-stats.thierry-garot-17.workers.dev/hit';try{{if(/[?&]moi=1/.test(location.search))localStorage.setItem('pbj_optout','1')}}catch(x){{}}try{{const u0=new URLSearchParams(location.search).get('utm_source');if(u0&&!/^(app|notification)$/.test(u0))localStorage.setItem('pbj_utm',u0)}}catch(x){{}}window.pbj=function(e,v){{try{{if(localStorage.getItem('pbj_optout'))return;const q=new URLSearchParams(location.search);const d=JSON.stringify({{p:location.pathname,r:e?'':document.referrer,l:navigator.language,w:innerWidth,u:q.get('utm_source')||'',e:e||'',v:v||''}});if(navigator.sendBeacon)navigator.sendBeacon(A,d);else fetch(A,{{method:'POST',body:d,keepalive:true}})}}catch(x){{}}}};pbj();{{const t0=Date.now();let mx=0,sent=0;const sc=()=>{{const h=document.documentElement;mx=Math.max(mx,Math.min(100,Math.round((scrollY+innerHeight)/Math.max(1,h.scrollHeight)*100)))}};sc();addEventListener('scroll',sc,{{passive:true}});const fin=()=>{{if(sent)return;sent=1;pbj('_fin',Math.round((Date.now()-t0)/1000)+'|'+mx)}};addEventListener('pagehide',fin);document.addEventListener('visibilitychange',()=>{{if(document.visibilityState==='hidden')fin()}})}}document.querySelectorAll('video[src*="/seances/"]').forEach(v=>{{const n=(v.getAttribute('src')||'').split('/').pop().replace('.mp4','');let h=0,e=0;v.addEventListener('timeupdate',()=>{{if(!h&&v.duration&&v.currentTime/v.duration>=.5){{h=1;pbj('mi_seance',n)}}}});v.addEventListener('ended',()=>{{if(!e){{e=1;pbj('fin_seance',n)}}}})}});document.addEventListener('click',ev=>{{const a=ev.target.closest('a');if(!a)return;if(a.pathname&&/newsletter/.test(a.pathname)&&a.host===location.host)pbj('clic_newsletter',location.pathname)}})}}</script>
<script>window.PBJ_POP=(function(){{var cur=null,q={{}};return{{take:function(n,f){{if(!cur){{cur=n;return true}}if(cur!==n&&f)q[n]=f;return false}},free:function(n){{if(cur!==n)return;cur=null;var k=Object.keys(q);if(k.length){{var f=q[k[0]];delete q[k[0]];setTimeout(f,2500)}}}}}}}})();</script>
<script>{{(function(){{const FR=document.documentElement.lang==='fr',ES=document.documentElement.lang==='es',VK='BAvVVsT0goxYtefwBLiCWDmNAXtPdmNKLj8IEi0DQSyJ2_miJbCINtOwXgXoSr_-kzuo5Q_jHNI0x1qW3XhHEBA',API='https://pickleballdujour-stats.thierry-garot-17.workers.dev';
if(!('serviceWorker' in navigator))return;navigator.serviceWorker.register('/sw.js').catch(()=>{{}});
const LS=(k,v)=>{{try{{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}}catch(e){{}}}};
const standalone=matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
const ios=/iphone|ipad|ipod/i.test(navigator.userAgent)&&!window.MSStream;
let vis=+(LS('pbj_visits')||0);if(!sessionStorage.getItem('pbj_v')){{try{{sessionStorage.setItem('pbj_v','1')}}catch(e){{}}vis++;LS('pbj_visits',vis)}}
// Notifications
const nb=document.getElementById('nfb'),nm=document.getElementById('nfm');
const u8=s=>{{const p='='.repeat((4-s.length%4)%4),b=atob((s+p).replace(/-/g,'+').replace(/_/g,'/'));return Uint8Array.from([...b].map(c=>c.charCodeAt(0)))}};
async function sub(){{try{{const perm=await Notification.requestPermission();if(perm!=='granted'){{nm.textContent=FR?'Notifications refusées. Vous pourrez les activer dans les réglages du navigateur.':ES?'Notificaciones bloqueadas. Puedes activarlas en los ajustes del navegador.':'Notifications blocked. You can enable them in your browser settings.';return}}
const reg=await navigator.serviceWorker.ready;const s=await reg.pushManager.subscribe({{userVisibleOnly:true,applicationServerKey:u8(VK)}});
await fetch(API+'/push/sub',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{endpoint:s.endpoint,lang:document.documentElement.lang}})}});
LS('pbj_push','1');nb.hidden=true;nm.textContent=FR?'C’est fait : le conseil arrivera chaque matin.':ES?'Hecho: el consejo llegará cada mañana.':'Done: the tip will arrive every morning.';window.pbj&&pbj('notif_abonne','')}}catch(e){{nm.textContent=FR?'L’activation n’a pas fonctionné. Réessayez plus tard.':ES?'No ha funcionado. Inténtalo más tarde.':'It did not work. Please try again later.'}}}}
if(nb){{const canPush='PushManager' in window&&'Notification' in window;
if(canPush&&Notification.permission!=='denied'){{navigator.serviceWorker.ready.then(r=>r.pushManager.getSubscription()).then(s=>{{if(!s){{nb.hidden=false;nb.onclick=sub}}}}).catch(()=>{{}})}}
else if(ios&&!standalone&&FR){{nb.hidden=false;nb.onclick=()=>{{nm.textContent='Sur iPhone, installez d’abord l’appli : touchez Partager, puis « Sur l’écran d’accueil ». Ouvrez-la et touchez ce bouton.'}}}}}}
// Invitation à installer (mobile, 2e visite ou plus, une fois tous les 60 jours)
if(standalone||!matchMedia('(max-width:820px)').matches)return;
const last=+(LS('pbj_inst')||0);if(Date.now()-last<60*864e5||vis<2)return;
let deferred=null;window.addEventListener('beforeinstallprompt',e=>{{e.preventDefault();deferred=e;setTimeout(show,4000)}});
if(ios)setTimeout(show,8000);
function show(){{if(document.querySelector('.avtoast,.insttoast'))return;if(!window.PBJ_POP.take('inst',show))return;LS('pbj_inst',Date.now());
const d=document.createElement('div');d.className='insttoast';d.setAttribute('role','dialog');d.setAttribute('aria-label',FR?'Installer l’appli':ES?'Instalar la app':'Install the app');
d.innerHTML='<button class="avx" aria-label="'+(FR?'Fermer':ES?'Cerrar':'Close')+'">×</button><img src="/img/icon-192.png" alt="" width="44" height="44"><div><b>'+(FR?'Pickleball du Jour en appli':ES?'Pickleball du Jour como app':'Pickleball du Jour as an app')+'</b><span>'+(ios?(FR?'Touchez Partager, puis « Sur l’écran d’accueil ».':ES?'Toca Compartir y luego «Añadir a pantalla de inicio».':'Tap Share, then “Add to Home Screen”.'):(FR?'Le conseil du jour en un geste, même hors connexion.':ES?'El consejo del día en un toque, incluso sin conexión.':'Today’s tip in one tap, even offline.'))+'</span></div>'+(ios?'':'<button class="btn instgo">'+(FR?'Installer':ES?'Instalar':'Install')+'</button>');
document.body.appendChild(d);requestAnimationFrame(()=>d.classList.add('in'));window.pbj&&pbj('appli_invite','vu');
d.querySelector('.avx').onclick=()=>{{d.remove();window.PBJ_POP.free('inst')}};const g=d.querySelector('.instgo');if(g)g.onclick=async()=>{{if(!deferred)return;deferred.prompt();const c=await deferred.userChoice;window.pbj&&pbj('appli_invite',c.outcome);d.remove();window.PBJ_POP.free('inst')}}}}
}})()}}</script>
<script>{{(function(){{var btn=document.getElementById('instbtn'),modal=document.getElementById('instmodal');if(!btn||!modal)return;
var FR=document.documentElement.lang==='fr',ES=document.documentElement.lang==='es';
var standalone=matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
window.__pbjInstallPrompt=null;
addEventListener('beforeinstallprompt',function(e){{e.preventDefault();window.__pbjInstallPrompt=e}});
function close(){{if(modal.hidden)return;modal.hidden=true;document.body.style.overflow=''}}
addEventListener('appinstalled',function(){{window.__pbjInstallPrompt=null;btn.classList.remove('on');close()}});
if(!standalone&&matchMedia('(max-width:820px)').matches)btn.classList.add('on');
var ua=navigator.userAgent||'';
var apps=[[/Instagram/i,'Instagram'],[/WhatsApp/i,'WhatsApp'],[/LinkedInApp/i,'LinkedIn'],[/musical_ly|TikTok/i,'TikTok'],[/FBAN|FBAV|FB_IAB/i,'Facebook']];
var appName=null;for(var i=0;i<apps.length;i++){{if(apps[i][0].test(ua)){{appName=apps[i][1];break}}}}
var inApp=!!appName||/; wv\\)/.test(ua);
var ios=/iphone|ipad|ipod/i.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
var inappP=document.getElementById('instinapp');
if(inappP&&appName)inappP.textContent=FR?'Vous êtes dans le navigateur de '+appName+' : l’installation n’y est pas possible. Ouvrez cette page dans votre navigateur, puis touchez le bouton « Installer » en haut de la page.':ES?'Estás en el navegador de '+appName+': ahí no se puede instalar. Abre esta página en tu navegador y luego toca el botón «Instalar» en la parte superior.':'You are in the '+appName+' browser: installing is not possible there. Open this page in your browser, then tap the “Install” button at the top of the page.';
function open(){{var c=inApp?'inapp':(ios?'ios':(window.__pbjInstallPrompt?'prompt':'generic'));modal.querySelectorAll('.instcase').forEach(function(d){{d.hidden=d.getAttribute('data-case')!==c}});modal.hidden=false;document.body.style.overflow='hidden';var x=document.getElementById('instx');if(x)x.focus()}}
btn.addEventListener('click',function(){{window.pbj&&pbj('appli_invite','bouton');open()}});
document.getElementById('instx').addEventListener('click',close);
modal.addEventListener('click',function(e){{if(e.target===modal)close()}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape')close()}});
var go=document.getElementById('instgo');
if(go)go.addEventListener('click',async function(){{var p=window.__pbjInstallPrompt;if(!p)return;p.prompt();var ch=await p.userChoice;window.pbj&&pbj('appli_invite',ch.outcome);window.__pbjInstallPrompt=null;if(ch.outcome==='accepted')close()}});
var nf=document.getElementById('instnf');
if(nf)nf.addEventListener('click',function(){{close();var tod=document.getElementById('tod');if(tod){{tod.scrollIntoView({{behavior:'smooth',block:'start'}});var nb=document.getElementById('nfb');if(nb&&!nb.hidden)setTimeout(function(){{nb.click()}},600)}}else location.href='{t['home']}#tod'}});
}})()}}</script>
<script>{{const o=document.getElementById('optout');if(o){{const done=()=>{{o.outerHTML='<b>'+({{fr:'C’est noté : vos visites ne sont plus comptées sur cet appareil.',es:'Hecho: tus visitas ya no se cuentan en este dispositivo.'}}[document.documentElement.lang]||'Done: your visits are no longer counted on this device.')+'</b>'}};try{{if(localStorage.getItem('pbj_optout'))done()}}catch(e){{}}o.addEventListener('click',ev=>{{ev.preventDefault();try{{localStorage.setItem('pbj_optout','1')}}catch(e){{}}done()}})}}}}</script>
<script>{{(function(){{if(document.documentElement.lang!=='fr')return;const K='pbj_avis',P=location.pathname;let st={{}};try{{st=JSON.parse(localStorage.getItem(K)||'{{}}')}}catch(e){{}}
const save=()=>{{try{{localStorage.setItem(K,JSON.stringify(st))}}catch(e){{}}}};
if(P.startsWith('/avis')){{const n=new URLSearchParams(location.search).get('note');if(n){{const r=document.getElementById('n'+n);if(r)r.checked=true;const f=document.getElementById('avf');if(f)setTimeout(()=>f.scrollIntoView({{behavior:'smooth',block:'start'}}),400)}}}}
let pv=0;try{{pv=+(sessionStorage.getItem('pbj_pv')||0)+1;sessionStorage.setItem('pbj_pv',pv)}}catch(e){{}}
let ok=pv>=2;const o=window.pbj;window.pbj=function(e,v){{if(e==='avis_envoye'){{st.done=1;save()}}if(e&&/^(lecture_seance|quiz_resultat)$/.test(e))ok=true;return o&&o(e,v)}};
const blocked=()=>st.done||(st.t&&Date.now()-st.t<30*864e5)||P.startsWith('/avis')||P.startsWith('/admin');
if(blocked())return;let shown=false;
function show(){{if(shown||!ok||blocked())return;if(!window.PBJ_POP.take('avis',show))return;shown=true;st.t=Date.now();save();pbj('avis_toast','vu');
const d=document.createElement('div');d.className='avtoast';d.setAttribute('role','dialog');d.setAttribute('aria-label','Donner votre avis');
d.innerHTML='<button class="avx" aria-label="Fermer">×</button><b>Le site vous est utile ?</b><span>Dites-le en 30 secondes, ça aide les autres joueurs.</span><div class="avst">'+[1,2,3,4,5].map(i=>'<a href="/avis/?note='+i+'#avis" aria-label="'+i+' sur 5"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2.6l2.85 6.05 6.65.82-4.9 4.58 1.28 6.6L12 17.4l-5.88 3.25 1.28-6.6-4.9-4.58 6.65-.82z"/></svg></a>').join('')+'</div>';
document.body.appendChild(d);requestAnimationFrame(()=>d.classList.add('in'));
d.querySelector('.avx').onclick=()=>{{d.remove();pbj('avis_toast','ferme');window.PBJ_POP.free('avis')}};d.querySelectorAll('.avst a').forEach(a=>a.onclick=()=>pbj('avis_toast','clic'))}}
const mobile=matchMedia('(hover:none)').matches;
if(!mobile)document.addEventListener('mouseout',e=>{{if(!e.relatedTarget&&e.clientY<=0)show()}});
setTimeout(function tick(){{if(ok)show();else setTimeout(tick,5000)}},mobile?25000:60000);
}})()}}</script>
<script src="/annonces.js" defer></script>
<script>(()=>{{if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
document.addEventListener('click',e=>{{const a=e.target.closest('a.btn,button.btn');if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;
const r=a.getBoundingClientRect(),b=document.createElement('span');b.className='pbball';b.style.left=(r.left+r.width/2-9)+'px';b.style.top=(r.top-4)+'px';document.body.appendChild(b);setTimeout(()=>b.remove(),900);
const h=a.getAttribute('href')||'';if(a.tagName==='A'&&/newsletter|tinypages|nl[.]pickleballdujour/.test(h)&&a.target!=='_blank'){{e.preventDefault();setTimeout(()=>{{location.href=a.href}},420)}}}},true);
}})()</script>
</body></html>'''


def crumbs(lang, items):
    t = T[lang]
    parts = [f'<a href="{t["home"]}">{t["home_crumb"]}</a>'] + [f'<a href="{h}">{esc(n)}</a>' if h else esc(n) for n, h in items]
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": t["home_crumb"], "item": SITE + t["home"]}] + [
        {"@type": "ListItem", "position": i + 2, "name": n, **({"item": SITE + h} if h else {})} for i, (n, h) in enumerate(items)]}
    return f'<p class="crumbs">{" › ".join(parts)}</p>', ld


def _villes_generees():
    """Slugs des pages villes réellement générées par ville_pages() : même règle (date de publication atteinte
    ET au moins MIN_LIEUX lieux autour). Audit 19/12/2026 : la page pilier et les guides liaient des villes dont
    la page n'est pas générée (Agen, Aix-en-Provence, Dijon, Lorient, Montauban, Rennes, Tours -> 404)."""
    import math as _m, datetime as _dt
    from content.villes import VILLES, MIN_LIEUX
    from mapview import points as _pts
    today = _dt.date.today().isoformat()
    pts = [p for p in _pts("fr") if p["k"] in ("c", "p") and "confirmer" not in (p.get("x") or "").lower()]
    ok = set()
    for slug, _nom, _av, la, lo, rayon, _z, pub in VILLES:
        if pub > today:
            continue
        n = sum(1 for p in pts if 6371 * 2 * _m.asin(_m.sqrt(_m.sin(_m.radians(p["la"] - la) / 2) ** 2 + _m.cos(_m.radians(la)) * _m.cos(_m.radians(p["la"])) * _m.sin(_m.radians(p["lo"] - lo) / 2) ** 2)) <= rayon)
        if n >= MIN_LIEUX:
            ok.add(slug)
    return ok


def villes_html():
    """Liens vers tous les guides « Où jouer au pickleball à <ville> » (content/articles.py)."""
    from content.articles import ARTICLES
    import datetime as _dt
    from content.villes import VILLES
    from content.departements import DEPS
    v = [a for a in ARTICLES if str(a.get("slug", "")).startswith("ou-jouer-au-pickleball-")]
    liens = [(a["h1"].replace("Où jouer au pickleball à ", "").rstrip(" ?"), f'/{a["slug"]}/', "pickleball à " + a["h1"].replace("Où jouer au pickleball à ", "").rstrip(" ?")) for a in v]
    today = _dt.date.today().isoformat()
    generees = _villes_generees()
    liens += [(nom, f"/ou-jouer-au-pickleball-{s}", "pickleball " + av) for s, nom, av, *_r, pub in VILLES if pub <= today and s in generees]
    liens.sort(key=lambda x: x[0])
    villes = ", ".join(f'<a href="{u}">{esc(t)}</a>' for _n, u, t in liens) or "bientôt en ligne"
    deps = " · ".join(f'<a href="{dep_slug(c)}">{esc(n)} ({c})</a>' for c, (n, _p) in sorted(DEPS.items(), key=lambda x: x[1][0]) if dep_slug(c))
    return villes + (f"</p><p><b>Par département</b> : {deps}" if deps else "")


def fill(body, lang):
    if "{{VILLES}}" in body:
        body = body.replace("{{VILLES}}", villes_html())
    body = body.replace("{{FINDER}}", finder_html(lang) + maplink(lang)).replace("{{PROFS}}", profs_html(lang, STATS_API) + maplink(lang)).replace("{{BOUTIQUES}}", boutiques_html(lang, STATS_API))
    return body.replace("{{COURT}}", court_svg(lang)).replace("{{PADDLE}}", paddle_svg(lang)).replace("{{SERVE}}", serve_svg(lang))


NL_URL = "https://thierry-garot-qfr5x.tinypages.co/inscription"
NL_URL_ES = "/es/newsletter/"
NL_URL_EN = "/en/newsletter/"


def nl_url(lang):
    return NL_URL_ES if lang == "es" else (NL_URL_EN if lang == "en" else NL_URL)


NLF_T = {
    "fr": ("Votre e-mail", "Je m'inscris", "Merci, vous êtes inscrit !", "Votre livret d'exercices arrive par e-mail dans l'heure (envois entre 7 h et 23 h). Pensez à regarder dans les indésirables.", "Adresse e-mail incomplète.", DESINSCRIPTION["fr"]),
    "en": ("Your e-mail", "Sign up", "Thanks, you're in!", "Your drill booklet arrives by e-mail within the hour (sent between 7am and 11pm, Paris time). Check your spam folder just in case.", "That e-mail address looks incomplete.", DESINSCRIPTION["en"]),
    "es": ("Tu e-mail", "Me apunto", "¡Gracias, ya estás dentro!", "Tu cuaderno de ejercicios llega por e-mail en menos de una hora (envíos de 7 h a 23 h, hora de París). Mira también en la carpeta de spam.", "La dirección parece incompleta.", DESINSCRIPTION["es"]),
}


def nl_form(lang, where, note=None, dark=False):
    """Bouton d'inscription vers la page TinyPages (retour au lien direct le 08/12/2026 : inscription comptée et livret envoyé tout de suite)."""
    # Libellés alignés sur la pub Facebook (« La lettre du dimanche » + livret offert), validés le 08/12/2026
    btn = tr(lang, "La lettre du dimanche + livret offert", "Get the Sunday letter", "Recibir la carta del domingo")
    sub = tr(lang, "Gratuit, avec le livret d'exercices offert", "Free, with the drill booklet as a gift", "Gratis, con el cuaderno de ejercicios de regalo")
    return (f'<div class="nlf nlgo{" dk" if dark else ""}"><a class="nlbtn" href="{nl_url(lang)}" onclick="window.pbj&&pbj(\'clic_inscription\',\'{where}\')">{esc(btn)}</a>'
            f'<small>{esc(sub)}</small></div>')


def signup(lang, where):
    if lang == "fr":
        h, txt, btn = "Recevez les conseils chaque dimanche matin", "Les conseils de la semaine avec leurs schémas, les tournois à venir, et le livret d'exercices offert dès l'inscription. Gratuit.", "Je m'inscris gratuitement"
    elif lang == "es":
        h, txt, btn = "Recibe los consejos cada domingo", "Los consejos de la semana con sus esquemas, los próximos torneos y el cuaderno de ejercicios de regalo al apuntarte. Gratis.", "Me apunto gratis"
    else:
        h, txt, btn = "Get the tips every Sunday", "The week's tips with their diagrams, upcoming tournaments, and the drill booklet free when you sign up. Free.", "Sign up for free"
    txt = txt.replace(" Gratuit.", "").replace(" Gratis.", "").replace(" Free.", "")
    return f'<aside class="signup nlside"><div><b>{h}</b><p>{txt}</p>{nl_form(lang, where)}</div></aside>'


PROG_URL = "https://thierry-garot-qfr5x.tinypages.co/pickleball-8-semaines-pour-progresser?utm_source=site&amp;utm_medium="


def programme(where):
    """Vraie carte d'offre du programme payant « 8 semaines pour progresser » (audit 19/12/2026) :
    prix, contenu et bouton, au lieu d'une simple ligne de texte. Page de vente TinyPages, en français uniquement.
    Contenu strictement repris de l'offre existante : 12 leçons, 12 quiz, 6 défis, 19 € TTC, paiement unique."""
    return (f'<aside class="price best progcard"><h3 style="margin-top:0">Le programme : 8 semaines pour progresser</h3>'
            f'<p class="progprix"><b>19 € TTC</b> · paiement unique</p>'
            f'<ul><li>12 leçons pour progresser, semaine après semaine</li><li>12 quiz pour vérifier ce que vous retenez</li><li>6 défis à relever sur le terrain</li></ul>'
            f'<a class="btn" href="{PROG_URL}{where}" onclick="window.pbj&&pbj(\'clic_programme\',\'{where}\')">Voir le programme</a></aside>')


# Test de niveau (pages TinyPages, une par langue) : il remplace le bilan de 8 questions depuis le 16/12/2026.
TEST_URL = {"fr": "https://thierry-garot-qfr5x.tinypages.co/mon-profil-pickleball", "en": "https://thierry-garot-qfr5x.tinypages.co/pickleball-level-test", "es": "https://thierry-garot-qfr5x.tinypages.co/test-nivel-pickleball"}


def test_url(lang, where):
    return f"{TEST_URL[lang]}?utm_source=site&amp;utm_medium={where}"


def quizlink(lang):
    if lang != "fr":
        return ""
    return testlink("fr", "conseil")


def testlink(lang, where):
    b = tr(lang, "Quel est votre niveau ?", "What's your level?", "¿Qué nivel tienes?")
    s = tr(lang, "Le test en 14 cartes : votre niveau, vos priorités et avec qui jouer. Gratuit, 3 minutes →",
           "The 14-card test: your level, your priorities and who to play with. Free, 3 minutes →",
           "El test de 14 cartas: tu nivel, tus prioridades y con quién jugar. Gratis, 3 minutos →")
    return f'<a class="quizlink" href="{test_url(lang, where)}" onclick="window.pbj&&pbj(\'clic_test_niveau\',\'{where}-{lang}\')"><b>{b}</b> {s}</a>'


DEFIS = [
    {"id": "win0", "t": "win", "d": 0, "n": 1, "txt": "Gagne une partie en niveau Facile"},
    {"id": "rally12", "t": "rally", "n": 12, "txt": "Tiens un échange de 12 coups"},
    {"id": "dink2", "t": "dink", "n": 2, "txt": "Gagne 2 échanges sur une amortie"},
    {"id": "win1", "t": "win", "d": 1, "n": 1, "txt": "Gagne une partie en Normal (ou en Pro)"},
    {"id": "smash3", "t": "smash", "n": 3, "txt": "Gagne 3 échanges au smash"},
    {"id": "streak4", "t": "streak", "n": 4, "txt": "Marque 4 points d'affilée"},
    {"id": "lob1", "t": "lob", "n": 1, "txt": "Gagne un échange sur un lob"},
    {"id": "rally25", "t": "rally", "n": 25, "txt": "Tiens un échange de 25 coups"},
    {"id": "shut5", "t": "win", "d": 1, "max": 5, "n": 1, "txt": "Gagne en Normal en laissant ton adversaire à 5 points maximum"},
    {"id": "dink4", "t": "dink", "n": 4, "txt": "Gagne 4 échanges sur une amortie"},
    {"id": "streak6", "t": "streak", "n": 6, "txt": "Marque 6 points d'affilée"},
    {"id": "win2", "t": "win", "d": 2, "n": 1, "txt": "Bats ton adversaire en niveau Pro"},
]


DEFIS_EN = {
    "win0": "Win a match on Easy", "rally12": "Keep a 12-shot rally going", "dink2": "Win 2 rallies with a dink",
    "win1": "Win a match on Normal (or Pro)", "smash3": "Win 3 rallies with a smash", "streak4": "Score 4 points in a row",
    "lob1": "Win a rally with a lob", "rally25": "Keep a 25-shot rally going", "shut5": "Win on Normal and hold your opponent to 5 points or fewer",
    "dink4": "Win 4 rallies with a dink", "streak6": "Score 6 points in a row", "win2": "Beat your opponent on Pro",
}

GAME_EN = [
    ('<html lang="fr">', '<html lang="en">'),
    ("const LANG='fr';", "const LANG='en';"),
    ('<title>Le jeu · Pickleball du Jour</title>', '<title>The game · Pickleball du Jour</title>'),
    ("Jeu de pickleball gratuit sur mobile : toi contre l'ordi, avec les vraies règles et un défi chaque jour.", "Free pickleball game for your phone: you against the computer, with the real rules and a new challenge every day."),
    ('https://pickleballdujour.fr/jeu/"', 'https://pickleballdujour.fr/en/game/"'),
    ('<small>Toi</small>', '<small>You</small>'), ('<small>Mike</small>', '<small>Mike</small>'),
    ('>Annonce 0 – 0<', '>Score call 0 – 0<'), ("'Annonce '+", "'Score call '+"),
    ('>Amortie<', '>Dink<'), ('>Servir<', '>Serve<'),
    ("Toi contre ton adversaire. Partie en 11 points, avec 2 points d'écart.", "You against your opponent. Games to 11, win by 2."),
    ("Niveau de l'adversaire", "Opponent level"), ('>Facile<', '>Easy<'),
    ('>Comment jouer<', '>How to play<'),
    ("Stick gauche : déplace ton joueur. Stick droit : choisis ton coup (vers l'avant lob, vers toi amortie, au centre drive, à gauche ou à droite pour viser). Touche le stick droit pour servir.", "Left stick: move your player. Right stick: pick your shot (forward for a lob, back for a dink, centre for a drive, left or right to aim). Touch the right stick to serve."),
    ("La frappe part toute seule quand la balle est à portée. Ça marche en portrait comme en paysage.", "Your player swings automatically when the ball is in reach. Works in portrait and landscape."),
    ("Deux rebonds : le retour de service et le coup suivant doivent rebondir avant d'être frappés.", "Two-bounce rule: the return of serve and the shot after it must bounce before they are hit."),
    ("Cuisine : pas de volée dans la zone près du filet.", "Kitchen: no volleys in the zone next to the net."),
    ("Seul le serveur marque. Si tu perds l'échange au service, le service passe à ton adversaire.", "Only the server scores. Lose the rally on your serve and the serve goes to your opponent."),
    ('>Jouer<', '>Play<'),
    ("Sur ordinateur : flèches pour bouger, J amortie, K lob, espace pour servir.", "On a computer: arrow keys to move, J for a dink, K for a lob, space to serve."),
    ('<a class="lk" href="/">← Retour à Pickleball du Jour</a><a class="lk" href="/regles-du-pickleball/">Les règles complètes</a>', '<a class="lk" href="/en/">← Back to Pickleball du Jour</a><a class="lk" href="/en/pickleball-rules/">The full rules</a>'),
    ('>Rejouer<', '>Play again<'), ('>Changer de niveau<', '>Change level<'),
    ('<a class="lk" href="/">Le conseil du jour</a><a class="lk" href="/newsletter/">Les conseils chaque dimanche (gratuit)</a>', '<a class="lk" href="/en/">Tip of the day</a><a class="lk" href="/en/newsletter/">The weekly tips letter (free)</a>'),
    ('>Reprendre<', '>Resume<'), ('>Quitter la partie<', '>Quit the match<'),
    ('<a class="lk" href="/">← Retour au site</a>', '<a class="lk" href="/en/">← Back to the site</a>'),
    ("res=w===0?'Point pour toi':\"Point pour Mike\"", "res=w===0?'Point to you':'Point to Mike'"),
    ("res=w===0?'Le service passe à toi':\"Le service passe à Mike\"", "res=w===0?'Side out: your serve':'Side out: Mike serves'"),
    ("'La balle reste de son côté'", "'The ball stayed on its own side'"),
    ("S.last===0?'Ta balle sort':\"La balle de Mike sort\"", "S.last===0?'Your shot is out':\"Mike's shot is out\""),
    ("'Service dans la cuisine : faute'", "'Serve in the kitchen: fault'"),
    ("'Service hors du carré : faute'", "'Serve outside the box: fault'"),
    ("side===0?'Double rebond, balle pas rattrapée':\"Mike ne la rattrape pas\"", "side===0?'Double bounce, you missed it':'Mike missed it'"),
    ("'Dans le filet'", "'Into the net'"),
    ("pill(X,Y,'Laisse rebondir')", "pill(X,Y,'Let it bounce')"),
    ("pill(X,Y,'Cuisine : pas de volée')", "pill(X,Y,'Kitchen: no volley')"),
    ("p:'/jeu/jouer/'", "p:'/en/game/play/'"),
    ("return 'Défi du jour réussi : '+DF.txt;", "return 'Daily challenge done: '+DF.txt;"),
    ("return 'Défi du jour : '+DF.txt", "return 'Daily challenge: '+DF.txt"),
    ("(ddone?'Défi du jour réussi':'Défi du jour')", "(ddone?'Daily challenge done':'Daily challenge')"),
    ("'Tes victoires : '+w[0]+' en Facile, '+w[1]+' en Normal, '+w[2]+' en Pro.'", "'Your wins: '+w[0]+' on Easy, '+w[1]+' on Normal, '+w[2]+' on Pro.'"),
    ("won?'Tu <span>gagnes</span> !':\"Mike gagne\"", "won?'You <span>win</span>!':'Mike wins'"),
    ("(won?'Belle partie : ':'Score final : ')+a+' – '+c+' en niveau '+['Facile','Normal','Pro'][S.diff]+'.'", "(won?'Great match: ':'Final score: ')+a+' – '+c+' on '+['Easy','Normal','Pro'][S.diff]+'.'"),
]



GAME_ES_MAP = {
    '<html lang="en">': '<html lang="es">',
    "const LANG='en';": "const LANG='es';",
    '<title>The game · Pickleball du Jour</title>': '<title>El juego · Pickleball du Jour</title>',
    'Free pickleball game for your phone: you against the computer, with the real rules and a new challenge every day.': 'Juego de pickleball gratis para el móvil: tú contra la máquina, con las reglas reales y un reto nuevo cada día.',
    'https://pickleballdujour.fr/en/game/"': 'https://pickleballdujour.fr/es/juego/"',
    '<small>You</small>': '<small>Tú</small>', '<small>Mike</small>': '<small>Mike</small>',
    '>Score call 0 – 0<': '>Marcador 0 – 0<', "'Score call '+": "'Marcador '+",
    '>Dink<': '>Dink<', '>Serve<': '>Sacar<',
    'You against your opponent. Games to 11, win by 2.': 'Tú contra tu rival. Partidos a 11 puntos, con 2 de diferencia.',
    'Opponent level': 'Nivel del rival', '>Easy<': '>Fácil<', '>How to play<': '>Cómo se juega<',
    'Left stick: move your player. Right stick: pick your shot (forward for a lob, back for a dink, centre for a drive, left or right to aim). Touch the right stick to serve.': 'Stick izquierdo: mueve a tu jugador. Stick derecho: elige tu golpe (hacia delante lob, hacia ti dink, al centro drive, a izquierda o derecha para apuntar). Toca el stick derecho para sacar.',
    'Your player swings automatically when the ball is in reach. Works in portrait and landscape.': 'Tu jugador golpea solo cuando la bola está a su alcance. Funciona en vertical y en horizontal.',
    'Two-bounce rule: the return of serve and the shot after it must bounce before they are hit.': 'Regla del doble bote: el resto y el golpe siguiente deben botar antes de golpearse.',
    'Kitchen: no volleys in the zone next to the net.': 'Cocina: no se puede volear en la zona junto a la red.',
    'Only the server scores. Lose the rally on your serve and the serve goes to your opponent.': 'Solo puntúa quien saca. Si pierdes el punto con tu saque, el saque pasa a tu rival.',
    '>Play<': '>Jugar<',
    'On a computer: arrow keys to move, J for a dink, K for a lob, space to serve.': 'En el ordenador: flechas para moverte, J para el dink, K para el lob, espacio para sacar.',
    '<a class="lk" href="/en/">← Back to Pickleball du Jour</a><a class="lk" href="/en/pickleball-rules/">The full rules</a>': '<a class="lk" href="/es/">← Volver a Pickleball du Jour</a><a class="lk" href="/es/reglas-del-pickleball/">Las reglas completas</a>',
    '>Play again<': '>Otra vez<', '>Change level<': '>Cambiar de nivel<',
    '<a class="lk" href="/en/">Tip of the day</a><a class="lk" href="/en/newsletter/">The weekly tips letter (free)</a>': '<a class="lk" href="/es/">El consejo del día</a><a class="lk" href="/es/newsletter/">La newsletter semanal (gratis)</a>',
    '>Pause</button>': '>Pausa</button>', '<h2>Pause</h2>': '<h2>Pausa</h2>',
    '>Resume<': '>Seguir<', '>Quit the match<': '>Salir del partido<',
    '<a class="lk" href="/en/">← Back to the site</a>': '<a class="lk" href="/es/">← Volver a la web</a>',
    "res=w===0?'Point to you':'Point to Mike'": "res=w===0?'Punto para ti':'Punto para Mike'",
    "res=w===0?'Side out: your serve':'Side out: Mike serves'": "res=w===0?'Cambio de saque: sacas tú':'Cambio de saque: saca Mike'",
    "'The ball stayed on its own side'": "'La bola se queda en su lado'",
    'S.last===0?\'Your shot is out\':"Mike\'s shot is out"': "S.last===0?'Tu bola sale':'La bola de Mike sale'",
    "'Serve in the kitchen: fault'": "'Saque en la cocina: falta'",
    "'Serve outside the box: fault'": "'Saque fuera del cuadro: falta'",
    "side===0?'Double bounce, you missed it':'Mike missed it'": "side===0?'Doble bote, no llegaste':'Mike no llega'",
    "'Into the net'": "'A la red'",
    "pill(X,Y,'Let it bounce')": "pill(X,Y,'Deja que bote')",
    "pill(X,Y,'Kitchen: no volley')": "pill(X,Y,'Cocina: sin volea')",
    "p:'/en/game/play/'": "p:'/es/juego/jugar/'",
    "return 'Daily challenge done: '+DF.txt;": "return 'Reto del día superado: '+DF.txt;",
    "return 'Daily challenge: '+DF.txt": "return 'Reto del día: '+DF.txt",
    "(ddone?'Daily challenge done':'Daily challenge')": "(ddone?'Reto del día superado':'Reto del día')",
    "'Your wins: '+w[0]+' on Easy, '+w[1]+' on Normal, '+w[2]+' on Pro.'": "'Tus victorias: '+w[0]+' en Fácil, '+w[1]+' en Normal, '+w[2]+' en Pro.'",
    "won?'You <span>win</span>!':'Mike wins'": "won?'¡<span>Ganas</span>!':'Gana Mike'",
    "(won?'Great match: ':'Final score: ')+a+' – '+c+' on '+['Easy','Normal','Pro'][S.diff]+'.'": "(won?'Buen partido: ':'Resultado final: ')+a+' – '+c+' en nivel '+['Fácil','Normal','Pro'][S.diff]+'.'",
}

DEFIS_ES = {
    "win0": "Gana un partido en Fácil", "rally12": "Aguanta un peloteo de 12 golpes", "dink2": "Gana 2 puntos con un dink",
    "win1": "Gana un partido en Normal (o en Pro)", "smash3": "Gana 3 puntos con un remate", "streak4": "Haz 4 puntos seguidos",
    "lob1": "Gana un punto con un lob", "rally25": "Aguanta un peloteo de 25 golpes", "shut5": "Gana en Normal dejando a tu rival en 5 puntos o menos",
    "dink4": "Gana 4 puntos con un dink", "streak6": "Haz 6 puntos seguidos", "win2": "Gana a tu rival en nivel Pro",
}


def game_file(lang):
    g = open(os.path.join(ROOT, "static", "jeu", "index.html"), encoding="utf-8").read()
    defis = DEFIS if lang == "fr" else [dict(d, txt=(DEFIS_EN if lang == "en" else DEFIS_ES)[d["id"]]) for d in DEFIS]
    if lang in ("en", "es"):
        for a, b in GAME_EN:
            assert a in g, "GAME_EN introuvable : " + a[:60]
            g = g.replace(a, b)
    if lang == "es":
        for a, b in GAME_ES_MAP.items():
            assert a in g, "GAME_ES introuvable : " + a[:60]
            g = g.replace(a, b)
    return g.replace("/*DEFIS*/[]", json.dumps(defis, ensure_ascii=False))


def game_page_en():
    path = "/en/game/"
    cr, crld = crumbs("en", [("Game", None)])
    dj = json.dumps({d["id"]: DEFIS_EN[d["id"]] for d in DEFIS}, ensure_ascii=False)
    ids = json.dumps([d["id"] for d in DEFIS])
    body = f'''<div class="wrap page">{cr}<h1>Free pickleball game: the daily challenge</h1>
<p class="lead">A real pickleball match on your phone against the computer, played by the official rules: diagonal serve, the kitchen, the two-bounce rule, and points scored only on serve. A new challenge every day.</p>
<div class="two jeu"><div>
<div class="tipcard"><span class="k">Daily challenge</span><p class="tdate" id="jd-d"></p><h2 id="jd-t">Win a match on Easy</h2><p id="jd-s">The challenge changes at midnight. Pass or fail, a new one is waiting tomorrow.</p>
<p class="herocta"><a class="btn" href="/en/game/play/" onclick="window.pbj&&pbj('clic_jeu','page-en')">Play now</a></p></div>
<h2>How to play</h2>
<ul><li>Two sticks, like on a console controller: the left stick moves your player, the right stick picks your shot. It works in portrait and landscape.</li>
<li>Push the right stick forward for a lob, back for a dink, left or right to aim; leave it centred for a drive. Touch it to serve. The swing is automatic when the ball is in reach, and a high ball taken on the volley becomes a smash.</li>
<li>Three opponent levels: Easy, Normal and Pro. On Easy and Normal, a marker shows where the ball will bounce.</li>
<li>On a computer: arrow keys to move, J for a dink, K for a lob, space to serve.</li></ul>
</div><div><a href="/en/game/play/" onclick="window.pbj&&pbj('clic_jeu','image-en')"><img class="jeuimg" src="/img/game-preview.jpg" width="390" height="760" alt="The Pickleball du Jour game: top-down court view, your orange player facing the computer" loading="lazy"></a></div></div>
<h2>What the game teaches you</h2>
<p>The faults that cost you points on a real court cost you here too. Volleying in the kitchen is not allowed, so your player waits for the bounce when standing in the zone. The return of serve and the next shot must bounce, and a “Let it bounce” reminder tells you so. Only the server scores, and the score call follows the official format. To go further, read <a href="/en/pickleball-rules/">the pickleball rules</a> or <a href="/en/how-to-start-pickleball/">how to start pickleball</a>.</p>
<a class="quizlink" href="/en/newsletter/" onclick="window.pbj&&pbj('clic_newsletter','game')"><b>Take it from the screen to the court</b> Get the week's tips by email, with the free drills booklet. Free →</a>
</div>
<script>{{const D={dj};const I={ids};const L=new Date(2026,10,27);const T=new Date();T.setHours(0,0,0,0);const n=Math.round((T-L)/864e5);const id=I[((n%I.length)+I.length)%I.length];document.getElementById('jd-t').textContent=D[id];
let ok=false;try{{const v=JSON.parse(localStorage.getItem('pbj-defi-'+T.getFullYear()+'-'+(T.getMonth()+1)+'-'+T.getDate()));ok=v&&v.d}}catch(e){{}}
if(ok)document.getElementById('jd-s').textContent='Well done, challenge completed today. Come back tomorrow for the next one.';
document.getElementById('jd-d').textContent=T.toLocaleDateString('en-GB',{{weekday:'long',day:'numeric',month:'long'}});}}</script>'''
    ld = {"@context": "https://schema.org", "@type": "VideoGame", "name": "Pickleball du Jour, the game", "url": SITE + path, "inLanguage": "en", "genre": "Sports", "gamePlatform": "Web browser", "applicationCategory": "Game", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "author": AUTHOR}
    write(path, layout("en", path, "Free online pickleball game: the daily challenge", "Play pickleball on your phone against the computer, with the real rules (kitchen, two-bounce rule, serve scoring) and a new challenge every day. Free, no sign-up.", body, "/jeu/", [crld, ld]))
    os.makedirs(os.path.join(OUT, "en", "game", "play"), exist_ok=True)
    with open(os.path.join(OUT, "en", "game", "play", "index.html"), "w", encoding="utf-8") as f:
        f.write(game_file("en"))
    return path


def game_page_es():
    path = "/es/juego/"
    cr, crld = crumbs("es", [("Juego", None)])
    dj = json.dumps(DEFIS_ES, ensure_ascii=False)
    ids = json.dumps([d["id"] for d in DEFIS])
    body = f'''<div class="wrap page">{cr}<h1>Juego de pickleball gratis: el reto del día</h1>
<p class="lead">Un partido de pickleball de verdad en tu móvil contra la máquina, con las reglas oficiales: saque en diagonal, la cocina, la regla del doble bote y puntos solo con el saque. Cada día, un reto nuevo.</p>
<div class="two jeu"><div>
<div class="tipcard"><span class="k">Reto del día</span><p class="tdate" id="jd-d"></p><h2 id="jd-t">Gana un partido en Fácil</h2><p id="jd-s">El reto cambia a medianoche. Lo superes o no, mañana te espera otro.</p>
<p class="herocta"><a class="btn" href="/es/juego/jugar/" onclick="window.pbj&&pbj('clic_jeu','page-es')">Jugar ahora</a></p></div>
<h2>Cómo se juega</h2>
<ul><li>Pulgar izquierdo en el joystick para moverte, pulgar derecho en los botones de golpe, como con un mando de consola. Funciona en vertical y en horizontal.</li>
<li>Tu jugador golpea solo cuando la bola está a su alcance. Por defecto juegas un drive; «Dink» juega corto en la cocina y «Lob» juega alto y profundo.</li>
<li>Modo competición: vence a 8 rivales cada vez más fuertes y desbloquea palas y pistas nuevas.</li>
<li>En el ordenador: flechas para moverte, J para el dink, K para el lob, espacio para sacar.</li></ul>
</div><div><a href="/es/juego/jugar/" onclick="window.pbj&&pbj('clic_jeu','image-es')"><img class="jeuimg" src="/img/game-preview.jpg" width="390" height="760" alt="El juego de Pickleball du Jour: pista vista desde arriba, tu jugador naranja frente a la máquina" loading="lazy"></a></div></div>
<h2>Lo que te enseña el juego</h2>
<p>Las faltas que cuestan puntos en una pista de verdad también los cuestan aquí. No se puede volear en la cocina, el resto y el golpe siguiente deben botar, y solo puntúa quien saca. Para saber más, lee <a href="/es/reglas-del-pickleball/">las reglas del pickleball</a> o <a href="/es/como-empezar-pickleball/">cómo empezar a jugar</a>.</p>
</div>
<script>{{const D={dj};const I={ids};const L=new Date(2026,10,27);const T=new Date();T.setHours(0,0,0,0);const n=Math.round((T-L)/864e5);const id=I[((n%I.length)+I.length)%I.length];document.getElementById('jd-t').textContent=D[id];
let ok=false;try{{const v=JSON.parse(localStorage.getItem('pbj-defi-'+T.getFullYear()+'-'+(T.getMonth()+1)+'-'+T.getDate()));ok=v&&v.d}}catch(e){{}}
if(ok)document.getElementById('jd-s').textContent='¡Bien hecho, reto superado hoy! Vuelve mañana para el siguiente.';
document.getElementById('jd-d').textContent=T.toLocaleDateString('es-ES',{{weekday:'long',day:'numeric',month:'long'}});}}</script>'''
    ld = {"@context": "https://schema.org", "@type": "VideoGame", "name": "Pickleball du Jour, el juego", "url": SITE + path, "inLanguage": "es", "genre": "Deportes", "gamePlatform": "Navegador web", "applicationCategory": "Game", "operatingSystem": "Cualquiera", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "author": AUTHOR}
    write(path, layout("es", path, "Juego de pickleball gratis online: el reto del día", "Juega al pickleball en el móvil contra la máquina, con las reglas reales (cocina, doble bote, puntos al saque), modo competición y un reto nuevo cada día. Gratis y sin registro.", body, "/en/game/", [crld, ld]))
    os.makedirs(os.path.join(OUT, "es", "juego", "jugar"), exist_ok=True)
    with open(os.path.join(OUT, "es", "juego", "jugar", "index.html"), "w", encoding="utf-8") as f:
        f.write(game_file("es"))
    return path


def jeu_page():
    path = "/jeu/"
    cr, crld = crumbs("fr", [("Jeu", None)])
    dj = json.dumps(DEFIS, ensure_ascii=False)
    body = f'''<div class="wrap page">{cr}<h1>Jeu de pickleball gratuit&nbsp;: le défi du jour</h1>
<p class="lead">Un vrai match de pickleball sur votre téléphone, contre l'ordinateur, avec les règles officielles&nbsp;: service en diagonale, cuisine, règle des deux rebonds, points marqués seulement au service. Chaque jour, un nouveau défi.</p>
<div class="two jeu"><div>
<div class="tipcard"><span class="k">Défi du jour</span><p class="tdate" id="jd-d"></p><h2 id="jd-t">Gagne une partie en niveau Facile</h2><p id="jd-s">Le défi change à minuit. Réussi ou pas, il en revient un nouveau demain.</p>
<p class="herocta"><a class="btn" href="/jeu/jouer/" onclick="window.pbj&&pbj('clic_jeu','page')">Jouer maintenant</a></p></div>
<h2>Comment on joue</h2>
<ul><li>Deux sticks, comme sur une manette de console&nbsp;: le stick gauche déplace votre joueur, le stick droit choisit le coup. Ça marche en portrait comme en paysage.</li>
<li>Stick droit vers l'avant pour un lob, vers vous pour une amortie, à gauche ou à droite pour viser&nbsp;; au centre, c'est un drive. Touchez-le pour servir. La frappe part toute seule quand la balle est à portée, et une balle haute prise de volée devient un smash.</li>
<li>Trois niveaux d'adversaire&nbsp;: Facile, Normal et Pro. En Facile et Normal, un repère montre où la balle va rebondir.</li>
<li>Sur ordinateur&nbsp;: flèches pour bouger, J pour l'amortie, K pour le lob, espace pour servir.</li></ul>
</div><div><a href="/jeu/jouer/" onclick="window.pbj&&pbj('clic_jeu','image')"><img class="jeuimg" src="/img/jeu-apercu.jpg" width="390" height="760" alt="Le jeu Pickleball du Jour : terrain vu de haut, votre joueur en orange face à l'ordinateur" loading="lazy"></a></div></div>
<h2>Ce que le jeu vous apprend</h2>
<p>Les fautes qui coûtent des points en vrai sont les mêmes ici. Volleyer dans la cuisine est interdit, alors votre joueur attend le rebond s'il se trouve dans la zone. Le retour de service et le coup suivant doivent rebondir&nbsp;: un message «&nbsp;Laisse rebondir&nbsp;» vous le rappelle. Et seul le serveur marque&nbsp;: l'annonce du score suit le format officiel. Pour tout revoir, lisez <a href="/regles-du-pickleball/">les règles du pickleball</a> ou faites <a href="/progresser/">votre bilan de niveau</a>.</p>
<a class="quizlink" href="/newsletter/" onclick="window.pbj&&pbj('clic_newsletter','jeu')"><b>Passez du jeu au terrain</b> Recevez chaque dimanche les conseils de la semaine et le livret d'exercices offert. Gratuit →</a>
</div>
<script>{{const D={dj};const L=new Date(2026,10,27);const T=new Date();T.setHours(0,0,0,0);const n=Math.round((T-L)/864e5);const x=D[((n%D.length)+D.length)%D.length];document.getElementById('jd-t').textContent=x.txt;
let ok=false;try{{const v=JSON.parse(localStorage.getItem('pbj-defi-'+T.getFullYear()+'-'+(T.getMonth()+1)+'-'+T.getDate()));ok=v&&v.d}}catch(e){{}}
if(ok)document.getElementById('jd-s').textContent='Bravo, défi réussi aujourd\\'hui. Revenez demain pour le suivant.';
const dd=T.toLocaleDateString('fr-FR',{{weekday:'long',day:'numeric',month:'long'}});document.getElementById('jd-d').textContent=dd.charAt(0).toUpperCase()+dd.slice(1);}}</script>'''
    ld = {"@context": "https://schema.org", "@type": "VideoGame", "name": "Pickleball du Jour, le jeu", "url": SITE + path, "inLanguage": "fr", "genre": "Sport", "gamePlatform": "Navigateur web", "applicationCategory": "Game", "operatingSystem": "Tous", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "author": AUTHOR}
    write(path, layout("fr", path, "Jeu de pickleball gratuit en ligne : le défi du jour", "Jouez au pickleball sur mobile contre l'ordinateur, avec les vraies règles (cuisine, deux rebonds, service) et un nouveau défi chaque jour. Gratuit, sans inscription.", body, "/en/game/", [crld, ld]))
    game = game_file("fr")
    os.makedirs(os.path.join(OUT, "jeu", "jouer"), exist_ok=True)
    with open(os.path.join(OUT, "jeu", "jouer", "index.html"), "w", encoding="utf-8") as f:
        f.write(game)
    return path


# Tutos vidéo de la FFT (page « Apprentissage et enseignement », fft.fr) : lecture intégrée
# via le lecteur officiel YouTube, aucune vidéo hébergée ni copiée. Identifiants relevés sur
# la page FFT et vérifiés un par un via l'endpoint oEmbed de YouTube le 21/12/2026
# (titre et auteur « Fédération Française de Tennis » concordants pour les 6).
FFT_TUTOS = [("lQJGpb47BzI", "Le scoring", "Le Scoring au Pickleball | Tutoriel | FFT"),
             ("ukaQzapA7P4", "Le service", "Le service au Pickleball | Tutoriel | FFT"),
             ("ZjsiLl_wINg", "Le retour de service", "Le retour de service au Pickleball | Tutoriel | FFT"),
             ("1x3UMJhhLsI", "Le dink", "Le dink au Pickleball | Tutoriel | FFT"),
             ("IyU9u35wKaE", "La volée", "La volée au Pickleball | Tutoriel | FFT"),
             ("dHDwsU1t2i8", "Le drop", "Le drop au Pickleball | Tutoriel | FFT")]


def fft_tutos_section():
    cards = "".join(
        f'<article class="qvid"><button type="button" class="qvid-f" data-yt="{vid}" data-title="{full}" aria-label="Lire la vidéo : {full} (FFT, YouTube)">'
        f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
        f'<span class="qvid-p" aria-hidden="true"></span></button>'
        f'<h3>{name} <span class="qvid-tag">Tuto FFT</span></h3></article>'
        for vid, name, full in FFT_TUTOS)
    return ('<style>.qvid-sec{margin:26px 0 6px}.qvid-grid{margin:14px 0 4px}'
            '.qvid-f{position:relative;display:block;width:100%;padding:0;border:0;background:#142A4C;border-radius:14px;overflow:hidden;aspect-ratio:16/9;cursor:pointer}'
            '.qvid-f img{width:100%;height:100%;object-fit:cover;display:block}'
            '.qvid-p{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:62px;height:62px;border-radius:50%;background:rgba(20,42,76,.88);box-shadow:0 4px 16px rgba(0,0,0,.35)}'
            '.qvid-p:before{content:"";position:absolute;top:50%;left:55%;transform:translate(-50%,-50%);border-style:solid;border-width:11px 0 11px 19px;border-color:transparent transparent transparent #D6F03F}'
            '.qvid-f:hover .qvid-p{background:#1F5FBF}.qvid-f:focus-visible{outline:3px solid var(--court);outline-offset:2px}'
            '.qvid iframe{width:100%;aspect-ratio:16/9;border:0;display:block;border-radius:14px;background:#142A4C}'
            '.qvid h3{font-size:17px;margin:10px 2px 0}.qvid-tag{display:inline-block;vertical-align:2px;background:#D6F03F;color:#142A4C;font:800 11px Archivo,Inter,sans-serif;border-radius:99px;padding:2px 8px;margin-left:4px}'
            '.qvid-src{font-size:14px;color:var(--soft)}</style>'
            '<section class="qvid-sec"><h2>Les tutos de la FFT</h2>'
            '<p>Les gestes en vrai, en vidéo : la Fédération Française de Tennis explique les fondamentaux du pickleball avec Jocelyn Devilliers. Touchez une vignette pour regarder ici même, sans quitter la page.</p>'
            f'<div class="grid qvid-grid">{cards}</div>'
            '<p class="qvid-src">Source : Fédération Française de Tennis (FFT) — tutos avec Jocelyn Devilliers, vidéos hébergées sur YouTube. '
            '<a href="https://www.fft.fr/nos-sports/pickleball/apprentissage-et-enseignement">La page d\u2019origine sur fft.fr</a></p></section>'
            '<script>document.querySelectorAll(".qvid-f").forEach(function(b){b.addEventListener("click",function(){'
            'var f=document.createElement("iframe");f.src="https://www.youtube-nocookie.com/embed/"+b.getAttribute("data-yt")+"?autoplay=1&rel=0";'
            'f.title=b.getAttribute("data-title");f.setAttribute("allow","accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture");'
            'f.setAttribute("allowfullscreen","");window.pbj&&pbj("lecture_tuto_fft",b.getAttribute("data-yt"));b.replaceWith(f);});});</script>')


def quiz_page():
    path = "/progresser/"
    cr, crld = crumbs("fr", [("Progresser", None)])
    frag = open(os.path.join(ROOT, "static", "quiz.html"), encoding="utf-8").read()
    body = frag.replace('<div class="wrap page qz">', '<div class="wrap page qz">' + cr, 1).replace("__TEST__", test_url("fr", "progresser"))
    # Section tutos FFT : après le bloc du test (hero), avant les blocs de niveaux.
    body = body.replace("<h2>Vous connaissez votre niveau&nbsp;?</h2>", fft_tutos_section() + "<h2>Vous connaissez votre niveau&nbsp;?</h2>", 1)
    write(path, layout("fr", path, "Quel est votre niveau au pickleball ? Le test en 3 minutes", "14 cartes, 3 minutes : votre niveau estimé de 2,0 à 4,0 ou plus, vos priorités et avec qui jouer. Puis les conseils et la séance vidéo de votre niveau.", body, "/en/", [crld]))
    return path


LEVEL_NAMES = [("avance", "Avancé", "#c2410c", "Pour les joueurs de tournoi qui gagnent sur les détails."),
               ("confirme", "Confirmé", "#142A4C", "On construit le point : patience, reset, accélérations."),
               ("initie", "Initié", "#1F5FBF", "On joue des matchs : monter au filet et s'organiser en double."),
               ("decouverte", "Découverte", "#2F7D57", "Les bases pour bien commencer : service et règles.")]


def ucf(s): return s[:1].upper() + s[1:]

LEVEL_LABEL = {k: n for k, n, c, b in LEVEL_NAMES}
LEVEL_COL = {k: c for k, n, c, b in LEVEL_NAMES}
VIDEO_SM = {}


def seance_pages():
    out = []
    for i, x in enumerate(SESSIONS):
        path = f"/seances/{x['slug']}/"
        lab, col = LEVEL_LABEL[x["level"]], LEVEL_COL[x["level"]]
        cr, crld = crumbs("fr", [("Séances", "/seances/"), (x["title"], None)])
        same = [y for y in SESSIONS if y["level"] == x["level"] and y["slug"] != x["slug"]]
        others = "".join(f'<a class="card svc" href="/seances/{y["slug"]}/"><img src="/seances/{y["slug"]}.jpg?v=2" alt="" loading="lazy" width="640" height="360"><h3>{esc(y["title"])}</h3><p>{y["dur"]} s · {esc(y["goal"])}</p></a>' for y in same)
        transcript = " ".join([x["intro"], x["desc"], x["exo"], x["outro"]])
        prev_, next_ = SESSIONS[i - 1] if i else None, SESSIONS[i + 1] if i + 1 < len(SESSIONS) else None
        nav = (f'<a href="/seances/{prev_["slug"]}/">← {esc(prev_["title"])}</a>' if prev_ else "<span></span>") + (f'<a href="/seances/{next_["slug"]}/">{esc(next_["title"])} →</a>' if next_ else "")
        body = f'''<div class="wrap page sp">{cr}
<p><span class="svb" style="background:{col}">Niveau {lab}</span></p>
<h1>{esc(x["title"])}</h1>
<p class="lead">Une séance vidéo de {x["dur"]} secondes : le principe animé sur le terrain, puis un exercice avec son objectif.</p>
<video class="spv" src="/seances/{x["slug"]}.mp4?v=2" poster="/seances/{x["slug"]}.jpg?v=2" controls playsinline preload="metadata" crossorigin="anonymous" width="1280" height="720" onplay="if(!this.dataset.p){{this.dataset.p=1;window.pbj&&pbj('lecture_seance','{x["slug"]}')}}"><track kind="subtitles" srclang="fr" label="Français" src="/seances/{x["slug"]}.vtt"></video>
<h2>Le principe</h2><p>{esc(x["desc"])}</p>
<h2>L'exercice</h2><p>{esc(ucf(x["exo"].replace("Exercice : ", "", 1)))}</p><p class="spgoal"><b>{esc(x["goal"])}</b></p>
<h2>À retenir</h2><p>{esc(ucf(x["outro"].replace("Retenez : ", "", 1)))}</p>
<details class="sptr"><summary>Transcription de la vidéo</summary><p>{esc(transcript)}</p></details>
<a class="quizlink" href="/progresser/"><b>Pas sûr de votre niveau ?</b> Faites le test en 3 minutes, puis suivez la séance de votre niveau →</a>
<h2>Autres séances niveau {lab}</h2><div class="grid">{others}</div>
<p class="spnav">{nav}</p>
<p><a href="/seances/">Toutes les séances vidéo →</a></p>
<p class="note">Ces séances donnent des conseils de joueur ; elles ne remplacent pas un entraîneur diplômé.</p></div>'''
        ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": x["title"], "description": x["desc"], "thumbnailUrl": SITE + "/seances/" + x["slug"] + ".jpg",
              "contentUrl": SITE + "/seances/" + x["slug"] + ".mp4", "uploadDate": x.get("date", "2026-11-27"), "duration": f"PT{x['dur']}S", "inLanguage": "fr",
              "transcript": transcript, "educationalLevel": lab, "publisher": {"@type": "Organization", "name": "Pickleball du Jour", "url": SITE}}
        title = f"{x['title']} : séance vidéo de pickleball ({lab})"
        desc = f"Séance vidéo de {x['dur']} s, niveau {lab}. {x['desc']}"[:158]
        write(path, layout("fr", path, title, desc, body, "/en/", [crld, ld], "video.other", f"/seances/{x['slug']}.jpg"))
        VIDEO_SM[path] = x
        out.append(path)
    return out


def seances_page():
    path = "/seances/"
    cr, crld = crumbs("fr", [("Séances", None)])
    secs, lds = [], []
    for key, name, col, blurb in LEVEL_NAMES:
        cards = "".join(f'''<article class="sv" id="{x["slug"]}"><video src="/seances/{x["slug"]}.mp4?v=2" poster="/seances/{x["slug"]}.jpg?v=2" controls playsinline preload="none" crossorigin="anonymous" onplay="if(!this.dataset.p){{this.dataset.p=1;window.pbj&&pbj('lecture_seance','{x["slug"]}')}}"><track kind="subtitles" srclang="fr" label="Français" src="/seances/{x["slug"]}.vtt"></video><div class="svm"><h3><a href="/seances/{x["slug"]}/">{esc(x["title"])}</a></h3><p>{x["dur"]} s · {esc(x["goal"])}</p></div></article>''' for x in SESSIONS if x["level"] == key)
        secs.append(f'<section class="svl"><h2><span class="svb" style="background:{col}">{name}</span></h2><p class="note">{esc(blurb)}</p><div class="svg">{cards}</div></section>')
    lds.append({"@context": "https://schema.org", "@type": "ItemList", "name": "Séances vidéo de pickleball", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + "/seances/" + x["slug"] + "/", "name": x["title"]} for i, x in enumerate(SESSIONS)]})
    body = f'''<div class="wrap page">{cr}<h1>Séances vidéo&nbsp;: 30 secondes pour progresser</h1>
<p class="lead">{len(SESSIONS)} séances courtes, du joueur de tournoi au débutant. Le principe animé sur le terrain, un exercice avec son objectif, une voix qui vous guide et les sous-titres.</p>
<a class="quizlink" href="/progresser/"><b>Quelle séance pour vous ?</b> Faites le test de niveau en 3 minutes, puis suivez la séance qui vous correspond →</a>
{"".join(secs)}
{programme("seances")}
<p class="note">Ces séances donnent des conseils de joueur ; elles ne remplacent pas un entraîneur diplômé.</p></div>''' + avis_block("seances")
    write(path, layout("fr", path, "Séances vidéo de pickleball : 30 secondes pour progresser", f"{len(SESSIONS)} séances vidéo de pickleball de 30 secondes, du débutant au joueur de tournoi : service, score, dink, drop, reset, lob, stacking, erne, interception. Avec exercice et objectif chiffré.", body, "/en/", [crld] + lds))
    return path


STATS_API = "https://pickleballdujour-stats.thierry-garot-17.workers.dev"
AVIS_NOTE = "Avis déposés par des joueurs et relus avant publication. Nous publions les avis positifs comme négatifs, sans contrepartie et sans les modifier. Ne sont écartés que les avis injurieux, hors sujet ou publicitaires."


AVIS_NOTE_EN = "Reviews are written by players and read before publication. We publish positive and negative reviews alike, with nothing given in return and without editing them. Only abusive, off-topic or promotional reviews are left out."


def avis_block(where, full=False, lang="fr"):
    """Bloc avis : liste des avis publiés + formulaire. Reste caché tant que le service des avis ne répond pas."""
    if lang == "en":
        return avis_block_en(where, full)
    return f'''<section class="band avisband" id="avis" hidden><div class="wrap">
<h2 style="margin-top:0">Ce qu'en disent les joueurs</h2>
<div class="avisstat" id="avstat"></div><div class="avisgrid{'' if full else ' swipe'}" id="avlist"></div>{'' if full else '<p class="swhint">Glissez pour voir les autres avis →</p>'}
<p class="avhello" id="avhello" hidden style="background:#fff7ed;color:#142A4C;border-left:4px solid #f97316;padding:12px 16px;border-radius:10px;margin:14px 0"></p>
<details class="avisform"{' open' if full else ''}><summary>Donner mon avis</summary>
<form id="avf" novalidate>
<div class="avrow"><label>Prénom <input name="nom" maxlength="40" autocomplete="given-name" required></label><label>Ville <input name="ville" maxlength="40" autocomplete="address-level2"></label></div>
<label>E-mail <span class="opt">facultatif, jamais publié : seulement pour pouvoir vous répondre</span><input type="email" name="email" maxlength="120" autocomplete="email" inputmode="email"></label>
<label>Votre niveau <select name="niveau"><option value="">Je préfère ne pas dire</option><option>Découverte</option><option>Initié</option><option>Confirmé</option><option>Avancé</option></select></label>
<fieldset class="stars"><legend>Votre note <span class="stxt" id="stxt">5 sur 5, excellent</span></legend><div class="srow">{"".join(f'<input type="radio" name="note" id="n{i}" value="{i}"{" checked" if i == 5 else ""}><label for="n{i}" title="{i} sur 5"><span class="sv">{i} sur 5</span><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2.6l2.85 6.05 6.65.82-4.9 4.58 1.28 6.6L12 17.4l-5.88 3.25 1.28-6.6-4.9-4.58 6.65-.82z"/></svg></label>' for i in range(5, 0, -1))}</div></fieldset>
<label>Votre avis <textarea name="texte" rows="4" minlength="20" maxlength="600" required placeholder="Ce qui vous a été utile, ce qui manque…"></textarea></label>
<input name="site" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<label class="chk"><input type="checkbox" name="accord" required> J'accepte que mon avis soit publié sur le site avec mon prénom et ma ville.</label>
<button class="btn" type="submit">Envoyer mon avis</button><p class="avmsg" id="avmsg" aria-live="polite"></p>
</form></details>
<p class="note">{AVIS_NOTE}{'' if full else ' <a href="/avis/">Tous les avis</a>'}</p>
</div></section>
<script>{{const A='{STATS_API}',S=document.getElementById('avis'),F=document.getElementById('avf'),M=document.getElementById('avmsg'),ST='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2.6l2.85 6.05 6.65.82-4.9 4.58 1.28 6.6L12 17.4l-5.88 3.25 1.28-6.6-4.9-4.58 6.65-.82z"/></svg>';
{{const W=['','1 sur 5, décevant','2 sur 5, moyen','3 sur 5, correct','4 sur 5, très bien','5 sur 5, excellent'],T=document.getElementById('stxt');F.addEventListener('change',e=>{{if(e.target.name==='note'&&T)T.textContent=W[+e.target.value]}})}}
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
const PID=(new URLSearchParams(location.search).get('prof')||'').replace(/\\D/g,'').slice(0,6);
if(PID){{fetch(A+'/profs/publics').then(r=>r.json()).then(d=>{{const p=(d.profs||[]).find(x=>String(x.id)===PID);const H=document.getElementById('avhello');if(!H)return;H.innerHTML='Merci d’être passé'+(p?', <b>'+esc(p.nom)+'</b>':'')+' ! Votre avis, même en une phrase, aide les joueurs qui découvrent le site et me dit ce qui manque. Le formulaire est juste en dessous.';H.hidden=false;const D=F.closest('details');if(D)D.open=true;setTimeout(()=>H.scrollIntoView({{behavior:'smooth',block:'center'}}),400)}}).catch(()=>{{}})}}
fetch(A+'/avis/publics').then(r=>{{if(!r.ok)throw 0;return r.json()}}).then(d=>{{S.hidden=false;const a=d.avis||[];
if(a.length){{const m=a.reduce((x,y)=>x+y.note,0)/a.length;document.getElementById('avstat').innerHTML='<b>'+m.toFixed(1).replace('.',',')+' / 5</b> · '+a.length+' avis';}}
else document.getElementById('avstat').textContent='Soyez le premier à donner votre avis.';
document.getElementById('avlist').innerHTML=a.slice(0,{60 if full else 6}).map(x=>'<figure class="avis"><div class="st" role="img" aria-label="'+x.note+' sur 5">'+ST.repeat(x.note)+'<span>'+ST.repeat(5-x.note)+'</span></div><blockquote>'+esc(x.texte)+'</blockquote><figcaption>'+esc(x.nom)+(x.ville?', '+esc(x.ville):'')+(x.niveau?' · '+esc(x.niveau):'')+'</figcaption></figure>').join('')}}).catch(()=>{{}});
F.addEventListener('submit',async e=>{{e.preventDefault();const f=new FormData(F);const d={{nom:f.get('nom'),email:(f.get('email')||'').trim(),ville:f.get('ville'),niveau:f.get('niveau'),note:+f.get('note'),texte:f.get('texte'),site:f.get('site'),accord:!!f.get('accord'),page:location.pathname+(PID?'?prof='+PID:'')}};
if((d.nom||'').trim().length<2){{M.textContent='Indiquez votre prénom.';return}}if((d.texte||'').trim().length<20){{M.textContent='Votre avis doit faire au moins 20 caractères.';return}}if(d.email&&!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(d.email)){{M.textContent='L’adresse e-mail semble incomplète (ou laissez le champ vide).';return}}if(!d.accord){{M.textContent='Cochez la case d’accord pour la publication.';return}}
M.textContent='Envoi…';try{{const r=await fetch(A+'/avis',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});
if(r.status===429){{M.textContent='Vous avez déjà envoyé plusieurs avis aujourd’hui. Merci !';return}}if(!r.ok)throw 0;F.reset();M.textContent='Merci ! Votre avis sera publié après relecture.';window.pbj&&pbj('avis_envoye','{where}')}}catch(x){{M.textContent='L’envoi n’a pas fonctionné. Réessayez dans un instant.'}}}})}}</script>'''



def avis_block_en(where, full=False):
    """Version anglaise du bloc avis : même service, même formulaire (les niveaux restent envoyés en français pour la console)."""
    h = avis_block(where, full, "fr")
    rep = [
        ("Ce qu'en disent les joueurs", "What players say"),
        ("Glissez pour voir les autres avis →", "Swipe to see more reviews →"),
        ("<summary>Donner mon avis</summary>", "<summary>Leave a review</summary>"),
        (">Prénom <input", ">First name <input"), (">Ville <input", ">Town <input"),
        ("E-mail <span class=\"opt\">facultatif, jamais publié : seulement pour pouvoir vous répondre</span>", "Email <span class=\"opt\">optional, never published: only so I can reply</span>"),
        ("Votre niveau <select", "Your level <select"),
        ('<option value="">Je préfère ne pas dire</option><option>Découverte</option><option>Initié</option><option>Confirmé</option><option>Avancé</option>',
         '<option value="">Prefer not to say</option><option value="Découverte">Beginner</option><option value="Initié">Improver</option><option value="Confirmé">Intermediate</option><option value="Avancé">Advanced</option>'),
        ('Votre note <span class="stxt" id="stxt">5 sur 5, excellent</span>', 'Your rating <span class="stxt" id="stxt">5 out of 5, excellent</span>'),
        (" sur 5\"", " out of 5\""), (" sur 5</span>", " out of 5</span>"),
        ('Votre avis <textarea', 'Your review <textarea'),
        ('placeholder="Ce qui vous a été utile, ce qui manque…"', 'placeholder="What helped you, what is missing… You can write in English."'),
        ("J'accepte que mon avis soit publié sur le site avec mon prénom et ma ville.", "I agree that my review may be published on the site with my first name and town."),
        ("Envoyer mon avis</button>", "Send my review</button>"),
        (AVIS_NOTE, AVIS_NOTE_EN),
        (' <a href="/avis/">Tous les avis</a>', ' <a href="/en/reviews/">All reviews</a>'),
        ("['','1 sur 5, décevant','2 sur 5, moyen','3 sur 5, correct','4 sur 5, très bien','5 sur 5, excellent']", "['','1 out of 5, disappointing','2 out of 5, average','3 out of 5, fair','4 out of 5, very good','5 out of 5, excellent']"),
        ("aria-label=\"'+x.note+' sur 5\"", "aria-label=\"'+x.note+' out of 5\""),
        ("m.toFixed(1).replace('.',',')+' / 5</b> · '+a.length+' avis'", "m.toFixed(1)+' / 5</b> · '+a.length+' reviews'"),
        ("'Soyez le premier à donner votre avis.'", "'Be the first to leave a review.'"),
        ("'Indiquez votre prénom.'", "'Please enter your first name.'"),
        ("'Votre avis doit faire au moins 20 caractères.'", "'Your review needs at least 20 characters.'"),
        ("'L’adresse e-mail semble incomplète (ou laissez le champ vide).'", "'The email address looks incomplete (or leave it empty).'"),
        ("'Cochez la case d’accord pour la publication.'", "'Please tick the box to agree to publication.'"),
        ("'Envoi…'", "'Sending…'"),
        ("'Vous avez déjà envoyé plusieurs avis aujourd’hui. Merci !'", "'You have already sent several reviews today. Thank you!'"),
        ("'Merci ! Votre avis sera publié après relecture.'", "'Thank you! Your review will be published once it has been read.'"),
        ("'L’envoi n’a pas fonctionné. Réessayez dans un instant.'", "'Sending did not work. Please try again in a moment.'"),
        ("'Merci d’être passé'", "'Thanks for stopping by'"),
        ("' ! Votre avis, même en une phrase, aide les joueurs qui découvrent le site et me dit ce qui manque. Le formulaire est juste en dessous.'", "'! Your review, even one sentence, helps players who discover the site and tells me what is missing. The form is just below.'"),
    ]
    for a, b in rep:
        h = h.replace(a, b)
    return h


MERCI = {
 "fr": ("/merci/", "Merci, vous êtes inscrit !", "Votre livret d'exercices arrive par e-mail dans l'heure (envois entre 7 h et 23 h : inscrit la nuit, il vous attend le lendemain matin).",
        "Ensuite, la lettre de Pickleball du Jour arrive <b>chaque dimanche matin</b> : les conseils de la semaine avec leurs schémas, un exercice à tester et les tournois près de chez vous.",
        "Lire le conseil du jour", "/", "Inscription confirmée · Pickleball du Jour"),
 "en": ("/en/thanks/", "Thank you, you're in!", "Your drill booklet arrives by email within the hour (sent between 7 am and 11 pm, French time).",
        "Then the Pickleball du Jour letter arrives <b>every Sunday morning</b>: the week's tips with their diagrams, a drill to try and upcoming tournaments.",
        "Read today's tip", "/en/", "Signed up · Pickleball du Jour"),
 "es": ("/es/gracias/", "¡Gracias, ya estás apuntado!", "Tu cuaderno de ejercicios llega por e-mail en menos de una hora (envíos entre las 7 h y las 23 h, hora de Francia).",
        "Después, la carta de Pickleball du Jour llega <b>cada domingo por la mañana</b>: los consejos de la semana con sus esquemas, un ejercicio para probar y los próximos torneos.",
        "Leer el consejo del día", "/es/", "Inscripción confirmada · Pickleball du Jour"),
}


MERCI_NOEL = """<div class="mnoel" id="mnoel"><p class="mnk">🎁 Jeu-concours de Noël</p><p class="mnt">Vous êtes dans le tirage !</p><p>Votre inscription vous fait participer au tirage au sort du <b>pack Joysent Carbone</b> offert par Pickle Master : 2 raquettes, 4 balles et le sac. Tirage le <b>21 décembre</b>, le gagnant est prévenu par e-mail. Bonne chance !</p><p class="mnb"><button type="button" class="mnshare" id="mnshare">Partager le concours à un partenaire de jeu</button></p></div>
<style>.mnoel{background:linear-gradient(160deg,#c62828,#8e1616);color:#fff;border-radius:20px;padding:18px 18px 16px;margin:18px auto 22px;text-align:center;box-shadow:0 10px 26px rgba(142,22,22,.3)}.mnoel p{margin:6px 0;color:#fff}.mnoel .mnk{color:#ffe08a;font-weight:800;font-size:14px}.mnoel .mnt{font-size:24px;font-weight:900;line-height:1.15}.mnshare{margin-top:6px;border:0;border-radius:999px;background:#d6f03f;color:#0e2a52;font-weight:800;font-size:16px;font-family:inherit;padding:12px 20px;cursor:pointer}.mnoel.nonoel{display:none}</style>
<script>(function(){var b=document.getElementById('mnoel');if(new Date()>=new Date(2026,11,21)){b.style.display='none';return}var u='https://pickleballdujour.fr/concours-noel/?utm_source=partage_merci',t='Jeu-concours de Noël : un pack de 2 raquettes de pickleball à gagner, gratuit jusqu’au 20 décembre';document.getElementById('mnshare').onclick=function(){if(window.pbj)pbj('partage','concours_merci');if(navigator.share){navigator.share({title:t,url:u}).catch(function(){})}else{location.href='https://wa.me/?text='+encodeURIComponent(t+' '+u)}}})()</script>"""


def merci_plan_page():
    """Page de remerciement après la demande du plan de progression (page TinyPages dédiée au bilan)."""
    path = "/merci-plan/"
    logo = ICON.replace('width="36" height="36"', 'width="120" height="120" class="mlogo"').replace('pdj', 'pdp')
    body = f'''<div class="wrap page merci"><div class="mbox">{logo}
<h1>C'est parti pour votre plan !</h1>
<p class="lead">La <b>semaine 1</b> de votre plan de progression arrive par e-mail dans l'heure (envois entre 7 h et 23 h : demandé la nuit, il vous attend le lendemain matin). Objet : « Votre plan pickleball · semaine 1 ».</p>
<ol class="mplan"><li><b>Chaque semaine pendant 4 semaines</b> : un conseil choisi pour votre niveau, son schéma et l'exercice à faire à la séance suivante.</li><li><b>Le livret d'exercices</b> arrive aussi, dans un e-mail à part.</li><li><b>Le dimanche matin</b> : la lettre avec les conseils de la semaine.</li></ol>
{MERCI_NOEL if datetime.date.today() <= datetime.date(2026, 12, 20) else ""}
<p>Vous ne voyez rien ? Pensez à regarder dans les promotions ou les spams.</p>
<p><a class="btn" href="/progresser/">Voir les conseils de mon niveau →</a></p></div></div>
<script>addEventListener('load',()=>{{let u='';try{{u=localStorage.getItem('pbj_utm')||''}}catch(e){{}}if(window.pbj)pbj('inscription_plan',u||'bilan')}})</script>
<style>.merci .mbox{{text-align:center;max-width:560px;margin:32px auto}}.merci h1{{margin:18px 0 8px}}.mplan{{text-align:left;margin:16px auto;max-width:480px;line-height:1.5}}.mplan li{{margin:8px 0}}.mlogo{{border-radius:28px;box-shadow:0 10px 30px rgba(31,95,191,.25)}}</style>'''
    write(path, layout("fr", path, "Votre plan de progression arrive · Pickleball du Jour", "Votre plan de progression pickleball sur 4 semaines arrive par e-mail.", body, None).replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"', 1))


def merci_page(lang):
    """Page de remerciement après l'inscription à la lettre (redirection depuis TinyPages), avec le logo animé."""
    path, h1, p1, p2, cta, home, title = MERCI[lang]
    logo = ICON.replace('width="36" height="36"', 'width="132" height="132" class="mlogo"').replace('pdj', 'pdm')
    body = f'''<div class="wrap page merci"><div class="mbox">{logo}
<h1>{h1}</h1>{MERCI_NOEL if lang == "fr" and datetime.date.today() <= datetime.date(2026, 12, 20) else ""}<p class="lead">{p1}</p><p>{p2}</p>
<p><a class="btn" href="{home}">{cta} →</a></p></div></div>
<script>addEventListener('load',()=>{{let u='';try{{u=localStorage.getItem('pbj_utm')||''}}catch(e){{}}if(window.pbj)pbj('inscription',u||'sans_campagne')}})</script>
<style>.merci .mbox{{text-align:center;max-width:560px;margin:32px auto}}.merci h1{{margin:18px 0 8px}}
.mlogo{{border-radius:30px;box-shadow:0 10px 30px rgba(31,95,191,.25);animation:mpop .7s cubic-bezier(.2,1.4,.4,1) both}}
.mlogo .ray{{transform-box:view-box;transform-origin:256px 334px;animation:mray 1.6s ease-in-out .6s infinite}}
.mlogo .ball{{animation:mbounce 1.6s ease-in-out .6s infinite;transform-box:view-box}}
@keyframes mpop{{from{{transform:scale(.3) rotate(-12deg);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes mbounce{{0%,100%{{transform:translateY(0)}}45%{{transform:translateY(-26px)}}60%{{transform:translateY(0)}}70%{{transform:translateY(-6px)}}}}
@keyframes mray{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
@media (prefers-reduced-motion:reduce){{.mlogo,.mlogo .ball,.mlogo .ray{{animation:none}}}}</style>
<script>window.pbj&&pbj('inscription_newsletter','{lang}')</script>'''
    write(path, layout(lang, path, title, h1, body, None).replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"', 1))


def tirage_page():
    """Page résultat du tirage du concours de Noël 2026 (recréée dans build.py le 22/12/2026 :
    la version du 21/12 vivait hors build.py et avait disparu au rebuild suivant)."""
    path = "/tirage-noel/"
    body = """<div class="wrap page"><div class="read">
<p class="kicker">Jeu-concours de Noël</p>
<h1>Le résultat du tirage</h1>
<p class="lead">Le tirage a eu lieu le lundi 21 décembre 2026, parmi les 262 abonnés de la Lettre du dimanche inscrits avant le dimanche 20 décembre à 23 h 59. Chaque abonné avait un numéro, attribué dans l'ordre d'inscription, et le numéro gagnant a été tiré au sort par programme, de façon totalement aléatoire.</p>
<p>🏆 <b>Le numéro gagnant est le 229 — bravo à Eric Quelen !</b></p>
<p>Eric remporte le pack Pickleball Master : 2 raquettes carbone, 4 balles et le sac de transport, expédié en janvier.</p>
<p><b>Eric, notre e-mail de gain n'a pas pu arriver dans ta boîte. Écris-nous en message privé sur Facebook ou libère un peu d'espace dans ta boîte, et on s'occupe de l'envoi de ton pack en janvier.</b></p>
<p>Merci à toutes et à tous d'avoir participé, et joyeux Noël ! 🎅🏓</p>
</div></div>"""
    write(path, layout("fr", path, "Concours de Noël : le résultat du tirage | Pickleball du Jour",
                       "Le résultat du tirage du concours de Noël Pickleball du Jour : le numéro 229, Eric Quelen, remporte le pack Pickleball Master, expédié en janvier.", body, None, []))
    return path


def avis_page():
    path = "/avis/"
    cr, crld = crumbs("fr", [("Avis", None)])
    body = f'<div class="wrap page">{cr}<h1>Les avis des joueurs</h1><p class="lead">Ce que les joueurs pensent de Pickleball du Jour : conseils, séances, bilan, tournois. Vous aussi, dites-nous ce qui vous aide et ce qui manque.</p></div>' + avis_block("page-avis", True)
    write(path, layout("fr", path, "Avis des joueurs sur Pickleball du Jour", "Les avis des joueurs sur Pickleball du Jour, relus avant publication, et le formulaire pour donner le vôtre.", body, "/en/reviews/", [crld]))
    return path


def avis_page_en():
    path = "/en/reviews/"
    cr, crld = crumbs("en", [("Reviews", None)])
    body = f'<div class="wrap page">{cr}<h1>Player reviews</h1><p class="lead">What players think of Pickleball du Jour: daily tips, drills, sessions, tournaments. Tell us what helps you and what is missing. Most reviews so far are in French, and you are welcome to write yours in English.</p></div>' + avis_block("page-avis-en", True, "en")
    write(path, layout("en", path, "Player reviews of Pickleball du Jour", "Reviews of Pickleball du Jour by players, read before publication, and the form to leave your own, in English.", body, "/avis/", [crld]))
    # ancienne adresse devinée /en/avis/ : redirection simple
    write("/en/avis/", '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="' + SITE + path + '"><meta http-equiv="refresh" content="0;url=' + path + '"><title>Player reviews</title></head><body><a href="' + path + '">Player reviews</a></body></html>')
    return path


MAP_PATH = {"fr": "/carte/", "en": "/en/map/", "es": "/es/mapa/"}


def maplink(lang):
    return (f'<p class="maplink"><a class="btn ghost" href="{MAP_PATH[lang]}">🗺 ' + tr(lang, "Voir les tournois, clubs et profs sur la carte", "See tournaments, clubs and coaches on the map", "Ver torneos, clubes y profesores en el mapa") + '</a></p>')


def map_page(lang):
    path = MAP_PATH[lang]
    if lang == "fr":
        h1, lead = "La carte du pickleball en France et en Europe", "Les tournois à venir, les clubs où jouer et les cours ou profs, sur une seule carte. Touchez un point pour voir les dates et le lien vers la fiche. Votre position reste sur votre téléphone : elle n'est ni envoyée ni enregistrée."
        title, desc, crumb = "Carte du pickleball en France, Belgique, Suisse, Luxembourg, Espagne : tournois, clubs, profs · Pickleball du Jour", "Carte interactive du pickleball en France, Belgique, Suisse, Luxembourg et Espagne : tournois homologués à venir, clubs et cours de pickleball près de chez vous.", "Carte"
        more = f'<p>Pour une liste triée par distance, voir <a href="/tournois-pickleball/#recherche">trouver un tournoi</a> et <a href="/prof-de-pickleball/">trouver un prof</a>. Votre club n\'apparaît pas ? <a href="/declarer-un-club/">Ajoutez-le ou corrigez sa fiche</a>. Vous organisez un tournoi ou une initiation ? <a href="/declarer-un-tournoi/">Déclarez-le gratuitement</a>.</p>'
    elif lang == "es":
        h1, lead = "El mapa del pickleball en Francia y Europa", "Los próximos torneos, los clubes donde jugar y las clases o profesores, en un solo mapa. Toca un punto para ver las fechas y el enlace a la ficha. Tu ubicación se queda en tu teléfono: no se envía ni se guarda."
        title, desc, crumb = "Mapa del pickleball en Francia, Bélgica, Suiza, Luxemburgo y España: torneos, clubes, profesores · Pickleball du Jour", "Mapa interactivo del pickleball en Francia, Bélgica, Suiza, Luxemburgo y España: próximos torneos homologados, clubes y clases de pickleball cerca de ti.", "Mapa"
        more = '<p>Para una lista ordenada por distancia, consulta <a href="/es/torneos-pickleball/#recherche">encontrar un torneo</a> y <a href="/es/profesor-de-pickleball/">encontrar un profesor</a>.</p>'
    else:
        h1, lead = "The pickleball map of France and Europe", "Upcoming tournaments, clubs to play at, and lessons or coaches, on one map. Tap a dot to see dates and a link to the listing. Your location stays on your phone: it is never sent or stored."
        title, desc, crumb = "Pickleball map of France, Belgium, Switzerland, Luxembourg and Spain: tournaments, clubs, coaches · Pickleball du Jour", "Interactive map of pickleball in France, Belgium, Switzerland, Luxembourg and Spain: upcoming sanctioned tournaments, clubs and lessons near you.", "Map"
        more = '<p>For a list sorted by distance, see <a href="/en/pickleball-tournaments/#recherche">find a tournament</a> and <a href="/en/find-a-pickleball-coach/">find a coach</a>.</p>'
    cr, crld = crumbs(lang, [(crumb, None)])
    body = f'<div class="wrap page">{cr}<h1>{h1}</h1><p class="lead">{lead}</p>{map_html(lang, STATS_API)}{more}</div>'
    write(path, layout(lang, path, title, desc, body, MAP_PATH["fr" if lang == "en" else "en"], [crld]))
    return path



def fiche_pages():
    """Fiches « maison » de Pickleball du Jour (10/12/2026) : une page par club, cours/prof et tournoi de la carte,
    pour que le visiteur reste sur le site. Fichiers plats /fiche/<id>.html, servis à l'adresse /fiche/<id>.
    Les fiches dont le pickleball reste « à confirmer » ne sont pas indexées (noindex) pour éviter les pages trop minces."""
    from mapview import points, LEAFLET
    from content.contacts import CONTACTS
    from content.pays import NOMS
    import math
    pts = [p for p in points("fr") if p.get("i")]
    seen, uniq = set(), []
    for p in pts:
        if p["i"] not in seen:
            seen.add(p["i"]); uniq.append(p)
    pts = uniq
    LAB = {"c": "Club", "t": "Tournoi", "p": "Cours et profs"}
    ICO = {"c": '<rect x="9" y="2.5" width="11" height="12.5" rx="5.2" transform="rotate(40 14.5 8.75)"/><path d="M9.8 14.2L4.5 19.5"/><circle cx="19" cy="19" r="2.2"/>',
           "t": '<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M9 20h6l-1-3h-4z"/>',
           "p": '<circle cx="9" cy="14" r="5"/><path d="M12 10l8-4v4l-6 2M9 14h.01"/>'}
    today = TODAY.isoformat()

    def norm_txt(t):
        import unicodedata
        t = unicodedata.normalize("NFKD", str(t)).encode("ascii", "ignore").decode().lower()
        return re.sub(r"[^a-z0-9]+", " ", t).strip()

    def km(a, b):
        la1, lo1, la2, lo2 = map(math.radians, (a["la"], a["lo"], b["la"], b["lo"]))
        h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
        return 2 * 6371 * math.asin(math.sqrt(h))

    def lieu(p):
        d = str(p.get("d") or "")
        if d[:1].isdigit():
            return f'{p["c"]} ({d})'
        return f'{p["c"]}, {NOMS.get(p["y"], {}).get("fr", "")}'.rstrip(", ")

    def quand(p):
        a, b = datetime.date.fromisoformat(p["s"]), datetime.date.fromisoformat(p["e"])
        f = T["fr"]["date_fmt"]
        return f"Le {f(a)}" if a == b else f"Du {f(a)} au {f(b)}"

    def row(q, dist):
        dt = ""
        if q["k"] == "t":
            d0 = datetime.date.fromisoformat(q["s"])
            dt = f'<span class="cdt"><em>{d0.day}</em>{["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."][d0.month - 1]}</span>'
        return (f'<a class="cit k-{q["k"]}" href="/fiche/{q["i"]}"><span class="cic"><svg viewBox="0 0 24 24" aria-hidden="true">{ICO[q["k"]]}</svg></span>'
                f'<span class="ctx"><b>{esc(q["n"])}</b><span>{esc(lieu(q))} · {dist:.0f} km</span></span>{dt}</a>')

    out = []
    for p in pts:
        path = f'/fiche/{p["i"]}'
        k = p["k"]
        x = p.get("x") or ""
        mince = "confirmer" in x.lower()
        near = sorted(((q, km(p, q)) for q in pts if q is not p and q["k"] != "t"), key=lambda z: z[1])[:6]
        tour = sorted(((q, km(p, q)) for q in pts if q is not p and q["k"] == "t" and q["e"] >= today and km(p, q) <= 150), key=lambda z: z[0]["s"])[:4]
        u = p.get("u") or ""
        u = u if u.startswith(("http://", "https://")) else ""
        _dp = dep_slug(p["d"]) if p.get("y") == "FR" else None
        if _dp:
            from content.departements import DEPS as _DEPS
        cr, crld = crumbs("fr", [("Carte", "/carte/")] + ([(_DEPS[str(p["d"])][0], _dp)] if _dp else []) + [(p["n"], None)])
        when = f'<p class="fwhen"><b>{esc(quand(p))}</b>{" · " + esc(p["l"]) if p.get("l") else ""}</p>' if k == "t" else ""
        photo = f'<img class="fph1" src="/img/fiches/{esc(p["ph"])}" alt="{esc(p["n"])}" width="900" height="600">' if p.get("ph") else ""
        site = f'<a class="fsite" href="{esc(u)}" target="_blank" rel="nofollow noopener" onclick="window.pbj&&pbj(\'site_fiche\',\'{k}\')">{"Site de l&#39;organisateur" if k == "t" else "Site du club"} ↗</a>' if u else ""
        orga = ""
        orga_id = None
        ld_tel = None
        if k == "t":
            mo = re.search(r"\(([^()]*)\)\s*$", p["n"]) or re.search(r"\(([^()]*)\)", p["n"])
            cands = [mo.group(1).split(",")[-1]] if mo else []
            if "," in p["n"]:
                cands.append(p["n"].rsplit(",", 1)[-1])
            for cand in [norm_txt(c) for c in cands]:
                if orga_id:
                    break
                for q in pts:
                    if q["k"] != "t" and str(q["d"]) == str(p["d"]) and (norm_txt(q["n"]) == cand or (len(cand) > 6 and (cand in norm_txt(q["n"]) or norm_txt(q["n"]) in cand))):
                        orga = f'<p class="forga">Club organisateur : <a href="/fiche/{q["i"]}">{esc(q["n"])}</a></p>'
                        orga_id = q["i"]
                        break
            if not u and re.search(r"\bK(25|100|250|500)\b|FFT|Open d", p["n"]):
                orga += '<p class="forga">Tournoi homologué FFT : les inscriptions se font sur <a href="https://tenup.fft.fr" target="_blank" rel="noopener">Ten&#39;Up</a> (licence pickleball ou multi-raquettes).</p>'
        ct = CONTACTS.get(p["i"], {})
        if not ct and orga_id:
            ct = {kk: vv for kk, vv in CONTACTS.get(orga_id, {}).items() if kk in ("tel", "mail", "fb", "insta", "adr")}
        cbtn = []
        if ct.get("tel"):
            num = re.sub(r"[^0-9+]", "", ct["tel"])
            _dd = str(p.get("d", "")).lower()
            _cc = "+32" if _dd.startswith("be") else "+41" if _dd.startswith("ch") else "+33"
            num = _cc + num[1:] if num.startswith("0") else num
            cbtn.append(f'<a class="cbt" href="tel:{num}" onclick="window.pbj&&pbj(\'appel_fiche\',\'{k}\')"><b>Appeler</b><span>{esc(ct["tel"])}</span></a>')
        if ct.get("mail"):
            cbtn.append(f'<a class="cbt" href="mailto:{esc(ct["mail"])}" onclick="window.pbj&&pbj(\'mail_fiche\',\'{k}\')"><b>Écrire</b><span>{esc(ct["mail"])}</span></a>')
        if ct.get("resa"):
            cbtn.append(f'<a class="cbt" href="{esc(ct["resa"])}" target="_blank" rel="nofollow noopener" onclick="window.pbj&&pbj(\'resa_fiche\',\'{k}\')"><b>{"S&#39;inscrire" if k == "t" else "Réserver"}</b><span>en ligne ↗</span></a>')
        for kk, lab in (("insta", "Instagram"), ("fb", "Facebook"), ("web", "Site")):
            if ct.get(kk) and not (kk == "web" and u):
                cbtn.append(f'<a class="cbt" href="{esc(ct[kk])}" target="_blank" rel="nofollow noopener" onclick="window.pbj&&pbj(\'{kk}_fiche\',\'{k}\')"><b>{lab}</b><span>↗</span></a>')
        contact = ""
        if cbtn or ct.get("adr"):
            contact = (f'<section class="fcont"><h2>Contacter {"l&#39;organisateur" if k == "t" else esc(p["n"])}</h2>'
                       f'{f"<p class=fadr>{esc(ct[chr(97)+chr(100)+chr(114)])}</p>" if ct.get("adr") else ""}<div class="cbts">{"".join(cbtn)}</div></section>')
        elif k != "t":
            contact = (f'<section class="fcont vide"><h2>Contacter {esc(p["n"])}</h2><p>Les coordonnées de ce lieu ne sont pas encore sur Pickleball du Jour. '
                       f'<a href="/declarer-un-club/?club={esc(p["n"])}">Vous gérez ce lieu ? Ajoutez votre téléphone, votre e-mail et vos réseaux</a>, c&#39;est gratuit.</p></section>')
        if ct.get("tel"):
            ld_tel = ct["tel"]
        fix = "" if k == "t" else f'<p class="ffix">Vous gérez ce lieu ? <a href="/declarer-un-club/?club={esc(p["n"])}">Mettez la fiche à jour gratuitement</a>.</p>'
        nearh = (f'<h2>À proximité</h2><div class="flist">' + "".join(row(q, d) for q, d in near) + '</div>') if near else ""
        tourh = (f'<h2>Prochains tournois autour</h2><div class="flist">' + "".join(row(q, d) for q, d in tour) + '</div>') if tour else ""
        def _court(base, nom, maxi=62):  # titres courts (audit SEO 14/12/2026) : on coupe le nom au mot, puis la marque si besoin
            t = base.replace("§", nom)
            if len(t) + 21 <= maxi + 3:
                return t + " · Pickleball du Jour"
            if len(t) > maxi:
                reste = maxi - len(base) + 1
                coupe = nom[:max(12, reste)].rsplit(" ", 1)[0].rstrip(" ,-–") + "…"
                t = base.replace("§", coupe)
            return t
        if k == "t":
            _d = p["s"][8:10] + "/" + p["s"][5:7] + "/" + p["s"][:4]
            title = _court(f'§, {p["c"]}, {_d}', p["n"])
        else:
            title = _court(f'Pickleball à {p["c"]} : §', p["n"])
        desc = (f'{p["n"]} à {lieu(p)} : {quand(p).lower()}{", " + p["l"] if p.get("l") else ""}. Itinéraire, clubs à proximité et prochains tournois.' if k == "t"
                else f'Où jouer au pickleball à {p["c"]} : {p["n"]}. {x[:110]}').strip()
        if k == "t":
            ld = {"@context": "https://schema.org", "@type": "SportsEvent", "name": p["n"], "startDate": p["s"], "endDate": p["e"], "sport": "Pickleball",
                  "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                  "location": {"@type": "Place", "name": p["c"], "address": {"@type": "PostalAddress", "addressLocality": p["c"], "addressCountry": p["y"]},
                               "geo": {"@type": "GeoCoordinates", "latitude": p["la"], "longitude": p["lo"]}}, "url": SITE + path}
        else:
            ld = {"@context": "https://schema.org", "@type": "SportsActivityLocation", "name": p["n"], "url": SITE + path, "sport": "Pickleball",
                  "address": {"@type": "PostalAddress", "addressLocality": p["c"], "addressCountry": p["y"]},
                  "geo": {"@type": "GeoCoordinates", "latitude": p["la"], "longitude": p["lo"]}, **({"sameAs": u} if u else {})}
        if k == "t":
            # Données structurées SportsEvent enrichies (audit 19/12/2026), uniquement avec les données
            # réellement présentes sur la fiche : texte, photo, club organisateur retrouvé, lien d'inscription.
            if x:
                ld["description"] = x
            if p.get("ph"):
                ld["image"] = SITE + "/img/fiches/" + p["ph"]
            if orga_id:
                _org = next((q for q in pts if q["i"] == orga_id), None)
                if _org:
                    ld["organizer"] = {"@type": "Organization", "name": _org["n"], "url": SITE + "/fiche/" + _org["i"]}
            _insc = ct.get("resa") or (u if "tenup" in u else "")
            if _insc:
                ld["offers"] = {"@type": "Offer", "url": _insc}
        if ld_tel and k != "t":
            ld["telephone"] = ld_tel
        if CONTACTS.get(p["i"], {}).get("adr") and k != "t":
            ld["address"]["streetAddress"] = CONTACTS[p["i"]]["adr"]
        js = ("<script>(()=>{if(!window.L)return;const P=[%s,%s];const m=L.map('fmap',{scrollWheelZoom:false,zoomControl:true}).setView(P,13);m.attributionControl.setPrefix('');"
              "L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:18,className:'cpale',attribution:'&copy; <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a>'}).addTo(m);"
              "L.marker(P,{icon:L.divIcon({className:'',iconSize:[30,38],iconAnchor:[15,37],html:'<div class=\"cpin\"><svg viewBox=\"0 0 30 38\"><path d=\"M15 37c-1-4-13-13-13-22a13 13 0 0 1 26 0c0 9-12 18-13 22z\" fill=\"%s\" stroke=\"#fff\" stroke-width=\"2\"/></svg></div>'})}).addTo(m)})();"
              "(()=>{const D='%s,%s',S=document.getElementById('itineraire'),F=document.getElementById('fgm'),M=document.getElementById('fitm');"
              "const go=()=>{S.hidden=false;window.pbj&&pbj('itineraire_fiche','%s');if(!F.src)F.src='https://maps.google.com/maps?q='+D+'&z=14&output=embed';S.scrollIntoView({behavior:'smooth',block:'start'});"
              "if(navigator.geolocation)navigator.geolocation.getCurrentPosition(x=>{F.src='https://maps.google.com/maps?saddr='+x.coords.latitude+','+x.coords.longitude+'&daddr='+D+'&output=embed'},()=>{M.textContent='Activez la localisation pour voir le trajet depuis chez vous.'},{timeout:8000})};"
              "document.getElementById('fiti').addEventListener('click',go);if(location.hash==='#itineraire')go()})();"
              "document.getElementById('fsh').addEventListener('click',async ev=>{const u=location.origin+location.pathname;window.pbj&&pbj('partage_fiche','%s');try{if(navigator.share){await navigator.share({title:document.title,url:u});return}await navigator.clipboard.writeText(u);ev.target.textContent='Lien copié'}catch(x){}});</script>"
              % (p["la"], p["lo"], {"c": "#1F5FBF", "t": "#D6F03F", "p": "#E8590C"}[k], p["la"], p["lo"], k, k))
        body = (f'<link rel="stylesheet" href="{LEAFLET}leaflet.css"><div class="wrap page fiche">{cr}<div class="fgrid"><article class="fmain">'
                f'{photo}<span class="cpk {k}">{LAB[k]}</span><h1>{esc(p["n"])}</h1><p class="lead fl1">{esc(lieu(p))}</p>{when}'
                f'{f"<p class=fx>{esc(x)}</p>" if x else ""}'
                f'<div class="fact"><button type="button" class="btn fgo" id="fiti">Itinéraire</button>'
                f'<a class="btn ghost" href="/carte/?club={p["i"]}">Voir sur la carte</a><button type="button" class="btn ghost" id="fsh">Partager</button><button type="button" class="btn ghost" data-carnet=\'{esc(json.dumps({"t": "competition" if k == "t" else "club", "id": p["i"], "n": p["n"], "u": path}, ensure_ascii=False))}\'>♡ Ajouter à mon carnet</button></div>{site}{orga}{contact}'
                f'<section class="fitin" id="itineraire" hidden><div class="fitf"><iframe id="fgm" title="Itinéraire Google Maps vers {esc(p["n"])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'
                f'<p class="fitl"><span id="fitm">Itinéraire depuis votre position.</span> <a href="https://www.google.com/maps/dir/?api=1&amp;destination={p["la"]},{p["lo"]}" target="_blank" rel="noopener">Ouvrir dans l&#39;appli GPS</a></p></section>'
                f'<div id="fmap" class="fmap" role="img" aria-label="Plan : {esc(p["n"])}"></div>{nearh}{tourh}{fix}</article>'
                f'<div class="fside">{signup("fr", "fiche")}</div></div></div>'
                f'<script src="{LEAFLET}leaflet.js"></script>{js}{CARNET_JS}')
        # Audit 19/12/2026 : une fiche club (ou cours) sans coordonnées publiques (ni téléphone ni e-mail dans CONTACTS)
        # est trop mince pour être indexée : noindex et hors sitemap, comme les fiches « à confirmer ». Elle reste sur la carte.
        sans_coord = k != "t" and not (ct.get("tel") or ct.get("mail"))
        html_ = layout("fr", path, title, desc, body, None, [crld, ld])
        if mince or sans_coord:
            html_ = html_.replace('<meta name="description"', '<meta name="robots" content="noindex,follow"><meta name="description"', 1)
        write(path + ".html", html_)
        redir_write(path, title)
        if not (mince or sans_coord):
            out.append(path)
    return out

NEWS_PATH = {"fr": "/actus/", "en": "/en/news/"}
REG = {"France": ("France", "France"), "Europe": ("Europe", "Europe"), "Monde": ("Monde", "World")}


def news_cards(lang, items):
    out = []
    for n in items:
        d = datetime.date.fromisoformat(n["date"])
        reg = REG[n["region"]][0 if lang == "fr" else 1]
        lire = "Lire sur" if lang == "fr" else "Read on"
        own = n["url"].startswith(SITE)
        url = n["url"].replace(SITE, "") if own else n["url"]
        if own and lang != "fr":
            url = {"en": "/en/pickleball-tournaments/", "es": "/es/torneos-pickleball/"}.get(lang, url) if "tournois" in url else url
        tgt = "" if own else ' target="_blank" rel="noopener"'
        src = (tr(lang, "Voir le calendrier des tournois", "See the tournament calendar", "Ver el calendario de torneos") if own else f'{lire} {esc(n["source"])} <span aria-hidden="true">↗</span>')
        out.append(f'<article class="card actu" data-r="{n["region"]}"><span class="k">{esc(reg)} · <time datetime="{n["date"]}">{T[lang]["date_fmt"](d)}</time></span>'
                   f'<h3><a href="{esc(url)}"{tgt} onclick="window.pbj&&pbj(\'clic_actu\',{json.dumps(n["source"])})">{esc(n["title"][lang])}</a></h3>'
                   f'<p>{esc(n["summary"][lang])}</p><p class="src">{src}</p></article>')
    return "".join(out)


def news_page(lang):
    path = NEWS_PATH[lang]
    t = T[lang]
    items = sorted(NEWS, key=lambda n: n["date"], reverse=True)
    upd = t["date_fmt"](datetime.date.fromisoformat(NEWS_UPDATED))
    if lang == "fr":
        h1, lead = "Actus du pickleball", f"L'essentiel de l'actualité du pickleball en France, en Europe et dans le monde, résumé en quelques lignes avec le lien vers l'article d'origine. Mis à jour chaque semaine (dernière mise à jour : {upd})."
        chips = [("all", "Tout"), ("France", "France"), ("Europe", "Europe"), ("Monde", "Monde")]
        title, desc, crumb = "Actus du pickleball : France, Europe, monde · Pickleball du Jour", "L'actualité du pickleball chaque semaine : compétitions FFT, Europe, PPA Tour, fédérations. Résumés courts et liens vers les sources.", "Actus"
        note = "Les liens ouvrent l'article sur le site de la source. Dans l'application, il s'affiche par-dessus et vous revenez ici d'un geste."
    else:
        h1, lead = "Pickleball news", f"The week's pickleball news from France, Europe and around the world, summed up in a few lines with a link to the original article. Updated every week (last update: {upd})."
        chips = [("all", "All"), ("France", "France"), ("Europe", "Europe"), ("Monde", "World")]
        title, desc, crumb = "Pickleball news: France, Europe, world · Pickleball du Jour", "Pickleball news every week: French competitions, Europe, PPA Tour, federations. Short summaries with links to the sources.", "News"
        note = "Links open the article on the source's website. In the app, it opens on top and you come back here in one gesture."
    cr, crld = crumbs(lang, [(crumb, None)])
    chip = "".join(f'<button type="button" class="chip{" on" if k == "all" else ""}" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{esc(v)}</button>' for k, v in chips)
    body = (f'<div class="wrap page">{cr}<h1>{h1}</h1><p class="lead">{lead}</p><div class="chips" role="group">{chip}</div>'
            f'<div class="grid actus hs">{news_cards(lang, items)}</div><p class="small">{note}</p>{prochains_tournois(4) if lang == "fr" else ""}{signup(lang, "actus")}</div>'
            '<script>(()=>{const b=document.querySelectorAll(".chips .chip"),c=document.querySelectorAll(".actu");b.forEach(x=>x.onclick=()=>{b.forEach(y=>{y.classList.toggle("on",y===x);y.setAttribute("aria-pressed",y===x)});const f=x.dataset.f;c.forEach(a=>a.hidden=!(f==="all"||a.dataset.r===f))})})()</script>')
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "url": SITE + path, "inLanguage": lang, "dateModified": NEWS_UPDATED,
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": n["url"], "name": n["title"][lang]} for i, n in enumerate(items)]}}
    write(path, layout(lang, path, title, desc, body, NEWS_PATH["en" if lang == "fr" else "fr"], [crld, ld]))
    return path


def faq_html(lang, faq):
    t = T[lang]
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return f"<h2>{t['faq']}</h2>{items}", ld


def ou_jouer_bloc():
    """Bloc « Où jouer près de chez vous » sous les guides FR : relie les guides aux pages ville (audit SEO du 14/12/2026)."""
    import datetime as _dt
    from content.villes import VILLES
    today = _dt.date.today().isoformat()
    generees = _villes_generees()
    pub = {v[0]: v[1] for v in VILLES if v[7] <= today and v[0] in generees}
    ordre = ["paris", "lyon", "marseille", "toulouse", "bordeaux", "nantes", "lille", "montpellier", "grenoble", "annecy", "rouen", "toulon"]
    lst = [(s, pub[s]) for s in ordre if s in pub][:12]
    if not lst:
        return ""
    liens = " · ".join(f'<a href="/ou-jouer-au-pickleball-{s}">{esc(n)}</a>' for s, n in lst)
    return (f'<div class="note" style="margin:22px 0"><b>Où jouer près de chez vous ?</b> {liens} · '
            f'<a href="/ou-jouer-au-pickleball/">toutes les villes et tous les départements</a> · <a href="/carte/">la carte</a></div>')


def pillar(lang, p, other_slug):
    t = T[lang]
    pre = PRE[lang]
    path = f"{pre}/{p['slug']}/"
    alt = (f"/{other_slug}/" if lang == "en" else f"/en/{other_slug}/")
    cr, crld = crumbs(lang, [(p["h1"], None)])
    fq, fqld = faq_html(lang, p["faq"])
    art = {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"], "inLanguage": lang,
           "datePublished": LAUNCH.isoformat(), "dateModified": TODAY.isoformat(), "author": AUTHOR,
           "publisher": {"@type": "Organization", "name": "Pickleball du Jour", "url": SITE}, "mainEntityOfPage": SITE + path}
    lds = [art, crld, fqld]
    if p["slug"] in ("tournois-pickleball", "pickleball-tournaments", "torneos-pickleball"):
        for e in TOURNEYS:
            lds.append({"@context": "https://schema.org", "@type": "Event", "name": e["name"].get(lang, e["name"]["en"]), "startDate": e["start"], "endDate": e["end"],
                        "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                        "location": {"@type": "Place", "name": e["place"], "address": e["addr"]}, "organizer": {"@type": "Organization", "name": e["org"]}})
    lst = {"fr": PFR, "en": PEN, "es": PES}[lang]
    gi = [x["slug"] for x in lst].index(p["slug"]) if p["slug"] in [x["slug"] for x in lst] else -1
    REL = {0: (3, 1, 5), 1: (2, 11, 3), 2: (1, 6, 4), 3: (4, 1, 6), 4: (8, 3, 9), 5: (0, 3, 4), 6: (7, 9, 3), 7: (6, 1, 9), 8: (4, 9, 6), 9: (6, 3, 7), 10: (7, 0, 5), 11: (1, 3, 0)}
    picks = [lst[j] for j in REL.get(gi, ()) if j < len(lst)]
    suite = rel_cards(lang, [(f"{pre}/{x['slug']}/", PHOTOS.get(x["slug"], "double"), x["kicker"], x["h1"], short(x["desc"])) for x in picks], avoid=PHOTOS.get(p["slug"])) if picks else ""
    # appel à l'action adapté au guide : trouver un club près de chez soi, ou faire son bilan
    CL = {"fr": "/carte/", "en": "/en/map/", "es": "/es/mapa/"}[lang]
    if gi in (0, 2, 3, 5, 6, 7, 9):
        cta = f'<a class="quizlink" href="{CL}?moi=1" onclick="window.pbj&&pbj(\'clic_autour\',\'{p["slug"]}\')"><b>{tr(lang, "Où jouer près de chez vous ?", "Where to play near you?", "¿Dónde jugar cerca de ti?")}</b> {tr(lang, "Clubs, cours et tournois autour de vous sur la carte, en un clic →", "Clubs, lessons and tournaments around you on the map, in one tap →", "Clubes, clases y torneos a tu alrededor en el mapa, con un clic →")}</a>'
    else:
        cta = quizlink(lang) or f'<a class="quizlink" href="{pre}/{t["tips"]}/"><b>{tr(lang, "", "One tip a day", "Un consejo al día")}</b> {tr(lang, "", "Short, practical tips with a court diagram, to try at your next game →", "Consejos cortos y prácticos con esquema de pista, para tu próximo partido →")}</a>'
    related = [x for x in lst if x["slug"] != p["slug"] and x not in picks][:6]
    rel = "".join(f'<a class="card" href="{pre}/{x["slug"]}/"><span class="k">{esc(x["kicker"])}</span><h3>{esc(x["h1"])}</h3></a>' for x in related)
    body = f'''<div class="wrap page">{cr}<div class="read">
<h1>{esc(p["h1"])}</h1>
{f'<figure class="ghero"><img src="/img/photos/{PHOTOS[p["slug"]]}-1400.jpg" srcset="/img/photos/{PHOTOS[p["slug"]]}-900.jpg 900w, /img/photos/{PHOTOS[p["slug"]]}-1400.jpg 1400w" sizes="(max-width: 820px) 100vw, 760px" alt="{esc(photo_alt(PHOTOS[p["slug"]], lang))}" width="1400" height="900" style="object-position:{POS.get(PHOTOS[p["slug"]], "50% 35%")}"></figure>' if p["slug"] in PHOTOS else ""}
<div class="answer"><strong>{t["short"]}</strong>{esc(p["answer"])}</div>
{share_bar(lang, path, p["h1"], True)}
{fill(p["body"], lang)}
{app_bloc(lang) if p["slug"] in ("pickleball-dans-le-monde", "pickleball-around-the-world", "pickleball-en-el-mundo") else ""}
{app_lien(lang) if p["slug"] in ("tournois-pickleball", "pickleball-tournaments", "torneos-pickleball") else ""}
{cta}
{ou_jouer_bloc() if lang == "fr" else ""}
{share_bar(lang, path, p["h1"])}
{parcours_nav(lang, lst, gi, pre)}
{suite}
{programme("debuter") if p["slug"] == "debuter-au-pickleball" else ""}
{signup(lang, "guide")}
{fq}
<p class="meta byline">{esc(p["kicker"])} · {t["updated"]} <time datetime="{TODAY.isoformat()}">{t["date_fmt"](TODAY)}</time> · {t["by"]}</p>
<div class="drill"><b>{t["tip_of_day"]}{" :" if lang=="fr" else ":"}</b> <a href="{pre}/{t["tips"]}/">{t["all_tips"]} →</a></div>
</div>
<h2>{t["guides"]}</h2><div class="grid">{rel}</div></div>'''
    write(path, layout(lang, path, p["title"], p["desc"], body, alt, lds, "article", f"/img/photos/{PHOTOS[p['slug']]}-1400.jpg" if p["slug"] in PHOTOS else OG_IMG[lang]))
    return path


def app_bloc(lang):
    """Calendrier du circuit pro APP (content/app_tour.py), sur les pages « dans le monde »."""
    from content.app_tour import EVENTS, VERIFIE, SOURCE
    MOIS = {"fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
            "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
            "es": ["ene.", "feb.", "mar.", "abr.", "may.", "jun.", "jul.", "ago.", "sept.", "oct.", "nov.", "dic."]}[lang]
    PAYS = {"us": tr(lang, "🇺🇸 États-Unis", "🇺🇸 USA", "🇺🇸 EE. UU."), "au": tr(lang, "🇦🇺 Australie", "🇦🇺 Australia", "🇦🇺 Australia")}
    TYP = {"tour": "APP Tour", "moneyball": "Moneyball Series", "college": tr(lang, "Universitaire", "Collegiate", "Universitario"), "intl": tr(lang, "International", "International", "Internacional")}
    def per(d1, d2):
        a, z = d1.split("-"), d2.split("-")
        if a[:2] == z[:2]:
            return f"{int(a[2])}–{int(z[2])} {MOIS[int(a[1]) - 1]} {a[0]}" if lang != "en" else f"{MOIS[int(a[1]) - 1]} {int(a[2])}–{int(z[2])}, {a[0]}"
        return f"{int(a[2])} {MOIS[int(a[1]) - 1]} – {int(z[2])} {MOIS[int(z[1]) - 1]} {z[0]}" if lang != "en" else f"{MOIS[int(a[1]) - 1]} {int(a[2])} – {MOIS[int(z[1]) - 1]} {int(z[2])}, {z[0]}"
    TRAD = {"Géorgie": "Georgia", "Californie": "California", "Floride": "Florida", "Détroit": "Detroit", "Australie": "Australia"}
    def lieu(x):
        if lang == "fr":
            return x
        for k, w in TRAD.items():
            x = x.replace(k, w)
        return x
    av = [e for e in EVENTS if e[1] >= TODAY.isoformat()]
    rows = "".join(f'<tr><td>{per(e[0], e[1])}</td><td><a href="https://www.theapp.global/tour-schedule/{e[7]}" target="_blank" rel="noopener" onclick="window.pbj&&pbj(\'clic_app\',\'{e[7]}\')">{esc(e[2])}</a><br><small>{TYP[e[6]]}</small></td><td>{esc(lieu(e[4]))}{"<br><small>" + esc(e[3]) + "</small>" if e[3] else ""}<br><small>{PAYS[e[5]]}</small></td></tr>' for e in av)
    v = VERIFIE.split("-")
    intro = tr(lang,
        "<p><strong>L'APP (Association of Pickleball Players)</strong> organise l'un des grands circuits professionnels, l'APP Tour, avec ses étapes « Open » aux États-Unis, des tournois en Australie et un circuit universitaire. Elle s'ouvre à l'Europe : elle s'est associée à la Fédération européenne de pickleball pour l'European Pickleball Open, et a lancé en 2026 le TOP Pickleball Tour pour l'Europe, l'Asie et l'Amérique latine. Aucune étape n'est annoncée en France pour l'instant.</p>",
        "<p><strong>The APP (Association of Pickleball Players)</strong> runs one of the major professional circuits, the APP Tour, with its US Open stops, events in Australia and a collegiate series. It is moving into Europe: it partnered with the European Pickleball Federation for the European Pickleball Open and launched the TOP Pickleball Tour for Europe, Asia and Latin America in 2026. No stop in France has been announced yet.</p>",
        "<p><strong>La APP (Association of Pickleball Players)</strong> organiza uno de los grandes circuitos profesionales, el APP Tour, con sus etapas Open en Estados Unidos, torneos en Australia y un circuito universitario. Se abre a Europa: se asoció con la Federación Europea de Pickleball para el European Pickleball Open y lanzó en 2026 el TOP Pickleball Tour para Europa, Asia y Latinoamérica. Por ahora no hay ninguna etapa anunciada en Francia.</p>")
    note = tr(lang, f'Calendrier mis à jour le {int(v[2])} {MOIS[int(v[1]) - 1]} {v[0]} d\'après <a href="{SOURCE}" target="_blank" rel="noopener">le calendrier officiel de l\'APP</a>, qui fait foi (dates et lieux peuvent changer). Les tournois passés disparaissent automatiquement.',
              f'Calendar updated {MOIS[int(v[1]) - 1]} {int(v[2])}, {v[0]} from <a href="{SOURCE}" target="_blank" rel="noopener">the official APP calendar</a>, which takes precedence (dates and venues may change).',
              f'Calendario actualizado el {int(v[2])} {MOIS[int(v[1]) - 1]} {v[0]} según <a href="{SOURCE}" target="_blank" rel="noopener">el calendario oficial de la APP</a>, que es la referencia (fechas y sedes pueden cambiar).')
    h = tr(lang, "Le calendrier du circuit pro APP", "The APP pro tour calendar", "El calendario del circuito profesional APP")
    th = tr(lang, "<th>Dates</th><th>Tournoi</th><th>Lieu</th>", "<th>Dates</th><th>Event</th><th>Venue</th>", "<th>Fechas</th><th>Torneo</th><th>Lugar</th>")
    tab = f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>' if rows else tr(lang, "<p>Pas de tournoi APP annoncé pour le moment.</p>", "<p>No APP event announced right now.</p>", "<p>Ningún torneo APP anunciado por ahora.</p>")
    return f'<section id="app"><h2>{h}</h2>{intro}{tab}<p class="note">{note}</p></section>'


def app_lien(lang):
    """Encart sur les pages tournois : renvoie vers le calendrier des pros."""
    href = {"fr": "/pickleball-dans-le-monde/#app", "en": "/en/pickleball-around-the-world/#app", "es": "/es/pickleball-en-el-mundo/#app"}[lang]
    return (f'<a class="quizlink" href="{href}" onclick="window.pbj&&pbj(\'clic_app\',\'encart\')"><b>{tr(lang, "Et chez les pros ?", "What about the pros?", "¿Y los profesionales?")}</b> '
            f'{tr(lang, "Le calendrier du circuit international APP, mis à jour sur Pickleball du Jour →", "The APP international tour calendar, kept up to date on Pickleball du Jour →", "El calendario del circuito internacional APP, actualizado en Pickleball du Jour →")}</a>')


def share_bar(lang, path, title, top=False):
    """Boutons de partage : WhatsApp, Facebook, copier le lien (+ partage natif du téléphone)."""
    from urllib.parse import quote
    u = SITE + path
    lab = {"fr": ("Partager", "Copier le lien", "Lien copié"), "en": ("Share", "Copy link", "Link copied"), "es": ("Compartir", "Copiar enlace", "Enlace copiado")}[lang]
    wa = "https://wa.me/?text=" + quote(f"{title} {u}")
    fb = "https://www.facebook.com/sharer/sharer.php?u=" + quote(u)
    ico = {"wa": '<path d="M20.5 3.5A11 11 0 0 0 3.1 17.1L2 22l5-1.1A11 11 0 0 0 20.5 3.5zM12 20.1a8.1 8.1 0 0 1-4.2-1.2l-.3-.2-3 .7.7-2.9-.2-.3A8.1 8.1 0 1 1 12 20.1zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.6 6.6 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/>',
           "fb": '<path d="M14 8V6.5c0-.7.5-1 1-1h2V2h-3a4 4 0 0 0-4 4v2H8v3.5h2V22h4V11.5h2.7L17 8z"/>',
           "ln": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'}
    return (f'<div class="share{" top" if top else ""}" data-u="{esc(u)}" data-t="{esc(title)}"><b>{lab[0]}</b>'
            f'<a class="sh wa" href="{esc(wa)}" target="_blank" rel="noopener" aria-label="WhatsApp" onclick="window.pbj&&pbj(\'partage\',\'whatsapp\')"><svg viewBox="0 0 24 24" aria-hidden="true">{ico["wa"]}</svg></a>'
            f'<a class="sh fb" href="{esc(fb)}" target="_blank" rel="noopener" aria-label="Facebook" onclick="window.pbj&&pbj(\'partage\',\'facebook\')"><svg viewBox="0 0 24 24" aria-hidden="true">{ico["fb"]}</svg></a>'
            f'<button class="sh ln" type="button" aria-label="{lab[1]}" data-ok="{lab[2]}"><svg viewBox="0 0 24 24" aria-hidden="true">{ico["ln"]}</svg></button><span class="shmsg" aria-live="polite"></span></div>'
            "<script>(()=>{const d=document.currentScript.previousElementSibling,b=d.querySelector('.ln'),m=d.querySelector('.shmsg');"
            "b.addEventListener('click',async()=>{const u=d.dataset.u;try{if(navigator.share&&matchMedia('(pointer:coarse)').matches){await navigator.share({title:d.dataset.t,url:u});window.pbj&&pbj('partage','natif');return}}catch(e){return}"
            "try{await navigator.clipboard.writeText(u);m.textContent=b.dataset.ok;setTimeout(()=>m.textContent='',2500);window.pbj&&pbj('partage','lien')}catch(e){prompt('',u)}})})()</script>")


PARCOURS = [0, 1, 2, 3, 4, 6]  # le pickleball c'est quoi → règles → terrain → débuter → raquette → où jouer


def parcours_nav(lang, lst, gi, pre):
    if gi not in PARCOURS:
        return ""
    k = PARCOURS.index(gi)
    lab = {"fr": ("Page précédente", "Page suivante", "Découvrir le pickleball"), "en": ("Previous", "Next", "Discover pickleball"), "es": ("Anterior", "Siguiente", "Descubrir el pickleball")}[lang]
    a = lst[PARCOURS[k - 1]] if k > 0 else None
    b = lst[PARCOURS[k + 1]] if k + 1 < len(PARCOURS) else None
    cell = lambda x, lb, cls: (f'<a class="pn {cls}" href="{pre}/{x["slug"]}/"><span>{lb}</span><b>{esc(x["h1"])}</b></a>' if x else '<span class="pn empty"></span>')
    return f'<nav class="parcours" aria-label="{lab[2]}"><p class="pk">{lab[2]} · {k + 1}/{len(PARCOURS)}</p><div class="pnrow">{cell(a, lab[0], "prev")}{cell(b, lab[1], "next")}</div></nav>'


TIPCAT = {x[0]: x[1] for x in TFR}
NEXT_T = {"fr": "À lire ensuite", "en": "Read next", "es": "Para leer después"}


def rel_cards(lang, items, avoid=None):
    """items : [(href, photo_key, kicker, title, desc)] → 3 cartes avec photo, comme sur l'accueil."""
    # jamais deux fois la même photo dans le bloc (ni celle de la page) : on pioche une autre photo du site
    pool = [c[0] for c in CREDITS if c[0] != "hero"]
    used, fixed = ({avoid} if avoid else set()), []
    for n, (h, k, kk, ti, de) in enumerate(items):
        if k in used:
            k = next((x for x in pool[(n * 5 + len(ti)) % len(pool):] + pool if x not in used), k)
        used.add(k)
        fixed.append((h, k, kk, ti, de))
    items = fixed
    cards = "".join(f'<a class="card ph" href="{h}" onclick="window.pbj&&pbj(\'clic_suite\',\'{esc(h)}\')"><img class="cimg" style="object-position:{POS.get(k, "50% 35%")}" src="/img/photos/{k}-900.jpg" alt="" loading="lazy" width="900" height="600"><span class="k">{esc(kk)}</span><h3>{esc(ti)}</h3><p>{esc(de)}</p></a>' for h, k, kk, ti, de in items)
    return f'<section class="suite"><h2>{NEXT_T[lang]}</h2><div class="grid">{cards}</div></section>'


def short(s, n=110):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"


def tip_pages(lang, tips, other):
    t = T[lang]
    pre = PRE[lang]
    base = f"{pre}/{t['tips']}/"
    alt_base = "/conseils/" if lang == "en" else "/en/tips/"
    paths = []
    for i, tip in enumerate(tips):
        slug, cat, title, summary, body, drill = tip[:6]
        tdate = tip[6] if len(tip) > 6 else LAUNCH.isoformat()
        fkey = slug if lang == "fr" else other[i][0]
        png = f"/img/scenes/{fkey}-{lang}.png"
        if lang == "es" and not os.path.exists(os.path.join(ROOT, "static", png.lstrip("/"))):
            png = f"/img/scenes/{fkey}-en.png"
        has_png = os.path.exists(os.path.join(ROOT, "static", png.lstrip("/")))
        path = f"{base}{slug}/"
        alt = f"{alt_base}{other[i][1] if lang == 'es' else other[i][0]}/"
        cr, crld = crumbs(lang, [(t["tips_t"], base), (title, None)])
        tk = TIP_IMG.get(TIPCAT.get(fkey, ""))
        tipfig = f'<figure class="ghero tph"><img src="/img/photos/{tk}-900.jpg" alt="{esc(photo_alt(tk, lang))}" width="900" height="600" style="object-position:{POS.get(tk, "50% 40%")}"></figure>' if tk else ""
        fk = lambda j: tips[j][0] if lang == "fr" else other[j][0]
        same = [j for j in range(len(tips)) if j != i and TIPCAT.get(fk(j)) == TIPCAT.get(fkey)]
        near = [j for k in range(1, len(tips)) for j in ((i + k) % len(tips), (i - k) % len(tips)) if j != i]
        pick = []
        for j in same + near:
            if j not in pick:
                pick.append(j)
            if len(pick) == 3:
                break
        suite = rel_cards(lang, [(f"{base}{tips[j][0]}/", TIP_IMG.get(TIPCAT.get(fk(j), ""), "double"), tips[j][1], tips[j][2], short(tips[j][3])) for j in pick], avoid=tk)
        prev_l = f'<a href="{base}{tips[i-1][0]}/">← {esc(tips[i-1][2])}</a>' if i > 0 else ""
        next_l = f'<a href="{base}{tips[(i+1)%len(tips)][0]}/">{esc(tips[(i+1)%len(tips)][2])} →</a>'
        art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": summary, "inLanguage": lang, "articleSection": cat,
               "datePublished": tdate, "dateModified": TODAY.isoformat(), "author": AUTHOR, "publisher": {"@type": "Organization", "name": "Pickleball du Jour", "url": SITE}}
        b = f'''<div class="wrap page">{cr}<div class="read">
<h1>{esc(title)}</h1>
{tipfig}<div class="answer"><strong>{t["short"]}</strong>{esc(summary)}</div>
<figure class="scene">{scenes.svg(fkey, lang, cat, title)}<figcaption>{scenes.LEGEND.get(lang, scenes.LEGEND["en"]) if scenes.INDEX.get(fkey, -1) not in scenes.SPECIAL else ""}</figcaption></figure>
{share_bar(lang, path, title, True)}
{body}
<div class="drill"><b>{t["try"]}{" :" if lang=="fr" else ":"}</b> {esc(drill)}</div>
<p class="meta byline">{t["tip_n"]}{i+1} · {esc(cat)} · {t["by"]}</p>
{quizlink(lang)}
{suite}
<section class="suite">{continuer_band(lang)}</section>
{share_bar(lang, path, title)}
{programme("conseil") if lang == "fr" else ""}
{signup(lang, "conseil")}
<p style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap">{prev_l}{next_l}</p>
</div></div>'''
        if has_png:
            art["image"] = SITE + png
        write(path, layout(lang, path, f"{title} · {t['tip_n']}{i+1}", summary, b, alt, [art, crld], "article", png if has_png else OG_IMG[lang]))
        paths.append(path)
    cats = sorted({x[1] for x in tips})
    chips = '<a class="on" href="#" data-c="">' + tr(lang, "Tous", "All", "Todos") + "</a>" + "".join(f'<a href="#" data-c="{esc(c)}">{esc(c)}</a>' for c in cats)
    cards = "".join(f'<a class="card" data-c="{esc(x[1])}" href="{base}{x[0]}/"><span class="k">{t["tip_n"]}{i+1} · {esc(x[1])}</span><h3>{esc(x[2])}</h3><p>{esc(x[3])}</p></a>' for i, x in enumerate(tips))
    h1 = tr(lang, "Tous les conseils de pickleball", "All pickleball tips", "Todos los consejos de pickleball")
    intro = tr(lang, "Un nouveau conseil chaque jour, à essayer dès votre prochaine partie. Filtrez par thème.", "A new tip every day, ready for your next game. Filter by topic.", "Un consejo nuevo cada día, listo para tu próximo partido. Filtra por tema.")
    cr, crld = crumbs(lang, [(t["tips_t"], None)])
    b = f'''<div class="wrap page">{cr}<h1>{h1}</h1><p>{intro}</p>{testlink(lang, "conseils") if lang != "fr" else ""}<div class="chips" id="chips">{chips}</div><div class="grid" id="tips">{cards}</div></div>
<script>{{const ch=document.getElementById('chips');ch.addEventListener('click',e=>{{const a=e.target.closest('a');if(!a)return;e.preventDefault();ch.querySelectorAll('a').forEach(x=>x.classList.toggle('on',x===a));const c=a.dataset.c;document.querySelectorAll('#tips .card').forEach(k=>k.style.display=!c||k.dataset.c===c?'':'none')}})}}</script>'''
    write(base, layout(lang, base, h1 + " · Pickleball du Jour", intro, b, alt_base, [crld]))
    paths.append(base)
    return paths


AVIS_SCORE_JS = f"""<script>{{fetch('{STATS_API}/avis/publics').then(r=>{{if(!r.ok)throw 0;return r.json()}}).then(d=>{{const a=d.avis||[];if(a.length<3)return;const m=a.reduce((x,y)=>x+y.note,0)/a.length;const e=document.getElementById('hav-m');if(e)e.textContent=m.toFixed(1).replace('.',',')+'/5, '+a.length+' avis de joueurs';const st=document.getElementById('hav-st');if(st){{st.innerHTML='<i style="width:'+(m/5*100).toFixed(0)+'%">★★★★★</i>★★★★★';st.hidden=false}}}}).catch(()=>{{}})}}</script>"""
HERO_AVIS = f'''<a class="heroavis" id="hav" href="/avis/" hidden onclick="window.pbj&&pbj('clic_avis','accueil-haut')"><span class="hst" id="hav-s" aria-hidden="true"></span><span id="hav-m"></span><span class="hl">Voir →</span></a>
<script>{{fetch('{STATS_API}/avis/publics').then(r=>{{if(!r.ok)throw 0;return r.json()}}).then(d=>{{const a=d.avis||[];if(!a.length)return;const m=a.reduce((x,y)=>x+y.note,0)/a.length,f=Math.round(m);
document.getElementById('hav-s').innerHTML='★'.repeat(f)+'<i>'+'★'.repeat(5-f)+'</i>';document.getElementById('hav-m').textContent=m.toFixed(1).replace('.',',')+'/5 · '+a.length+' avis de joueurs';
const E=document.getElementById('hav');E.setAttribute('aria-label','Note moyenne '+m.toFixed(1).replace('.',',')+' sur 5, '+a.length+' avis de joueurs. Lire les avis');E.hidden=false}}).catch(()=>{{}})}}</script>
'''


# Photos d'illustration (Pexels, licence Pexels : usage libre ; auteurs crédités sur la page « Crédits photos »)
CREDITS = [  # (fichier, auteur, id Pexels, légende fr, en, es)
 ("hero", "HONG SON", 32975182, "Joueuse en extension pour reprendre une balle", "Player stretching to reach a ball", "Jugadora estirándose para llegar a la pelota"),
 ("quoi", "Sergio Contreras Arcos", 20823430, "Joueuse souriante, raquette et balle en main", "Smiling player with paddle and ball", "Jugadora sonriente con pala y pelota"),
 ("regles", "HONG SON", 32975185, "Jeune joueur en fente basse", "Young player lunging low", "Joven jugador en zancada baja"),
 ("terrain", "Frank Schrader", 29821186, "Terrains de pickleball vus du ciel", "Pickleball courts seen from above", "Pistas de pickleball vistas desde arriba"),
 ("coup-droit", "Jessie Kiermayr", 35775691, "Joueuse frappant un coup droit", "Player hitting a forehand", "Jugadora golpeando una derecha"),
 ("raquette", "Mason Tuttle", 17299530, "Raquette posée contre le filet", "Paddle resting against the net", "Pala apoyada en la red"),
 ("padel", "Sanket Mishra", 34618471, "Joueur en position d'attente", "Player in ready position", "Jugador en posición de espera"),
 ("filet", "Jessie Kiermayr", 35775728, "Joueurs qui se serrent la main au filet", "Players shaking hands at the net", "Jugadores dándose la mano en la red"),
 ("double", "Keith Cassill", 37661179, "Match de double en extérieur", "Outdoor doubles match", "Partido de dobles en exterior"),
 ("boutique", "Kadir Avşar", 36513707, "Raquettes, balles et casquettes de pickleball", "Pickleball paddles, balls and caps", "Palas, pelotas y gorras de pickleball"),
 ("prof", "Anh Lee", 29439346, "Joueuse en salle, revers à deux mains", "Indoor player, two-handed backhand", "Jugadora en pista cubierta, revés a dos manos"),
 ("monde", "K", 37143606, "Terrains de pickleball à Philadelphie", "Pickleball courts in Philadelphia", "Pistas de pickleball en Filadelfia"),
 ("lexique", "Mason Tuttle", 17299528, "Raquette et balle sur un terrain bleu", "Paddle and ball on a blue court", "Pala y pelota en una pista azul"),
 ("soiree", "Jessie Kiermayr", 35688546, "Match en soirée sous les lumières", "Evening match under the lights", "Partido nocturno bajo las luces"),
 ("strategie", "Jessie Kiermayr", 35688558, "Partenaires de double qui se parlent au filet", "Doubles partners talking at the net", "Compañeros de dobles hablando en la red"),
 ("volee", "Anh Lee", 29439336, "Joueur en pleine volée au filet", "Player hitting a volley at the net", "Jugador haciendo una volea en la red"),
 ("frappe", "Anh Lee", 29439366, "Joueur concentré au moment de la frappe", "Focused player at the moment of contact", "Jugador concentrado en el golpe"),
 ("echauffement", "Gunel Huseynova", 39602995, "Joueuse qui lace ses chaussures avant de jouer", "Player lacing her shoes before playing", "Jugadora atándose las zapatillas antes de jugar"),
 ("materiel", "AnnRoth 20", 37968668, "Raquettes, balles et gourdes", "Paddles, balls and water bottles", "Palas, pelotas y botellas de agua"),
 ("competition", "Thanh Long Bùi", 29665447, "Joueuse sur un court de tournoi", "Player on a tournament court", "Jugadora en una pista de torneo"),
 ("service", "Thanh Long Bùi", 29665452, "Joueuse qui lance la balle pour servir", "Player tossing the ball to serve", "Jugadora lanzando la pelota para sacar"),
 ("retour", "Rodrigo Ortega", 30864598, "Joueur prêt à retourner la balle", "Player ready to return the ball", "Jugador listo para devolver la pelota"),
 ("soleil", "Frank Schrader", 29820785, "Filet et ombres sur un terrain au soleil", "Net shadows on a sunny court", "Red y sombras en una pista soleada"),
 ("sourire", "Jessie Kiermayr", 35775730, "Joueur souriant et détendu sur le terrain", "Smiling, relaxed player on court", "Jugador sonriente y relajado en la pista"),
]
# Photo d'illustration de chaque conseil, selon sa catégorie (catégories du fichier français)
TIP_IMG = {"Stratégie": "strategie", "Technique": "volee", "Double": "double", "Avancé": "frappe", "Règles": "regles", "Santé": "echauffement",
           "Matériel": "materiel", "Compétition": "competition", "Simple": "padel", "Service": "service", "Retour": "retour", "Extérieur": "soleil", "Mental": "sourire"}
CRED = {c[0]: c for c in CREDITS}
GUIDE_IMG = ["quoi", "regles", "terrain", "coup-droit", "raquette", "padel", "filet", "double", "boutique", "prof", "monde", "lexique"]
POS = {"regles": "50% 62%", "filet": "50% 42%", "double": "50% 45%", "boutique": "50% 70%", "padel": "50% 55%"}
POS.update({"volee": "50% 30%", "frappe": "50% 30%", "echauffement": "50% 55%", "materiel": "50% 50%", "competition": "50% 45%", "retour": "50% 40%", "soleil": "50% 50%", "sourire": "50% 30%", "service": "50% 40%", "strategie": "50% 50%"})
PHOTOS = {}
for _lst in (PFR, PEN, PES):
    for _k, _p in zip(GUIDE_IMG, _lst):
        PHOTOS[_p["slug"]] = _k


def photo_alt(k, lang):
    c = CRED[k]
    return c[{"fr": 3, "en": 4, "es": 5}[lang]]


CREDIT_PATH = {"fr": "/credits-photos/", "en": "/en/photo-credits/", "es": "/es/creditos-fotos/"}


def ville_pages():
    """Pages /ou-jouer-au-pickleball-<ville>/ générées depuis la carte (content/villes.py), avec carte centrée et « Autour de moi »."""
    import math, datetime as _dt
    from content.villes import VILLES, MIN_LIEUX
    from content.local_tourneys import LOCAL
    from mapview import points, map_html, club_id
    def km(a, b, c, d):
        return 6371 * 2 * math.asin(math.sqrt(math.sin(math.radians(c - a) / 2) ** 2 + math.cos(math.radians(a)) * math.cos(math.radians(c)) * math.sin(math.radians(d - b) / 2) ** 2))
    today = _dt.date.today().isoformat()
    def fr_jour(d):
        return T["fr"]["date_fmt"](_dt.date.fromisoformat(d)).rsplit(" ", 1)[0]
    out = []
    for slug, nom, a_v, la, lo, rayon, z, pub in VILLES:
        if pub > today:
            continue
        lieux = sorted(((km(la, lo, p["la"], p["lo"]), p) for p in points("fr") if p["k"] in ("c", "p") and "confirmer" not in (p.get("x") or "").lower()), key=lambda x: x[0])
        lieux = [(d, p) for d, p in lieux if d <= rayon]
        if len(lieux) < MIN_LIEUX:
            continue
        cours = [p for d, p in lieux if p["k"] == "p"]
        tours = [t for t in sorted(LOCAL) if t[0] >= today and t[0] <= (_dt.date.today() + _dt.timedelta(days=120)).isoformat() and km(la, lo, t[7], t[8]) <= max(rayon * 3, 60)]
        def li(d, p):
            dans = p["c"].startswith(nom)
            lieu = esc(p["c"]) if dans else f'{esc(p["c"])} · à {d:.0f} km'
            return (f'<li><a href="/carte/?club={p["i"]}"><b>{esc(p["n"])}</b></a> <span class="muted">· {lieu}{" · cours" if p["k"] == "p" else ""}</span>'
                    f'<br><span style="font-size:15px">{esc(p.get("x", ""))}</span></li>')
        lis = "".join(li(d, p) for d, p in lieux)
        tl = "".join(f'<li>{fr_jour(t[0])} : {esc(t[2])}, {esc(t[3])} ({esc(t[4])})</li>' for t in tours[:8])
        n = len(lieux)
        answer = (f"{n} lieux où jouer au pickleball dans un rayon de {rayon} km autour de {nom}, dont {len(cours)} qui annoncent des cours ou des séances encadrées. "
                  f"Le plus proche du centre : {lieux[0][1]['n']} ({lieux[0][1]['c']}).")
        faq = [(f"Où jouer au pickleball {a_v} ?", f"Pickleball du Jour recense {n} clubs et salles dans un rayon de {rayon} km. La carte ci-dessus les montre tous ; le bouton « Autour de moi » trie les plus proches de vous."),
               (f"Où prendre des cours de pickleball {a_v} ?", (f"{len(cours)} lieux annoncent des cours ou des séances encadrées, par exemple {', '.join(p['n'] for p in cours[:3])}." if cours else "Aucun lieu n'annonce encore de cours encadrés publiquement : demandez directement aux clubs de la liste, beaucoup proposent des séances découverte.")),
               ("Faut-il avoir sa raquette pour essayer ?", "Non. La plupart des clubs prêtent une raquette pour une séance découverte. Demandez-le au club avant de venir."),
               (f"Y a-t-il des tournois de pickleball près de {nom} ?", (f"Oui, {len(tours)} dans les quatre prochains mois, le prochain le {fr_jour(tours[0][0])} : {tours[0][2]}." if tours else "Aucun tournoi n'est annoncé dans les quatre prochains mois autour de la ville. L'agenda complet est sur la page des tournois."))]
        faqh = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>" for q, r in faq)
        path = f"/ou-jouer-au-pickleball-{slug}"
        body = f'''<div class="wrap page"><div class="read">
<p class="kicker">Où jouer</p>
<h1>Où jouer au pickleball {esc(a_v)} ?</h1>
<div class="answer"><strong>En bref</strong>{esc(answer)}</div>
</div>
{map_html("fr", STATS_API, (la, lo, z))}
<div class="read">
<h2>Les {n} clubs et salles autour de {esc(nom)}</h2>
<p class="muted">Classés du plus proche au plus éloigné du centre de {esc(nom)}, à vol d\'oiseau. Un clic ouvre la fiche sur la carte, et le bouton Autour de moi les montre depuis l\'endroit où vous êtes.</p>
<ul class="reglist" style="padding-left:18px">{lis}</ul>
<h2>Les prochains tournois autour de {esc(nom)}</h2>
{f'<ul>{tl}</ul>' if tl else '<p>Aucun tournoi annoncé dans les quatre prochains mois autour de la ville.</p>'}
<p><a href="/tournois-pickleball/#recherche">Tout l\'agenda des tournois</a></p>
<h2>Questions fréquentes</h2>
{faqh}
<p class="note">Votre club n'y est pas, ou une info est fausse ? <a href="/declarer-un-club/">Ajoutez-le ou corrigez sa fiche</a> en deux minutes. Liste établie à partir des pages des clubs, de la FFT et des communes, mise à jour le {fr_jour(today)}.</p>
{signup("fr", "ville")}
</div></div>'''
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}
        write(path + ".html", layout("fr", path, f"Pickleball {a_v} : {n} clubs, cours et tournois | Pickleball du Jour",
                           f"Où jouer au pickleball {a_v} : {n} clubs et salles sur la carte, {len(cours)} avec des cours, les prochains tournois et un bouton « Autour de moi ».", body, None, [ld]))
        redir_write(path, f"Où jouer au pickleball {a_v}")
        out.append(path)
    return out


def dep_slug(code):
    """Chemin de la page département /pickleball-<nom>-<code>/ si elle est publiée (au moins MIN_LIEUX lieux), sinon None."""
    import unicodedata
    from content.departements import DEPS, MIN_LIEUX
    from mapview import points
    code = str(code)
    if code not in DEPS or code == "75":  # Paris : la page ville couvre déjà la recherche
        return None
    global _DEPN
    try:
        _DEPN
    except NameError:
        _DEPN = {}
        for p in points("fr"):
            if p["k"] in ("c", "p") and "confirmer" not in (p.get("x") or "").lower():
                _DEPN[str(p["d"])] = _DEPN.get(str(p["d"]), 0) + 1
    if _DEPN.get(code, 0) < MIN_LIEUX:
        return None
    n = unicodedata.normalize("NFD", DEPS[code][0].lower()).encode("ascii", "ignore").decode()
    n = re.sub(r"[^a-z0-9]+", "-", n).strip("-")
    return f"/pickleball-{n}-{code.lower()}"


def departement_pages():
    """Pages « Pickleball dans le <département> » : tous les lieux du département, carte centrée, tournois, villes. (11/12/2026)"""
    import datetime as _dt
    from content.departements import DEPS
    from content.villes import VILLES
    from content.local_tourneys import LOCAL
    from mapview import points, map_html
    today = _dt.date.today().isoformat()
    fr_jour = lambda d: T["fr"]["date_fmt"](_dt.date.fromisoformat(d)).rsplit(" ", 1)[0]
    pts = [p for p in points("fr") if p["k"] in ("c", "p") and "confirmer" not in (p.get("x") or "").lower()]
    out = []
    for code, (nom, prep) in DEPS.items():
        path = dep_slug(code)
        if not path:
            continue
        lieux = sorted((p for p in pts if str(p["d"]) == code), key=lambda p: (p["c"].lower(), p["n"].lower()))
        n = len(lieux)
        cours = [p for p in lieux if p["k"] == "p"]
        villes_n = len({p["c"] for p in lieux})
        la = sum(p["la"] for p in lieux) / n
        lo = sum(p["lo"] for p in lieux) / n
        tours = [t for t in sorted(LOCAL) if t[0] >= today and str(t[4]) == code][:8]
        vil = [(v[0], v[1]) for v in VILLES if v[7] <= today and any(str(p["d"]) == code and abs(p["la"] - v[3]) < 0.25 and abs(p["lo"] - v[4]) < 0.35 for p in lieux)]
        lis = "".join(f'<li><a href="/fiche/{p["i"]}"><b>{esc(p["n"])}</b></a> <span class="muted">· {esc(p["c"])}{" · cours" if p["k"] == "p" else ""}</span>'
                      f'{f"<br><span style=font-size:15px>{esc(p.get(chr(120), chr(32)))}</span>" if p.get("x") else ""}</li>' for p in lieux)
        tl = "".join(f'<li>{fr_jour(t[0])} : {esc(t[2])}, {esc(t[3])}</li>' for t in tours)
        vl = " · ".join(f'<a href="/ou-jouer-au-pickleball-{s}">Pickleball à {esc(nv)}</a>' for s, nv in vil)
        top = sorted({p["c"] for p in lieux}, key=lambda c: -sum(1 for q in lieux if q["c"] == c))[:3]
        answer = (f"{n} lieux où jouer au pickleball {prep} ({code}), répartis dans {villes_n} communes"
                  f"{', dont ' + str(len(cours)) + ' qui annoncent des cours' if cours else ''}. On en trouve notamment à {', '.join(top)}.")
        faq = [(f"Où jouer au pickleball {prep} ?", f"Pickleball du Jour recense {n} clubs et salles {prep}, de {lieux[0]['c']} à {lieux[-1]['c']}. Chaque lieu a sa fiche avec l'itinéraire et, quand le club les publie, ses coordonnées."),
               (f"Où prendre des cours de pickleball {prep} ?", (f"{len(cours)} lieux annoncent des cours ou des séances encadrées, par exemple {', '.join(p['n'] for p in cours[:3])}." if cours else "Aucun lieu n'annonce encore de cours encadrés publiquement. La plupart des clubs de la liste proposent pourtant des séances découverte : demandez-leur directement.")),
               (f"Y a-t-il des tournois de pickleball {prep} ?", (f"Oui, {len(tours)} à venir, le prochain le {fr_jour(tours[0][0])} : {tours[0][2]}." if tours else "Aucun tournoi n'est annoncé pour l'instant dans le département. L'agenda complet, avec les départements voisins, est sur la page des tournois.")),
               ("Faut-il une licence pour jouer ?", "Pas pour une séance découverte : le club prête souvent la raquette. Pour les tournois homologués, il faut une licence FFT (pickleball ou multi-raquettes).")]
        faqh = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>" for q, r in faq)
        cr, crld = crumbs("fr", [("Carte", "/carte/"), (f"Pickleball {prep}", None)])
        body = f'''<div class="wrap page">{cr}<div class="read">
<p class="kicker">Où jouer · {esc(nom)} ({esc(code)})</p>
<h1>Pickleball {esc(prep)} : {n} clubs et lieux où jouer</h1>
<div class="answer"><strong>En bref</strong>{esc(answer)}</div>
</div>
{map_html("fr", STATS_API, (round(la, 4), round(lo, 4), 9))}
<div class="read">
<h2>Les {n} clubs et salles {esc(prep)}</h2>
<p class="muted">Classés par commune. Un clic ouvre la fiche du lieu : itinéraire, contact quand le club l\'a publié, clubs voisins.</p>
<ul class="reglist" style="padding-left:18px">{lis}</ul>
{f"<p><b>Guides par ville :</b> {vl}</p>" if vl else ""}
<h2>Les prochains tournois {esc(prep)}</h2>
{f"<ul>{tl}</ul>" if tl else "<p>Aucun tournoi annoncé pour l\'instant dans le département.</p>"}
<p><a href="/tournois-pickleball/#recherche">Tout l\'agenda des tournois</a></p>
<h2>Questions fréquentes</h2>
{faqh}
<p class="note">Votre club n\'y est pas, ou une info est fausse ? <a href="/declarer-un-club/">Ajoutez-le ou corrigez sa fiche</a> en deux minutes. Vous organisez un tournoi ? <a href="/declarer-un-tournoi/">Annoncez-le gratuitement</a>. Liste mise à jour le {fr_jour(today)}.</p>
{signup("fr", "departement")}
</div></div>'''
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}
        write(path + ".html", layout("fr", path, f"Pickleball {prep} ({code}) : {n} clubs, cours et tournois | Pickleball du Jour",
                           f"Où jouer au pickleball {prep} : {n} clubs et salles dans {villes_n} communes, {len(cours)} avec des cours, les prochains tournois et la carte.", body, None, [crld, ld]))
        redir_write(path, f"Pickleball {prep} ({code})")
        out.append(path)
    return out


def _carnet_v(name):
    import hashlib
    return hashlib.md5(open(os.path.join(ROOT, "static", name), "rb").read()).hexdigest()[:8]


CARNET_JS = '<script src="/carnet.js?v=' + _carnet_v("carnet.js") + '" defer></script>'



def barometre_page():
    """Baromètre du pickleball français : chiffres officiels sourcés + données collectées par Pickleball du Jour (carte)."""
    from mapview import points
    from content.barometre import OFFICIELS, DEP_REGION
    from content.departements import DEPS
    from collections import Counter
    P = {}
    for q in points("fr"):
        if q.get("i"):
            P[q["i"]] = q
    P = list(P.values())
    today = TODAY.isoformat()
    fr = [q for q in P if q.get("y") == "FR"]
    lieux = [q for q in fr if q["k"] in ("c", "p")]
    conf = [q for q in lieux if "confirmer" not in (q.get("x") or "").lower()]
    tours = sorted([q for q in fr if q["k"] == "t" and (q.get("e") or "") >= today], key=lambda q: q.get("s") or "")
    reg = Counter(DEP_REGION.get(str(q.get("d")), "Non classé") for q in lieux)
    dep = Counter(str(q.get("d")) for q in lieux if q.get("d"))
    cat = Counter((q.get("l") or "Autre") for q in tours)
    mois = Counter((q.get("s") or "")[:7] for q in tours)
    etr = Counter(q.get("y") for q in P if q.get("y") != "FR" and q["k"] in ("c", "p"))
    snap = {"mois": today[:7], "date": today, "lieux_fr": len(lieux), "lieux_confirmes": len(conf), "tournois_a_venir": len(tours), "departements": len(dep), "regions": len([r for r in reg if r != "Non classé"])}
    hp = os.path.join(ROOT, "content", "barometre_historique.json")
    try:
        H = json.load(open(hp, encoding="utf-8"))
    except Exception:
        H = []
    if not H or H[-1]["mois"] != snap["mois"]:
        H.append(snap)
    else:
        H[-1] = snap
    with open(hp, "w", encoding="utf-8") as _f:
        json.dump(H, _f, ensure_ascii=False, indent=1)
    def bars(rows, lab=lambda k: k):
        m = max([n for _, n in rows] or [1])
        return '<div class="bbars">' + "".join(f'<div class="bb"><span class="bk">{esc(lab(k))}</span><span class="bt"><i style="width:{n / m * 100:.1f}%"></i></span><b>{n}</b></div>' for k, n in rows) + "</div>"
    MO = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    mlab = lambda k: f"{MO[int(k[5:7]) - 1]} {k[:4]}" if len(k) == 7 else k
    off = "".join(f'<div class="bcard"><b>{esc(o["chiffre"])}</b><p>{esc(o["texte"])}</p><small><span class="bnat">{esc(o["nature"])}</span> {esc(o["source"])}. <a href="{esc(o["url"])}" rel="noopener" target="_blank">Source</a></small></div>' for o in OFFICIELS)
    hist = "".join(f'<tr><td>{mlab(h["mois"])}</td><td class="r">{h["lieux_fr"]}</td><td class="r">{h["lieux_confirmes"]}</td><td class="r">{h["departements"]}</td><td class="r">{h["tournois_a_venir"]}</td></tr>' for h in reversed(H))
    css = """<style>.baro .bkpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:18px 0}.baro .bkpis div,.baro .bcard{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px}
.baro .bkpis b,.baro .bcard>b{display:block;font:800 30px Archivo,Inter,sans-serif;color:var(--court)}.baro .bkpis span{color:var(--soft);font-size:15px}.baro .bgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.baro .bcard p{margin:6px 0}.baro .bcard small{color:var(--soft)}.bnat{display:inline-block;font-weight:700;font-size:12px;background:var(--tint);border-radius:999px;padding:1px 8px;margin-right:4px}
.bbars{margin:12px 0}.bb{display:grid;grid-template-columns:minmax(120px,210px) 1fr 44px;gap:10px;align-items:center;margin:6px 0;font-size:15px}.bt{height:12px;background:var(--tint);border-radius:999px;overflow:hidden}.bt i{display:block;height:100%;background:var(--court);border-radius:999px}.bb b{text-align:right}
.baro table{width:100%;border-collapse:collapse}.baro td,.baro th{padding:8px;border-bottom:1px solid var(--line);text-align:left}.baro .r{text-align:right}
@media(max-width:560px){.bb{grid-template-columns:1fr 44px}.bb .bt{grid-column:1/-1;grid-row:2}}</style>"""
    path = "/barometre-pickleball-france/"
    cr, crld = crumbs("fr", [("Baromètre du pickleball français", None)])
    body = f"""{css}<div class="wrap page baro">{cr}<div class="read">
<p class="kicker">Baromètre · mis à jour le {TODAY.strftime("%d/%m/%Y")}</p>
<h1>Le baromètre du pickleball français</h1>
<p class="lead">Où en est le pickleball en France ? Les chiffres officiels, avec leur source, et ce que nous observons sur la carte de Pickleball du Jour, mise à jour chaque jour.</p>
<h2>Les chiffres officiels</h2>
<p class="note">Chiffres publiés par la fédération ou par des études, avec leur date. Nous ne les modifions pas.</p>
<div class="bgrid">{off}</div>
<h2>Ce que nous observons</h2>
<p class="note">Données collectées par Pickleball du Jour : clubs, cours et tournois référencés sur <a href="/carte/">notre carte</a>. Elles ne sont pas exhaustives et ne remplacent pas les chiffres fédéraux.</p>
<div class="bkpis"><div><b>{len(lieux)}</b><span>lieux de pratique référencés en France</span></div><div><b>{len(conf)}</b><span>dont pratique du pickleball confirmée</span></div><div><b>{len(dep)}</b><span>départements représentés</span></div><div><b>{len(tours)}</b><span>tournois à venir référencés</span></div></div>
<h3>Lieux de pratique par région</h3>
{bars(sorted(((r, n) for r, n in reg.items()), key=lambda x: -x[1]))}
<h3>Les 10 départements les plus équipés</h3>
{bars(dep.most_common(10), lambda d: f"{DEPS[d][0]} ({d})" if d in DEPS else d)}
<h3>Tournois à venir</h3>
{bars(sorted(mois.items()), mlab) if mois else '<p>Aucun tournoi à venir référencé pour l’instant.</p>'}
{('<p>Par catégorie : ' + ", ".join(f"{esc(k)} : {n}" for k, n in cat.most_common()) + '. <a href="/tournois-pickleball/">Voir le calendrier</a>.</p>') if cat else ''}
{('<h3>Chez nos voisins</h3><p>Nous référençons aussi ' + ", ".join(f"{n} lieux en {dict(BE='Belgique', CH='Suisse', LU='Luxembourg').get(k, k)}" for k, n in etr.most_common()) + ".</p>") if etr else ''}
<h2>Historique</h2>
<p class="note">Un relevé par mois, à partir de décembre 2026.</p>
<div class="scroll"><table><thead><tr><th>Mois</th><th class="r">Lieux référencés</th><th class="r">Confirmés</th><th class="r">Départements</th><th class="r">Tournois à venir</th></tr></thead><tbody>{hist}</tbody></table></div>
<h2>Méthode</h2>
<ul><li><b>Chiffres officiels</b> : repris tels que publiés, avec leur source et leur date. Une estimation fédérale reste une estimation.</li>
<li><b>Données Pickleball du Jour</b> : lieux, cours et tournois de notre carte, déclarés par les clubs ou trouvés sur leurs sites, la FFT et les offices de tourisme. Un lieu « confirmé » a une source qui mentionne le pickleball ; les autres sont à vérifier.</li>
<li>Les variations d'un mois à l'autre reflètent aussi notre travail de recensement, pas seulement l'essor du sport.</li>
<li>Une erreur ou un club manquant ? <a href="/declarer-un-club/">Déclarez-le</a>.</li></ul>
</div></div>"""
    ld = {"@context": "https://schema.org", "@type": "Dataset", "name": "Baromètre du pickleball français", "description": "Lieux de pratique, tournois et chiffres officiels du pickleball en France, mis à jour chaque jour.",
          "url": SITE + path, "creator": {"@type": "Organization", "name": "Pickleball du Jour"}, "dateModified": today, "spatialCoverage": "France", "isAccessibleForFree": True}
    write(path, layout("fr", path, "Baromètre du pickleball en France : chiffres 2026 | PDJ", "Combien de clubs et de tournois de pickleball en France ? Chiffres officiels de la FFT et données de la carte Pickleball du Jour, par région et par département.", body, None, [crld, ld]))
    return path


# LOT-A — fonction à insérer dans build.py, juste après barometre_page()
# (ancre : la ligne « def carnet_page(): » ; insérer avant, en gardant deux
# lignes vides entre les fonctions, comme dans le reste du fichier).
#
# Modèle suivi : barometre_page() (page de données FR, CSS en ligne via les
# variables du site) et carnet_page() (crumbs, write, layout).
# Charte : variables CSS du site (--card, --line, --ink, --soft, --court,
# --deep, --ball) — aucun code couleur en dur, aucun nouveau fichier CSS.
# La barre du bas n'est pas touchée (gérée par layout()).


def classements_page():
    """Classements FFT pickleball : top 10 des 6 tableaux Seniors, édition en cours.

    Données : content/classements.py, généré par tools/import_classements.py
    depuis les PDF officiels FFT. Rang, nom, prénom, ligue, club, nombre de
    tournois et points — jamais de numéro de licence (décision du 20/12/2026).
    """
    from content.classements import TABLEAUX, EDITION, PAGE_SOURCE, SOURCE_NOM
    path = "/classements/"
    cr, crld = crumbs("fr", [("Classements FFT", None)])

    def fmt(n):
        return f"{n:,}".replace(",", " ")

    chips = "".join(
        f'<a class="cl-chip" href="#{t["cle"]}">{esc(t["label"])}</a>'
        for t in TABLEAUX)
    cartes = ""
    for t in TABLEAUX:
        lignes = ""
        for j in t["top"]:
            lignes += (f'<tr><td class="cl-rang">{j["rang"]}</td>'
                       f'<td><b>{esc(j["prenom"])} {esc(j["nom"])}</b>'
                       f'<span class="cl-sub">{esc(j["club"])} · {esc(j["ligue"])} · '
                       f'{j["tournois"]} tournoi{"s" if j["tournois"] > 1 else ""}</span></td>'
                       f'<td class="r cl-pts">{fmt(j["points"])}</td></tr>')
        cartes += f"""<section class="cl-card" id="{t['cle']}">
<h2>{esc(t['label'])}</h2>
<p class="note">{t['total']} joueurs classés dans ce tableau.</p>
<div class="scroll"><table><thead><tr><th>Rang</th><th>Joueur</th><th class="r">Points</th></tr></thead>
<tbody>{lignes}</tbody></table></div>
<p><a href="{t['pdf']}" rel="noopener" target="_blank">Le classement complet (PDF officiel FFT) →</a></p>
</section>"""
    body = f"""<style>
.cl-chips{{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}}
.cl-chip{{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:7px 13px;color:var(--ink);text-decoration:none;font-size:14px;font-weight:600}}
.cl-chip:hover{{border-color:var(--court)}}
.cl-card{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;margin:16px 0}}
.cl-card h2{{margin-top:0}}
.cl-rang{{font-weight:800;color:var(--court);width:38px}}
.cl-sub{{display:block;color:var(--soft);font-size:13.5px}}
.cl-pts{{font-weight:700}}
</style>
<div class="wrap page">{cr}
<p class="kicker">Compétition · classement national FFT</p>
<h1>Classements FFT pickleball</h1>
<p class="lead">Les meilleurs joueurs de France, d'après le classement officiel de la Fédération Française de Tennis. Édition {esc(EDITION)} : les 10 meilleurs résultats de chaque joueur sur les 12 derniers mois.</p>
<div class="cl-chips">{chips}</div>
{cartes}
<p class="note">Source : {esc(SOURCE_NOM)} — <a href="{PAGE_SOURCE}" rel="noopener" target="_blank">page officielle des classements</a>. Le classement est republié par la FFT chaque trimestre ; seul le classement officiel fait foi. Et vous, combien vaudrait votre prochain tournoi ? Estimez vos points dans <a href="/mon-carnet/#simulateur">le Carnet</a>.</p>
</div>"""
    ld = {"@context": "https://schema.org", "@type": "Dataset",
          "name": "Classements FFT pickleball",
          "description": "Top 10 des tableaux Seniors du classement national FFT de pickleball, édition " + EDITION + ".",
          "url": SITE + path,
          "creator": {"@type": "Organization", "name": "Fédération Française de Tennis"},
          "isAccessibleForFree": True}
    write(path, layout("fr", path,
                       "Classements FFT pickleball : les meilleurs joueurs de France | PDJ",
                       "Le classement national FFT de pickleball : top 10 des tableaux Seniors (simple, double, mixte), édition " + EDITION + ". Source officielle FFT.",
                       body, None, [crld, ld]))
    return path


def carnet_page():
    from content.materiel import RAQUETTES
    rq = json.dumps([{"id": r["id"], "n": f'{r["marque"]} {r["modele"]}'} for r in RAQUETTES], ensure_ascii=False)
    path = "/mon-carnet/"
    cr, crld = crumbs("fr", [("Mon carnet", None)])
    body = f"""<link rel="stylesheet" href="/carnet.css?v={_carnet_v('carnet.css')}"><div class="wrap page"><div class="ck">{cr}
<p class="kicker">Mon espace · gratuit, sans inscription</p>
<h1>Mon Carnet Pickleball</h1>
<p class="lead">Notez une partie en 30 secondes. Le carnet suit vos résultats, vos partenaires et vos adversaires, repère ce qui revient dans vos défaites et vous oriente vers le bon conseil. Tout reste sur votre téléphone, sans compte.</p>
<ul class="ck-pitch" aria-label="En bref"><li><span aria-hidden="true">⏱️</span>30 s par partie</li><li><span aria-hidden="true">📈</span>Vos stats</li><li><span aria-hidden="true">🏅</span>Badges</li><li><span aria-hidden="true">🔒</span>Sans compte</li></ul>
<style>
.sim{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;margin:16px 0}}
.sim h2{{margin:0 0 6px}}
.sim .champ{{margin:12px 0}}
.sim .champ label{{display:block;font-weight:600;margin-bottom:6px}}
.sim .champ select{{width:100%;box-sizing:border-box;padding:11px 12px;border:1px solid var(--line);border-radius:10px;font:15px inherit;background:var(--card);color:var(--ink)}}
#sim-resultat{{margin-top:16px;background:var(--deep);color:#fff;border-radius:14px;padding:18px}}
#sim-resultat .sim-pts{{font-size:34px;font-weight:800;margin:0 0 8px;color:var(--ball)}}
#sim-resultat .sim-cond{{font-size:13.5px;line-height:1.6;margin:0;color:#dbe4f0}}
#sim-resultat .sim-ko{{font-size:16px;margin:0 0 8px}}
</style>
<section class="sim" id="simulateur">
<h2>Combien vaut ton prochain tournoi&nbsp;?</h2>
<p class="lead" style="margin:0">Choisissez la catégorie du tournoi, votre niveau de tableau et la place que vous visez : voici les points FFT que ce résultat vous rapporterait, d'après le barème officiel 2026-2027.</p>
<div class="champ">
  <label for="sim-age">Votre catégorie d'âge</label>
  <select id="sim-age">
    <option value="seniors" selected>Seniors (+19 ans)</option>
    <option value="+50">+50 ans (barème FFT en attente)</option>
    <option value="u18">U18 (barème FFT en attente)</option>
    <option value="u14">U14 (barème FFT en attente)</option>
  </select>
</div>
<div class="champ">
  <label for="sim-niveau">Niveau de votre tableau</label>
  <select id="sim-niveau">
    <option value="3.0">3.0</option>
    <option value="4.0" selected>4.0</option>
    <option value="5.0">5.0</option>
  </select>
</div>
<div class="champ">
  <label for="sim-categorie">Catégorie du tournoi</label>
  <select id="sim-categorie">
    <option value="K25">K25</option>
    <option value="K100" selected>K100</option>
    <option value="K250">K250</option>
    <option value="K500">K500</option>
    <option value="K1000">K1000</option>
  </select>
</div>
<div class="champ">
  <label for="sim-taille">Taille du tableau (joueurs en simple, paires en double)</label>
  <select id="sim-taille">
    <option value="9-16" selected>9 à 16</option>
    <option value="5-8">5 à 8 (barème FFT en attente)</option>
    <option value="17+">17 et plus (barème FFT en attente)</option>
  </select>
</div>
<div class="champ">
  <label for="sim-place">Votre place finale visée</label>
  <select id="sim-place">
    <option value="1" selected>Vainqueur</option>
    <option value="2">Finaliste (2e)</option>
    <option value="3">3e</option>
    <option value="4">4e</option>
    <option value="5-8">5e à 8e</option>
    <option value="9-12">9e à 12e</option>
    <option value="13-16">13e à 16e</option>
  </select>
</div>
<div id="sim-resultat" aria-live="polite"></div>
<p class="note" style="margin:14px 0 0">Un tournoi en vue ? <a href="/tournois-pickleball/">Voir le calendrier des tournois en France</a> — et où vous situent les meilleurs ? <a href="/classements/">Les classements FFT</a>.</p>
<p style="margin:14px 0 0;line-height:1.65"><strong>Et les K, au fait ?</strong> K25, K100, K250, K500, K1000 : le chiffre indique les points que remporte le vainqueur du tableau 5.0 — 100 points pour un K100, 1 000 pour un K1000. Plus le K est élevé, plus le tournoi compte. Le K25 est l'exception : un seul tableau pour tous les niveaux (sauf les 5.0), et 5 points pour le vainqueur — c'est la porte d'entrée des tournois homologués. Le K100, c'est le tournoi de club classique ; les K250 et K500 sont attribués par la FFT en nombre limité chaque saison, et le K1000 est réservé à ses grands rendez-vous.</p>
<p style="margin:14px 0 0;line-height:1.65"><strong>Pourquoi le niveau commence à 3.0 ?</strong> C'est le tableau d'entrée officiel de la FFT (3.0, 4.0, 5.0) : si vous débutez, c'est en 3.0 que vous jouerez vos premiers tournois, et le K25 est ouvert à tous les niveaux sauf 5.0. Et les autres classements ? La FFT n'en publie que six — simple, double et double mixte, messieurs et dames — qui regroupent toutes les catégories d'âge, avec une équivalence pour les +50 ans. Ce sont ceux que vous trouverez sur <a href="/classements/">notre page Classements</a>. Dès que la FFT publiera le barème complet (+50, jeunes, autres tailles de tableau), le simulateur l'intégrera : nous avons demandé le guide officiel à la fédération.</p>
</section>
<div id="carnet"><p class="note">Chargement du carnet…</p></div>
<noscript><p>Le carnet a besoin de JavaScript.</p></noscript>
</div></div><script>window.PBJ_RQ={rq};</script>{CARNET_JS}<script src="/carnet-app.js?v={_carnet_v('carnet-app.js')}" defer></script>
<script src="/simulateur.js?v=1" defer></script>"""
    ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Mon Carnet Pickleball", "applicationCategory": "SportsApplication", "operatingSystem": "Web",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "url": SITE + path}
    write(path, layout("fr", path, "Mon Carnet Pickleball : parties, objectifs, équipement | PDJ", "Carnet de pickleball gratuit et sans inscription : notez vos parties en 30 secondes, suivez votre progression, votre équipement et vos favoris.", body, None, [crld, ld]))
    return path


# ====================== Rubrique Matériel (phase 1, 15/12/2026) ======================
MAT_CSS = """<style>
.mat .qz{max-width:680px}.mat .qopt{font-size:16px}
.mgrid{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));margin:16px 0}
.mcard{display:flex;flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;color:var(--ink);text-decoration:none}
.mcard:hover{border-color:var(--court)}
.mcard .mimg{display:block;aspect-ratio:1/1;margin:-6px -6px 4px;border-radius:12px;overflow:hidden;background:#fff}.mcard .mimg img{width:100%;height:100%;max-height:none;object-fit:contain;display:block}
.mgal{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;max-width:760px;margin:18px 0 6px;padding-bottom:4px}.mgal a{flex:0 0 calc(25% - 8px);scroll-snap-align:start}.mgal img{width:100%;height:auto;aspect-ratio:1/1;object-fit:contain;background:#fff;border:1px solid var(--line);border-radius:12px;display:block}.mcred{font-size:12px;color:var(--soft);margin:0 0 14px}
@media(max-width:640px){.mgal a{flex:0 0 72%}}
.mcard .k{font-size:13px;font-weight:700;color:var(--court)}.mcard b{font:800 19px Archivo,Inter,sans-serif}
.mprix{font:800 22px Archivo,Inter,sans-serif}.mdispo{font-size:13px;font-weight:700;border-radius:999px;padding:2px 10px;display:inline-block;width:max-content}
.mdispo.epuise{background:#fde8e1;color:#9a3412}.mdispo.stock{background:#e3f4e8;color:#166534}
.mtags{display:flex;flex-wrap:wrap;gap:6px}.mtags span{font-size:13px;border:1px solid var(--line);border-radius:999px;padding:2px 10px}
.mpart{border:2px solid var(--line);border-radius:18px;padding:20px;margin:22px 0}
.mdisc{font-size:13px;color:var(--soft)}
.mscore{font:800 15px Inter,sans-serif;color:var(--court)}
.mwhy{margin:6px 0 0;padding-left:18px;font-size:15px}.mwhy li{margin:3px 0}
.mcmp{overflow-x:auto}.mcmp table{min-width:560px}.mcmp th:first-child{position:sticky;left:0;background:var(--tint)}
.mpick{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.mpick label{border:2px solid var(--line);border-radius:999px;padding:6px 12px;cursor:pointer;font-size:15px}
.mpick input{margin-right:6px}.mpick label:has(input:checked){border-color:var(--court);background:var(--tint)}
</style>"""


def mat_data():
    from content.materiel import RAQUETTES, PARTENAIRE, lien_partenaire, NIVEAU_LIB, ORIENT_LIB, DISPO_LIB
    return RAQUETTES, PARTENAIRE, lien_partenaire, NIVEAU_LIB, ORIENT_LIB, DISPO_LIB


def mat_euro(x):
    return ("%.2f" % x).replace(".", ",").replace(",00", "") + " €" if x is not None else "non communiqué"


def mat_disclosure():
    _, P, *_ = mat_data()
    rem = ("" if P["remuneration"] is None else f" {P['remuneration']}")
    return (f'<p class="mdisc">Transparence : {esc(P["nom"])} est partenaire commercial de Pickleball du Jour. Les liens vers sa boutique sont des liens partenaires, '
            f'signalés comme tels, et le code {esc(P["code"])} y est appliqué automatiquement ({esc(P["code_avantage"])}).{esc(rem)} '
            f'Si Pickleball du Jour est rémunéré sur certaines ventes, cela ne change rien à nos recommandations : elles sont calculées à partir de vos réponses et des caractéristiques publiées par les fabricants. '
            f'Pickle Master n\'est pas la seule boutique : <a href="/boutique-pickleball/">voir toutes les boutiques</a>. <a href="/materiel/methode/">Notre méthode</a>.</p>')


def mat_btn(r, where):
    _, P, lien, *_ = mat_data()
    lab = "Être prévenu du retour en stock chez Pickle Master" if r["dispo"] == "epuise" else "Découvrir chez Pickle Master"
    return (f'<a class="btn" href="{lien(r["handle"])}" rel="sponsored noopener" target="_blank" '
            f'onclick="window.pbj&&pbj(\'clic_partenaire\',\'pm-{r["id"]}-{where}\')">{lab}</a>')


def mat_card(r):
    R, P, lien, NL, OL, DL = mat_data()
    tags = "".join(f"<span>{esc(OL[o])}</span>" for o in r["orientation"])
    im = r.get("images") or []
    thumb = f'<span class="mimg"><img src="{esc(im[0][0])}&amp;width=480" alt="{esc(im[0][1])}" loading="lazy" width="480" height="480"></span>' if im else ""
    return (f'<a class="mcard" href="/materiel/raquettes/{r["id"]}/">{thumb}<span class="k">{esc(r["marque"])} · {esc(", ".join(NL[n] for n in r["niveaux"]))}</span>'
            f'<b>{esc(r["modele"])}</b><span class="mprix">{mat_euro(r["prix"])}</span>'
            f'<span class="mdispo {r["dispo"]}">{esc(DL[r["dispo"]])} au {r["verif"][8:10]}/{r["verif"][5:7]}</span><span class="mtags">{tags}</span></a>')


def mat_json():
    R, P, lien, NL, OL, DL = mat_data()
    keep = ["id", "marque", "modele", "type", "prix", "dispo", "poids_g", "epaisseur_mm", "epaisseur_note", "longueur_cm", "largeur_cm", "forme", "manche_cm", "grip_cm",
            "surface", "noyau", "homologation", "niveaux", "orientation", "forts", "limites", "verif", "images"]
    out = []
    for r in R:
        d = {k: r[k] for k in keep}
        d["lien"] = lien(r["handle"])
        out.append(d)
    return json.dumps({"r": out, "nl": NL, "ol": OL, "dl": {k or "": v for k, v in DL.items()}}, ensure_ascii=False)


MAT_GUIDES = [
    ("raquette-homologuee", "Raquette homologuée : quand est-ce obligatoire ?",
     "Une raquette « homologuée » figure sur la liste de USA Pickleball. Les tournois USA Pickleball l'exigent ; en France, vérifiez le règlement du tournoi, et choisissez une raquette homologuée si vous visez la compétition : c'est la seule qui passe partout.",
     """<h2>Ce que veut dire « homologuée »</h2>
<p>USA Pickleball, l'organisme qui écrit les règles du jeu, teste les raquettes et publie la liste de celles qui respectent ses normes. Une raquette « homologuée » (en anglais <i>USA Pickleball Approved</i>) figure sur cette liste avec la mention « Pass ». Elle porte en général le logo sur le manche ou sur l'emballage.</p>
<h2>Les normes à respecter</h2>
<ul><li>Longueur et largeur additionnées, protège-tranche et capuchon compris : 60,96 cm (24 pouces) au maximum.</li>
<li>Longueur : 43,18 cm (17 pouces) au maximum.</li>
<li>Pas de limite d'épaisseur ni de poids.</li>
<li>Une surface sans trou, fissure, délaminage ni relief qui donnerait un effet excessif à la balle.</li></ul>
<h2>Quand est-ce obligatoire ?</h2>
<p>Dans les tournois USA Pickleball, le joueur doit vérifier que sa raquette est sur la liste ; sinon il doit en changer. En France, le règlement sportif de la FFT que nous avons consulté impose des <b>balles</b> homologuées USA Pickleball mais ne dit rien des raquettes. Certains organisateurs l'exigent quand même : lisez le règlement de votre tournoi.</p>
<p>Notre conseil : si vous pensez faire des tournois, prenez une raquette homologuée. Elle ne coûte pas plus cher (la Joysent Horizon S1, homologuée, est à 39 €) et vous évite une mauvaise surprise le jour J.</p>
<h2>Comment vérifier ?</h2>
<p>Cherchez la marque et le modèle exact sur la liste en ligne de USA Pickleball. Dans notre <a href="/materiel/comparer/">comparateur</a>, la ligne « Homologation » indique pour chaque raquette si elle figure sur la liste, et depuis quand.</p>
<p class="note">Sources : règles officielles USA Pickleball, section 2 (2.E « Paddle Specifications » et 2.F « USA Pickleball-Approved Paddle List ») ; règlements sportifs pickleball de la FFT, article 287 (balles). Consultés le 15/12/2026.</p>""",
     [("Une raquette non homologuée est-elle de moins bonne qualité ?", "Pas forcément. L'homologation coûte cher aux fabricants, et certaines raquettes de loisir ne sont jamais testées. Elle ne pose un problème que dans les tournois qui exigent la liste."),
      ("Ma raquette peut-elle perdre son homologation ?", "Oui, si la surface est abîmée (fissure, délaminage) ou si vous la modifiez au point de sortir des normes. Le modèle reste sur la liste, mais votre raquette n'est plus conforme."),
      ("Les balles aussi doivent-elles être homologuées ?", "En tournoi FFT, oui : le règlement impose des balles homologuées par USA Pickleball, fournies par l'organisation.")]),
    ("poids-raquette-pickleball", "Quel poids de raquette de pickleball choisir ?",
     "Pour la plupart des joueurs, une raquette de 210 à 235 g est le bon compromis. Plus légère, vous gagnez en vitesse de main au filet ; plus lourde, en puissance et en stabilité, au prix d'un bras plus vite fatigué.",
     """<h2>Il n'y a pas de poids officiel</h2>
<p>Les règles ne fixent aucun poids. Les fabricants et les boutiques classent les raquettes en trois familles, avec des limites qui varient d'une source à l'autre :</p>
<ul><li><b>Légère</b> : moins de 207 à 220 g environ (7,3 à 7,75 onces).</li>
<li><b>Intermédiaire</b> : de 207–220 g à 230–235 g environ.</li>
<li><b>Lourde</b> : au-delà de 235 g environ (8,3 onces).</li></ul>
<h2>Ce que change le poids</h2>
<p>Une raquette légère se manie plus vite : utile au filet en double, quand les échanges de volées s'accélèrent, et moins fatigante pour le coude et l'épaule. Une raquette lourde emmagasine plus d'énergie : la balle part plus fort avec le même geste, et la raquette bouge moins sur les frappes décentrées.</p>
<h2>Comment choisir</h2>
<ul><li>Vous débutez ou vous avez le coude ou l'épaule sensibles : restez autour de 220 g.</li>
<li>Vous venez du tennis avec une raquette plutôt lourde : une intermédiaire (225–235 g) vous semblera naturelle.</li>
<li>Vous jouez surtout en double, au filet : privilégiez la maniabilité, donc une légère ou une intermédiaire.</li></ul>
<p>Toutes les raquettes de notre catalogue partenaire sont entre 220 et 235 g : ce sont des intermédiaires. Le poids exact est indiqué sur chaque fiche.</p>
<h2>Ajuster sans racheter</h2>
<p>Un surgrip ajoute quelques grammes dans le manche. Une bande de plomb collée sur le cadre ajoute du poids là où vous la posez : en haut pour la puissance, sur les côtés pour la stabilité. Allez-y par petites touches, et vérifiez que votre raquette reste conforme si vous jouez en tournoi.</p>
<p class="note">Sources : règles officielles USA Pickleball, 2.E.4 (pas de restriction de poids) ; guides de poids publiés par les fabricants et boutiques spécialisées (Paddletek, Tennis Warehouse, JustPaddles), dont les seuils diffèrent. Consultés le 15/12/2026.</p>""",
     [("Une raquette lourde fait-elle mal au bras ?", "Elle fatigue plus vite le bras, surtout sur de longues séances. Si vous ressentez une douleur, essayez d'abord plus léger et vérifiez votre prise : un grip trop serré est une cause fréquente."),
      ("Le poids indiqué est-il exact ?", "Les fabricants donnent une fourchette (par exemple 225 à 235 g) : deux raquettes du même modèle peuvent différer de quelques grammes.")]),
    ("debuter-quel-materiel-quel-budget", "Débuter au pickleball : quel matériel et quel budget ?",
     "Pour commencer, il vous faut une raquette, quelques balles et des chaussures de sport à semelle adaptée. Comptez 40 à 70 € pour une personne, ou moins de 90 € pour équiper deux joueurs avec un pack.",
     """<h2>La raquette</h2>
<p>Pour débuter, prenez une raquette tolérante, autour de 220 g, en fibre de verre ou en carbone d'entrée de gamme. Inutile de dépenser plus de 60 € pour vos premiers mois. Dans le catalogue partenaire (prix relevés le 15/12/2026) : la Joysent Horizon S1, fibre de verre et homologuée, à 39 € ; l'Arcus S1, carbone, à 59 €.</p>
<h2>À deux ? Le pack</h2>
<p>Les packs regroupent deux raquettes, des balles et un sac. Le Pack Découverte Joysent (fibre de verre) est à 69 € mais ses raquettes ne sont pas homologuées ; le Pack carbone Joysent (deux Arcus S1 homologuées) est à 89 €.</p>
<h2>Les balles</h2>
<p>Les balles d'extérieur ont environ 40 petits trous et sont plus dures ; celles d'intérieur ont de plus gros trous (souvent 26) et sont plus légères. Prenez celles qui correspondent au terrain où vous jouez. Exemples chez Pickle Master : un lot de 3 balles d'extérieur à 12,90 €, un lot de 12 balles d'intérieur à 32,90 €. Beaucoup de clubs prêtent des balles pour les premières séances.</p>
<h2>Les chaussures</h2>
<p>Pas besoin de chaussures spéciales : des chaussures de tennis (en extérieur) ou de salle (en intérieur), qui tiennent bien la cheville sur les déplacements latéraux. Évitez les chaussures de course, faites pour avancer droit.</p>
<h2>Et avant d'acheter ?</h2>
<p>Essayez ! De nombreux clubs prêtent des raquettes pour une séance découverte. <a href="/carte/">Trouvez un club près de chez vous</a>, puis faites <a href="/materiel/trouver-ma-raquette/">le sélecteur</a> pour savoir quoi chercher.</p>
<p class="note">Sources : fiches produits et prix publiés par Pickle Master, relevés le 15/12/2026 ; règlement sportif FFT (balles homologuées en tournoi).</p>""",
     [("Puis-je jouer avec une raquette de padel ?", "Non : la raquette de padel est percée et plus épaisse, et elle n'est pas faite pour la balle de pickleball. Prenez une vraie raquette de pickleball, même d'entrée de gamme."),
      ("Faut-il une licence pour jouer ?", "Pas pour jouer en loisir. La licence FFT n'est demandée que pour les compétitions homologuées et selon le fonctionnement de chaque club.")]),
    ("entretenir-changer-raquette", "Entretenir sa raquette et savoir quand la changer",
     "Nettoyez la surface après le jeu, rangez la raquette à l'abri de la chaleur et changez le grip quand il glisse. Changez de raquette seulement si la surface est lisse et usée, fissurée, ou si le noyau sonne creux.",
     """<h2>Entretenir sa raquette</h2>
<ul><li><b>La surface</b> : essuyez-la avec un chiffon légèrement humide après le jeu. Sur une surface carbone texturée, une gomme de nettoyage retire les traces de balle qui réduisent l'effet (Pickle Master en vend une à 19,90 €).</li>
<li><b>La chaleur</b> : ne laissez pas votre raquette dans une voiture au soleil. La chaleur peut abîmer la colle et le noyau.</li>
<li><b>Le grip</b> : quand il devient lisse ou humide, posez un surgrip par-dessus. C'est le moyen le moins cher de retrouver une bonne prise.</li>
<li><b>Le rangement</b> : une housse protège le cadre et la surface des chocs.</li></ul>
<h2>Les vrais signes qu'il faut changer</h2>
<ul><li>La surface est devenue lisse : la balle n'accroche plus et vous perdez de l'effet.</li>
<li>Une fissure, une bosse ou un décollement (délaminage) apparaît sur la surface. En tournoi, une telle raquette n'est d'ailleurs plus conforme aux règles.</li>
<li>Le noyau sonne creux ou « mort » à certains endroits, ou une zone renvoie la balle nettement plus fort que le reste.</li>
<li>Votre jeu a changé et la raquette ne vous convient plus (par exemple, vous passez à la compétition et elle n'est pas homologuée).</li></ul>
<h2>Les mauvaises raisons</h2>
<p>Une nouvelle couleur, un nouveau modèle ou une mauvaise série de matchs ne sont pas des raisons de changer. Avant de racheter, essayez un nouveau surgrip ou ajustez le poids : c'est souvent suffisant. Si vous hésitez, notez vos sensations dans <a href="/mon-carnet/">Mon Carnet Pickleball</a> : il garde la date d'achat et votre satisfaction.</p>
<p class="note">Sources : règles officielles USA Pickleball, 2.E.2 (surface sans délaminage, fissure ni indentation). Prix relevé chez Pickle Master le 15/12/2026.</p>""",
     [("Combien de temps dure une raquette ?", "Cela dépend surtout du nombre d'heures de jeu et du soin qu'on lui apporte. Plutôt que de suivre une durée fixe, surveillez les signes d'usure de la surface et du noyau."),
      ("Peut-on réparer une raquette fissurée ?", "Non, pas de façon fiable : une fissure fragilise la structure et rend la raquette non conforme en tournoi.")]),
    ("carbone-ou-fibre-de-verre", "Raquette de pickleball : carbone ou fibre de verre ?",
     "Fibre de verre pour débuter à petit prix et en douceur, carbone pour gagner en contrôle et en effet dès que vous jouez chaque semaine.",
     """<h2>Ce que change la surface</h2>
<p>La surface est la couche qui touche la balle. La fibre de verre est plus souple : la balle reste un peu plus longtemps sur la raquette et repart avec de la vitesse sans gros effort. Le carbone est plus rigide : la balle part plus nette, ce qui aide à placer les dinks et les volées au centimètre, et une surface carbone texturée accroche mieux la balle pour donner de l'effet.</p>
<h2>Fibre de verre : pour qui ?</h2>
<p>Pour vos premières parties, et si vous jouez quelques fois par mois. Elle pardonne les balles mal centrées et coûte moins cher. Exemple dans le catalogue partenaire : la Joysent Horizon S1, en fibre de verre, à 39 € (prix relevé le 15/12/2026).</p>
<h2>Carbone : pour qui ?</h2>
<p>Dès que vous jouez chaque semaine et que vous cherchez à placer la balle plutôt qu'à la frapper fort. Les modèles carbone d'entrée de gamme sont devenus abordables : la Joysent Arcus S1 (carbone T300) est à 59 €, la Halo X5 (carbone T700 texturé, 16 mm) à 64,90 €.</p>
<h2>Et le reste ?</h2>
<p>La surface ne fait pas tout : l'épaisseur du noyau compte autant pour le contrôle (voir <a href="/materiel/guides/epaisseur-raquette-13-14-16-mm/">13, 14 ou 16 mm</a>), et la forme et la longueur du manche changent la maniabilité. Pour un avis adapté à votre jeu, <a href="/materiel/trouver-ma-raquette/">répondez aux 7 questions du sélecteur</a>.</p>""",
     [("La fibre de verre est-elle interdite en tournoi ?", "Non. Le matériau n'est pas en cause : ce qui compte, c'est l'homologation de la raquette par USA Pickleball, exigée par certains tournois (voir notre guide sur la raquette homologuée). La Joysent Horizon S1, en fibre de verre, est homologuée."),
      ("Le carbone fait-il mal au bras ?", "Pas plus que la fibre de verre si la raquette a un noyau assez épais : un noyau de 16 mm absorbe davantage les vibrations. Les douleurs viennent surtout d'un geste trop crispé ou d'un grip mal adapté.")]),
    ("epaisseur-raquette-13-14-16-mm", "Raquette de 13, 14 ou 16 mm : quelles différences ?",
     "Un noyau de 16 mm donne plus de stabilité et de contrôle, un noyau de 13 ou 14 mm plus de vitesse de balle et de réactivité.",
     """<h2>Le noyau, c'est quoi ?</h2>
<p>Entre les deux surfaces se trouve le noyau, le plus souvent un nid d'abeille en polypropylène, parfois une mousse. Son épaisseur se mesure en millimètres et change la sensation à l'impact.</p>
<h2>16 mm : stabilité et contrôle</h2>
<p>Un noyau épais amortit davantage la balle : elle repart un peu moins vite mais de façon plus prévisible, ce qui aide aux dinks, aux resets et aux retours de smash. C'est le choix le plus courant pour progresser. Exemple : la Joysent Halo X5, 16 mm.</p>
<h2>13 à 14 mm : vitesse et réactivité</h2>
<p>Un noyau plus fin renvoie la balle plus vite, au prix d'un peu moins de tolérance. Les joueurs qui attaquent beaucoup l'apprécient. Exemples : Horizon S1 (environ 13 mm), Arcus S1 et Gearfoam Max (14 mm annoncés).</p>
<h2>Attention aux chiffres</h2>
<p>L'épaisseur annoncée par la marque et celle mesurée par USA Pickleball peuvent différer : 13,2 mm mesurés pour la Gearfoam Max annoncée à 14 mm, par exemple. Nos fiches indiquent les deux quand elles sont connues.</p>
<p>Pour trouver l'épaisseur adaptée à votre jeu, <a href="/materiel/trouver-ma-raquette/">faites le sélecteur</a>, ou comparez directement les modèles dans le <a href="/materiel/comparer/">comparateur</a>.</p>""",
     [("Quelle épaisseur pour débuter ?", "Une épaisseur entre 13 et 16 mm convient. Si vous hésitez, 16 mm est le choix le plus tolérant pour le contrôle, 13 mm le plus simple pour envoyer la balle loin sans forcer."),
      ("Une raquette plus épaisse est-elle plus lourde ?", "Pas forcément : le poids dépend surtout des matériaux de surface. Dans le catalogue partenaire, les modèles de 13 à 16 mm pèsent tous entre 220 et 240 g.")]),
]


def materiel_pages():
    R, P, lien, NL, OL, DL = mat_data()
    out = []
    rq = [r for r in R if r["type"] == "raquette"]
    kits = [r for r in R if r["type"] == "kit"]
    # ---- Page principale
    path = "/materiel/"
    cr, crld = crumbs("fr", [("Matériel", None)])
    par_niv = [("Pour débuter", "decouverte", "Tolérance, petit prix, et un kit pour se lancer à deux."),
               ("Pour les joueurs réguliers", "regulier", "Passer au carbone pour le contrôle et l'effet."),
               ("Pour la compétition", "competition", "Homologuées, stables, pour gagner les points serrés.")]
    sel = "".join(f'<h3>{esc(t)}</h3><p class="note">{esc(d)}</p><div class="mgrid">' + "".join(mat_card(r) for r in R if n in r["niveaux"]) + "</div>" for t, n, d in par_niv)
    gl = "".join(f'<a class="card" href="/materiel/guides/{s}/"><span class="k">Guide d\'achat</span><h3>{esc(t)}</h3><p>{esc(a)}</p></a>' for s, t, a, _b, _f in MAT_GUIDES)
    gl += '<a class="card" href="/choisir-raquette-pickleball/"><span class="k">Guide</span><h3>Comment choisir sa raquette de pickleball</h3><p>Poids, forme, prise en main : le guide complet.</p></a>'
    gl += '<a class="card" href="/debuter-au-pickleball/"><span class="k">Guide</span><h3>Débuter au pickleball</h3><p>Le matériel qu\'il faut vraiment pour votre première partie.</p></a>'
    autres = ("<ul><li><b>Balles, filets, sacs et chaussures :</b> la rubrique s'enrichit. En attendant, toutes les boutiques françaises sont sur <a href=\"/boutique-pickleball/\">la carte des boutiques</a>.</li>"
              "<li><b>Kits de découverte :</b> " + ", ".join(f'<a href="/materiel/raquettes/{k["id"]}/">{esc(k["modele"])}</a> ({mat_euro(k["prix"])})' for k in kits) + ".</li></ul>")
    body = f'''{MAT_CSS}<div class="wrap page mat">{cr}<div class="read">
<p class="kicker">Matériel</p>
<h1>Le matériel de pickleball : bien choisir sa raquette</h1>
<div class="answer"><strong>En bref</strong>Pour débuter, une raquette tolérante de 40 à 70 € suffit. Quand vous jouez chaque semaine, une surface carbone et un noyau de 16 mm vous donnent plus de contrôle. En compétition, vérifiez que la raquette est homologuée.</div>
<p>Pickleball du Jour vous conseille et vous oriente : nous ne vendons rien nous-mêmes. Les prix et disponibilités viennent des boutiques et sont vérifiés à la date indiquée sur chaque fiche.</p>
<p style="display:flex;gap:10px;flex-wrap:wrap;margin:18px 0"><a class="btn" href="/materiel/trouver-ma-raquette/" onclick="window.pbj&&pbj('materiel','cta_selecteur')">Trouver la raquette faite pour moi</a><a class="btn ghost" href="/materiel/comparer/">Comparer des raquettes</a></p>
<h2>Les raquettes, par type de joueur</h2>
{sel}
<h2>Les guides d'achat</h2>
<div class="cards">{gl}</div>
<h2>Balles, filets, sacs et kits</h2>
{autres}
<div class="mpart"><h2 style="margin-top:0">Notre partenaire : {esc(P["nom"])}</h2>
<p>{esc(P["description"])} Pickle Master offre le lot du jeu-concours de Noël et un avantage aux abonnés de la lettre du dimanche : {esc(P["code_avantage"])} avec le code {esc(P["code"])}.</p>
<p><a class="btn" href="{P["lien_code"]}" rel="sponsored noopener" target="_blank" onclick="window.pbj&&pbj('clic_partenaire','pm-materiel')">Découvrir Pickle Master</a></p>
{mat_disclosure()}</div>
<p class="note">Catalogue vérifié le {R[0]["verif"][8:10]}/{R[0]["verif"][5:7]}/{R[0]["verif"][:4]}. Vous êtes une marque ou une boutique et souhaitez voir vos raquettes ici ? <a href="/partenaires/">Contactez-nous</a>.</p>
{signup("fr", "materiel")}
</div></div>'''
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Matériel de pickleball", "url": SITE + path,
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/materiel/raquettes/{r['id']}/", "name": f"{r['marque']} {r['modele']}"} for i, r in enumerate(R)]}}
    write(path, layout("fr", path, "Matériel de pickleball : choisir sa raquette | Pickleball du Jour", "Quelle raquette de pickleball choisir ? Sélecteur en 7 questions, comparateur, fiches détaillées et guides d'achat, par niveau et par budget.", body, None, [crld, ld]))
    out.append(path)
    # ---- Fiches produits
    for r in R:
        p = f"/materiel/raquettes/{r['id']}/"
        cr, crld = crumbs("fr", [("Matériel", "/materiel/"), (f"{r['marque']} {r['modele']}", None)])
        def val(x, unit=""):
            return "non communiqué" if x is None else (f"{x[0]} à {x[1]}{unit}" if isinstance(x, tuple) else f"{str(x).replace('.', ',')}{unit}")
        rows = [("Prix relevé", mat_euro(r["prix"])), ("Disponibilité", f'{DL[r["dispo"]]} chez {P["nom"]} au {r["verif"][8:10]}/{r["verif"][5:7]}/{r["verif"][:4]}'),
                ("Poids", val(r["poids_g"], " g")), ("Épaisseur", val(r["epaisseur_mm"], " mm") + (f' ({r["epaisseur_note"]})' if r.get("epaisseur_note") else "")),
                ("Dimensions", "non communiquées" if r["longueur_cm"] is None else f'{val(r["longueur_cm"], " cm")} × {val(r["largeur_cm"], " cm")}'),
                ("Forme", val(r["forme"])), ("Longueur du manche", val(r["manche_cm"], " cm")), ("Circonférence du grip", val(r["grip_cm"], " cm")),
                ("Surface", val(r["surface"])), ("Noyau", val(r["noyau"])), ("Homologation", val(r["homologation"]))]
        tab = "<table>" + "".join(f"<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>" for a, b in rows) + "</table>"
        sim = sorted([x for x in R if x["id"] != r["id"] and set(x["niveaux"]) & set(r["niveaux"])], key=lambda x: (x["dispo"] == "epuise", abs(x["prix"] - r["prix"])))[:3]
        im = r.get("images") or []
        alts = [x for x in R if x["id"] != r["id"] and x["dispo"] != "epuise" and set(x["niveaux"]) & set(r["niveaux"])]
        alts.sort(key=lambda x: (-len(set(x["orientation"]) & set(r["orientation"])), abs(x["prix"] - r["prix"])))
        alth = ('<div class="qcard" style="margin:18px 0"><h2 style="margin-top:0">Épuisée : les alternatives disponibles</h2><p>Ce modèle n\'est pas disponible chez ' + esc(P["nom"]) + ' en ce moment. Voici les raquettes disponibles les plus proches, pour le même niveau de jeu.</p><div class="mgrid">' + "".join(mat_card(x) for x in alts[:3]) + '</div></div>') if r["dispo"] == "epuise" and alts else ""
        if not r.get("homologation", "").startswith("USA"):
            hom = [x for x in R if x["id"] != r["id"] and x["type"] == "raquette" and (x.get("homologation") or "").startswith("USA") and x["dispo"] != "epuise" and set(x["orientation"]) & set(r["orientation"])]
            hom.sort(key=lambda x: abs(x["prix"] - r["prix"]))
            alth += (f'<p class="note">Vous visez les tournois ? Cette raquette n\'est pas homologuée. L\'équivalent homologué le plus proche : <a href="/materiel/raquettes/{hom[0]["id"]}/">{esc(hom[0]["marque"] + " " + hom[0]["modele"])}</a> ({mat_euro(hom[0]["prix"])}).</p>') if hom else ""
        fresh = f'<p class="note" id="mfrais" data-verif="{r["verif"]}" hidden></p><script>(()=>{{const e=document.getElementById("mfrais"),d=Math.floor((Date.now()-Date.parse(e.dataset.verif))/864e5);if(d>30){{e.textContent="Prix et disponibilité relevés il y a "+d+" jours : vérifiez-les chez {P["nom"]} avant d\u2019acheter.";e.hidden=false}}}})()</script>'
        gal = ('<div class="mgal">' + "".join(f'<a href="{esc(u)}" target="_blank" rel="noopener"><img src="{esc(u)}&amp;width={900 if k == 0 else 360}" alt="{esc(a)}" loading="{"eager" if k == 0 else "lazy"}" width="{900 if k == 0 else 360}" height="{900 if k == 0 else 360}"></a>' for k, (u, a) in enumerate(im)) + f'</div><p class="mcred">Photos : {esc(P["nom"])}, reproduites avec son autorisation.</p>') if im else ""
        simh = '<div class="mgrid">' + "".join(mat_card(x) for x in sim) + "</div>" if sim else ""
        body = f'''{MAT_CSS}<div class="wrap page mat">{cr}<div class="read">
<p class="kicker">{esc(r["marque"])} · {esc(", ".join(NL[n] for n in r["niveaux"]))}</p>
<h1>{esc(r["marque"])} {esc(r["modele"])}</h1>
<p class="lead">{esc(r["description"])}</p>
{gal}
<p><span class="mprix">{mat_euro(r["prix"])}</span> <span class="mdispo {r["dispo"]}">{esc(DL[r["dispo"]])}</span></p>
{fresh}{alth}
<p style="display:flex;gap:10px;flex-wrap:wrap">{mat_btn(r, "fiche")}<a class="btn ghost" href="/materiel/comparer/?r={r["id"]}">Ajouter au comparateur</a><button class="btn ghost" type="button" data-carnet='{esc(json.dumps({"t": "raquette", "id": r["id"], "n": r["marque"] + " " + r["modele"], "u": p}, ensure_ascii=False))}'>♡ Ajouter à mon carnet</button></p>
<h2>Pour qui ?</h2><p>{esc(r["profil"])}</p>
<h2>Caractéristiques du fabricant</h2>
{tab}
<p class="note">Source : <a href="{r["source"]}" rel="sponsored noopener" target="_blank">fiche produit publiée par {esc(P["nom"])}</a>, consultée le {r["verif"][8:10]}/{r["verif"][5:7]}/{r["verif"][:4]}. Aucune donnée n'est ajoutée : ce qui n'est pas publié est noté « non communiqué ».</p>
<h2>L'avis de Pickleball du Jour</h2>
<p class="note">Analyse rédigée à partir des caractéristiques publiées. Ce n'est pas un test sur le terrain, et aucune note n'est attribuée.</p>
<h3>Points forts</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in r["forts"])}</ul>
<h3>Limites</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in r["limites"])}</ul>
<h3>Notre conseil</h3><p>{esc(r["conseil"])}</p>
<p style="display:flex;gap:10px;flex-wrap:wrap">{mat_btn(r, "fiche-bas")}<a class="btn ghost" href="/materiel/trouver-ma-raquette/">Est-ce la bonne pour moi ?</a></p>
{f"<h2>Raquettes similaires</h2>{simh}" if simh else ""}
{mat_disclosure()}
</div></div>{CARNET_JS}'''
        avail = {"epuise": "https://schema.org/OutOfStock", "stock": "https://schema.org/InStock", "commande": "https://schema.org/InStock"}.get(r["dispo"], "https://schema.org/LimitedAvailability")
        ld = {"@context": "https://schema.org", "@type": "Product", "name": f"{r['marque']} {r['modele']}", "brand": {"@type": "Brand", "name": r["marque"]},
              "description": r["description"], "category": "Raquette de pickleball" if r["type"] == "raquette" else "Kit de pickleball",
              "offers": {"@type": "Offer", "price": f"{r['prix']:.2f}", "priceCurrency": "EUR", "availability": avail, "url": r["source"],
                         "seller": {"@type": "Organization", "name": P["nom"]}, "priceValidUntil": "2027-01-31"}}
        if im:
            ld["image"] = [u for u, a in im]
        if r["poids_g"]:
            ld["weight"] = {"@type": "QuantitativeValue", "minValue": r["poids_g"][0], "maxValue": r["poids_g"][1], "unitCode": "GRM"}
        write(p, layout("fr", p, f"{r['marque']} {r['modele']} : avis, caractéristiques, prix"[:58] + " | PDJ", f"{r['marque']} {r['modele']} : {r['description']} Caractéristiques du fabricant, points forts, limites et prix relevé le {r['verif'][8:10]}/{r['verif'][5:7]}.", body, None, [crld, ld], "product", (im[0][0] + "&width=1200") if im else None))
        out.append(p)
    # ---- Méthode et indépendance
    path = "/materiel/methode/"
    cr, crld = crumbs("fr", [("Matériel", "/materiel/"), ("Notre méthode", None)])
    body = f"""{MAT_CSS}<div class="wrap page mat">{cr}<div class="read">
<p class="kicker">Confiance et transparence</p>
<h1>Comment nous recommandons le matériel</h1>
<p class="lead">Nos recommandations partent de votre jeu, pas de ce qui rapporte le plus. Voici exactement comment nous travaillons.</p>
<h2>D'où viennent les données</h2>
<p>Les caractéristiques des raquettes (poids, épaisseur, dimensions, surface, noyau) sont celles publiées par les fabricants et par la boutique, avec la source et la date de vérification sur chaque fiche. Quand une donnée n'est pas publiée, nous écrivons « non communiqué » : nous n'inventons rien. L'homologation est vérifiée sur la liste de USA Pickleball.</p>
<h2>Ce que nous ajoutons</h2>
<p>Les points forts, les limites et les conseils sont notre lecture de ces caractéristiques. Ce ne sont pas des tests sur le terrain, et nous ne donnons ni notes ni étoiles. Nous ne publions aucun avis client inventé.</p>
<h2>Comment le sélecteur choisit</h2>
<ul><li>Chaque raquette reçoit un indice sur 100, détaillé à l'écran : niveau (40), priorité de jeu (30), préférence de poids ou de stabilité (15), expérience sportive (15).</li>
<li>Le budget est un filtre strict, et le prix ne fait jamais monter une raquette dans le classement : à indice égal, la moins chère passe devant.</li>
<li>Les raquettes disponibles passent avant les raquettes épuisées. Une raquette non homologuée n'est jamais proposée pour la compétition.</li>
<li>Si rien ne convient, nous le disons, avec les critères à chercher ailleurs.</li></ul>
<h2>Notre partenaire</h2>
<p>{esc(P["nom"])} est le partenaire commercial de Pickleball du Jour pour le matériel. Ce partenariat n'est pas exclusif : nous listons aussi <a href="/boutique-pickleball/">les autres boutiques françaises</a>. Les liens vers {esc(P["nom"])} sont signalés comme liens partenaires et appliquent le code {esc(P["code"])} ({esc(P["code_avantage"])}). Si Pickleball du Jour est rémunéré sur certaines ventes, cette rémunération ne change ni l'indice du sélecteur ni nos conseils.</p>
<h2>Prix et disponibilité</h2>
<p>Les prix et la disponibilité sont relevés à la date indiquée sur chaque fiche. Ils peuvent changer : au-delà de 30 jours, la fiche vous invite à les vérifier sur la boutique avant d'acheter.</p>
<h2>Une erreur ?</h2>
<p>Un prix, une caractéristique ou une homologation incorrecte ? Écrivez-nous depuis la page <a href="/a-propos/">À propos</a> : nous corrigeons et nous mettons à jour la date de vérification.</p>
<p class="note">Mise à jour : 15/12/2026.</p>
<p><a class="btn" href="/materiel/trouver-ma-raquette/">Trouver la raquette faite pour moi</a></p>
</div></div>"""
    write(path, layout("fr", path, "Notre méthode de recommandation du matériel | PDJ", "Comment Pickleball du Jour recommande les raquettes : sources, indice du sélecteur, partenariat Pickle Master, prix et corrections.", body, None, [crld]))
    out.append(path)
    # ---- Catalogue pour la console (pas de secret, données publiques)
    os.makedirs(os.path.join(OUT, "admin"), exist_ok=True)
    with open(os.path.join(OUT, "admin", "materiel.json"), "w", encoding="utf-8") as _f:
        json.dump({"partenaire": {"nom": P["nom"], "code": P["code"], "avantage": P["code_avantage"], "remuneration": P.get("remuneration"), "exclusivite": P.get("exclusivite"), "visuels": P.get("droits_visuels")},
                   "produits": [{"id": r["id"], "modele": f'{r["marque"]} {r["modele"]}', "prix": mat_euro(r["prix"]), "dispo": DL[r["dispo"]], "homologation": "oui" if (r.get("homologation") or "").startswith("USA") else "non", "verif": r["verif"]} for r in R]}, _f, ensure_ascii=False)
    # ---- Sélecteur
    path = "/materiel/trouver-ma-raquette/"
    cr, crld = crumbs("fr", [("Matériel", "/materiel/"), ("Trouver ma raquette", None)])
    qs = [("niv", "Votre niveau", ["Je découvre le pickleball", "Je joue occasionnellement", "Je joue régulièrement", "Je participe à des compétitions"]),
          ("freq", "Votre fréquence de jeu", ["Quelques fois par an", "Une fois par semaine", "Plusieurs fois par semaine", "Pratique intensive"]),
          ("prio", "Votre priorité", ["Contrôle", "Puissance", "Précision", "Maniabilité", "Confort", "Polyvalence"]),
          ("exp", "Votre expérience sportive", ["Aucun sport de raquette", "Tennis", "Padel", "Badminton", "Tennis de table", "Autre"]),
          ("bud", "Votre budget", ["Moins de 50 €", "Entre 50 et 100 €", "Entre 100 et 150 €", "Entre 150 et 200 €", "Plus de 200 €"]),
          ("pref", "Vos préférences éventuelles", ["Raquette légère", "Raquette équilibrée", "Raquette apportant davantage de stabilité", "Sans préférence particulière"]),
          ("obj", "Votre objectif", ["Découvrir", "Jouer pour le plaisir", "Progresser techniquement", "Participer à des compétitions"])]
    qjson = json.dumps([{"k": k, "t": t, "o": o} for k, t, o in qs], ensure_ascii=False)
    _qcss = re.search(r'<style>.*?</style>', open(os.path.join(ROOT, 'static', 'quiz.html'), encoding='utf-8').read(), re.S).group(0)
    body = f'''{_qcss}{MAT_CSS}<div class="wrap page qz mat">{cr}
<p class="qkick">Sélecteur · 7 questions, 1 minute, sans inscription</p>
<h1>Trouvez la raquette faite pour vous</h1>
<div id="sel" aria-live="polite"><p class="qlead">Répondez à 7 questions : vous obtenez votre profil, les caractéristiques à chercher et jusqu'à trois raquettes qui y correspondent vraiment.</p>
<p><button class="btn" id="go">Commencer</button></p></div>
{mat_disclosure()}
<p class="note">Comment ça marche : chaque raquette du catalogue reçoit un indice de correspondance sur 100, détaillé point par point (niveau 40, priorité 30, préférence 15, expérience 15). Le budget est un filtre strict. Aucune raquette n'est mise en avant pour des raisons commerciales.</p>
</div>
<script>
(()=>{{const D={mat_json()},Q={qjson};const el=document.getElementById('sel');let i=0,A={{}};
const T=s=>s.replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
const eur=x=>x==null?'non communiqué':(Math.round(x*100)/100).toString().replace('.',',')+' €';
function step(){{const q=Q[i];el.innerHTML=`<p class="qstep">Question ${{i+1}} sur ${{Q.length}}</p><div class="qbar"><i style="width:${{(i/Q.length)*100}}%"></i></div><h2>${{q.t}}</h2><ul class="qopts">${{q.o.map((o,j)=>`<li><button class="qopt" data-j="${{j}}" aria-pressed="${{A[q.k]===j}}"><span class="qck">✓</span>${{T(o)}}</button></li>`).join('')}}</ul><div class="qnav">${{i?'<button class="qlink" id="bk">← Retour</button>':'<span></span>'}}</div>`;
el.querySelectorAll('.qopt').forEach(b=>b.onclick=()=>{{A[q.k]=+b.dataset.j;i++;if(i<Q.length)step();else res()}});const bk=document.getElementById('bk');if(bk)bk.onclick=()=>{{i--;step()}};el.querySelector('h2').focus&&el.scrollIntoView({{block:'start'}})}}
document.getElementById('go').onclick=()=>{{window.pbj&&pbj('selecteur','debut');step()}};
window.addEventListener('pagehide',()=>{{if(i>0&&i<Q.length&&window.pbj)pbj('selecteur','abandon_q'+(i+1))}});
function cible(){{if(A.niv===3||A.obj===3)return'competition';if(A.niv===2||A.freq>=2||A.obj===2)return'regulier';if(A.niv===1||A.obj===1)return'loisir';return'decouverte'}}
const HOM=r=>/^USA/.test(r.homologation||'');const DISPO=r=>r.dispo!=='epuise';const AGE=r=>Math.floor((Date.now()-Date.parse(r.verif))/864e5);const FRAIS=r=>AGE(r)>30?`<p class="note">Prix et disponibilité relevés il y a ${{AGE(r)}} jours : vérifiez-les chez Pickle Master avant d'acheter.</p>`:'';
const ORD=['decouverte','loisir','regulier','competition'];const PRIO=['controle','puissance','precision','maniabilite','confort','polyvalence'];const BMAX=[50,100,150,200,1e9];const BMIN=[0,50,100,150,200];
function score(r,c){{let s=0,w=[];const n=r.niveaux;
if(n.includes(c)){{s+=40;w.push('Niveau conseillé : '+D.nl[c]+' (+40)')}}else{{const d=Math.min(...n.map(x=>Math.abs(ORD.indexOf(x)-ORD.indexOf(c))));if(d===1){{s+=20;w.push('Niveau proche du vôtre ('+n.map(x=>D.nl[x]).join(', ')+') (+20)')}}else w.push('Niveau éloigné du vôtre (+0)')}}
const p=PRIO[A.prio];if(p==='maniabilite'){{if(r.poids_g&&r.poids_g[0]<=220){{s+=20;w.push('Maniabilité : poids annoncé dès '+r.poids_g[0]+' g (+20)')}}else w.push('Maniabilité : rien dans la fiche ne l\\'indique particulièrement (+0)')}}
else if(r.orientation.includes(p)){{s+=30;w.push(D.ol[p]+' : mis en avant par la fiche fabricant (+30)')}}else if(r.orientation.includes('polyvalence')){{s+=12;w.push('Raquette polyvalente, sans être spécialisée en '+D.ol[p].toLowerCase()+' (+12)')}}else w.push(D.ol[p]+' : pas le point fort de ce modèle (+0)');
if(A.pref===0){{if(r.poids_g&&r.poids_g[0]<=220){{s+=15;w.push('Légèreté : dès '+r.poids_g[0]+' g (+15)')}}else w.push('Légèreté : poids non inférieur à 220 g (+0)')}}
else if(A.pref===2){{if(r.epaisseur_mm>=16||/mousse/i.test(r.noyau||'')){{s+=15;w.push('Stabilité : '+(r.epaisseur_mm>=16?'noyau de '+r.epaisseur_mm+' mm':'noyau en mousse')+' (+15)')}}else w.push('Stabilité : noyau plus fin, moins stable (+0)')}}
else{{s+=15;w.push('Préférence de poids ouverte : aucun modèle écarté (+15)')}}
if(A.exp===1||A.exp===2){{if(r.manche_cm&&r.manche_cm>=14){{s+=15;w.push('Venant du '+(A.exp===1?'tennis':'padel')+' : manche long ('+String(r.manche_cm).replace('.',',')+' cm), pratique pour le revers à deux mains (+15)')}}else{{s+=5;w.push('Manche '+(r.manche_cm?'de '+String(r.manche_cm).replace('.',',')+' cm':'non communiqué')+', plus court que ce qu\\'un joueur de '+(A.exp===1?'tennis':'padel')+' a l\\'habitude (+5)')}}}}
else if(A.exp===3||A.exp===4){{if(r.poids_g&&r.poids_g[1]<=235){{s+=15;w.push('Habitué aux raquettes légères : poids contenu (+15)')}}else{{s+=8;w.push('Poids jusqu\\'à '+(r.poids_g?r.poids_g[1]+' g':'non communiqué')+' (+8)')}}}}
else{{if(n.includes('decouverte')||n.includes('loisir')){{s+=15;w.push('Sans habitude de raquette : modèle tolérant (+15)')}}else{{s+=6;w.push('Modèle exigeant pour qui n\\'a pas joué à un sport de raquette (+6)')}}}}
if(c==='competition'||A.obj===3){{if(HOM(r))w.push('Homologuée : '+r.homologation);else{{s=Math.min(s,20);w.push('Non homologuée USA Pickleball : écartée, car certains tournois refusent les raquettes absentes de la liste')}}}}return{{s,w}}}}
function profil(c){{return{{decouverte:'Vous découvrez le pickleball : il vous faut une raquette tolérante, légère et abordable.',loisir:'Vous jouez pour le plaisir : une raquette polyvalente et confortable fera l\\'affaire longtemps.',regulier:'Vous jouez régulièrement : une surface carbone et un noyau épais vous aideront à placer la balle.',competition:'Vous visez la compétition : raquette homologuée, stable et précise.'}}[c]}}
function carac(c){{const p=PRIO[A.prio];const l=[];l.push(c==='decouverte'||c==='loisir'?'Surface fibre de verre ou carbone d\\'entrée de gamme, pour la tolérance':'Surface carbone, pour le contrôle et l\\'effet');
l.push(A.pref===2||p==='controle'||p==='precision'?'Noyau de 16 mm, pour la stabilité':(p==='puissance'?'Noyau de 13 à 14 mm, pour la vitesse de balle':'Noyau de 14 à 16 mm'));
l.push(A.pref===0||p==='maniabilite'?'Poids autour de 220 g':'Poids entre 220 et 240 g');if(c==='competition'||A.obj===3)l.push('Homologation USA Pickleball (liste officielle)');if(A.exp===1||A.exp===2)l.push('Manche de 14 cm ou plus si vous jouez le revers à deux mains');return l}}
function res(){{const c=cible(),bmax=BMAX[A.bud],bmin=BMIN[A.bud];const all=D.r.filter(r=>r.type==='raquette'||(c==='decouverte'||c==='loisir'||A.obj===0));
let ok=all.filter(r=>r.prix<=bmax).map(r=>Object.assign({{}},r,score(r,c))).sort((a,b)=>b.s-a.s||a.prix-b.prix);const fit=ok.filter(r=>r.s>=45);const top=fit.filter(DISPO).slice(0,3);const ko=fit.filter(r=>!DISPO(r));
window.pbj&&pbj('selecteur','fin_'+c);if(window.pbj)top.forEach(r=>pbj('selecteur','reco_'+r.id));try{{localStorage.setItem('pbj_selecteur',JSON.stringify({{A,c,t:Date.now()}}))}}catch(e){{}}
let h=`<div class="qprofile"><p class="qkick">Votre profil</p><h2>${{D.nl[c]}}</h2><p>${{profil(c)}}</p></div><div class="qcard"><h3>Ce qu'il vous faut</h3><ul>${{carac(c).map(x=>'<li>'+x+'</li>').join('')}}</ul></div>`;
if(!top.length&&ko.length){{top.push(...ko.slice(0,2));ko.length=0;h+=`<p class="note">Les raquettes qui vous correspondent sont épuisées pour le moment chez Pickle Master. Inscrivez-vous à l'alerte de retour en stock, ou regardez la plus proche disponible ci-dessous.</p>`;const alt=ok.filter(r=>DISPO(r)&&r.s>=25)[0];if(alt)top.push(alt)}}
if(!top.length&&ok.length&&ok[0].s>=25){{const b=ok.filter(DISPO)[0]||ok[0];top.push(b);h+=`<p class="note">Correspondance partielle : aucune raquette de ce budget ne coche toutes vos cases. Voici la plus proche, avec le détail de ce qui manque.</p>`}}
if(!top.length){{const near=all.filter(r=>r.prix>bmax).map(r=>Object.assign({{}},r,score(r,c))).sort((a,b)=>b.s-a.s)[0];
h+=`<div class="qcard"><h3>Pickle Master n'a pas aujourd'hui de raquette adaptée à votre demande</h3><p>${{bmin>=150?'Le catalogue partenaire ne compte pas encore de raquette dans cette gamme de prix.':'Aucune raquette de ce budget ne correspond assez à votre profil.'}} Nous préférons vous le dire plutôt que de vous proposer un modèle inadapté.</p><p>Ce qu'il vous faut est résumé plus haut : gardez ces critères en main. Vous pouvez élargir votre budget, choisir « Polyvalence » comme priorité, ou chercher un modèle qui les remplit dans <a href="/boutique-pickleball/">les autres boutiques françaises</a>.</p>${{near?`<p>Le modèle le plus proche hors budget : <a href="/materiel/raquettes/${{near.id}}/">${{T(near.marque+' '+near.modele)}}</a> (${{eur(near.prix)}}).</p>`:''}}</div>`}}
else{{if(bmin>=150&&top.every(r=>r.prix<bmin))h+=`<p class="note">Aucune raquette du catalogue n'atteint votre budget : voici les meilleures en dessous, vous ferez des économies.</p>`;
h+='<h2>Vos raquettes</h2>'+top.map((r,k)=>`<div class="qcard">${{r.images&&r.images.length?`<img src="${{r.images[0][0]}}&width=360" alt="${{T(r.images[0][1])}}" loading="lazy" style="float:right;width:96px;height:96px;object-fit:contain;background:#fff;border-radius:12px;margin:0 0 8px 12px">`:''}}<p class="mscore">Correspondance : ${{r.s}}/100${{DISPO(r)?'':' · épuisée'}}</p><h3><a href="/materiel/raquettes/${{r.id}}/">${{T(r.marque+' '+r.modele)}}</a></h3><p><span class="mprix">${{eur(r.prix)}}</span> <span class="mdispo ${{r.dispo}}">${{D.dl[r.dispo]}} au ${{r.verif.slice(8,10)}}/${{r.verif.slice(5,7)}}</span></p>${{FRAIS(r)}}<p><b>Pourquoi :</b></p><ul class="mwhy">${{r.w.map(x=>'<li>'+T(x)+'</li>').join('')}}</ul><p><b>Avantages :</b> ${{T(r.forts.join(' · '))}}</p><p><b>Limites :</b> ${{T(r.limites.join(' · '))}}</p><p style="display:flex;gap:8px;flex-wrap:wrap"><a class="btn" href="${{r.lien}}" rel="sponsored noopener" target="_blank" onclick="window.pbj&&pbj('clic_partenaire','pm-${{r.id}}-selecteur')">${{r.dispo==='epuise'?'Être prévenu du retour en stock':'Découvrir chez Pickle Master'}}</a><a class="btn ghost" href="/materiel/raquettes/${{r.id}}/">La fiche</a></p></div>`).join('');
if(ko.length)h+=`<p class="note">Aussi adaptée${{ko.length>1?'s':''}} à votre profil, mais épuisée${{ko.length>1?'s':''}} : ${{ko.map(r=>`<a href="/materiel/raquettes/${{r.id}}/">${{T(r.marque+' '+r.modele)}}</a>`).join(', ')}}. La fiche permet d'être prévenu du retour en stock.</p>`;
h+=`<p><a class="btn ghost" href="/materiel/comparer/?r=${{top.map(r=>r.id).join(',')}}" onclick="window.pbj&&pbj('comparateur','depuis_selecteur')">Comparer ces raquettes</a></p>`}}
h+=`<div class="qcta"><p><b>Gardez vos recommandations</b> : elles sont enregistrées sur ce téléphone et visibles dans <a href="/mon-carnet/">Mon Carnet Pickleball</a>. Pour recevoir chaque dimanche nos conseils matériel et technique, inscrivez-vous à la lettre (facultatif).</p><a class="btn" href="/newsletter/">Recevoir la lettre du dimanche</a></div><p><button class="qlink" id="again">Refaire le sélecteur</button></p>`;
el.innerHTML=h;window.scrollTo({{top:el.offsetTop-80}});document.getElementById('again').onclick=()=>{{i=0;A={{}};step()}}}}
}})()</script>'''
    ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Trouvez la raquette faite pour vous", "applicationCategory": "SportsApplication", "operatingSystem": "Web",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "url": SITE + path}
    write(path, layout("fr", path, "Quelle raquette de pickleball choisir ? Le sélecteur | PDJ", "7 questions, 1 minute, sans inscription : votre profil de joueur, les caractéristiques à chercher et jusqu'à 3 raquettes qui vous correspondent, avec le détail du calcul.", body, None, [crld, ld]))
    out.append(path)
    # ---- Comparateur
    path = "/materiel/comparer/"
    cr, crld = crumbs("fr", [("Matériel", "/materiel/"), ("Comparer", None)])
    picks = "".join(f'<label><input type="checkbox" value="{r["id"]}">{esc(r["marque"] + " " + r["modele"])}</label>' for r in R)
    body = f'''{MAT_CSS}<div class="wrap page mat">{cr}<div class="read">
<h1>Comparer des raquettes de pickleball</h1>
<p class="lead">Choisissez jusqu'à trois raquettes. Les caractéristiques sont celles publiées par les fabricants, sans note inventée ; l'orientation de jeu est notre lecture de ces fiches.</p>
<div class="mpick" id="pk">{picks}</div>
<p class="note" id="lim"></p>
<div class="mcmp" id="cmp"></div>
<p style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn ghost" id="sh" hidden>Copier le lien de cette comparaison</button><button class="btn ghost" type="button" id="cmp-save">♡ Enregistrer dans mon carnet</button></p>
{mat_disclosure()}
</div></div>{CARNET_JS}
<script>(()=>{{const D={mat_json()};const pk=document.getElementById('pk'),cmp=document.getElementById('cmp'),sh=document.getElementById('sh'),lim=document.getElementById('lim');
const T=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));const v=(x,u='')=>x==null?'non communiqué':(Array.isArray(x)?x[0]+' à '+x[1]+u:String(x).replace('.',',')+u);
const eur=x=>x==null?'non communiqué':String(Math.round(x*100)/100).replace('.',',')+' €';
let sel=(new URLSearchParams(location.search).get('r')||'').split(',').filter(id=>D.r.some(r=>r.id===id)).slice(0,3);
function draw(){{pk.querySelectorAll('input').forEach(c=>{{c.checked=sel.includes(c.value);c.disabled=!c.checked&&sel.length>=3}});lim.textContent=sel.length>=3?'Trois raquettes au maximum : décochez-en une pour en choisir une autre.':'';
const rs=sel.map(id=>D.r.find(r=>r.id===id));if(!rs.length){{cmp.innerHTML='<p>Cochez au moins une raquette pour commencer.</p>';sh.hidden=true;return}}
const rows=[['',r=>r.images&&r.images.length?`<img src="${{r.images[0][0]}}&width=360" alt="${{T(r.images[0][1])}}" loading="lazy" style="width:100%;max-width:160px;aspect-ratio:1/1;object-fit:contain;background:#fff;border-radius:12px">`:''],['Prix relevé',r=>eur(r.prix)],['Disponibilité',r=>D.dl[r.dispo]+' au '+r.verif.slice(8,10)+'/'+r.verif.slice(5,7)],['Poids',r=>v(r.poids_g,' g')],['Épaisseur',r=>v(r.epaisseur_mm,' mm')],['Surface',r=>v(r.surface)],['Noyau',r=>v(r.noyau)],['Forme',r=>v(r.forme)],['Manche',r=>v(r.manche_cm,' cm')],['Grip',r=>v(r.grip_cm,' cm')],['Niveau conseillé',r=>r.niveaux.map(n=>D.nl[n]).join(', ')],['Orientation (notre lecture)',r=>r.orientation.map(o=>D.ol[o]).join(', ')],['Homologation',r=>v(r.homologation)],['Avantages',r=>r.forts.join(' · ')],['Limites',r=>r.limites.join(' · ')],['',r=>`<a class="btn" href="${{r.lien}}" rel="sponsored noopener" target="_blank" onclick="window.pbj&&pbj('clic_partenaire','pm-${{r.id}}-comparateur')">${{r.dispo==='epuise'?'Retour en stock':'Voir chez Pickle Master'}}</a>`]];
cmp.innerHTML='<table><tr><th></th>'+rs.map(r=>`<th><a href="/materiel/raquettes/${{r.id}}/">${{T(r.marque+' '+r.modele)}}</a></th>`).join('')+'</tr>'+rows.map(([l,f])=>'<tr><th>'+l+'</th>'+rs.map(r=>'<td>'+(l?T(f(r)):f(r))+'</td>').join('')+'</tr>').join('')+'</table>';
sh.hidden=false;history.replaceState(null,'','?r='+sel.join(','))}}
pk.addEventListener('change',e=>{{const id=e.target.value;sel=e.target.checked?[...sel,id].slice(0,3):sel.filter(x=>x!==id);window.pbj&&pbj('comparateur',sel.join('+'));draw()}});
sh.onclick=()=>{{navigator.clipboard&&navigator.clipboard.writeText(location.href).then(()=>{{sh.textContent='Lien copié'}})}};draw()}})()</script>'''
    write(path, layout("fr", path, "Comparateur de raquettes de pickleball | Pickleball du Jour", "Comparez jusqu'à trois raquettes de pickleball : prix, poids, épaisseur, surface, noyau, homologation, avantages et limites. Données des fabricants, sans note inventée.", body, None, [crld]))
    out.append(path)
    # ---- Guides d'achat
    for s, t, a, html_, faq in MAT_GUIDES:
        p = f"/materiel/guides/{s}/"
        cr, crld = crumbs("fr", [("Matériel", "/materiel/"), (t, None)])
        fq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>" for q, r in faq)
        body = f'''{MAT_CSS}<div class="wrap page mat">{cr}<div class="read">
<p class="kicker">Guide d'achat</p><h1>{esc(t)}</h1>
<div class="answer"><strong>En bref</strong>{esc(a)}</div>
{html_}
<p style="margin:22px 0"><a class="btn" href="/materiel/trouver-ma-raquette/">Trouver ma raquette en 7 questions</a></p>
<h2>Questions fréquentes</h2>{fq}
<p class="meta byline">Guide d'achat · mis à jour le <time datetime="{TODAY.isoformat()}">{T["fr"]["date_fmt"](TODAY)}</time> · par <a href="/a-propos/">Thierry Garot</a></p>
{mat_disclosure()}
{signup("fr", "guide-materiel")}
</div></div>'''
        lds = [crld, {"@context": "https://schema.org", "@type": "Article", "headline": t, "datePublished": "2026-12-15", "dateModified": TODAY.isoformat(), "author": {"@type": "Person", "name": "Thierry Garot", "url": SITE + "/a-propos/"}, "publisher": {"@type": "Organization", "name": "Pickleball du Jour", "url": SITE}},
               {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]
        write(p, layout("fr", p, t if len(t) <= 60 else t[:57] + "…", a, body, None, lds, "article"))
        out.append(p)
    return out


def kit_club_page():
    """Kit à destination des clubs : message à transférer aux adhérents + affiche avec QR code (05/12/2026)."""
    path = "/kit-club/"
    msg = ("Bonjour à toutes et à tous,\n\nPour celles et ceux qui veulent progresser au pickleball, on vous recommande Pickleball du Jour, un site gratuit fait par un joueur : "
           "un conseil par jour avec son schéma de terrain, les règles expliquées simplement, et les tournois près de chez nous.\n\n"
           "Chaque dimanche, une lettre gratuite reprend les conseils de la semaine avec un exercice à faire à la séance suivante, et un livret d'exercices est offert à l'inscription :\n"
           "https://pickleballdujour.fr/newsletter/?utm_source=club&utm_medium=email\n\nBon jeu à tous,\nLe bureau du club")
    body = f'''<div class="wrap page"><div class="read">
<p class="kicker">Pour les clubs</p>
<h1>Le kit Pickleball du Jour pour vos adhérents</h1>
<p class="lead">Tout est gratuit et prêt à l\'emploi : un message à transférer à vos adhérents, une affiche à imprimer, et le widget du conseil du jour pour votre site.</p>
<h2>1. Le message à transférer</h2>
<p>Copiez-le tel quel dans votre e-mail aux adhérents, ou adaptez-le à votre club.</p>
<pre id="kmsg" style="white-space:pre-wrap;background:var(--tint);border:1px solid var(--line);border-radius:12px;padding:14px;font-family:inherit;font-size:15px;line-height:1.55">{esc(msg)}</pre>
<p><button class="btn" data-copy="kmsg" data-ok="Copié ✓">Copier le message</button></p>
<h2>2. L\'affiche à imprimer</h2>
<p>Format A4, avec un QR code qui mène directement à l\'inscription. À afficher au club-house ou près des terrains.</p>
<p><img src="/img/kit-club-affiche.png" alt="Affiche Pickleball du Jour avec QR code d\'inscription à la lettre gratuite" width="420" style="max-width:100%;height:auto;border:1px solid var(--line);border-radius:12px"></p>
<p style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="/img/kit-club-affiche.pdf" download onclick="window.pbj&&pbj('kit_club','pdf')">Télécharger l\'affiche (PDF)</a><a class="btn ghost" href="/img/kit-club-affiche.png" download onclick="window.pbj&&pbj('kit_club','png')">Image (PNG)</a></p>
<h2>3. Le conseil du jour sur votre site</h2>
<p>Un petit encadré qui affiche un conseil nouveau chaque matin, sans publicité ni cookie : <a href="/widget/">récupérer le code du widget</a>.</p>
<p class="note">Une info à corriger sur la fiche de votre club ? <a href="/declarer-un-club/">C\'est ici</a>, en deux minutes.</p>
</div></div>
<script>document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{{const t=document.getElementById(b.dataset.copy).innerText;navigator.clipboard&&navigator.clipboard.writeText(t).then(()=>{{b.textContent=b.dataset.ok}})}}))</script>'''
    write(path, layout("fr", path, "Kit pour les clubs de pickleball : message aux adhérents et affiche | Pickleball du Jour",
                       "Un kit gratuit pour les clubs de pickleball : message prêt à transférer aux adhérents, affiche A4 avec QR code et widget du conseil du jour.", body, None, []))
    return path


def region_pages():
    """Pages /bienvenue/<région>/ pour les visiteurs venus des groupes Facebook (français uniquement)."""
    from content.regions import REGIONS
    from content.clubs import CLUBS
    from content.profs import LIST as PL
    from mapview import club_id
    out = []
    for slug, (nom, deps, (la, lo, z), acc) in REGIONS.items():
        seen, items = set(), []
        for row in list(PL) + list(CLUBS):
            n, typ, c, d = row[0], row[1], row[2], str(row[3])
            if d.zfill(2) in deps and n not in seen:
                seen.add(n)
                items.append((c, n, typ, d))
        items.sort(key=lambda x: (x[0].lower(), x[1].lower()))
        lis = "".join(f'<li><a href="/carte/?club={club_id(n, d)}">{esc(n)}</a> <span class="muted">· {esc(c)}{" · cours" if typ in ("cours", "prof") else ""}</span></li>' for c, n, typ, d in items)
        path = f"/bienvenue/{slug}/"
        h1 = f"Bienvenue aux joueurs de {nom} 👋"
        body = f'''<div class="wrap page"><div class="read">
<h1>{esc(h1)}</h1>
<p class="lead">{esc(acc)} Pickleball du Jour est un site gratuit, sans pub et indépendant : un conseil de jeu chaque jour, les règles expliquées simplement, et la carte des clubs et des tournois.</p>
<p style="display:flex;gap:10px;flex-wrap:wrap;margin:18px 0"><a class="btn" href="/carte/?r={la},{lo},{z}" onclick="window.pbj&&pbj('clic_region','{slug}')">Voir la carte de {esc(nom)}</a><a class="btn ghost" href="/carte/?moi=1">Autour de moi</a></p>
<h2>Où jouer en {esc(nom.replace("la ", "").replace("les ", "")) if False else esc(nom)}{f" : {len(items)} lieux sur la carte" if len(items) > 1 else ""}</h2>
{f'<ul class="reglist" style="columns:2 260px;padding-left:18px">{lis}</ul>' if items else '<p>La carte de la région se remplit en ce moment.</p>'}
<p class="note">Votre club n'y est pas, ou une info est fausse ? <a href="/declarer-un-club/">Ajoutez-le ou corrigez sa fiche</a> en deux minutes. Vous organisez un tournoi ? <a href="/declarer-un-tournoi/">Déclarez-le gratuitement</a>.</p>
{rel_cards("fr", [("/debuter-au-pickleball/", "coup-droit", "Débuter", "Débuter au pickleball", "Les bases pour votre première partie, sans se blesser ni se ruiner."), ("/regles-du-pickleball/", "regles", "Règles", "Les règles du pickleball", "Service, rebond, cuisine, score : tout expliqué simplement."), ("/conseils/", "strategie", "Chaque jour", "Le conseil du jour", "Un conseil concret avec son schéma, à tester à la prochaine partie.")])}
{signup("fr", "region")}
</div></div>'''
        # Audit 19/12/2026 : pages d'atterrissage Facebook redondantes avec la carte -> noindex, hors sitemap,
        # canonique vers la vue carte de la région (il n'existe pas de page ville/région équivalente à fusionner).
        _h = layout("fr", path, f"Pickleball en {nom} : clubs, cours et tournois · Pickleball du Jour", f"Où jouer au pickleball en {nom} : {len(items)} clubs et lieux sur la carte, les tournois à venir et un conseil de jeu par jour. Gratuit.", body, None, [])
        _h = _h.replace(f'<link rel="canonical" href="{SITE}{path}">', f'<link rel="canonical" href="{SITE}/carte/?r={la},{lo},{z}">', 1)
        _h = _h.replace('<meta name="description"', '<meta name="robots" content="noindex,follow"><meta name="description"', 1)
        write(path, _h)
        out.append(path)
    return out


def event_page(lang):
    from content import events as EV
    t = EV.TXT[lang]
    path = EV.PATH[lang]
    cr, crld = crumbs(lang, [(t["h1"], None)])
    body = f'<div class="wrap page">{cr}<div class="read"><h1>{esc(t["h1"])}</h1>{EV.event_body(lang, STATS_API)}</div></div>'
    write(path, layout(lang, path, t["title"], t["desc"], body, EV.PATH["fr" if lang == "en" else "en"], [crld]))
    return path


def club_page(lang):
    from content import clubform as CF
    t = CF.TXT[lang]
    path = CF.PATH[lang]
    cr, crld = crumbs(lang, [(t["h1"], None)])
    body = f'<div class="wrap page">{cr}<div class="read"><h1>{esc(t["h1"])}</h1>{CF.club_body(lang, STATS_API)}</div></div>'
    write(path, layout(lang, path, t["title"], t["desc"], body, CF.PATH["fr" if lang == "en" else "en"], [crld]))
    return path


def credits_page(lang):
    path = CREDIT_PATH[lang]
    h1 = tr(lang, "Crédits photos", "Photo credits", "Créditos fotográficos")
    intro = tr(lang, "Les photos d'illustration du site viennent de Pexels, sous licence Pexels (utilisation libre). Merci à leurs auteurs :",
               "The site's illustration photos come from Pexels, under the Pexels license (free to use). Thanks to their authors:",
               "Las fotos de ilustración del sitio proceden de Pexels, con licencia Pexels (uso libre). Gracias a sus autores:")
    rows = "".join(f'<li style="display:flex;gap:14px;align-items:center"><img src="/img/photos/{c[0]}-{800 if c[0] == "hero" else 900}.jpg" alt="" loading="lazy" width="120" height="80" style="flex:none;width:120px;height:80px;object-fit:cover;border-radius:10px">'
                   f'<span>{esc(c[{"fr": 3, "en": 4, "es": 5}[lang]])}<br><a href="https://www.pexels.com/photo/{c[2]}/" rel="noopener" target="_blank">{esc(c[1])} · Pexels</a></span></li>' for c in CREDITS)
    from content.fiche_photos import FICHE_PHOTOS
    if FICHE_PHOTOS:
        rows += "".join(f'<li style="display:flex;gap:14px;align-items:center"><img src="/img/fiches/{f}" alt="" loading="lazy" width="120" height="80" style="flex:none;width:120px;height:80px;object-fit:cover;border-radius:10px"><span>{esc(n)}<br>{tr(lang, "Photo", "Photo", "Foto")} : {esc(c)}</span></li>' for n, (f, c) in FICHE_PHOTOS.items())
    note = tr(lang, "Les schémas de terrain et les illustrations sont originaux.", "Court diagrams and illustrations are original.", "Los esquemas de pista y las ilustraciones son originales.")
    cr, crld = crumbs(lang, [(h1, None)])
    body = f'<div class="wrap page">{cr}<div class="read"><h1>{h1}</h1><p>{intro}</p><ul class="credl" style="list-style:none;padding:0;display:grid;gap:12px">{rows}</ul><p class="note">{note}</p></div></div>'
    write(path, layout(lang, path, h1 + " · Pickleball du Jour", intro[:150], body, CREDIT_PATH["fr" if lang == "en" else "en"], [crld]))
    return path

PART_PATH = {"fr": "/partenaires/", "en": "/en/partners/", "es": "/es/socios/"}


def partners_page(lang):
    """Page « Nos partenaires » (demande de Thierry du 14/12/2026). Liens commerciaux toujours en rel=sponsored."""
    path = PART_PATH[lang]
    h1 = tr(lang, "Nos partenaires", "Our partners", "Nuestros socios")
    intro = tr(lang, "Le pickleball grandit vite, et on le fait grandir à plusieurs. Nos partenaires partagent la même envie que nous : faire découvrir ce sport, aider chaque joueur à progresser et rendre la pratique plus belle, du premier échange au premier tournoi.",
               "Pickleball is growing fast, and we grow it together. Our partners share the same drive: helping more people discover the sport, helping every player improve and making the game even better, from the first rally to the first tournament.",
               "El pickleball crece rápido, y lo hacemos crecer juntos. Nuestros socios comparten las mismas ganas: dar a conocer este deporte, ayudar a cada jugador a progresar y hacer el juego aún mejor, del primer intercambio al primer torneo.")
    pm = f'''<article style="border:2px solid #e3e9f2;border-radius:18px;padding:20px;margin:22px 0;display:grid;gap:14px">
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap"><img src="/img/partenaires/pickle-master.png" alt="Pickle Master" width="160" style="max-width:160px;height:auto"><div><h2 style="margin:0">Pickle Master</h2><p style="margin:4px 0 0">{tr(lang, "Boutique en ligne de matériel de pickleball", "Online pickleball equipment shop", "Tienda online de material de pickleball")}</p></div></div>
<ul style="margin:0">
<li>{tr(lang, "<strong>Jeu-concours de Noël 2026 :</strong> Pickle Master offre le lot, un pack Joysent Carbone avec 2 raquettes, 4 balles et le sac.", "<strong>2026 Christmas giveaway:</strong> Pickle Master provides the prize, a Joysent Carbon pack with 2 paddles, 4 balls and the bag.", "<strong>Sorteo de Navidad 2026:</strong> Pickle Master ofrece el premio, un pack Joysent Carbon con 2 palas, 4 pelotas y la bolsa.")}</li>
<li>{tr(lang, "<strong>Un avantage pour les abonnés :</strong> -10 % sur la boutique, avec le code envoyé dans la lettre du dimanche.", "<strong>A perk for subscribers:</strong> 10% off the shop, with the code sent in the Sunday letter.", "<strong>Una ventaja para los suscriptores:</strong> -10 % en la tienda, con el código enviado en la carta del domingo.")}</li>
</ul>
<p style="margin:0"><a href="https://picklemaster.fr/" rel="sponsored noopener" target="_blank" onclick="window.pbj&&pbj('clic_partenaire','pickle-master-page')">{tr(lang, "Découvrir la boutique Pickle Master", "Visit the Pickle Master shop", "Descubrir la tienda Pickle Master")} →</a> · <a href="{t_nl(lang)}">{tr(lang, "Recevoir la lettre du dimanche", "Get the Sunday letter", "Recibir la carta del domingo")}</a></p>
</article>'''
    sl = f'''<article style="border:2px solid #e3e9f2;border-radius:18px;padding:20px;margin:22px 0;display:grid;gap:14px">
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap"><img src="/img/partenaires/spinlab.svg" alt="SpinLab" width="180" style="max-width:180px;height:auto"><div><h2 style="margin:0">SpinLab</h2><p style="margin:4px 0 0">{tr(lang, "La plateforme qui connecte coachs et joueurs", "The platform connecting coaches and players", "La plataforma que conecta entrenadores y jugadores")}</p></div></div>
<ul style="margin:0">
<li>{tr(lang, "<strong>Trouver un coach de pickleball près de chez vous :</strong> des coachs adaptés à votre niveau, en tennis, padel et pickleball, avec une réservation simple et rapide.", "<strong>Find a pickleball coach near you:</strong> coaches matched to your level, across tennis, padel and pickleball, with simple, fast booking.", "<strong>Encuentra un entrenador de pickleball cerca de ti:</strong> entrenadores adaptados a tu nivel, en tenis, pádel y pickleball, con reserva simple y rápida.")}</li>
<li>{tr(lang, "<strong>Gratuit pour les joueurs comme pour les coachs :</strong> SpinLab se rémunère par une petite commission sur les cours réservés via la plateforme, sans engagement.", "<strong>Free for players and coaches alike:</strong> SpinLab earns a small commission on lessons booked through the platform, with no commitment.", "<strong>Gratis para jugadores y entrenadores:</strong> SpinLab se financia con una pequeña comisión sobre las clases reservadas en la plataforma, sin compromiso.")}</li>
<li>{tr(lang, "<strong>Le bon coach au bon moment :</strong> le complément naturel du conseil du jour pour passer de la lecture à la pratique, et progresser plus vite.", "<strong>The right coach at the right time:</strong> the natural companion to the daily tip, turning reading into practice and faster progress.", "<strong>El entrenador adecuado en el momento adecuado:</strong> el complemento natural del consejo del día para pasar de la lectura a la práctica y progresar más rápido.")}</li>
</ul>
<p style="margin:0"><a href="https://spinlab.fr" rel="sponsored noopener" target="_blank" onclick="window.pbj&&pbj('clic_partenaire','spinlab-page')">{tr(lang, "Découvrir SpinLab", "Visit SpinLab", "Descubrir SpinLab")} →</a></p>
</article>'''
    join = tr(lang, """<h2>Devenir partenaire</h2>
<p>Vous êtes une marque, une boutique, un club, un lieu équipé de terrains ou un organisateur de tournois ? Pickleball du Jour s'adresse chaque jour à des joueurs francophones, avec un conseil quotidien, la lettre du dimanche, la carte des clubs et l'agenda des tournois, en français, en anglais et en espagnol.</p>
<ul><li><strong>Un partenariat utile aux joueurs :</strong> un lot pour un concours, un avantage pour les abonnés, une démonstration, un tournoi.</li><li><strong>Une visibilité claire :</strong> votre présence sur cette page, dans le pied de page du site et, selon le partenariat, dans la lettre du dimanche.</li><li><strong>La confiance des joueurs :</strong> des liens clairement signalés comme partenaires, et des conseils pensés avant tout pour les joueurs.</li></ul>
<p>Pour en parler : <a href="https://www.linkedin.com/in/thierry-garot" rel="noopener" target="_blank">Thierry Garot sur LinkedIn</a>.</p>""",
"""<h2>Become a partner</h2>
<p>Are you a brand, a shop, a club, a venue with courts or a tournament organiser? Pickleball du Jour reaches players every day with a daily tip, the Sunday letter, the club map and the tournament calendar, in French, English and Spanish.</p>
<ul><li><strong>A partnership that helps players:</strong> a giveaway prize, a subscriber perk, a demo day, a tournament.</li><li><strong>Clear visibility:</strong> a place on this page, in the site footer and, depending on the partnership, in the Sunday letter.</li><li><strong>Players' trust:</strong> partner links are clearly labelled, and the tips are written for players first.</li></ul>
<p>To talk about it: <a href="https://www.linkedin.com/in/thierry-garot" rel="noopener" target="_blank">Thierry Garot on LinkedIn</a>.</p>""",
"""<h2>Hazte socio</h2>
<p>¿Eres una marca, una tienda, un club, un lugar con pistas o un organizador de torneos? Pickleball du Jour llega cada día a jugadores con un consejo diario, la carta del domingo, el mapa de clubes y el calendario de torneos, en francés, inglés y español.</p>
<ul><li><strong>Una colaboración útil para los jugadores:</strong> un premio para un sorteo, una ventaja para los suscriptores, una demostración, un torneo.</li><li><strong>Una visibilidad clara:</strong> tu presencia en esta página, en el pie de página del sitio y, según la colaboración, en la carta del domingo.</li><li><strong>La confianza de los jugadores:</strong> enlaces claramente señalados como de socios y consejos pensados ante todo para los jugadores.</li></ul>
<p>Para hablarlo: <a href="https://www.linkedin.com/in/thierry-garot" rel="noopener" target="_blank">Thierry Garot en LinkedIn</a>.</p>""")
    cr, crld = crumbs(lang, [(h1, None)])
    body = f'<div class="wrap page">{cr}<div class="read"><h1>{h1}</h1><p class="lead">{intro}</p>{pm}{sl}{join}</div></div>'
    write(path, layout(lang, path, h1 + " · Pickleball du Jour", intro[:155], body, PART_PATH["fr" if lang == "en" else "en"], [crld]))
    return path


def t_nl(lang):
    return {"fr": "/newsletter/", "en": "/en/newsletter/", "es": "/es/newsletter/"}[lang]

# 40e Téléthon (4 et 5/12/2026, dons au 3637 jusqu'au 11/12) : encart sur l'accueil, masqué automatiquement après le 11/12
CONCOURS_BAND = '''<section class="wrap cnband-w" id="cnband"><a class="cnband" href="/concours-noel/" onclick="window.pbj&&pbj('clic_concours','accueil')"><span class="cnico" aria-hidden="true">🎁</span><span class="cntx"><b>Jeu-concours de Noël</b><span>Un pack de 2 raquettes carbone, 4 balles et le sac à gagner avec Pickle Master. Gratuit, jusqu'au 20 décembre.</span></span><span class="cngo">Je participe</span></a></section>
<script>(function(){var s=document.getElementById('cnband');if(!s)return;var n=new Date(),fin=new Date(2026,11,20,23,59),tir=new Date(2026,11,21,10,0),retrait=new Date(2026,11,24,0,0);
if(n>=retrait){s.remove();return}
if(n>fin){var a=s.querySelector('a.cnband'),b=s.querySelector('.cntx b'),t=s.querySelector('.cntx>span'),g=s.querySelector('.cngo');
a.href='https://www.facebook.com/profile.php?id=100079488213913';
if(n<tir){b.textContent='Jeu-concours de Noël : le tirage';t.textContent='Les inscriptions sont closes. Le tirage a lieu aujourd\\'hui à 10 h, sur la page Facebook de Pickleball du Jour.';g.textContent='Voir le tirage'}
else{b.textContent='Jeu-concours de Noël : tirage fait';t.textContent='Le tirage a eu lieu le 21 décembre à 10 h sur Facebook. Merci à toutes et à tous d\\'avoir participé !';g.textContent='Le résultat sur Facebook'}}})()</script>'''
TELETHON = '''<section class="wrap" id="tlt" style="margin:22px auto;text-align:center"><a href="https://www.telethon.fr/" target="_blank" rel="noopener" onclick="window.pbj&&pbj('clic_telethon','accueil')"><img src="/img/telethon-2026.png" width="600" height="240" alt="40e Téléthon : Pickleball du Jour soutient la recherche sur les maladies rares. Je donne sur telethon.fr" style="max-width:100%;height:auto;border-radius:14px"></a></section>
<script>if(new Date()>new Date("2026-12-12T00:00:00+01:00")){var _t=document.getElementById("tlt");if(_t)_t.remove()}</script>
'''


def prochains_tournois(n=3):
    """Encart FR : les n prochains tournois locaux (content/local_tourneys.py)."""
    from content.local_tourneys import LOCAL
    today = TODAY.isoformat()
    nx = [t for t in sorted(LOCAL, key=lambda t: t[0]) if t[1] >= today][:n]
    if not nx:
        return ""
    def quand(t):
        a, b = datetime.date.fromisoformat(t[0]), datetime.date.fromisoformat(t[1])
        f = T["fr"]["date_fmt"]
        return f(a).rsplit(" ", 1)[0] if a == b else (f"{a.day} au {f(b).rsplit(' ', 1)[0]}" if a.month == b.month else f"{f(a).rsplit(' ', 1)[0]} au {f(b).rsplit(' ', 1)[0]}")
    li = "".join(f'<li><span class="pt-d">{esc(quand(t))}</span><b>{esc(t[2])}</b><span class="pt-l">{esc(t[3])} ({esc(t[4])}) · {esc(t[6])}</span></li>' for t in nx)
    return (f'<aside class="ptourn" aria-label="Prochains tournois"><h2>Prochains tournois</h2><ul>{li}</ul>'
            f'<a href="/tournois-pickleball/#recherche" onclick="window.pbj&&pbj(\'clic_tournois\',\'encart\')">Trouver un tournoi près de chez vous →</a></aside>')


def chiffres_cles():
    """Bandeau de chiffres clés sur l'accueil FR (calculé à chaque build)."""
    from content.clubs import CLUBS
    from content.local_tourneys import LOCAL
    today = TODAY.isoformat()
    nt = sum(1 for t in LOCAL if t[1] >= today)
    d7 = (TODAY - datetime.timedelta(days=7)).isoformat()
    d30 = (TODAY - datetime.timedelta(days=30)).isoformat()
    n7 = sum(1 for c in CLUBS if len(c) > 10 and str(c[10]) >= d7)
    n30 = sum(1 for c in CLUBS if len(c) > 10 and str(c[10]) >= d30)
    n2 = sum(1 for c in CLUBS if len(c) > 10 and str(c[10]) >= (TODAY - datetime.timedelta(days=1)).isoformat())
    tot = len(CLUBS)
    prog = {"pin": f"+{n2} depuis hier" if n2 else (f"+{n7} cette semaine" if 0 < n7 < tot else (f"+{n30} ce mois-ci" if 0 < n30 < tot else ""))}
    ic = {
        "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/>',
        "cup": '<path d="M7 4h10v4a5 5 0 0 1-10 0V4z"/><path d="M7 6H4a3 3 0 0 0 3 4M17 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9 17h6"/>',
        "people": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M16 14.2c2.8.3 5 2.6 5 5.8"/>',
        "play": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5v5l4.5-2.5z"/>',
        "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
        "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
    }
    # Audit 19/12/2026 : chiffres affichés directement, sans animation de défilement ; le compteur de clubs compte
    # TOUTES les fiches -> « clubs référencés » (« vérifié » réservé aux fiches complétées) ; pratiquants en texte.
    items = [(f"{len(CLUBS):,}".replace(",", " "), "clubs référencés", "/carte/", "pin"), (str(nt), "tournois à venir", "/tournois-pickleball/", "cup"),
             ("250+", "abonnés à la lettre du dimanche", "/newsletter/", "mail"),
             ("près de 30 000", "pratiquants en France*", "/le-pickleball-cest-quoi/", "people")]
    li = "".join(f'<a class="kpi{" wide" if k == "people" else ""}" href="{u}" onclick="window.pbj&&pbj(\'clic_kpi\',\'{k}\')">{"<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\">" + ic[k] + "</svg>"}{f"<span class=\"kpicol\"><b>{v}</b><span>{esc(l)}</span></span>" if k == "people" else f"<b>{v}</b><span>{esc(l)}</span>"}{f'<em class="kpiup">{esc(prog[k])}</em>' if prog.get(k) else ""}</a>' for v, l, u, k in items)
    from content.pays import NOMS as _NP
    _cp = {}
    for c in CLUBS:
        d = str(c[3]); k = "FR" if d[:2].isdigit() or d[:2] in ("2A", "2B") else d.split("-")[0].upper()
        _cp[k] = _cp.get(k, 0) + 1
    _fl = {"FR": "🇫🇷", "BE": "🇧🇪", "CH": "🇨🇭", "LU": "🇱🇺", "ES": "🇪🇸", "DE": "🇩🇪", "IT": "🇮🇹", "NL": "🇳🇱", "PT": "🇵🇹"}
    pays_ligne = ('<p class="kpipays" style="margin:14px 0 0;font-size:15px;line-height:1.6;text-align:center">Clubs référencés par pays&nbsp;: '
                  + " · ".join(f'<a href="/carte/" style="white-space:nowrap;color:inherit">{_fl.get(k, "")} {esc(_NP.get(k, {}).get("fr", k))}&nbsp;<b>{n}</b></a>' for k, n in sorted(_cp.items(), key=lambda x: -x[1]))
                  + '</p>')
    return (f'<section class="kpis" aria-label="Le pickleball en chiffres"><div class="wrap"><p class="kpik">Le pickleball en chiffres</p>'
            f'<div class="kpirow">{li}</div>{pays_ligne}<p class="kpis-src">* Près de 30 000 pratiquants, dont 3 500 licenciés : estimation de la Fédération française de tennis, janvier 2026.</p></div></section>')

def lettre_hero(lang):
    """Carte « La lettre du dimanche » de l'accueil (nouveaux écrans validés par Thierry le 19/12/2026) :
    l'UNE action principale du premier écran, dans sa propre carte juste sous le héros.
    Un seul gros bouton « Recevoir le livret », qui mène à la page d'inscription TinyPages actuelle
    (nl_url) : aucun champ e-mail sur le site, la chaîne d'inscription TinyPages est inchangée."""
    h = tr(lang, "La lettre du dimanche", "The Sunday letter", "La carta del domingo")
    p = tr(lang, "Les conseils de la semaine et les tournois près de chez vous, gratuitement, une fois par semaine. Le livret d'exercices est offert dès l'inscription.",
           "The week's tips and the tournaments near you, free, once a week. The drill booklet is free when you sign up.",
           "Los consejos de la semana y los torneos cerca de ti, gratis, una vez por semana. El cuaderno de ejercicios es gratis al apuntarte.")
    b = tr(lang, "Recevoir le livret", "Get the booklet", "Recibir el cuaderno")
    s = tr(lang, "Gratuit, sans mot de passe. Votre adresse n'est jamais vendue.", "Free, no password. Your address is never sold.", "Gratis, sin contraseña. Tu dirección nunca se vende.")
    return (f'<section class="band"><div class="wrap"><div class="price best nlph lettrehero"><h2 style="margin-top:0">{h}</h2>'
            f'<p>{p}</p><p><a class="nlbtn" href="{nl_url(lang)}" onclick="window.pbj&&pbj(\'clic_inscription\',\'accueil-lettre\')">{b}</a></p>'
            f'<small>{s}</small></div></div></section>')


# Formulaire d'inscription Brevo de la liste n°3 « Lettre du dimanche » (créé le 21/12/2026,
# double opt-in activé) : URL d'envoi (action du formulaire) fournie par Brevo. L'habillage est
# 100 % site (classes .nlf/.nlph du style.css + le petit bloc .ltf ci-dessous) : ni le CSS ni le
# JavaScript de Brevo ne sont inclus.
BREVO_FORM_URL = "https://56ce86e8.sibforms.com/serve/MUIFAEgAMXefLe4lWE_26jdvh7cgMuemFSKwkFDePT1cOyfER_ZNLE7R1S5UaB4RFdoQfU-CLjCTxpk2FNWqtIqHZIKT48sVWf66wtfij9YbODcG_fJ4_uoQZmYjTaOtLWTgS9w0WAAu-z6D2q8De4RWDxozyzxlmPg76o7R2i4hkZoK7h_XxqlVKA86i02x2JWBPIZtdEfepQykMg=="

BREVO_FORM_CSS = '<style>\n        \n\n        \n\n        \n        :where(.sib-form-message-panel) {\n  display: none;\n}\n\n:where(.sib-form-message-panel .sib-notification__icon) {\n  width: 20px;\n  height: 20px;\n}\n\n        \n            #sib-container input:-ms-input-placeholder { font-family:Helvetica, sans-serif; text-align:left; color:#c0ccda; }\n            #sib-container input::placeholder { font-family:Helvetica, sans-serif; text-align:left; color:#c0ccda; }\n            #sib-container textarea::placeholder { font-family:Helvetica, sans-serif; text-align:left; color:#c0ccda; }\n        \n        \n            #sib-container a {\n                text-decoration: underline;\n                color: #2BB2FC;\n            }\n        \n    </style><style>.lettrehero .sib-form{background:transparent!important;padding:0!important;text-align:left!important}.lettrehero #sib-container{background:transparent!important;border:none!important;max-width:100%!important;padding:0!important;margin:0 auto!important;text-align:left!important}.lettrehero #sib-container .input{width:100%!important;box-sizing:border-box;padding:12px 14px!important;border-radius:12px!important;border:2px solid #fff!important;background:#fff!important;color:#0e2a52!important;font:16px Inter,system-ui,sans-serif!important;min-height:46px}.lettrehero #sib-container input::placeholder{font-family:Inter,system-ui,sans-serif!important}.lettrehero .sib-form-block__button{width:100%;cursor:pointer}.lettrehero .sib-form-block{padding:6px 0!important}.lettrehero .entry__error{color:#ffb4b4!important}</style><style>.lettrehero #sib-container .entry__label{font-family:Inter,system-ui,sans-serif!important}.lettrehero #sib-container .sib-form-block__button{font-family:Inter,system-ui,sans-serif!important}.lettrehero #sib-container input::placeholder{color:#8fa3bd!important}</style>'
BREVO_FORM_HTML = '<div\n    class="sib-form"\n      >\n    <div\n      id="sib-form-container"\n      class="sib-form-container">\n      <div\n        id="error-message" role="alert" aria-atomic="true"\n        class="sib-form-message-panel"\n        style="font-family:Helvetica, sans-serif; font-size:16px; text-align:left; color:#661d1d; background-color:#ffeded; border-color:#ff4949; border-radius:3px;\n        max-width:540px;"\n      >\n        <div class="sib-form-message-panel__text sib-form-message-panel__text--center">\n          <svg viewBox="0 0 512 512" class="sib-icon sib-notification__icon" aria-hidden="true" focusable="false">\n            <path d="M256 40c118.621 0 216 96.075 216 216 0 119.291-96.61 216-216 216-119.244 0-216-96.562-216-216 0-119.203 96.602-216 216-216m0-32C119.043 8 8 119.083 8 256c0 136.997 111.043 248 248 248s248-111.003 248-248C504 119.083 392.957 8 256 8zm-11.49 120h22.979c6.823 0 12.274 5.682 11.99 12.5l-7 168c-.268 6.428-5.556 11.5-11.99 11.5h-8.979c-6.433 0-11.722-5.073-11.99-11.5l-7-168c-.283-6.818 5.167-12.5 11.99-12.5zM256 340c-15.464 0-28 12.536-28 28s12.536 28 28 28 28-12.536 28-28-12.536-28-28-28z"/>\n          </svg>\n          <span class="sib-form-message-panel__inner-text">\n            \n              \n                Nous n&#39;avons pas pu confirmer votre inscription.\n              \n            \n          </span>\n        </div>\n      </div>\n      <div></div>\n      <div\n        id="success-message" role="status" aria-atomic="true"\n        class="sib-form-message-panel"\n        style="font-family:Helvetica, sans-serif; font-size:16px; text-align:left; color:#085229; background-color:#e7faf0; border-color:#13ce66; border-radius:3px;\n        max-width:540px;"\n      >\n        <div class="sib-form-message-panel__text sib-form-message-panel__text--center">\n          <svg viewBox="0 0 512 512" class="sib-icon sib-notification__icon" aria-hidden="true" focusable="false">\n            <path d="M256 8C119.033 8 8 119.033 8 256s111.033 248 248 248 248-111.033 248-248S392.967 8 256 8zm0 464c-118.664 0-216-96.055-216-216 0-118.663 96.055-216 216-216 118.664 0 216 96.055 216 216 0 118.663-96.055 216-216 216zm141.63-274.961L217.15 376.071c-4.705 4.667-12.303 4.637-16.97-.068l-85.878-86.572c-4.667-4.705-4.637-12.303.068-16.97l8.52-8.451c4.705-4.667 12.303-4.637 16.97.068l68.976 69.533 163.441-162.13c4.705-4.667 12.303-4.637 16.97.068l8.451 8.52c4.668 4.705 4.637 12.303-.068 16.97z"/>\n          </svg>\n          <span class="sib-form-message-panel__inner-text">\n            \n            \n                Presque fini ! Cliquez sur le lien dans l\'e-mail de confirmation que vous venez de recevoir pour valider votre inscription.\n             \n            \n          </span>\n        </div>\n      </div>\n      <div></div>\n      <div\n        id="sib-container"\n        class="sib-container--large sib-container--vertical"\n      >\n          <form\n            id="sib-form"\n            method="POST"\n            action="https://56ce86e8.sibforms.com/serve/MUIFAEgAMXefLe4lWE_26jdvh7cgMuemFSKwkFDePT1cOyfER_ZNLE7R1S5UaB4RFdoQfU-CLjCTxpk2FNWqtIqHZIKT48sVWf66wtfij9YbODcG_fJ4_uoQZmYjTaOtLWTgS9w0WAAu-z6D2q8De4RWDxozyzxlmPg76o7R2i4hkZoK7h_XxqlVKA86i02x2JWBPIZtdEfepQykMg=="\n            data-type="subscription"\n          >\n            \n              \n              \n              \n              <div style="padding: 8px 0;">\n              \n                \n                  \n\n                \n              \n              </div>\n              \n            \n              \n              \n              \n              <div style="padding: 8px 0;">\n              \n                \n                  \n\n                \n              \n              </div>\n              \n            \n              \n              \n              \n              <div style="padding: 8px 0;">\n              \n                \n                  \n<div class="sib-input sib-form-block">\n  <div class="form__entry entry_block">\n    <div\n      class="form__label-row "\n    >\n      \n        \n        <label\n  class="entry__label"\n  \n  style="font-weight: 700; text-align: left; font-family:Helvetica, sans-serif; font-size:16px; font-weight:700; text-align:left; color:#ffffff;"\n   for="EMAIL" \n   data-required="*" \n>Votre e-mail</label>\n\n      \n\n      \n        <div class="entry__field">\n          \n            <input\n              aria-describedby="sib-field-3-help"\n              class="input "\n              \n              type="text"\n              id="EMAIL"\n              name="EMAIL"\n              autocomplete="email"\n              \n                value=""\n                \n                \n              \n              \n                placeholder="EMAIL"\n              \n               data-required="true" \n               required \n            />\n          \n        </div>\n      \n      </div>\n\n<div\n  id="sib-field-3-error"\n  class="entry__error entry__error--primary"\n  style="font-family:Helvetica, sans-serif; font-size:16px; text-align:left; color:#661d1d; background-color:#ffeded; border-color:#ff4949; border-radius:3px;"\n>\n</div>\n\n\n    \n      <div\n          id="sib-field-3-help" class="entry__specification"\n          style="font-family:Helvetica, sans-serif; font-size:12px; text-align:left; color:#8390A4; text-align: left "\n      ></div>\n    \n  </div>\n</div>\n\n\n                \n              \n              </div>\n              \n            \n              \n              \n              \n              <div style="padding: 8px 0;">\n              \n                \n                  \n<div class="sib-input sib-form-block">\n  <div class="form__entry entry_block">\n    <div\n      class="form__label-row "\n    >\n      \n        \n        <label\n  class="entry__label"\n  \n  style="font-weight: 700; text-align: left; font-family:Helvetica, sans-serif; font-size:16px; font-weight:700; text-align:left; color:#ffffff;"\n   for="PRENOM" \n  \n>Votre prénom</label>\n\n      \n\n      \n        <div class="entry__field">\n          \n            <input\n              aria-describedby="sib-field-4-help"\n              class="input "\n              \n                maxlength="200"\n              \n              type="text"\n              id="PRENOM"\n              name="PRENOM"\n              autocomplete="off"\n              \n              \n                placeholder="PRENOM"\n              \n              \n              \n            />\n          \n        </div>\n      \n      </div>\n\n<div\n  id="sib-field-4-error"\n  class="entry__error entry__error--primary"\n  style="font-family:Helvetica, sans-serif; font-size:16px; text-align:left; color:#661d1d; background-color:#ffeded; border-color:#ff4949; border-radius:3px;"\n>\n</div>\n\n\n    \n      <div\n          id="sib-field-4-help" class="entry__specification"\n          style="font-family:Helvetica, sans-serif; font-size:12px; text-align:left; color:#8390A4; text-align: left "\n      ></div>\n    \n  </div>\n</div>\n\n\n                \n              \n              </div>\n              \n            \n              \n              \n              \n              <div style="padding: 8px 0;">\n              \n                \n                  <div\n  class="sib-form-block"\n   style="text-align: left" \n>\n  <button onclick="window.pbj&&pbj(\\\'clic_inscription\\\',\\\'accueil-lettre\\\')"\n    class="sib-form-block__button sib-form-block__button-with-loader"\n    style="font-family:Helvetica, sans-serif; font-size:16px; font-weight:700; text-align:center; color:#142A4C; background-color:#D6F03F; border-width:0px; border-radius:999px;"\n    form="sib-form"\n    type="submit"\n  >\n    <svg class="icon clickable__icon progress-indicator__icon sib-hide-loader-icon" viewBox="0 0 512 512">\n        <path d="M460.116 373.846l-20.823-12.022c-5.541-3.199-7.54-10.159-4.663-15.874 30.137-59.886 28.343-131.652-5.386-189.946-33.641-58.394-94.896-95.833-161.827-99.676C261.028 55.961 256 50.751 256 44.352V20.309c0-6.904 5.808-12.337 12.703-11.982 83.556 4.306 160.163 50.864 202.11 123.677 42.063 72.696 44.079 162.316 6.031 236.832-3.14 6.148-10.75 8.461-16.728 5.01z"/>\n    </svg>\n    Recevoir la lettre\n  </button>\n  \n  \n</div>\n\n                \n              \n              </div>\n              \n            \n\n            <input type="text" name="email_address_check" value="" class="input--hidden">\n\n            \n                <input type="hidden" name="locale" value="fr">\n            \n            \n          </form>\n      </div>\n    </div>\n  </div>'
BREVO_FORM_JS = '<script>\n      window.REQUIRED_CODE_ERROR_MESSAGE = \'Veuillez choisir un code pays\';\n      window.LOCALE = \'fr\';\n      \n      \n          \n      \n      window.EMAIL_INVALID_MESSAGE = window.SMS_INVALID_MESSAGE = "Les informations que vous avez fournies ne sont pas valides. Veuillez vérifier le format du champ et réessayer.";\n\n      \n      \n          \n      \n      window.REQUIRED_ERROR_MESSAGE = "Vous devez renseigner ce champ. ";\n\n      window.GENERIC_INVALID_MESSAGE = "Les informations que vous avez fournies ne sont pas valides. Veuillez vérifier le format du champ et réessayer.";\n\n      \n          window.INVALID_NUMBER = "Les informations que vous avez fournies ne sont pas valides. Veuillez vérifier le format du champ et réessayer.";\n      \n\n    \n      \n          window.INVALID_DATE = "Veuillez saisir une date valide";\n      \n\n      \n          window.REQUIRED_MULTISELECT_MESSAGE = \'Veuillez choisir au moins une option\';\n      \n\n      window.translation = {\n          common: {\n              selectedList: \'{quantity} liste sélectionnée\',\n              selectedLists: \'{quantity} listes sélectionnées\',\n              selectedOption: \'{quantity} sélectionné\',\n              selectedOptions: \'{quantity} sélectionnés\',\n          }\n      };\n\n      var AUTOHIDE = Boolean(0);\n  </script>\n\n\n\n<script>(function(){var done=false;function load(){if(done)return;done=true;var l=document.createElement(\'link\');l.rel=\'stylesheet\';l.href=\'https://sibforms.com/forms/end-form/build/sib-styles.css\';document.head.appendChild(l);var s=document.createElement(\'script\');s.src=\'https://sibforms.com/forms/end-form/build/main.js\';document.body.appendChild(s);}var c=document.getElementById(\'sib-form-container\');if(!c||!(\'IntersectionObserver\' in window)){load();return;}var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){load();io.disconnect();}},{rootMargin:\'800px\'});io.observe(c);c.addEventListener(\'pointerdown\',load,{once:true});c.addEventListener(\'focusin\',load,{once:true});})();</script>'

# Habillage minimal du formulaire lettre, limité à la carte lettre (classe .ltf) : les champs
# reprennent le modèle du formulaire d'avis (libellé au-dessus du champ, champ blanc bordé,
# hauteur 46 px, police 16 px) adapté à la carte sombre .nlph ; le bouton et le champ piège
# sont déjà habillés par les classes du site (.nlf button, .nlf .hp / .hp).
LETTRE_FORM_CSS = BREVO_FORM_CSS


def lettre_accueil(lang):
    """Bloc lettre de l'accueil (décision de Thierry, 21/12/2026) : placé juste sous le conseil
    du jour, AVANT le bandeau Continuer. FR : formulaire Brevo OFFICIEL intégré (markup + script
    sibforms, double opt-in liste n°3) — le formulaire maison sans le script Brevo ne partait pas
    (test du 21/12 au soir : aucun envoi, aucun message). Textes du formulaire adaptés au site,
    titre et description Brevo par défaut retirés (déjà portés par le bloc).
    EN/ES : bouton vers nl_url(lang), au même emplacement."""
    h = tr(lang, "La semaine complète, chaque dimanche", "The whole week, every Sunday", "La semana completa, cada domingo")
    p = tr(lang, "Les conseils de la semaine et les tournois près de chez vous, gratuitement, une fois par semaine. Le livret d'exercices est offert dès l'inscription.",
           "The week's tips and the tournaments near you, free, once a week. The drill booklet is free when you sign up.",
           "Los consejos de la semana y los torneos cerca de ti, gratis, una vez por semana. El cuaderno de ejercicios es gratis al apuntarte.")
    b = tr(lang, "Recevoir la lettre", "Get the letter", "Recibir la carta")
    s = tr(lang, "Gratuit, sans mot de passe. Votre adresse n'est jamais vendue.", "Free, no password. Your address is never sold.", "Gratis, sin contraseña. Tu dirección nunca se vende.")
    if lang == "fr":
        action = BREVO_FORM_HTML
        s = s + "<br>Un e-mail de confirmation validera votre inscription."
        head = BREVO_FORM_CSS
        tail = BREVO_FORM_JS
    else:
        action = f'<p><a class="nlbtn" href="{nl_url(lang)}" onclick="window.pbj&&pbj(\'clic_inscription\',\'accueil-lettre\')">{b}</a></p>'
        head = ""
        tail = ""
    return (head + f'<section class="band"><div class="wrap"><div class="price best nlph lettrehero"><h2 style="margin-top:0">{h}</h2>'
            f'<p>{p}</p>{action}'
            f'<small>{s}</small></div></div></section>' + tail)
def tuiles_accueil(lang):
    """Tuiles d'accès rapide de l'accueil (nouveaux écrans validés le 19/12/2026) : la carte et les tournois,
    les deux usages principaux après le conseil et la lettre. Mêmes cartes que les guides (classes existantes)."""
    cal = tr(lang, "/tournois-pickleball/", "/en/pickleball-tournaments/", "/es/torneos-pickleball/")
    c1 = (MAP_PATH[lang], tr(lang, "La carte", "The map", "El mapa"), tr(lang, "Où jouer près de chez moi", "Where to play near me", "Dónde jugar cerca de mí"),
          tr(lang, "Clubs, cours et terrains autour de vous, sur la carte.", "Clubs, lessons and courts around you, on the map.", "Clubes, clases y pistas cerca de ti, en el mapa."), "tuile-carte")
    c2 = (cal, tr(lang, "Tournois", "Tournaments", "Torneos"), tr(lang, "Les tournois qui arrivent", "Upcoming tournaments", "Los torneos que vienen"),
          tr(lang, "Le calendrier des tournois en France, près de chez vous.", "The tournament calendar in France, near you.", "El calendario de torneos en Francia, cerca de ti."), "tuile-tournois")
    cards = "".join(f'<a class="card" href="{h}" onclick="window.pbj&&pbj(\'clic_tuile\',\'{w}\')"><span class="k">{esc(k)}</span><h3>{esc(h3)}</h3><p>{esc(p)}</p></a>' for h, k, h3, p, w in (c1, c2))
    return f'<section class="band tint"><div class="wrap"><div class="grid hs tuiles">{cards}</div></div></section>'


def teaser(s):
    """Accroche d'un résumé de conseil : sa première phrase s'il en contient au moins deux,
    sinon le texte tronqué proprement à ~90 caractères (frontière de mot + « … »).
    Sert au bloc « conseil du jour » de l'accueil : le résumé complet ne se lit que sur la page du conseil."""
    s = re.sub(r"\s+", " ", s or "").strip()
    parts = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Þ\"«])", s)
    if len(parts) >= 2:
        first = parts[0]
        return first if len(first) <= 160 else first[:140].rsplit(" ", 1)[0] + "…"
    return s if len(s) <= 90 else s[:90].rsplit(" ", 1)[0] + "…"


def continuer_band(lang):
    """Bandeau « Continuer » : 3 portes internes (défi du jour, tournois, carte des clubs).
    Mêmes classes que les cartes existantes (card / grid), aucun style nouveau.
    Renvoie titre + grille ; chaque appelant l'enveloppe dans sa section habituelle."""
    jeu = tr(lang, "/jeu/", "/en/game/", "/es/juego/")
    cal = tr(lang, "/tournois-pickleball/", "/en/pickleball-tournaments/", "/es/torneos-pickleball/")
    items = [
        (jeu, tr(lang, "Le jeu", "The game", "El juego"),
         tr(lang, "Le défi du jour", "The daily challenge", "El reto del día"),
         tr(lang, "Un vrai match contre l'ordinateur, et un défi nouveau chaque jour. Gratuit, sans inscription.", "A real match against the computer, with a new challenge every day. Free, no sign-up.", "Un partido de verdad contra el ordenador, con un reto nuevo cada día. Gratis, sin registro.")),
        (cal, tr(lang, "Tournois", "Tournaments", "Torneos"),
         tr(lang, "Les tournois près de chez vous", "Tournaments near you", "Los torneos cerca de ti"),
         tr(lang, "Le calendrier des tournois en France, près de chez vous.", "The tournament calendar in France, near you.", "El calendario de torneos en Francia, cerca de ti.")),
        (MAP_PATH[lang], tr(lang, "La carte", "The map", "El mapa"),
         tr(lang, "La carte des clubs", "The club map", "El mapa de clubes"),
         tr(lang, "Clubs, cours et terrains autour de vous, sur la carte.", "Clubs, lessons and courts around you, on the map.", "Clubes, clases y pistas cerca de ti, en el mapa.")),
    ]
    cards = "".join(f'<a class="card cta" href="{h}"><span class="k">{esc(k)}</span><h3>{esc(ti)}</h3><p>{esc(de)}</p><span class="cgo" aria-hidden="true">→</span></a>' for h, k, ti, de in items)
    return f'<h2 style="margin-top:0">{tr(lang, "Continuer", "Keep going", "Seguir")}</h2><div class="grid">{cards}</div>'


_NEIGE_NOEL = """<canvas id="neige" aria-hidden="true" style="position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:9999"></canvas>
<script>(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;var c=document.getElementById('neige'),x=c.getContext('2d'),W,H,f=[],i,k;function r(){W=c.width=innerWidth;H=c.height=innerHeight}r();addEventListener('resize',r);for(i=0;i<80;i++)f.push({x:Math.random()*innerWidth,y:Math.random()*innerHeight,r:1+Math.random()*2.2,s:.4+Math.random()*.9,p:Math.random()*6.28});(function t(){x.clearRect(0,0,W,H);x.fillStyle='rgba(125,160,205,.85)';for(i=0;i<f.length;i++){k=f[i];k.y+=k.s;k.p+=.01;k.x+=Math.sin(k.p)*.4;if(k.y>H+4){k.y=-4;k.x=Math.random()*W}if(k.x>W+4)k.x=-4;if(k.x<-4)k.x=W+4;x.beginPath();x.arc(k.x,k.y,k.r,0,6.29);x.fill()}requestAnimationFrame(t)})()</script>"""


def home(lang, pages, tips, otips):
    t = T[lang]
    pre = PRE[lang]
    base = f"{pre}/{t['tips']}/"
    if lang == "fr":
        x0 = tips[0]
        with open(os.path.join(OUT, "tip-du-jour.json"), "w", encoding="utf-8") as f:
            json.dump({"date": x0[6] if len(x0) > 6 else "", "title": "Conseil du jour : " + x0[2], "summary": teaser(x0[3]), "url": f"{base}{x0[0]}/?utm_source=notification"}, f, ensure_ascii=False)
    os.makedirs(os.path.join(OUT, "widget"), exist_ok=True)
    with open(os.path.join(OUT, "widget", f"conseils-{lang}.json"), "w", encoding="utf-8") as f:
        json.dump([[f"{base}{x[0]}/", x[1], x[2], teaser(x[3]), x[6] if len(x) > 6 else ""] for x in tips], f, ensure_ascii=False)
    fresh = len(tips[0]) > 6 and tips[0][6] == TODAY.isoformat()
    idx = 0 if fresh else (TODAY - LAUNCH).days % len(tips)
    tip = tips[idx]
    fk = lambda j: tips[j][0] if lang == "fr" else otips[j][0]
    il = "en" if lang == "es" and not os.path.exists(os.path.join(ROOT, "static", "img", "scenes", f"{fk(0)}-es.png")) else lang
    data = json.dumps([[f"{base}{x[0]}/", x[1], x[2], teaser(x[3]), f"/img/scenes/{fk(j)}-{il}.png", x[6] if len(x) > 6 else ""] for j, x in enumerate(tips)], ensure_ascii=False)
    def gcard(p):
        k = PHOTOS.get(p["slug"])
        img = f'<img class="cimg" style="object-position:{POS.get(k, "50% 30%")}" src="/img/photos/{k}-900.jpg" alt="{esc(photo_alt(k, lang))}" loading="lazy" width="900" height="600">' if k else ""
        return f'<a class="card{" ph" if k else ""}" href="{pre}/{p["slug"]}/">{img}<span class="k">{esc(p["kicker"])}</span><h3>{esc(p["h1"])}</h3><p>{esc(p["desc"])}</p></a>'
    guides = "".join(gcard(p) for p in pages)
    latest = "".join(f'<a class="card ph" href="{base}{x[0]}/"><img class="cimg sc" src="/img/scenes/{fk(j)}-{il}.png" alt="" loading="lazy" width="300" height="{scenes.H}"><span class="k">{esc(x[1])}</span><h3>{esc(x[2])}</h3><p>{esc(teaser(x[3]))}</p></a>' for j, x in enumerate(tips[:6]))
    ev = "".join(f'<tr><td class="n">{esc(e["label"].get(lang, e["label"]["en"]))}</td><td>{esc(e["name"].get(lang, e["name"]["en"]))}</td><td>{esc(e["place"])}</td></tr>' for e in TOURNEYS[:5])
    cal = tr(lang, "/tournois-pickleball/", "/en/pickleball-tournaments/", "/es/torneos-pickleball/")
    avis_l = {"fr": ("/avis/", "Les avis des joueurs", "Lire les avis, donner le vôtre"), "en": ("/en/reviews/", "Player reviews", "Read them, add yours")}.get(lang)
    avis_c = (f'<a class="rowlink" href="{avis_l[0]}" onclick="window.pbj&&pbj(\'clic_avis\',\'accueil-haut\')"><span class="rlic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg></span><span class="rltx"><b>{avis_l[1]}</b><span class="rlav"><span class="rlst" id="hav-st" hidden aria-hidden="true"></span><span id="hav-m">{avis_l[2]}</span></span></span><svg class="pchev" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></a>') if avis_l else ""
    nl_h = tr(lang, "La lettre du dimanche", "The Sunday letter", "La carta del domingo")
    nl_p = tr(lang, "Gratuite, avec le livret d'exercices offert. Votre adresse n'est jamais vendue.", "Free. Your address is never sold.", "Gratis. Tu dirección nunca se vende.")
    # Nouveaux écrans validés le 19/12/2026 : le titre H1 de l'accueil FR devient la promesse de la maquette.
    # Le <title> et la meta description de l'accueil ne sont PAS touchés (gelés jusqu'au 29/12/2026, cf. TECHNIQUE.md).
    # La carte conseil passe en secondaire : le bouton d'inscription (nl_form) sort de la carte conseil de l'ACCUEIL
    # (inchangé sur toutes les autres pages). Ordre de l'accueil depuis le 21/12/2026 (décision de Thierry) :
    # héros+conseil, bloc lettre (lettre_accueil), bandeau Continuer, chiffres, tuiles, concours, programme, guides…
    hero_h = "Un conseil par jour. Tous les clubs de France, sur une carte." if lang == "fr" else t["hero_h"]
    body = f'''<section class="today"><div class="wrap">
<h1 class="todbrand">{hero_h}</h1>
<div class="mk" aria-hidden="true">{ICON.replace('width="36" height="36"', 'width="120" height="120" class="mklogo"').replace('pdj', 'pdm')}<div class="mkn">Pickleball <span>du Jour</span></div><p>{tr(lang, "Le seul rendez-vous quotidien du pickleball en français", "A pickleball tip every day", "Un consejo de pickleball cada día")}</p><p style="margin:8px 0 0;font-size:15.5px">{tr(lang, "Un site d'un passionné, pour les passionnés", "A site by a pickleball lover, for pickleball lovers", "Un sitio de un apasionado, para los apasionados")} <span style="white-space:nowrap"><svg width="15" height="15" viewBox="0 0 24 24" aria-hidden="true" style="vertical-align:-2px;fill:#E5484D"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg> — Thierry</span></p></div>
<div class="todgrid">
<article class="todcard" id="tod" style="position:relative"><span aria-hidden="true" style="position:absolute;top:-20px;right:-8px;width:66px;height:66px;z-index:5;transform:rotate(14deg);pointer-events:none"><svg viewBox="0 0 64 64" width="66" height="66"><path d="M8 44 C10 26 24 10 46 8 C52 7.5 56 11 54.5 16 C53.5 20 48 22 44 27 C39 33 38 39 40 44 Z" fill="#E5484D"/><rect x="4" y="42" width="44" height="10" rx="5" fill="#ffffff" stroke="#d9dee6" stroke-width="1"/><circle cx="52" cy="47" r="7" fill="#ffffff" stroke="#d9dee6" stroke-width="1"/></svg></span>
<a class="todpic" id="tod-ia" href="{base}{tip[0]}/" tabindex="-1" aria-hidden="true"><img id="tod-img" src="/img/scenes/{fk(idx)}-{il}.png" width="300" height="{scenes.H}" alt="" fetchpriority="high"></a>
<div class="todtxt"><p class="todmeta"><span class="lvl" id="tod-c">{esc(tip[1])}</span><span id="tod-d"></span></p>
<span class="mkl">{tr(lang, "Le conseil du jour", "Today's tip", "El consejo del día")}</span>
<h2 class="todh"><span class="sr">{t["tip_of_day"]} : </span><span id="tod-t">{esc(tip[2])}</span></h2>
<p id="tod-s">{esc(teaser(tip[3]))}</p>
<a class="btn ghost" id="tod-a" href="{base}{tip[0]}/">{t["read"]}</a>
{'<button class="notifbtn" id="nfb" type="button" hidden>' if PUSH_READY else '<button class="notifbtn" id="nfb-off" type="button" hidden>'}{tr(lang, "Recevoir le conseil chaque matin", "Get the tip every morning", "Recibir el consejo cada mañana")}</button><p class="notifmsg" id="nfm" aria-live="polite"></p></div>
</article>
<div class="todside">
{avis_c}
{'<a class="rowlink" href="' + test_url("fr", "accueil") + '" onclick="window.pbj&&pbj(\'clic_test_niveau\',\'accueil-fr\')"><span class="rlic g"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20V14M10 20V9M16 20V4M2 20h20"/></svg></span><span class="rltx"><b>Tester mon niveau</b><span class="rlav"><svg width="64" height="14" viewBox="0 0 64 16" aria-hidden="true" style="vertical-align:-2px"><rect x="0" y="12" width="9" height="4" rx="1.5" fill="#CFE08A"/><rect x="13" y="9" width="9" height="7" rx="1.5" fill="#B9D94A"/><rect x="26" y="6" width="9" height="10" rx="1.5" fill="#9CCB3B"/><rect x="39" y="3" width="9" height="13" rx="1.5" fill="#5FA84F"/><rect x="52" y="0" width="9" height="16" rx="1.5" fill="#2F7D57"/></svg><span style="margin-left:7px">de 2,0 à 5,0</span></span><span>14 cartes, 3 minutes, gratuit</span></span><svg class="pchev" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></a>' if lang == "fr" else ""}
</div></div></div></section>
{lettre_accueil(lang)}<section class="band"><div class="wrap">{continuer_band(lang)}</div></section>
{AVIS_SCORE_JS if lang == "fr" else ""}{chiffres_cles() if lang == "fr" else ""}{tuiles_accueil(lang)}{CONCOURS_BAND if lang == "fr" else ""}{'<section class="band"><div class="wrap">' + programme("accueil") + '</div></section>' if lang == "fr" else ""}{TELETHON if lang == "fr" else ""}<section class="band"><div class="wrap"><h2 style="margin-top:0">{t["guides"]}</h2><div class="grid hs">{guides}</div></div></section>
<section class="band tint"><div class="wrap"><h2 style="margin-top:0">{t["all_tips"]}</h2><div class="grid hs">{latest}</div><p><a href="{base}">{t["all_tips"]} →</a></p></div></section>
{"" if lang == "es" else f'<section class="band"><div class="wrap"><h2 style="margin-top:0">{"Les actus du pickleball" if lang == "fr" else "Pickleball news"}</h2><div class="grid actus">{news_cards(lang, sorted(NEWS, key=lambda n: n["date"], reverse=True)[:3])}</div><p><a href="{NEWS_PATH[lang]}">{"Toutes les actus" if lang == "fr" else "All the news"} →</a></p></div></section>'}
{'<section class="band tint"><div class="wrap"><a class="quizlink jeulink" href="/jeu/" onclick="window.pbj&&pbj(\'clic_jeu\',\'accueil\')"><b>Nouveau : le jeu de pickleball, avec un défi chaque jour</b> Un vrai match contre l\'ordinateur sur votre téléphone, avec les règles officielles. Gratuit, sans inscription →</a></div></section>' if lang == "fr" else ""}
{'<section class="band tint"><div class="wrap"><a class="quizlink jeulink" href="/en/game/" onclick="window.pbj&&pbj(\'clic_jeu\',\'home-en\')"><b>New: the pickleball game, with a daily challenge</b> A real match against the computer on your phone, played by the official rules. Free, no sign-up →</a></div></section>' if lang == "en" else ""}
{avis_block("accueil") if lang == "fr" else ""}
<section class="band"><div class="wrap"><div><h2 style="margin-top:0">{t["events"]}</h2><div class="tbl"><table><tbody>{ev}</tbody></table></div><p><a href="{cal}">{t["see_cal"]} →</a></p></div>
</div></section>
<script>{{const D={data};const L=new Date(2026,10,27);const T=new Date();const iso=T.getFullYear()+'-'+String(T.getMonth()+1).padStart(2,'0')+'-'+String(T.getDate()).padStart(2,'0');const n=Math.floor((new Date().setHours(0,0,0,0)-L.getTime())/864e5);const i=D[0][5]===iso?0:((n%D.length)+D.length)%D.length;const x=D[i];document.getElementById('tod-c').textContent=x[1];
document.getElementById('tod-t').textContent=x[2];document.getElementById('tod-s').textContent=x[3];document.getElementById('tod-a').href=x[0];const im=document.getElementById('tod-img');im.src=x[4];im.alt=x[2];document.getElementById('tod-ia').href=x[0];const dd=new Date().toLocaleDateString('{dict(fr="fr-FR", en="en-GB", es="es-ES")[lang]}',{{weekday:'long',day:'numeric',month:'long',year:'numeric'}});document.getElementById('tod-d').textContent=dd.charAt(0).toUpperCase()+dd.slice(1);}}</script>'''
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Pickleball du Jour", "url": SITE + t["home"], "inLanguage": lang,
           "description": t["hero_p"], "publisher": {"@type": "Organization", "@id": SITE + "/#organization", "name": "Pickleball du Jour", "url": SITE, "logo": SITE + "/img/icon-512.png", "founder": AUTHOR,
           "sameAs": ["https://www.facebook.com/profile.php?id=100079488213913", "https://www.youtube.com/@thierrygarotfr", "https://www.linkedin.com/in/thierry-garot"]}}]
    title = tr(lang, "Pickleball en France : conseils et tournois | Pickleball du Jour", "Pickleball du Jour · One pickleball tip a day", "Pickleball du Jour · Un consejo de pickleball al día")
    hdesc = "Découvrez le pickleball : règles, raquettes, clubs, tournois, exercices et conseils personnalisés pour débuter et progresser à tous les niveaux." if lang == "fr" else t["hero_p"]
    body = body + _NEIGE_NOEL
    _home_html = layout(lang, t["home"], title, hdesc, body, "/" if lang == "en" else "/en/", ld)
    # Audit 19/12/2026 : l'image du conseil du jour est l'élément principal du premier écran -> preload + fetchpriority.
    _home_html = _home_html.replace('<link rel="stylesheet"', f'<link rel="preload" as="image" href="/img/scenes/{fk(idx)}-{il}.png" fetchpriority="high"><link rel="stylesheet"', 1)
    write(t["home"], _home_html)
    return t["home"]


def article_pages():
    """Articles ciblés FR (content/articles.py) : même gabarit que les guides, avec date de publication."""
    lang, t, out = "fr", T["fr"], []
    for a in ARTICLES:
        path = f"/{a['slug']}/"
        cr, crld = crumbs(lang, [(a["h1"], None)])
        fq, fqld = faq_html(lang, a["faq"])
        d = datetime.date.fromisoformat(a["date"])
        art = {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"], "inLanguage": lang,
               "datePublished": a["date"], "dateModified": max(d, TODAY).isoformat() if TODAY >= d else a["date"], "author": AUTHOR,
               "publisher": {"@type": "Organization", "@id": SITE + "/#organization", "name": "Pickleball du Jour", "url": SITE}, "mainEntityOfPage": SITE + path}
        rel = "".join(f'<a class="card" href="/{x["slug"]}/"><span class="k">{esc(x["kicker"])}</span><h3>{esc(x["h1"])}</h3></a>' for x in [x for x in ARTICLES if x["slug"] != a["slug"]][:3] + PFR[:6 - min(3, len(ARTICLES) - 1)])
        body = f'''<div class="wrap page">{cr}<div class="read">
<h1>{esc(a["h1"])}</h1>
<div class="answer"><strong>{t["short"]}</strong>{esc(a["answer"])}</div>
{share_bar("fr", path, a.get("h1") or a.get("title", ""), True)}
{fill(a["body"], lang)}
{share_bar("fr", path, a.get("h1") or a.get("title", ""))}
{prochains_tournois()}
{signup(lang, "article")}
{fq}
<p class="meta byline">{esc(a["kicker"])} · {t["updated"]} <time datetime="{a["date"]}">{t["date_fmt"](d)}</time> · {t["by"]}</p>
</div>
<h2>{t["guides"]}</h2><div class="grid">{rel}</div></div>'''
        write(path, layout(lang, path, a["title"] + " | Pickleball du Jour", a["desc"], body, None, [art, crld, fqld], "article"))
        out.append(path)
    return out


def extra_pages(lang):
    out = []
    for e in EXTRA[lang]:
        cr, crld = crumbs(lang, [(e["h1"], None)])
        body = f'<div class="wrap page">{cr}<div class="read"><h1>{esc(e["h1"])}</h1>{e["body"]}</div></div>'
        lds = [crld]
        if e.get("profile"):
            lds.append({"@context": "https://schema.org", "@type": "ProfilePage", "url": SITE + e["path"], "inLanguage": lang, "name": e["title"],
                        "mainEntity": dict(AUTHOR, image=SITE + "/img/thierry-garot.jpg", jobTitle=tr(lang, "Fondateur de Pickleball du Jour", "Founder of Pickleball du Jour", "Fundador de Pickleball du Jour"),
                                           description=e["desc"])})
        write(e["path"], layout(lang, e["path"], e["title"], e["desc"], body, e["alt"], lds, og_img=e.get("og")))
        out.append(e["path"])
    return out


def rss(lang, tips, otips):
    from email.utils import format_datetime
    t = T[lang]
    pre = PRE[lang]
    base = f"{pre}/{t['tips']}/"
    title = tr(lang, "Pickleball du Jour : le conseil du jour", "Pickleball du Jour: tip of the day", "Pickleball du Jour: el consejo del día")
    items = []
    for i, tip in enumerate(sorted(tips, key=lambda x: (x[6] if len(x) > 6 else "", -tips.index(x)), reverse=True)[:30]):
        slug, cat, ti, summary, body, drill = tip[:6]
        d = datetime.datetime.fromisoformat((tip[6] if len(tip) > 6 else LAUNCH.isoformat()) + "T06:45:00+01:00") - datetime.timedelta(minutes=i)
        url = SITE + base + slug + "/"
        fkey = slug if lang == "fr" else otips[tips.index(tip)][0]
        png = f"/img/scenes/{fkey}-{'en' if lang == 'es' else lang}.png"
        img = f'<p><img src="{SITE}{png}" alt="{html.escape(ti, quote=True)}" width="600" style="max-width:100%;height:auto"></p>' if os.path.exists(os.path.join(ROOT, "static", png.lstrip("/"))) else ""
        desc = img + f"<p><strong>{html.escape(summary, quote=False)}</strong></p>{body}<p><em>{t['try']}{' :' if lang == 'fr' else ':'}</em> {html.escape(drill, quote=False)}</p><p><a href=\"{url}\">{t['read']}</a></p>"
        items.append(f"<item><title>{html.escape(ti, quote=False)}</title><link>{url}</link><guid isPermaLink=\"true\">{url}</guid><category>{html.escape(cat, quote=False)}</category><pubDate>{format_datetime(d)}</pubDate><description><![CDATA[{desc}]]></description></item>")
    xml = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{title}</title><link>{SITE}{t["home"]}</link><atom:link href="{SITE}{base}feed.xml" rel="self" type="application/rss+xml"/><description>{html.escape(t["hero_p"])}</description><language>{lang}</language>{"".join(items)}</channel></rss>'
    path = os.path.join(OUT, (base + "feed.xml").lstrip("/"))
    with open(path, "w", encoding="utf-8") as f:
        f.write(xml)


def langgroup(path):
    lang, alt = REG[path]
    en = path if lang == "en" else None
    if lang == "fr" and alt and REG.get(alt, (None, None)) == ("en", path):
        en = alt
    if lang == "es" and alt and REG.get(alt, (None, None))[0] == "en":
        en = alt
    g = {lang: path}
    if en:
        g["en"] = en
        fr = REG[en][1]
        if fr and REG.get(fr, (None, None)) == ("fr", en):
            g["fr"] = fr
        es = ES_OF.get(en)
        if es:
            g["es"] = es
    return g


ES_OF = {}


def _page_file(path):
    """Fichier HTML réel d'un chemin du registre, ou None s'il n'existe pas (correctif 19/12/2026).
    Trois formes coexistent : page répertoire (« /x/ » -> x/index.html) ; page « fichier .html » dont
    l'adresse canonique est sans barre (fiches, pages villes, départements) : la vraie page est le fichier
    « <chemin>.html » et le répertoire « <chemin>/ » ne contient que la redirection barre finale — ouvrir
    le répertoire lui-même plantait le build (IsADirectoryError) ; fichier direct (« /404.html »)."""
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    elif os.path.isdir(full):
        if os.path.isfile(full + ".html"):
            return full + ".html"
        full = os.path.join(full, "index.html")
    return full if os.path.isfile(full) else None


def langlinks(urls):
    """Après génération : balises hreflang à 3 langues et sélecteur de langue sur chaque page."""
    ES_OF.clear()
    for p, (l, a) in REG.items():
        if l == "es" and a:
            ES_OF[a] = p
    for path, (lang, alt) in REG.items():
        full = _page_file(path)
        if not full:
            continue
        g = langgroup(path)
        hl = ""
        if len(g) > 1:
            hl = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{g[l]}">' for l in LANGS if l in g)
            hl += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{g.get("fr", g.get("en"))}">'
        others = [l for l in LANGS if l != lang]
        href = {l: g.get(l, T[l]["home"]) for l in others}
        top = '<span class="langtop">' + " ".join(f'<a href="{href[l]}" hreflang="{l}" lang="{l}" aria-label="{LANG_NAME[l]}">{l.upper()}</a>' for l in others) + "</span>"
        nav = "".join(f'<a class="lang" href="{href[l]}" hreflang="{l}" lang="{l}">{LANG_NAME[l]}</a>' for l in others)
        foot = "".join(f'<li><a href="{href[l]}" hreflang="{l}" lang="{l}">{LANG_NAME[l]}</a></li>' for l in others)
        with open(full, encoding="utf-8") as f:
            h = f.read()
        h = h.replace("<!--HREFLANG-->", hl, 1).replace("<!--LANGTOP-->", top, 1).replace("<!--LANGNAV-->", nav, 1).replace("<!--LANGFOOT-->", foot, 1)
        with open(full, "w", encoding="utf-8") as f:
            f.write(h)


def annonces_json():
    """Bulle « Nouveau sur la carte » / « Bientôt » (static/annonces.js) : clubs ajoutés ces 14 derniers jours
    et tournois des 15 prochains jours. Choix de Thierry du 07/12/2026 (formule 2 : petite bulle, une fois par visite)."""
    import datetime as _dt, json as _json
    from content.clubs import CLUBS
    from content.local_tourneys import LOCAL
    from mapview import club_id
    MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    today = _dt.date.today()
    items = []
    recent = [c for c in CLUBS if len(c) > 10 and c[10] and c[10] >= (today - _dt.timedelta(days=14)).isoformat()]
    recent.sort(key=lambda c: c[10], reverse=True)
    for c in recent[:60]:
        items.append({"id": "c-" + club_id(c[0], c[3]), "k": "Nouveau sur la carte",
                      "t": f"{c[0]}, à {c[2]} ({c[3]})", "c": "Voir la fiche", "u": "/carte/?club=" + club_id(c[0], c[3])})
    fin = (today + _dt.timedelta(days=15)).isoformat()
    for t in sorted(LOCAL, key=lambda t: t[0]):
        if today.isoformat() <= t[0] <= fin:
            d = _dt.date.fromisoformat(t[0])
            quand = "aujourd'hui" if d == today else ("demain" if d == today + _dt.timedelta(days=1) else f"le {d.day if d.day > 1 else '1er'} {MOIS[d.month - 1]}")
            items.append({"id": "t-" + t[0] + "-" + club_id(t[2], t[4]), "k": "Tournoi " + quand,
                          "t": (f"{t[2]} ({t[4]})" if t[3].lower() in t[2].lower() else f"{t[2]}, {t[3]} ({t[4]})"), "c": "Tous les tournois", "u": "/tournois-pickleball/#recherche"})
    write("/annonces.json", _json.dumps({"maj": today.isoformat(), "items": items}, ensure_ascii=False))


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    assert len(PFR) == len(PEN) and len(TFR) == len(TEN), "FR/EN content must match"
    urls = []
    if len(PES) != len(PEN):
        print("ATTENTION : guides ES et EN pas alignés, compléter content/pages_es.py")
    en_of_fr = {f[0]: e[0] for f, e in zip(TFR, TEN)}
    TES = [tuple(TES_BY_FR[f[0]]) + (f[6] if len(f) > 6 else LAUNCH.isoformat(),) for f in TFR if f[0] in TES_BY_FR]
    TES_O = [(f[0], en_of_fr[f[0]]) for f in TFR if f[0] in TES_BY_FR]
    for lang, pages, other, tips, otips in (("fr", PFR, PEN, TFR, TEN), ("en", PEN, PFR, TEN, TFR), ("es", PES, PEN, TES, TES_O)):
        urls.append(home(lang, pages, tips, otips))
        for p, o in zip(pages, other):
            urls.append(pillar(lang, p, o["slug"]))
        urls += tip_pages(lang, tips, otips)
        urls += extra_pages(lang)
        if lang != "es":
            urls.append(news_page(lang))
        merci_page(lang)
        if lang == "fr":
            merci_plan_page()
        urls.append(credits_page(lang))
        urls.append(partners_page(lang))
        urls.append(event_page(lang))
        if lang == "fr":
            region_pages()  # pages /bienvenue/ : noindex + canonique carte, hors sitemap (audit 19/12/2026)
            urls.append(kit_club_page())
            urls.extend(ville_pages())
            urls.extend(departement_pages())
            urls.extend(materiel_pages())
            urls.append(carnet_page())
            urls.append(barometre_page())
            urls.append(classements_page())
        if lang == "en":
            urls.append(game_page_en())
        if lang == "es":
            urls.append(game_page_es())
        urls.append(club_page(lang))
        urls.append(map_page(lang))
        urls.append(contact_page(lang))
        if lang == "fr":
            urls += fiche_pages()
        plus_page(lang)  # page utilitaire : noindex et hors sitemap (audit 19/12/2026)
        if lang == "fr":
            urls.append(quiz_page())
            urls.append(jeu_page())
            urls.append(seances_page())
            urls += seance_pages()
            urls.append(avis_page())
            urls.append(tirage_page())
            urls += article_pages()
        if lang == "en":
            urls.append(avis_page_en())
        rss(lang, tips, otips)
    shutil.copy(os.path.join(ROOT, "static", "style.css"), os.path.join(OUT, "style.css"))
    shutil.copy(os.path.join(ROOT, "static", "widget.js"), os.path.join(OUT, "widget.js"))
    shutil.copy(os.path.join(ROOT, "static", "annonces.js"), os.path.join(OUT, "annonces.js"))
    shutil.copy(os.path.join(ROOT, "static", "carte-fond.json"), os.path.join(OUT, "carte-fond.json"))  # fond de la carte (Natural Earth, domaine public)
    annonces_json()
    shutil.copy(os.path.join(ROOT, "static", "img", "icone.svg"), os.path.join(OUT, "favicon.svg"))
    os.makedirs(os.path.join(OUT, "admin"), exist_ok=True)
    with open(os.path.join(OUT, "admin", "seances.json"), "w", encoding="utf-8") as _f:
        json.dump({x["slug"]: {"t": x["title"], "l": x["level"]} for x in SESSIONS}, _f, ensure_ascii=False)
    os.makedirs(os.path.join(OUT, "admin"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "static", "admin.html"), os.path.join(OUT, "admin", "index.html"))
    # Coordonnées des communes connues (clubs, profs, tournois) pour la carte des abonnés de la console :
    # elle place ces villes tout de suite, sans attendre le service de géolocalisation (demande du 12/12/2026)
    import mapview as _mv, unicodedata as _ud
    def _nk(s):
        s = _ud.normalize("NFD", str(s).lower()); s = "".join(ch for ch in s if _ud.category(ch) != "Mn")
        return " ".join(s.replace("-", " ").replace("'", " ").replace("’", " ").split())
    _geo = {}
    for _p in _mv.points("fr"):
        _c = str(_p["c"]).split("(")[0].strip()
        if _c and _p.get("la") is not None:
            _geo.setdefault(f"{_nk(_c)}|{_p['y']}", [round(_p["la"], 3), round(_p["lo"], 3)])
    with open(os.path.join(OUT, "admin", "geo.json"), "w", encoding="utf-8") as _f:
        json.dump(_geo, _f, ensure_ascii=False, separators=(",", ":"))
    # Bible technique (TECHNIQUE.md) et version en ligne, affichées dans la console (demande du 12/12/2026)
    from tools.md_html import convert as _md
    os.makedirs(os.path.join(OUT, "admin", "bible"), exist_ok=True)
    _bib = _md(open(os.path.join(ROOT, "TECHNIQUE.md"), encoding="utf-8").read())
    with open(os.path.join(OUT, "admin", "bible", "index.html"), "w", encoding="utf-8") as _f:
        _f.write('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                 '<meta name="robots" content="noindex,nofollow"><title>Bible technique · Pickleball du Jour</title><style>'
                 'body{font:16px/1.6 Inter,system-ui,sans-serif;color:#1b2430;background:#f6f7f9;margin:0}main{max-width:920px;margin:0 auto;padding:24px 18px 60px}'
                 'h1{color:#1E3A5F;font-size:30px}h2{color:#1E3A5F;margin-top:36px;border-top:2px solid #F97316;padding-top:14px}h3{color:#1E3A5F}'
                 'table{width:100%;border-collapse:collapse;background:#fff;font-size:14px;margin:10px 0}td,th{border:1px solid #e3e7ee;padding:7px 9px;text-align:left;vertical-align:top}'
                 'th{background:#FFF7ED}code{background:#eef1f5;padding:1px 5px;border-radius:5px;font-size:13px}pre{background:#1E3A5F;color:#fff;padding:14px;border-radius:10px;overflow:auto}'
                 'pre code{background:none;color:inherit}a{color:#c2410c}.top{display:inline-block;margin-bottom:10px}</style></head><body><main>'
                 '<a class="top" href="/admin/">← Retour à la console</a>' + _bib + '</main></body></html>')
    import subprocess as _sp, importlib.metadata as _im, re as _re
    try:
        _sha = _sp.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except Exception:
        _sha = ""
    _deps = {}
    for _p in ["playwright", "cryptography", "pillow", "numpy", "reportlab", "sherpa-onnx"]:
        try:
            _deps[_p] = _im.version(_p)
        except Exception:
            _deps[_p] = None
    _lf = _re.search(r"Leaflet ([0-9.]+)", open(os.path.join(ROOT, "static", "vendor", "leaflet", "leaflet.js"), encoding="utf-8").read(400))
    _deps["leaflet"] = _lf.group(1) if _lf else None
    import platform as _pl
    _deps["python"] = _pl.python_version()
    with open(os.path.join(OUT, "admin", "versions.json"), "w", encoding="utf-8") as _f:
        json.dump({"commit": _sha, "build": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                   "depot": "https://github.com/tgarot559/pickleballdujour", "dependances": _deps,
                   "pages_html": sum(len([x for x in fs if x.endswith(".html")]) for _d, _s, fs in os.walk(OUT))}, _f, ensure_ascii=False, indent=1)
    os.makedirs(os.path.join(OUT, "admin", "messagerie"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "static", "admin-messagerie.html"), os.path.join(OUT, "admin", "messagerie", "index.html"))
    # Page Entreprises (page autonome fournie par Thierry, 10/12/2026), FR uniquement
    os.makedirs(os.path.join(OUT, "entreprises"), exist_ok=True)
    with open(os.path.join(ROOT, "static", "entreprises", "index.html"), encoding="utf-8") as f:
        ent = f.read()
    ent = ent.replace("</body>", "<script>{const A='https://pickleballdujour-stats.thierry-garot-17.workers.dev/hit';try{if(!localStorage.getItem('pbj_optout')){const q=new URLSearchParams(location.search);navigator.sendBeacon(A,JSON.stringify({p:location.pathname,r:document.referrer,l:navigator.language,w:innerWidth,u:q.get('utm_source')||'',e:'',v:''}))}}catch(x){}}</script>\n</body>")
    with open(os.path.join(OUT, "entreprises", "index.html"), "w", encoding="utf-8") as f:
        f.write(ent)
    urls.append("/entreprises/")
    calendrier_admin()
    try:
        from tools.plan_bilan import render as _pr, slug as _ps
        from content.plan_bilan import PLAN as _PP
        os.makedirs(os.path.join(OUT, "admin", "plan"), exist_ok=True)
        _idx = []
        for _lv in _PP:
            _idx.append(f"<h2>{esc(_lv)}</h2><ol>")
            for _n in range(1, 5):
                _r = _pr(_lv, _n)
                _f = f"{_ps(_lv)}-{_n}.html"
                with open(os.path.join(OUT, "admin", "plan", _f), "w", encoding="utf-8") as _o:
                    _o.write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + esc(_r["objet"]) + '</title></head><body style="background:#eef2f7;margin:0;padding:16px"><p style="font:14px Arial;max-width:600px;margin:0 auto 10px"><b>Objet :</b> ' + esc(_r["objet"]) + '</p>' + _r["html"].replace("{prenom}", "Thierry") + "</body></html>")
                _idx.append(f'<li><a href="{_f}">Semaine {_n} : {esc(_r["objet"].split(" : ", 1)[1])}</a></li>')
            _idx.append("</ol>")
        with open(os.path.join(OUT, "admin", "plan", "index.html"), "w", encoding="utf-8") as _o:
            _o.write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Plan de progression · aperçus</title></head><body style="font:16px/1.5 Arial;max-width:640px;margin:20px auto;padding:0 16px"><h1>Plan de progression du bilan : les 16 e-mails</h1><p>Un e-mail par semaine pendant 4 semaines, selon le niveau trouvé par le bilan.</p>' + "".join(_idx) + "</body></html>")
    except Exception as _x:
        print("Aperçus du plan : erreur", _x)
    for short, _u in (("inscription", NL_URL), ("en/signup", "https://thierry-garot.tinypages.co/newsletter-pickleball-du-jour-en"), ("es/apuntarse", "https://thierry-garot.tinypages.co/newsletter-pickleball-du-jour-es")):
        os.makedirs(os.path.join(OUT, short), exist_ok=True)
        with open(os.path.join(OUT, short, "index.html"), "w") as f:
            f.write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={_u}"><title>Pickleball du Jour</title></head><body><script>location.replace("{_u}")</script><p><a href="{_u}">→</a></p></body></html>')
    for _cf in ("carnet.js", "carnet-app.js", "carnet.css", "simulateur.js"):
        shutil.copy(os.path.join(ROOT, "static", _cf), os.path.join(OUT, _cf))
    shutil.copytree(os.path.join(ROOT, "static", "img"), os.path.join(OUT, "img"))
    shutil.copytree(os.path.join(ROOT, "static", "fonts"), os.path.join(OUT, "fonts"), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(ROOT, "static", "seances")):
        shutil.copytree(os.path.join(ROOT, "static", "seances"), os.path.join(OUT, "seances"), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(ROOT, "static", "vendor")):
        shutil.copytree(os.path.join(ROOT, "static", "vendor"), os.path.join(OUT, "vendor"), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(ROOT, "static", "livret")):
        shutil.copytree(os.path.join(ROOT, "static", "livret"), os.path.join(OUT, "livret"))
        # Lien de téléchargement suivi (e-mail de bienvenue) : compte le téléchargement puis ouvre le PDF
        os.makedirs(os.path.join(OUT, "livret", "telecharger"), exist_ok=True)
        with open(os.path.join(OUT, "livret", "telecharger", "index.html"), "w") as f:
            f.write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Livret d\'exercices · Pickleball du Jour</title></head><body style="font-family:system-ui;padding:24px">'
                    '<p>Ouverture du livret… <a id="l" href="/livret/exercices-pickleball.pdf">Cliquez ici s\'il ne s\'ouvre pas</a>.</p>'
                    '<script>(function(){var q=new URLSearchParams(location.search),l=q.get("l")||"fr",s=q.get("src")||"lien",p=l==="fr"?"/livret/exercices-pickleball.pdf":"/livret/pickleball-drills.pdf";document.getElementById("l").href=p;'
                    'var d=JSON.stringify({p:"/livret/",r:"",l:navigator.language,w:innerWidth,u:s,e:"telechargement_livret",v:l+"|"+s});'
                    'try{if(!localStorage.getItem("pbj_optout"))navigator.sendBeacon("https://pickleballdujour-stats.thierry-garot-17.workers.dev/hit",d)}catch(e){}'
                    'setTimeout(function(){location.replace(p)},350)})()</script></body></html>')
    with open(os.path.join(OUT, "manifest.webmanifest"), "w") as f:
        json.dump({"id": "/", "name": "Pickleball du Jour", "short_name": "Pickleball", "description": "Un conseil de pickleball par jour, des séances vidéo de 30 secondes et les tournois près de chez vous.",
                   "lang": "fr", "start_url": "/?utm_source=app", "scope": "/", "display": "standalone", "orientation": "portrait", "background_color": "#ffffff", "theme_color": "#1f5fbf", "categories": ["sports", "education"],
                   "icons": [{"src": "/img/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"}, {"src": "/img/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}],
                   "shortcuts": [{"name": "Le conseil du jour", "url": "/?utm_source=app"}, {"name": "Noter une partie", "url": "/mon-carnet/#partie"}, {"name": "Séances vidéo", "url": "/seances/"}, {"name": "Trouver un tournoi", "url": "/tournois-pickleball/"}, {"name": "Mon bilan", "url": "/progresser/"}, {"name": "Carte", "url": "/carte/"}, {"name": "Actus", "url": "/actus/"}]}, f)
    with open(os.path.join(OUT, "CNAME"), "w") as f:
        f.write("pickleballdujour.fr\n")
    # Fichiers de validation moteurs (Search Console, IndexNow) servis à la racine
    rootdir = os.path.join(ROOT, "static", "root")
    if os.path.isdir(rootdir):
        for fn in os.listdir(rootdir):
            shutil.copy(os.path.join(rootdir, fn), os.path.join(OUT, fn))
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    with open(os.path.join(ROOT, "static", "sw.js"), encoding="utf-8") as f:
        swsrc = f.read().replace("__VERSION__", CSSV + "-" + __import__("hashlib").md5("".join(_carnet_v(x) for x in ("carnet.css", "carnet.js", "carnet-app.js")).encode()).hexdigest()[:6]).replace("__CARNET__", json.dumps(["/mon-carnet/", "/carnet.css?v=" + _carnet_v("carnet.css"), "/carnet.js?v=" + _carnet_v("carnet.js"), "/carnet-app.js?v=" + _carnet_v("carnet-app.js")]))
    with open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8") as f:
        f.write(swsrc)
    write("/hors-ligne/", layout("fr", "/hors-ligne/", "Hors connexion · Pickleball du Jour", "Vous êtes hors connexion.", '''<div class="wrap page"><h1>Vous êtes hors connexion</h1><p class="lead">Pas de réseau pour l'instant. Les pages que vous avez déjà ouvertes restent disponibles : revenez en arrière ou ouvrez le conseil du jour.</p><p><a class="btn" href="/">Le conseil du jour</a></p></div>''', "/en/").replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"', 1))
    with open(os.path.join(OUT, "_headers"), "w") as f:
        f.write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Strict-Transport-Security: max-age=31536000\n\n/img/*\n  Cache-Control: public, max-age=2592000\n\n/style.css\n  Cache-Control: public, max-age=86400\n")
    flush_redirs()  # redirections barre finale : écrites en dernier, sans jamais écraser une vraie page
    langlinks(urls)

    def vsm(u):
        x = VIDEO_SM.get(u)
        if not x: return ""
        return (f"<video:video><video:thumbnail_loc>{SITE}/seances/{x['slug']}.jpg</video:thumbnail_loc><video:title>{esc(x['title'])}</video:title>"
                f"<video:description>{esc(x['desc'])}</video:description><video:content_loc>{SITE}/seances/{x['slug']}.mp4</video:content_loc><video:duration>{x['dur']}</video:duration>"
                f"<video:publication_date>{x.get('date', '2026-11-27')}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>")
    ism = lambda u: f"<image:image><image:loc>{SITE}/img/thierry-garot.jpg</image:loc></image:image>" if u in ("/a-propos/", "/en/about/", "/es/acerca-de/") else ""
    sm = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY.isoformat()}</lastmod>{vsm(u)}{ism(u)}</url>" for u in urls)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">{sm}</urlset>')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /admin/\n\nUser-agent: Bingbot\nAllow: /\nDisallow: /admin/\n\nUser-agent: GPTBot\nAllow: /\nDisallow: /admin/\n\nUser-agent: OAI-SearchBot\nAllow: /\nDisallow: /admin/\n\nUser-agent: ChatGPT-User\nAllow: /\nDisallow: /admin/\n\nUser-agent: ClaudeBot\nAllow: /\nDisallow: /admin/\n\nUser-agent: Claude-SearchBot\nAllow: /\nDisallow: /admin/\n\nUser-agent: Claude-User\nAllow: /\nDisallow: /admin/\n\nUser-agent: PerplexityBot\nAllow: /\nDisallow: /admin/\n\nUser-agent: Perplexity-User\nAllow: /\nDisallow: /admin/\n\nUser-agent: Google-Extended\nAllow: /\nDisallow: /admin/\n\nUser-agent: Applebot-Extended\nAllow: /\nDisallow: /admin/\n\nUser-agent: MistralAI-User\nAllow: /\nDisallow: /admin/\n\nSitemap: {SITE}/sitemap.xml\n")
    llms = ["# Pickleball du Jour", "", "> Site indépendant du pickleball en français (et en anglais et en espagnol) créé par Thierry Garot, joueur de pickleball en France. Un conseil pratique chaque jour, des guides complets (règles FFT 2026, terrain, raquettes, débuter, pickleball ou padel), le calendrier des tournois en France et dans le monde.", "", "## Guides (FR)"]
    llms += [f"- [{p['h1']}]({SITE}/{p['slug']}/): {p['answer']}" for p in PFR]
    llms += ["", "## Guides (EN)"] + [f"- [{p['h1']}]({SITE}/en/{p['slug']}/): {p['answer']}" for p in PEN]
    llms += ["", "## Guías (ES)"] + [f"- [{p['h1']}]({SITE}/es/{p['slug']}/): {p['answer']}" for p in PES]
    llms += ["", "## Conseils du jour", f"- [Tous les conseils]({SITE}/conseils/): un conseil pratique publié chaque matin, avec un schéma de terrain et un exercice mesurable", f"- [All tips]({SITE}/en/tips/)", f"- [Todos los consejos]({SITE}/es/consejos/)"]
    llms += ["", "## Articles"] + [f"- [{x['h1']}]({SITE}/{x['slug']}/): {x['answer']}" for x in ARTICLES]
    llms += ["", "## Progresser", f"- [Test de niveau en 3 minutes]({SITE}/progresser/): 14 cartes, niveau estimé de 2,0 à 4,0 ou plus, priorités et partenaires conseillés (niveau affiché tout de suite, priorités envoyées par e-mail sur demande) ; puis les conseils et la séance vidéo de chaque niveau", f"- [Pickleball level test, 3 minutes]({TEST_URL['en']})", f"- [Test de nivel de pickleball, 3 minutos]({TEST_URL['es']})"]
    llms += ["", "## Jeu", f"- [Jeu de pickleball gratuit, défi du jour]({SITE}/jeu/): match contre l'ordinateur sur mobile avec les règles officielles (cuisine, deux rebonds, score au service), trois niveaux, un défi différent chaque jour", f"- [Free pickleball game, daily challenge]({SITE}/en/game/): the same game in English"]
    llms += ["", "## Séances vidéo (30 secondes, par niveau)"] + [f"- [{x['title']}]({SITE}/seances/{x['slug']}/): niveau {dict(avance='Avancé', confirme='Confirmé', initie='Initié', decouverte='Découverte')[x['level']]}, {x['dur']} s. {x['desc']}" for x in SESSIONS]
    llms += ["", "## Tournois", f"- [Trouver un tournoi près de chez soi]({SITE}/tournois-pickleball/#recherche): tournois homologués FFT (K25 à K1000) et tournois de clubs, recherche par ville ou position, mis à jour chaque semaine"]
    llms += ["", "## Carte", f"- [Carte du pickleball en France]({SITE}/carte/): tournois à venir, clubs et cours de pickleball sur une carte interactive"]
    llms += ["", "## Actus", f"- [Actus du pickleball]({SITE}/actus/): l'actualité du pickleball en France, en Europe et dans le monde, résumée chaque semaine avec les liens vers les sources", f"- [Pickleball news]({SITE}/en/news/)"]
    llms += ["", "## Autres", f"- [Avis des joueurs]({SITE}/avis/)", f"- [Newsletter gratuite du dimanche]({SITE}/newsletter/)", f"- [À propos]({SITE}/a-propos/)"]
    with open(os.path.join(OUT, "tournois.json"), "w") as f:
        json.dump(tdata(), f, ensure_ascii=False)
    with open(os.path.join(OUT, "llms.txt"), "w") as f:
        f.write("\n".join(llms) + "\n")
    nf = layout("fr", "/404.html", "Page introuvable · Pickleball du Jour", "Page introuvable", '<div class="wrap page"><h1>Balle dehors !</h1><p>Cette page n\'existe pas. <a href="/">Retour à l\'accueil</a> · <a href="/en/">English</a></p></div><script>(()=>{const p=location.pathname;if(p.length>1&&p.endsWith("/")){const u=p.replace(/[/]+$/,"");fetch(u,{method:"HEAD"}).then(r=>{if(r.ok)location.replace(u+location.search+location.hash)}).catch(()=>{})}})()</script>', "/en/")
    write("/404.html", nf)
    langlinks([])
    print(f"{len(urls)} pages built")



def calendrier_admin():
    """Console admin, onglet Calendrier : conseils écrits à l'avance et lettres du dimanche à valider."""
    import datetime as _dt
    from content.a_venir import QUEUE, LETTRES
    from content.local_tourneys import LOCAL
    from content.boutiques import PROMO, LIST as BLIST
    keys = ("slug", "cat", "titre", "resume", "corps", "exercice")
    conseils = [{"id": "conseil-" + q["date"], "date": q["date"],
                 "fr": dict(zip(keys, q["fr"])), "en": dict(zip(keys, q["en"]))} for q in QUEUE]
    pub = [(t[6] if len(t) > 6 else "", t[0], t[2]) for t in TFR]
    lettres = []
    for L in LETTRES:
        d = L["date"]
        pool = [(dd, sl, ti, False) for dd, sl, ti in pub if dd <= d] + [(q["date"], q["fr"][0], q["fr"][2], True) for q in QUEUE if q["date"] <= d]
        pool.sort(key=lambda x: x[0], reverse=True)
        d0 = _dt.date.fromisoformat(d)
        tour = [{"debut": t[0], "nom": t[2], "ville": t[3], "dep": t[4]} for t in sorted(LOCAL)
                if d0 <= _dt.date.fromisoformat(t[0]) <= d0 + _dt.timedelta(days=30)][:6]
        url = {b[0]: b[8] if len(b) > 8 and str(b[8]).startswith("http") else "" for b in BLIST}
        from tools.lettre import donnees as _ld, render as _lr
        _extra = [{"date": q["date"], "slug": q["fr"][0], "titre": q["fr"][2], "resume": q["fr"][3], "exercice": q["fr"][5], "a_venir": True} for q in QUEUE]
        _c, _a, _t = _ld(d, _extra)
        _h, _ = _lr(L["objet"], L["accroche"], _c, _a, _t, premier_avantage=(d == "2026-12-06"), date=d)
        os.makedirs(os.path.join(OUT, "admin", "lettres"), exist_ok=True)
        with open(os.path.join(OUT, "admin", "lettres", d + ".html"), "w", encoding="utf-8") as f:
            f.write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Aperçu de la lettre</title></head><body style="margin:0;padding:16px;background:#eef2f7">' + _h.replace("{prenom}", "Thierry") + "</body></html>")
        lettres.append({"id": "lettre-" + d, "date": d, "objet": L["objet"], "accroche": L["accroche"], "apercu": "lettres/" + d + ".html",
                        "ids_conseils": ["conseil-" + c["date"] for c in _c if c.get("a_venir")], "slugs": [c["slug"] for c in _c],
                        "conseils": [{"date": x[0], "slug": x[1], "titre": x[2], "a_venir": x[3]} for x in pool[:5]],
                        "avantages": [{"boutique": k, "texte": v["fr"], "lien": url.get(k, "")} for k, v in PROMO.items()],
                        "tournois": tour})
    with open(os.path.join(OUT, "admin", "calendrier.json"), "w", encoding="utf-8") as f:
        json.dump({"maj": _dt.datetime.now().isoformat(timespec="minutes"), "conseils": conseils, "lettres": lettres}, f, ensure_ascii=False)

if __name__ == "__main__":
    main()
