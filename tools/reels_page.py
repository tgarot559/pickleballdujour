"""Page de livraison des 30 reels : aperçu vidéo, texte de publication et premier commentaire à copier, lien de téléchargement Drive."""
import os, sys, json, html, datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.reels_data import REELS, B

DRIVE = json.load(open("/home/claude/reels/drive.json")) if os.path.exists("/home/claude/reels/drive.json") else {}
FOLDER = "https://drive.google.com/drive/folders/1RKXnIbAxQnb2C-4vrofwZqcjKmtwC_sr"
J = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
start = datetime.date(2026, 12, 2)
TAGS = "#pickleball #pickleballfrance #pickleballdujour"

items = []
for i, r in enumerate(REELS):
    d = start + datetime.timedelta(days=i)
    items.append(dict(n=i + 1, date=f"{J[d.weekday()]} {d.day} décembre", hook=r["hook"], ans=r["answer"],
                      post=f'{r["caption"]}\n\n{r["question"]} 👇\n\n{TAGS}',
                      com=f'Le conseil complet, avec le schéma du terrain : {B}{r["page"]}',
                      drive=DRIVE.get(str(i + 1), FOLDER)))

page = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>30 reels pickleball</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800;900&display=swap" rel="stylesheet">
<style>
/* VOICE: carnet de tournage, concret, prêt à publier
   IDEA: une planche de calendrier de publication, un reel par jour
   PICTURE: les reels eux-mêmes, verticaux, en vignettes jouables
   COLOUR and TYPE: bleu nuit du site, citron vert d'accent, Inter
   LAYOUT: bandeau mode d'emploi, puis grille de cartes jour par jour */
:root{color-scheme:light dark;--bg:light-dark(#f4f6fb,#0b1630);--card:light-dark(#fff,#13234a);--ink:light-dark(#0e1a33,#eef2ff);--mut:light-dark(#5a6680,#a9b6d6);--navy:#0e285c;--lime:#d6f03f;--line:light-dark(#dfe5f1,#22365f)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}
header{background:var(--navy);color:#fff;padding:clamp(28px,5vw,56px) max(5vw,16px)}
header h1{margin:0 0 10px;font-size:clamp(30px,5vw,48px);line-height:1.05;font-weight:900;text-wrap:balance}
header p{margin:0;max-width:70ch;color:#d5def5}
.how{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:14px;margin-top:24px}
.how div{background:rgba(255,255,255,.08);border-radius:14px;padding:14px 16px;font-size:15px}
.how b{color:var(--lime);display:block;font-size:17px}
.btnd{display:inline-block;margin-top:22px;background:var(--lime);color:var(--navy);font-weight:800;padding:12px 22px;border-radius:999px;text-decoration:none}
main{padding:clamp(20px,4vw,48px) max(5vw,16px);display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:22px;max-width:1240px;margin:auto}
.c{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:16px;display:flex;flex-direction:column;gap:12px}
.top{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.n{font-weight:900;font-size:22px}.d{color:var(--mut);font-size:14px;white-space:nowrap}
video{width:100%;aspect-ratio:9/16;border-radius:14px;background:#000;max-height:560px;object-fit:contain}
.h{font-weight:800;font-size:17px;line-height:1.3}.h span{display:block;color:var(--mut);font-weight:600;font-size:14px}
label{font-size:13px;font-weight:700;color:var(--mut)}
textarea{width:100%;font:15px/1.45 Inter,sans-serif;color:var(--ink);background:transparent;border:1px solid var(--line);border-radius:10px;padding:10px;resize:vertical}
.row{display:flex;gap:8px;flex-wrap:wrap}
button,.dl{min-height:44px;border-radius:999px;border:0;font:700 15px Inter,sans-serif;padding:10px 16px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}
button{background:var(--navy);color:#fff}.dl{background:var(--lime);color:var(--navy)}
button:focus-visible,.dl:focus-visible{outline:3px solid var(--lime);outline-offset:2px}
.ok{background:#1f8a4c!important}
.note{color:var(--mut);font-size:14px;text-align:center;padding:0 16px 40px}
</style></head><body>
<header><h1>30 reels pickleball, un par jour jusqu'au 31 décembre</h1>
<p>Chaque reel dure 12 secondes : une accroche en grand dès la première image, la réponse sur le schéma animé, puis une question pour faire commenter. Le texte de publication et le premier commentaire (avec le lien) sont prêts à copier.</p>
<div class="how"><div><b>1. Téléchargez</b>la vidéo du jour depuis le dossier Drive, sur votre téléphone.</div><div><b>2. Publiez en reel</b>Facebook et Instagram : ajoutez une musique tendance dans l'éditeur (le son booste la diffusion).</div><div><b>3. Collez le texte</b>puis publiez le lien en premier commentaire : les liens des reels ne sont pas cliquables.</div><div><b>4. Répondez</b>aux commentaires dans la première heure, c'est ce qui fait décoller un reel.</div></div>
<a class="btnd" href="__FOLDER__">Ouvrir le dossier Drive des 30 vidéos</a></header>
<main id="g"></main><p class="note">Vidéos 1080×1920, 12 s, sans musique (à ajouter dans l'appli). Photos et schémas : Pickleball du Jour.</p>
<script>{
const R=__DATA__;
const e=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
document.getElementById('g').innerHTML=R.map(r=>`<article class="c" id="r${r.n}"><div class="top"><span class="n">Reel ${r.n}</span><span class="d">${e(r.date)}</span></div>
<video src="reels/${String(r.n).padStart(2,'0')}.mp4" controls playsinline preload="metadata"></video>
<div class="h">${e(r.hook)}<span>${e(r.ans)}</span></div>
<label for="p${r.n}">Texte de la publication</label><textarea id="p${r.n}" rows="7" readonly>${e(r.post)}</textarea>
<label for="c${r.n}">Premier commentaire</label><textarea id="c${r.n}" rows="3" readonly>${e(r.com)}</textarea>
<div class="row"><button data-t="p${r.n}">Copier le texte</button><button data-t="c${r.n}">Copier le commentaire</button><a class="dl" href="${e(r.drive)}">Vidéo sur Drive</a></div></article>`).join('');
document.addEventListener('click',async ev=>{const b=ev.target.closest('button[data-t]');if(!b)return;const t=document.getElementById(b.dataset.t);try{await navigator.clipboard.writeText(t.value);b.textContent='Copié ✓';b.classList.add('ok')}catch(x){t.focus();t.select();b.textContent='Sélectionné : copiez'}setTimeout(()=>{b.classList.remove('ok');b.textContent=b.dataset.t[0]==='p'?'Copier le texte':'Copier le commentaire'},2200)});
}</script></body></html>"""
os.makedirs("/home/claude/reels/site/reels", exist_ok=True)
open("/home/claude/reels/site/index.html", "w").write(page.replace("__DATA__", json.dumps(items, ensure_ascii=False)).replace("__FOLDER__", FOLDER))
print("ok", len(items))
