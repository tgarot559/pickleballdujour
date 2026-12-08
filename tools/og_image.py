"""Génère les images de partage (Open Graph, 1200x630) : static/img/og.jpg, og-en.jpg, og-es.jpg (+ og.png pour les anciens liens).

Usage : python3 tools/og_image.py   (Playwright + Chromium requis)
"""
import base64, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
ST = ROOT / "static"
b64 = lambda p: base64.b64encode((ST / p).read_bytes()).decode()

TXT = {
    "fr": ("og", "Progressez au pickleball,", "un conseil par jour.",
           ["Plus de 500 clubs vérifiés", "Tournois près de chez vous", "100 % gratuit, sans inscription"],
           "Le seul rendez-vous <b>quotidien</b><br>du pickleball en français"),
    "en": ("og-en", "Get better at pickleball,", "one tip a day.",
           ["30-second video drills", "Tournaments near you", "100% free, no sign-up"], ""),
    "es": ("og-es", "Mejora en pickleball,", "un consejo al día.",
           ["Sesiones en vídeo de 30 s", "Torneos cerca de ti", "100 % gratis, sin registro"], ""),
}

CHECK = '<svg viewBox="0 0 24 24" width="30" height="30"><circle cx="12" cy="12" r="12" fill="#d6f03f"/><path d="M6.5 12.5l3.6 3.4 7.4-8" fill="none" stroke="#0e3a78" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def html(h1, h2, items, tag=""):
    icon = (ST / "img/icone.svg").read_text()
    li = "".join(f"<li>{CHECK}<span>{t}</span></li>" for t in items)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Archivo;font-weight:800;src:url(data:font/woff2;base64,{b64('fonts/archivo-latin-800-normal.woff2')})}}
@font-face{{font-family:Inter;font-weight:600;src:url(data:font/woff2;base64,{b64('fonts/inter-latin-600-normal.woff2')})}}
@font-face{{font-family:Inter;font-weight:700;src:url(data:font/woff2;base64,{b64('fonts/inter-latin-700-normal.woff2')})}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;font-family:Inter;background:#0e3a78}}
.ph{{position:absolute;right:0;top:0;width:640px;height:630px;background:url(data:image/jpeg;base64,{b64('img/photos/hero-1400.jpg')}) 45% 50%/auto 100% no-repeat}}
.fade{{position:absolute;inset:0;background:linear-gradient(90deg,#0f3f86 0,#0f3f86 530px,rgba(15,63,134,.8) 580px,rgba(15,63,134,0) 680px)}}
.c{{position:absolute;left:64px;top:48px;width:600px;color:#fff}}
.logo{{display:flex;align-items:center;gap:16px;font-family:Archivo;font-size:34px;letter-spacing:-.5px}}
.logo svg{{width:64px;height:64px;border-radius:15px;box-shadow:0 0 0 2px rgba(255,255,255,.25)}}
.logo b{{color:#d6f03f}}
h1{{font-family:Archivo;font-weight:800;font-size:60px;line-height:1.04;letter-spacing:-1.5px;margin-top:36px}}
h1 em{{font-style:normal;color:#d6f03f;display:block}}
ul{{list-style:none;margin-top:28px;display:grid;gap:12px}}
li{{display:flex;align-items:center;gap:14px;font-weight:600;font-size:26px}}
.tg{{position:absolute;right:0;bottom:0;width:640px;padding:90px 48px 40px 150px;background:linear-gradient(0deg,rgba(9,36,78,.92) 0,rgba(9,36,78,.75) 55%,rgba(9,36,78,0));color:#fff;font-family:Archivo;font-weight:800;font-size:30px;line-height:1.15;letter-spacing:-.3px;text-align:right}}
.tg b{{color:#d6f03f}}
.url{{position:absolute;left:64px;bottom:44px;background:#d6f03f;color:#0e3a78;font-weight:700;font-size:26px;padding:12px 24px;border-radius:999px}}
</style></head><body><div class="ph"></div><div class="fade"></div>
<div class="c"><div class="logo">{icon}<span>Pickleball <b>du Jour</b></span></div>
<h1>{h1}<em>{h2}</em></h1><ul>{li}</ul></div>
{f'<div class="tg">{tag}</div>' if tag else ""}<div class="url">pickleballdujour.fr</div></body></html>"""


with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]) if __import__("os").path.exists("/usr/bin/google-chrome") else p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    for lang, (fn, h1, h2, items, tag) in TXT.items():
        pg.set_content(html(h1, h2, items, tag))
        pg.wait_for_timeout(200)
        png = ST / "img" / f"{fn}.png"
        pg.screenshot(path=str(png), type="png")
        jpg = png.with_suffix(".jpg")
        Image.open(png).convert("RGB").save(jpg, quality=86, optimize=True, progressive=True)
        if fn != "og":  # og.png reste (anciens liens) ; les autres PNG sont inutiles
            png.unlink()
        print(jpg)
    b.close()
