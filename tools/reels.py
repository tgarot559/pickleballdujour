"""Rendu des reels verticaux 1080x1920 (12 s, 30 i/s) : accroche animée → schéma animé → question finale.
Usage : python3 tools/reels.py [indices…] [--frames 0,1.5,6]   (sortie : /home/claude/reels/NN.mp4)"""
import os, re, sys, json, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import scenes
from build import ICON
from tools.reels_data import REELS, B

OUT = "/home/claude/reels"
DUR, FPS = 12.0, 30
T_SCENE, T_END = 3.0, 9.4
def esc(x):
    return html.escape(x).replace(" ?", "\u00a0?").replace(" !", "\u00a0!").replace(" :", "\u00a0:")


def anim_svg(key, title):
    if key not in scenes.INDEX:  # pas de schéma pour ce conseil : photo d'illustration du site
        ph = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static/img/photos/competition-900.jpg")
        return f'<img id="sc" src="file://{ph}" style="width:860px;object-fit:cover">'
    s = scenes.svg(key, "fr", "", title)
    s = s.replace("<svg ", '<svg id="sc" ', 1)
    paths = list(re.finditer(r'<path d="(M[^"]+)"([^>]*stroke="#d6f03f"[^>]*)/>', s))
    extra, t0 = "", T_SCENE + 0.5
    for k, m in enumerate(paths):
        pid = f"tr{k}"
        b = t0 + k * 1.3
        s = s.replace(m.group(0), f'<path id="{pid}" d="{m.group(1)}"{m.group(2)} opacity="0"><set attributeName="opacity" to="1" begin="{b:.2f}s" fill="freeze"/></path>', 1)
        extra += (f'<circle r="9" fill="#f4ff6a" stroke="#0f1c2e" stroke-width="2.5" opacity="0"><set attributeName="opacity" to="1" begin="{b:.2f}s" fill="freeze"/>'
                  f'<animateMotion dur="1.2s" begin="{b:.2f}s" fill="freeze" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".3 .1 .5 1"><mpath href="#{pid}"/></animateMotion></circle>')
    return s.replace("</svg>", extra + "</svg>")


def page(r):
    pts = "".join(f'<li style="animation-delay:{T_SCENE + 0.9 + i * 1.55:.2f}s">{esc(p)}</li>' for i, p in enumerate(r["points"]))
    return f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;background:#0e285c;color:#fff}}
.f{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center}}
.brand{{position:absolute;top:70px;left:0;right:0;display:flex;gap:18px;align-items:center;justify-content:center;font-weight:800;font-size:44px;opacity:.95}}
.brand svg{{width:70px;height:70px}}.brand b{{color:#d6f03f}}
#hook{{background:radial-gradient(circle at 50% 35%,#1d4fa8 0,#0e285c 65%);animation:out .35s {T_SCENE - .3:.2f}s forwards}}
#hook h1{{margin-top:430px;padding:0 80px;font-size:104px;line-height:1.08;font-weight:900;text-align:center;letter-spacing:-1px;animation:pop0 .55s cubic-bezier(.3,1.6,.5,1) both}}
#hook .tag{{margin-top:70px;background:#d6f03f;color:#0e285c;font-weight:900;font-size:54px;padding:18px 42px;border-radius:999px;animation:pop .5s .9s cubic-bezier(.3,1.6,.5,1) both}}
.ball{{position:absolute;bottom:300px;left:50%;width:120px;height:120px;margin-left:-60px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fbffc2,#d6f03f 55%,#9fb514);box-shadow:0 30px 40px -20px rgba(0,0,0,.5);animation:bounce .62s cubic-bezier(.3,0,.7,1) infinite alternate}}
.ball::after{{content:"";position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle,#0e285c 7px,transparent 8px) 22px 26px/38px 38px}}
#scene{{opacity:0;animation:in .35s {T_SCENE - .05:.2f}s forwards, out .35s {T_END - .3:.2f}s forwards;background:#0e285c}}
#scene .ans{{margin-top:190px;background:#d6f03f;color:#0e285c;font-weight:900;font-size:70px;line-height:1.1;text-align:center;padding:26px 50px;border-radius:30px;max-width:960px;animation:pop .5s {T_SCENE + .1:.2f}s cubic-bezier(.3,1.6,.5,1) both}}
#sc{{margin-top:36px;height:1010px;width:auto;border-radius:30px}}
#scene ul{{list-style:none;margin-top:34px;width:960px}}
#scene li{{font-size:50px;font-weight:800;line-height:1.18;padding:10px 0 10px 64px;position:relative;opacity:0;animation:up .45s both}}
#scene li::before{{content:"";position:absolute;left:8px;top:24px;width:34px;height:34px;border-radius:50%;background:#d6f03f}}
#end{{opacity:0;animation:in .4s {T_END - .05:.2f}s forwards;background:radial-gradient(circle at 50% 40%,#1d4fa8 0,#0e285c 70%)}}
#end h2{{margin-top:470px;padding:0 90px;font-size:96px;font-weight:900;line-height:1.1;text-align:center;animation:pop .55s {T_END:.2f}s cubic-bezier(.3,1.6,.5,1) both}}
#end .c{{margin-top:60px;font-size:60px;font-weight:800;animation:pop .5s {T_END + .5:.2f}s both}}
#end .url{{position:absolute;bottom:250px;background:#fff;color:#0e285c;font-size:52px;font-weight:900;padding:22px 48px;border-radius:999px;animation:pop .5s {T_END + .9:.2f}s both}}
#end .sub{{position:absolute;bottom:180px;font-size:38px;font-weight:700;opacity:.85;animation:pop .5s {T_END + 1.1:.2f}s both}}
@keyframes pop0{{0%{{transform:scale(.88)}}100%{{transform:scale(1)}}}}
@keyframes pop{{0%{{transform:scale(.6);opacity:0}}100%{{transform:scale(1);opacity:1}}}}
@keyframes up{{0%{{transform:translateY(40px);opacity:0}}100%{{transform:none;opacity:1}}}}
@keyframes in{{to{{opacity:1}}}}@keyframes out{{to{{opacity:0}}}}
@keyframes bounce{{0%{{transform:translateY(-260px)}}100%{{transform:translateY(0) scale(1.06,.92)}}}}
</style></head><body>
<div class="f" id="hook"><div class="brand">{ICON}<span>Pickleball <b>du Jour</b></span></div><h1>{esc(r["hook"])}</h1><div class="tag">La réponse ↓</div><div class="ball"></div></div>
<div class="f" id="scene"><div class="brand">{ICON}<span>Pickleball <b>du Jour</b></span></div><div class="ans">{esc(r["answer"])}</div>{anim_svg(r["scene"], r["hook"])}<ul>{pts}</ul></div>
<div class="f" id="end"><div class="brand">{ICON}<span>Pickleball <b>du Jour</b></span></div><h2>{esc(r["question"])}</h2><div class="c">Répondez en commentaire 👇</div><div class="url">pickleballdujour.fr</div><div class="sub">Un conseil de pickleball par jour, gratuit</div></div>
<script>window.T=function(t){{document.getAnimations().forEach(a=>{{a.pause();a.currentTime=t*1000}});const s=document.getElementById('sc');if(s&&s.pauseAnimations){{s.pauseAnimations();s.setCurrentTime(t)}}}}</script>
</body></html>'''


def render(idxs, frames=None):
    from playwright.sync_api import sync_playwright
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for i in idxs:
            r = REELS[i]
            hp = f"{OUT}/{i + 1:02d}.html"
            open(hp, "w").write(page(r))
            pg.goto("file://" + hp)
            pg.wait_for_timeout(300)
            pg.evaluate("document.fonts.ready")
            if frames:
                for t in frames:
                    pg.evaluate(f"T({t})")
                    pg.screenshot(path=f"{OUT}/f{i + 1:02d}_{t}.jpg", type="jpeg", quality=80)
                continue
            tmp = f"{OUT}/{i + 1:02d}.tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
            for f in range(int(DUR * FPS)):
                pg.evaluate(f"T({f / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() == 0:
                os.replace(tmp, f"{OUT}/{i + 1:02d}.mp4")
                print("ok", i + 1, flush=True)
        b.close()


if __name__ == "__main__":
    a = sys.argv[1:]
    fr = None
    if "--frames" in a:
        k = a.index("--frames"); fr = [float(x) for x in a[k + 1].split(",")]; a = a[:k] + a[k + 2:]
    render([int(x) for x in a] if a else range(len(REELS)), fr)
