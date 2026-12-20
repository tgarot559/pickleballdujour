"""Moteur de recherche des tournois par ville, code postal ou position (mobile first)."""
import json, datetime, re, unicodedata
API = "https://pickleballdujour-stats.thierry-garot-17.workers.dev"
MAPP = {"fr": "/carte/", "en": "/en/map/", "es": "/es/mapa/"}
DECL = {"fr": "/declarer-un-tournoi/", "en": "/en/submit-an-event/", "es": "/es/declarar-un-torneo/"}
from content.local_tourneys import LOCAL, CHECKED
from content.pays import pays

TXT = {
 "fr": {"h": "Trouver un tournoi près de chez vous", "ph": "Ville ou code postal", "go": "Chercher", "me": "Autour de moi",
        "r": "Rayon", "all": "Tous pays", "none": "Aucun tournoi dans ce rayon pour l'instant. Élargissez la zone.",
        "km": "km", "pres": "près de", "src": "S'inscrire", "fiche": "Voir la fiche", "more": "Voir plus de tournois", "found": "tournois trouvés", "checked": "Liste vérifiée le",
        "geo_err": "Position indisponible. Tapez plutôt une ville.", "notfound": "Ville introuvable. Essayez un code postal.",
        "decl": "Vous organisez un tournoi ? Déclarez-le gratuitement →", "lv": {"tournoi": "Tournoi", "club": "Club", "initiation": "Initiation", "stage": "Stage", "autre": "Rencontre"},
        "near": "près de chez vous", "note": "Tournois homologués FFT (K25 à K1000) et tournois de clubs (France, Belgique, Suisse, Luxembourg, Espagne). Inscription sur Ten'Up ou sur la fiche de l'organisateur. Votre position reste sur votre téléphone : elle n'est ni envoyée ni enregistrée.",
        "alerte": {"btn": "🔔 Me prévenir", "mail": "Votre e-mail",
                   "ouv": "Dès l'ouverture des inscriptions", "ouv_le": "le",
                   "ouv_inc": "Date pas encore annoncée pour ce tournoi : seul le rappel est possible, on ne promet rien qu'on ne sait pas.",
                   "rap": "Rappel 7 jours et 2 jours avant le tournoi",
                   "consent": "J'accepte de recevoir ces alertes pour ce tournoi. Désinscription en un clic dans chaque e-mail.",
                   "go": "Activer l'alerte", "ok": "C'est noté ! Vous serez prévenu pour ce tournoi.",
                   "err": "L'adresse e-mail semble incomplète.", "err2": "L'envoi n'a pas abouti. Réessayez dans un moment.",
                   "min": "Cochez au moins un type d'alerte.", "accord": "Merci de cocher la case d'accord."}},
 "en": {"h": "Find a tournament near you", "ph": "Town or postcode", "go": "Search", "me": "Near me",
        "r": "Radius", "all": "All countries", "none": "No tournament within this radius yet. Try a wider area.",
        "km": "km", "pres": "near", "src": "Enter", "fiche": "See details", "more": "Show more tournaments", "found": "tournaments found", "checked": "List checked on",
        "geo_err": "Location unavailable. Type a town instead.", "notfound": "Town not found. Try a postcode.",
        "decl": "Organising a tournament? List it for free →", "lv": {"tournoi": "Tournament", "club": "Club", "initiation": "Taster", "stage": "Clinic", "autre": "Meet-up"},
        "near": "near you", "note": "FFT-sanctioned tournaments (K25 to K1000) and club events in France and neighbouring countries. Entry via Ten'Up or the organiser's page. Your location stays on your phone: it is never sent or stored."},
 "es": {"h": "Encuentra un torneo cerca de ti", "ph": "Ciudad o código postal", "go": "Buscar", "me": "Cerca de mí",
        "r": "Radio", "all": "Todos los países", "none": "Todavía no hay torneos en este radio. Prueba con una zona más amplia.",
        "km": "km", "pres": "cerca de", "src": "Inscribirse", "fiche": "Ver la ficha", "more": "Ver más torneos", "found": "torneos encontrados", "checked": "Lista revisada el",
        "geo_err": "Ubicación no disponible. Escribe una ciudad.", "notfound": "Ciudad no encontrada. Prueba con un código postal.",
        "decl": "¿Organizas un torneo? Anúncialo gratis →", "lv": {"tournoi": "Torneo", "club": "Club", "initiation": "Iniciación", "stage": "Cursillo", "autre": "Encuentro"},
        "near": "cerca de ti", "note": "Torneos homologados por la FFT (K25 a K1000) y torneos de clubes en Francia y países vecinos. Inscripción en Ten'Up o en la página del organizador. Tu ubicación se queda en tu teléfono: no se envía ni se guarda."}
}

# Adresses qui ne sont pas la page du tournoi (listes générales) : on ne les présente pas comme « site du tournoi »
GENERIQUES = ("pickledeck.com/tournois", "tournoipickleball.fr/tournois", "pickleballdujour.fr/tournois-pickleball", "bonjourpickleball.fr/tournois-pickleball",
              "fft.fr/nos-sports/pickleball/competitions-pickleball")


def propre(u):
    v = (u or "").strip()
    nu = v.lower().rstrip("/").split("://")[-1].replace("www.", "")
    if not v or any(nu.endswith(g) for g in GENERIQUES) or nu in ("tenup.fft.fr",):
        return ""
    return v


def _slug(nom, dep):
    """Réplique de mapview.club_id() (mapview importe finder : pas d'import
    inverse possible). Doit rester strictement identique à mapview.club_id."""
    t = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") + "-" + str(dep).lower()


def data():
    today = datetime.date.today().isoformat()
    out = []
    for t in LOCAL:
        a, b, n, c, d, g, lv, la, lo, u = t[:10]
        if b < today:
            continue
        r = list(t[10:]) + ["", "", ""]
        out.append(dict(y=pays(d), s=a, e=b, n=n, c=c, d=d, g=g, l=lv, la=la, lo=lo,
                        u=propre(u), io=r[0] or "", ic=r[1] or "", li=r[2] or "",
                        tid="t-" + a + "-" + _slug(n, d)))
    return out

def finder_html(lang):
    t = TXT[lang]
    D = json.dumps(data(), ensure_ascii=False)
    loc = {"fr": "fr-FR", "es": "es-ES"}.get(lang, "en-GB")
    CL = '<p class="evcta"><a class="btn ghost" href="/classements/">🏅 Voir les classements FFT</a></p>' if lang == "fr" else ""
    return f'''<section class="finder" id="recherche"><style>
.alerte{{margin-top:8px}}
.alerte-btn{{font:600 14px/1.2 inherit;color:var(--ink);background:var(--ball);border:0;border-radius:999px;padding:8px 14px;cursor:pointer;white-space:nowrap}}
.alerte-btn[aria-expanded="true"]{{background:var(--deep);color:#fff}}
.alerte-box{{margin-top:10px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px}}
.alerte-box label{{display:flex;gap:8px;align-items:flex-start;margin:8px 0;cursor:pointer;font-weight:400}}
.alerte-box input[type="email"]{{width:100%;box-sizing:border-box;padding:10px 12px;border:1px solid var(--line);border-radius:10px;font:15px inherit;background:var(--bg);color:var(--ink)}}
.alerte-box .ago{{margin-top:10px;width:100%;padding:11px;border:0;border-radius:10px;background:var(--court);color:#fff;font:600 15px inherit;cursor:pointer}}
.alerte-box .aok{{color:var(--kitchen);font-weight:600;margin:0}}
.alerte-box .anote{{font-size:13px;color:var(--soft);margin:8px 0 0}}
</style><h2 style="margin-top:0">{t["h"]}</h2>
<form id="ff" class="ffrow" role="search"><label class="sr" for="fq">{t["ph"]}</label><input id="fq" type="search" inputmode="search" autocomplete="address-level2" placeholder="{t["ph"]}"><button class="btn" type="submit">{t["go"]}</button></form>
<div class="ffrow"><button class="btn ghost" id="fme" type="button">◎ {t["me"]}</button>
<label class="sr" for="fr">{t["r"]}</label><select id="fr"><option value="50">50 {t["km"]}</option><option value="100" selected>100 {t["km"]}</option><option value="200">200 {t["km"]}</option><option value="0">{t["all"]}</option></select></div>
<p class="meta" id="fs" aria-live="polite"></p><ul class="tlist" id="fl"></ul><p><button class="btn ghost" id="fm" type="button" hidden></button></p>
<p class="note">{t["note"]} {t["checked"]} {datetime.date.fromisoformat(CHECKED).strftime("%d/%m/%Y")}.</p><p class="evcta"><a class="btn ghost" href="{DECL[lang]}">{t["decl"]}</a></p>{CL}</section>
<script>{{const D={D};const T={json.dumps(t, ensure_ascii=False)};let P=null,N=12;const MAPP='{MAPP[lang]}';D.forEach(o=>o.st=1);
const cid=(n,d)=>String(n).normalize('NFKD').replace(/[\\u0080-\\uffff]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'')+'-'+String(d).toLowerCase();
const q=document.getElementById('fq'),r=document.getElementById('fr'),L=document.getElementById('fl'),S=document.getElementById('fs');
const km=(a,b,c,d)=>{{const R=6371,x=(c-a)*Math.PI/180,y=(d-b)*Math.PI/180,h=Math.sin(x/2)**2+Math.cos(a*Math.PI/180)*Math.cos(c*Math.PI/180)*Math.sin(y/2)**2;return 2*R*Math.asin(Math.sqrt(h))}};
const fd=s=>new Date(s+'T12:00:00').toLocaleDateString('{loc}',{{weekday:'short',day:'numeric',month:'short'}});
const esc=s=>String(s).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
function draw(){{const rad=+r.value;let x=D.map(o=>({{...o,k:P?km(P[0],P[1],o.la,o.lo):null}}));
if(P&&rad)x=x.filter(o=>o.k<=rad);x.sort((a,b)=>a.s<b.s?-1:a.s>b.s?1:0);
S.textContent=x.length?x.length+' '+T.found+(P&&P[2]?' · '+P[2]:''):T.none;
const M=document.getElementById('fm');M.hidden=x.length<=N;M.textContent=T.more+' ('+(x.length-N)+')';L.innerHTML=x.slice(0,N).map(o=>`<li><div class="td"><b>${{esc(fd(o.s))}}</b>${{o.e!==o.s?'<span> → '+esc(fd(o.e))+'</span>':''}}</div><div class="ti"><span class="lv">${{esc(o.l)}}</span><strong>${{esc(o.n)}}</strong><span class="meta">${{esc(o.c)}} (${{esc(o.d)}})${{o.k!=null?(P[3]?' · '+T.pres+' '+esc(P[2]):' · '+Math.round(o.k)+' '+T.km):''}}</span>${{o.st?`<a class="tfi" href="/fiche/${{encodeURIComponent(cid(o.n+' '+o.s,o.d))}}" onclick="window.pbj&&pbj('fiche_tournoi',this.dataset.n)" data-n="${{esc(o.n)}}">${{T.fiche}} →</a> `:''}}${{o.u?`<a class="tins" href="${{esc(o.u)}}" rel="nofollow noopener" target="_blank" onclick="window.pbj&&pbj('clic_inscription_tournoi',this.dataset.n)" data-n="${{esc(o.n)}}">${{T.src}} ↗</a>`:''}}${{T.alerte&&o.tid?`<div class="alerte"><button type="button" class="alerte-btn" data-abtn data-tid="${{o.tid}}" data-nom="${{esc(o.n)}}" data-debut="${{o.s}}" data-ouv="${{o.io||''}}" aria-expanded="false">${{T.alerte.btn}}</button><div class="alerte-box" data-abox hidden></div></div>`:''}}</div></li>`).join('')}}
async function geo(v){{try{{const j=await fetch('https://api-adresse.data.gouv.fr/search/?type=municipality&limit=1&q='+encodeURIComponent(v)).then(x=>x.json());const f=j.features&&j.features[0];if(!f){{S.textContent=T.notfound;return}}P=[f.geometry.coordinates[1],f.geometry.coordinates[0],f.properties.city];draw()}}catch(e){{S.textContent=T.notfound}}}}
document.getElementById('ff').addEventListener('submit',e=>{{e.preventDefault();const v=q.value.trim();if(v){{geo(v);window.pbj&&pbj('recherche_tournoi',v)}}}});
document.getElementById('fme').addEventListener('click',()=>{{if(!navigator.geolocation){{S.textContent=T.geo_err;return}}window.pbj&&pbj('autour_de_moi','');navigator.geolocation.getCurrentPosition(p=>{{P=[p.coords.latitude,p.coords.longitude,''];draw()}},()=>{{S.textContent=T.geo_err}},{{timeout:8000}})}});
r.addEventListener('change',()=>{{N=12;draw()}});document.getElementById('fm').addEventListener('click',()=>{{N+=12;draw()}});
const AG=g=>{{if(P||!g||!isFinite(g.la))return 0;P=[g.la,g.lo,g.v||{json.dumps(t.get("near", "près de chez vous"), ensure_ascii=False)},1];for(const v of ['100','200','0']){{r.value=v;if(!+v||D.some(o=>km(P[0],P[1],o.la,o.lo)<=+v))break}}if(g.v&&!q.value)q.value=g.v;window.pbj&&pbj('tournoi_proche','page');return 1}};
try{{AG(JSON.parse(sessionStorage.getItem('pbj_geo')||'null'))}}catch(e){{}}
window.addEventListener('load',()=>{{if(!P&&window.pbjGeo)pbjGeo().then(g=>{{if(AG(g)){{N=12;draw()}}}}).catch(()=>{{}})}});
draw();
fetch('{API}/events/publics').then(x=>{{if(!x.ok)throw 0;return x.json()}}).then(j=>{{const td=new Date().toISOString().slice(0,10);(j.events||[]).forEach(v=>{{if(v.la&&v.lo&&(v.fin||v.debut)>=td)D.push({{s:v.debut,e:v.fin||v.debut,n:v.nom+(v.club&&v.nom.indexOf(v.club)<0?', '+v.club:''),c:v.ville,d:v.dept||'',l:v.niveau||T.lv[v.type]||'Club',la:+v.la,lo:+v.lo,u:v.url||''}})}});draw()}}).catch(()=>{{}});
document.addEventListener('click',e=>{{const b=e.target.closest('[data-abtn]');if(!b)return;const box=b.parentElement.querySelector('[data-abox]');const open=b.getAttribute('aria-expanded')==='true';document.querySelectorAll('[data-abox]').forEach(x=>x.hidden=true);document.querySelectorAll('[data-abtn]').forEach(x=>x.setAttribute('aria-expanded','false'));if(open||!box)return;b.setAttribute('aria-expanded','true');if(!box.dataset.plein){{box.dataset.plein='1';const A=T.alerte,ouv=b.dataset.ouv;box.innerHTML=`<form data-aform novalidate><input type="email" name="email" required autocomplete="email" placeholder="${{A.mail}}" aria-label="${{A.mail}}"><label><input type="checkbox" name="ouverture" ${{ouv?'checked':''}} ${{ouv?'':'disabled'}}> <span>${{A.ouv}}${{ouv?' ('+A.ouv_le+' '+ouv.split('-').reverse().join('/')+')':''}}</span></label>${{ouv?'':`<p class="anote">${{A.ouv_inc}}</p>`}}<label><input type="checkbox" name="rappel" checked> <span>${{A.rap}}</span></label><label><input type="checkbox" name="consent" required> <span>${{A.consent}}</span></label><input type="text" name="site" tabindex="-1" autocomplete="off" style="display:none"><button type="submit" class="ago">${{A.go}}</button><p class="anote" data-amsg></p></form>`;}}box.hidden=false;}});
document.addEventListener('submit',async e=>{{const f=e.target.closest('[data-aform]');if(!f)return;e.preventDefault();const box=f.closest('[data-abox]'),btn=box.parentElement.querySelector('[data-abtn]'),msg=f.querySelector('[data-amsg]'),A=T.alerte;const ouv=f.ouverture.checked,rap=f.rappel.checked;if(!ouv&&!rap){{msg.textContent=A.min;return}}if(!f.consent.checked){{msg.textContent=A.accord;return}}try{{const r=await fetch('{API}/alertes',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{email:f.email.value,tournoi_id:btn.dataset.tid,tournoi_nom:btn.dataset.nom,tournoi_debut:btn.dataset.debut,type_alerte:ouv&&rap?'les-deux':ouv?'ouverture':'rappel',consent:true,site:f.site.value}})}});const d=await r.json();if(d.ok){{box.innerHTML=`<p class="aok">${{A.ok}}</p>`;if(window.pbj)pbj('alerte_tournoi','activee');}}else msg.textContent=A.err;}}catch(x){{msg.textContent=A.err2}}}});
}}</script>'''
