"""Ajoute (une seule fois) le guide « installer sur son téléphone » à la fin des guides FR, EN et ES."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SCRIPT = """<script>(function(){var b=document.getElementById('instbtn'),m=document.getElementById('instmsg'),d=null;
var ios=/iphone|ipad|ipod/i.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),and=/android/i.test(navigator.userAgent);
var st=matchMedia('(display-mode: standalone)').matches||navigator.standalone;
var s=document.getElementById(ios?'g-iphone':and?'g-android':'');if(s)s.classList.add('moi');
if(st&&m){m.textContent=m.dataset.ok;return}
window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();d=e;if(b)b.hidden=false});
if(b)b.onclick=async function(){if(!d)return;d.prompt();var c=await d.userChoice;window.pbj&&pbj('appli_guide',c.outcome);if(c.outcome==='accepted'&&m)m.textContent=m.dataset.ok;b.hidden=true};})()</script>
<style>.gvid{display:block;width:100%;max-width:300px;margin:6px auto 4px;border-radius:22px;background:#0f3270;aspect-ratio:9/16}
.gsteps{counter-reset:g;list-style:none;padding:0}.gsteps li{counter-increment:g;position:relative;padding:4px 0 10px 46px}
.gsteps li:before{content:counter(g);position:absolute;left:0;top:2px;width:32px;height:32px;border-radius:50%;background:#1f5fbf;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
section.gbloc{border:2px solid #e3e9f2;border-radius:16px;padding:4px 18px 8px;margin:18px 0}section.gbloc.moi{border-color:#1f5fbf;box-shadow:0 6px 20px rgba(31,95,191,.12)}
section.gbloc .tag{display:none;background:#d6f03f;color:#0f3270;font-weight:800;font-size:.8rem;padding:3px 10px;border-radius:999px;margin-left:8px;vertical-align:middle}section.gbloc.moi .tag{display:inline-block}
#instbtn{font:inherit;font-weight:800;background:#1f5fbf;color:#fff;border:0;border-radius:999px;padding:12px 22px;cursor:pointer}</style>"""


def body(l):
    T = {
        "fr": dict(
            vid="La démonstration en 30 secondes (vidéo sans son)",
            ios="Sur iPhone ou iPad (Safari)", ios_tag="Votre téléphone",
            ios_steps=["Ouvrez <a href=\"https://pickleballdujour.fr/\">pickleballdujour.fr</a> dans <strong>Safari</strong>. Le raccourci ne s'ajoute pas depuis l'application Facebook ou Instagram : si vous venez d'un de ces liens, touchez les trois points puis « Ouvrir dans le navigateur ».",
                       "Touchez le bouton <strong>Partager</strong> : le carré avec une flèche vers le haut, en bas de l'écran (sur certaines versions récentes, il est d'abord derrière les trois points « ••• »).",
                       "Faites défiler la liste et choisissez <strong>« Sur l'écran d'accueil »</strong>.",
                       "Touchez <strong>« Ajouter »</strong> en haut à droite. L'icône Pickleball apparaît sur votre écran d'accueil."],
            and_="Sur Android (Chrome)",
            and_steps=["Ouvrez <a href=\"https://pickleballdujour.fr/\">pickleballdujour.fr</a> dans <strong>Chrome</strong>.",
                       "Touchez les <strong>trois points</strong> en haut à droite.",
                       "Choisissez <strong>« Ajouter à l'écran d'accueil »</strong> ou <strong>« Installer l'application »</strong> (le nom change selon le téléphone).",
                       "Confirmez avec <strong>« Installer »</strong> ou <strong>« Ajouter »</strong>. L'icône apparaît sur votre écran d'accueil, parfois aussi dans la liste des applications."],
            btn="Installer en un geste", ok="C'est fait : Pickleball du Jour est installé sur cet appareil.",
            why="Pourquoi l'installer ?",
            whyt="<ul><li><strong>Un geste au lieu de trois :</strong> le conseil du jour s'ouvre directement, en plein écran, sans barre d'adresse.</li><li><strong>Rien à télécharger dans un magasin d'applications</strong>, aucun compte à créer, aucune place prise sur le téléphone.</li><li><strong>Le conseil chaque matin en notification :</strong> une fois l'icône ouverte, touchez « Recevoir le conseil chaque matin » en bas de la page d'accueil. Sur iPhone, cela ne marche que depuis l'icône installée.</li></ul>",
            other="Les autres navigateurs", othert="<p>Sur Samsung Internet : menu en bas à droite, puis « Ajouter page à » et « Écran d'accueil ». Sur Firefox pour Android : les trois points, puis « Installer » ou « Ajouter à l'écran d'accueil ». Sur ordinateur, Chrome et Edge proposent aussi d'installer le site avec la petite icône à droite de la barre d'adresse.</p>",
        ),
        "en": dict(
            vid="The 30-second demo (no sound)",
            ios="On iPhone or iPad (Safari)", ios_tag="Your phone",
            ios_steps=["Open <a href=\"https://pickleballdujour.fr/en/\">pickleballdujour.fr</a> in <strong>Safari</strong>. You can't add the shortcut from inside the Facebook or Instagram app: if you came from one of their links, tap the three dots, then “Open in browser”.",
                       "Tap the <strong>Share</strong> button: the square with an upward arrow, at the bottom of the screen (on some recent versions it sits behind the “•••” button first).",
                       "Scroll down and choose <strong>“Add to Home Screen”</strong>.",
                       "Tap <strong>“Add”</strong> in the top right corner. The Pickleball icon appears on your home screen."],
            and_="On Android (Chrome)",
            and_steps=["Open <a href=\"https://pickleballdujour.fr/en/\">pickleballdujour.fr</a> in <strong>Chrome</strong>.",
                       "Tap the <strong>three dots</strong> in the top right corner.",
                       "Choose <strong>“Add to Home screen”</strong> or <strong>“Install app”</strong> (the wording depends on the phone).",
                       "Confirm with <strong>“Install”</strong> or <strong>“Add”</strong>. The icon appears on your home screen, sometimes in the app list too."],
            btn="Install in one tap", ok="Done: Pickleball du Jour is installed on this device.",
            why="Why install it?",
            whyt="<ul><li><strong>One tap instead of three:</strong> the tip of the day opens straight away, full screen, with no address bar.</li><li><strong>Nothing to download from an app store</strong>, no account to create, no storage used.</li><li><strong>The tip every morning as a notification:</strong> open the icon, then tap “Get the tip every morning” at the bottom of the home page. On iPhone, this only works from the installed icon.</li></ul>",
            other="Other browsers", othert="<p>Samsung Internet: menu at the bottom right, then “Add page to” and “Home screen”. Firefox for Android: the three dots, then “Install” or “Add to Home screen”. On a computer, Chrome and Edge also offer to install the site with the small icon on the right of the address bar.</p>",
        ),
        "es": dict(
            vid="La demostración en 30 segundos (vídeo sin sonido)",
            ios="En iPhone o iPad (Safari)", ios_tag="Tu móvil",
            ios_steps=["Abre <a href=\"https://pickleballdujour.fr/es/\">pickleballdujour.fr</a> en <strong>Safari</strong>. El acceso directo no se puede añadir desde la app de Facebook o Instagram: si vienes de uno de sus enlaces, toca los tres puntos y luego «Abrir en el navegador».",
                       "Toca el botón <strong>Compartir</strong>: el cuadrado con una flecha hacia arriba, abajo en la pantalla (en algunas versiones recientes está primero detrás del botón «•••»).",
                       "Desliza la lista y elige <strong>«Añadir a pantalla de inicio»</strong>.",
                       "Toca <strong>«Añadir»</strong> arriba a la derecha. El icono Pickleball aparece en tu pantalla de inicio."],
            and_="En Android (Chrome)",
            and_steps=["Abre <a href=\"https://pickleballdujour.fr/es/\">pickleballdujour.fr</a> en <strong>Chrome</strong>.",
                       "Toca los <strong>tres puntos</strong> arriba a la derecha.",
                       "Elige <strong>«Añadir a pantalla de inicio»</strong> o <strong>«Instalar aplicación»</strong> (el nombre cambia según el móvil).",
                       "Confirma con <strong>«Instalar»</strong> o <strong>«Añadir»</strong>. El icono aparece en tu pantalla de inicio y a veces también en la lista de aplicaciones."],
            btn="Instalar con un toque", ok="Hecho: Pickleball du Jour está instalado en este dispositivo.",
            why="¿Por qué instalarlo?",
            whyt="<ul><li><strong>Un toque en vez de tres:</strong> el consejo del día se abre directamente, a pantalla completa, sin barra de direcciones.</li><li><strong>Nada que descargar de una tienda de aplicaciones</strong>, ninguna cuenta que crear, sin ocupar espacio.</li><li><strong>El consejo cada mañana en una notificación:</strong> abre el icono y toca «Recibir el consejo cada mañana» abajo en la página de inicio. En iPhone, solo funciona desde el icono instalado.</li></ul>",
            other="Otros navegadores", othert="<p>Samsung Internet: menú abajo a la derecha, luego «Añadir página a» y «Pantalla de inicio». Firefox para Android: los tres puntos, luego «Instalar» o «Añadir a pantalla de inicio». En un ordenador, Chrome y Edge también permiten instalar la web con el pequeño icono a la derecha de la barra de direcciones.</p>",
        ),
    }[l]
    li = lambda xs: "<ol class=\"gsteps\">" + "".join(f"<li>{x}</li>" for x in xs) + "</ol>"
    return f"""
<figure><video class="gvid" src="/img/guide/installer-{l}.mp4" poster="/img/guide/installer-{l}.jpg" controls playsinline muted preload="metadata" width="540" height="960" onplay="if(!this.dataset.p){{this.dataset.p=1;window.pbj&&pbj('lecture_guide_appli','{l}')}}"></video><figcaption style="text-align:center">{T['vid']}</figcaption></figure>
<p style="text-align:center"><button id="instbtn" type="button" hidden>{T['btn']}</button></p><p id="instmsg" aria-live="polite" data-ok="{T['ok']}" style="text-align:center;font-weight:700"></p>
<section class="gbloc" id="g-iphone"><h2>{T['ios']} <span class="tag">{T['ios_tag']}</span></h2>{li(T['ios_steps'])}</section>
<section class="gbloc" id="g-android"><h2>{T['and_']} <span class="tag">{T['ios_tag']}</span></h2>{li(T['and_steps'])}</section>
<h2>{T['why']}</h2>
{T['whyt']}
<h2>{T['other']}</h2>
{T['othert']}
{SCRIPT}
"""


PAGES = {
    "fr": {"slug": "installer-pickleball-du-jour-telephone", "en": "install-pickleball-du-jour-phone",
           "title": "Installer Pickleball du Jour sur son téléphone (iPhone, Android)",
           "h1": "Installer Pickleball du Jour sur votre téléphone",
           "desc": "Ajoutez Pickleball du Jour à l'écran d'accueil de votre iPhone ou de votre téléphone Android en 3 gestes, avec une vidéo de 30 secondes. Gratuit, sans magasin d'applications.",
           "kicker": "Pratique",
           "answer": "Sur iPhone, ouvrez pickleballdujour.fr dans Safari, touchez Partager puis « Sur l'écran d'accueil » et « Ajouter ». Sur Android, ouvrez le site dans Chrome, touchez les trois points puis « Ajouter à l'écran d'accueil » ou « Installer l'application ». L'icône s'ouvre ensuite comme une appli, en plein écran.",
           "faq": [("Faut-il télécharger une application ?", "Non. Le site s'ajoute directement à l'écran d'accueil depuis le navigateur, sans passer par l'App Store ni Google Play, et sans créer de compte."),
                   ("Pourquoi je ne trouve pas « Sur l'écran d'accueil » sur iPhone ?", "Vérifiez que la page est ouverte dans Safari et pas dans l'application Facebook ou Instagram. Dans la liste de partage, faites défiler vers le bas : l'option est souvent plus bas."),
                   ("Comment recevoir le conseil chaque matin ?", "Ouvrez l'icône installée, puis touchez « Recevoir le conseil chaque matin » en bas de la page d'accueil et acceptez les notifications."),
                   ("Comment retirer l'icône ?", "Appuyez longuement sur l'icône puis choisissez Supprimer ou Désinstaller, comme pour une autre appli.")]},
    "en": {"slug": "install-pickleball-du-jour-phone",
           "title": "Install Pickleball du Jour on your phone (iPhone, Android)",
           "h1": "Install Pickleball du Jour on your phone",
           "desc": "Add Pickleball du Jour to the home screen of your iPhone or Android phone in 3 taps, with a 30-second video. Free, no app store needed.",
           "kicker": "How-to",
           "answer": "On iPhone, open pickleballdujour.fr in Safari, tap Share, then “Add to Home Screen” and “Add”. On Android, open the site in Chrome, tap the three dots, then “Add to Home screen” or “Install app”. The icon then opens like an app, full screen.",
           "faq": [("Do I need to download an app?", "No. The site is added to your home screen straight from the browser, without the App Store or Google Play, and without an account."),
                   ("I can't find “Add to Home Screen” on iPhone", "Make sure the page is open in Safari, not inside the Facebook or Instagram app. In the share list, scroll down: the option is often lower."),
                   ("How do I get the tip every morning?", "Open the installed icon, tap “Get the tip every morning” at the bottom of the home page and allow notifications."),
                   ("How do I remove the icon?", "Long-press the icon and choose Remove or Uninstall, as for any other app.")]},
    "es": {"slug": "instalar-pickleball-du-jour-movil",
           "title": "Instalar Pickleball du Jour en el móvil (iPhone, Android)",
           "h1": "Instalar Pickleball du Jour en tu móvil",
           "desc": "Añade Pickleball du Jour a la pantalla de inicio de tu iPhone o Android en 3 toques, con un vídeo de 30 segundos. Gratis, sin tienda de aplicaciones.",
           "kicker": "Práctico",
           "answer": "En iPhone, abre pickleballdujour.fr en Safari, toca Compartir y luego «Añadir a pantalla de inicio» y «Añadir». En Android, abre la web en Chrome, toca los tres puntos y luego «Añadir a pantalla de inicio» o «Instalar aplicación». El icono se abre después como una app, a pantalla completa.",
           "faq": [("¿Hay que descargar una aplicación?", "No. La web se añade directamente a la pantalla de inicio desde el navegador, sin App Store ni Google Play y sin crear una cuenta."),
                   ("No encuentro «Añadir a pantalla de inicio» en iPhone", "Comprueba que la página está abierta en Safari y no dentro de la app de Facebook o Instagram. En la lista de compartir, desliza hacia abajo: la opción suele estar más abajo."),
                   ("¿Cómo recibir el consejo cada mañana?", "Abre el icono instalado, toca «Recibir el consejo cada mañana» abajo en la página de inicio y acepta las notificaciones."),
                   ("¿Cómo quitar el icono?", "Mantén pulsado el icono y elige Eliminar o Desinstalar, como con cualquier otra app.")]},
}

for l, fn in (("fr", "pages_fr.py"), ("en", "pages_en.py"), ("es", "pages_es.py")):
    path = os.path.join(ROOT, "content", fn)
    txt = open(path, encoding="utf-8").read()
    p = dict(PAGES[l]); p["body"] = body(l)
    if f'"slug": "{p["slug"]}"' in txt or f"'slug': '{p['slug']}'" in txt:
        print(l, "déjà présent"); continue
    order = ["slug"] + (["en"] if "en" in p else []) + ["title", "h1", "desc", "kicker", "answer", "body", "faq"]
    entry = "{\n" + "".join(f"{k!r}: {p[k]!r},\n" for k in order) + "},\n"
    i = txt.rstrip().rfind("]")
    open(path, "w", encoding="utf-8").write(txt[:i] + entry + txt[i:])
    print(l, "ajouté")
