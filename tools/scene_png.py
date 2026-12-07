"""Render each tip's situation diagram to PNG (used by the RSS feed, the newsletter and social previews).
Usage: python3 tools/scene_png.py [--all]   (default: only missing files)"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import scenes
from content.tips_fr import TIPS as TFR
from content.tips_en import TIPS as TEN
from content.tips_es import TIPS as TES
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "img", "scenes")

FONTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "fonts")
FACES = (f"@font-face{{font-family:'Archivo DA';font-weight:100 900;font-stretch:62% 125%;src:url(file://{FONTS}/archivo-latin-wdth-normal.woff2)}}"
         f"@font-face{{font-family:Inter;font-weight:400 800;src:url(file://{FONTS}/inter-latin-700-normal.woff2)}}")
TMP = "/tmp/scene_png_render.html"


async def main():
    from playwright.async_api import async_playwright
    jobs = []
    for i, t in enumerate(TFR):
        langs = [("fr", t), ("en", TEN[i])] + ([("es", TES[t[0]])] if t[0] in TES else [])
        for lang, tip in langs:
            f = os.path.join(OUT, f"{t[0]}-{lang}.png")
            fz = f.replace(".png", "-zoom.png")
            if "--all" in sys.argv or not os.path.exists(f):
                jobs.append((f, scenes.svg(t[0], lang, tip[1], tip[2])))
            if "--all" in sys.argv or not os.path.exists(fz):
                jobs.append((fz, scenes.svg(t[0], lang, tip[1], tip[2], crop=True)))
    if not jobs:
        print("nothing to render"); return
    async with async_playwright() as p:
        kw = {"executable_path": "/usr/bin/google-chrome"} if os.path.exists("/usr/bin/google-chrome") else {}
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(device_scale_factor=2)
        for f, s in jobs:
            open(TMP, "w", encoding="utf-8").write(f'<html><head><meta charset="utf-8"><style>{FACES}</style></head><body style="margin:0;background:#fff"><div id="s" style="width:300px;display:inline-block">{s}</div></body></html>')
            await pg.goto("file://" + TMP)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(120)
            await (await pg.query_selector("#s svg")).screenshot(path=f, omit_background=True)
        await b.close()
    print(len(jobs), "rendered")
asyncio.run(main())
