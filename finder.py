"""Moteur de recherche des tournois par ville, code postal ou position (mobile first)."""
import json, datetime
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
        "near": "près de chez vous", "note": "Tournois homologués FFT (K25 à K1000) et tournois de clubs (France, Belgique, Suisse, Luxembourg, Espagne). Inscription sur Ten'Up ou sur la fiche de l'organisateur. Votre position reste sur votre téléphone : elle n'est ni envoyée ni enregistrée."},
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


def data():
    today = datetime.date.today().isoformat()
    return [dict(y=pays(d), s=a, e=b, n=n, c=c, d=d, g=g, l=lv, la=la, lo=lo, u=propre(u)) for (a, b, n, c, d, g, lv, la, lo, u) in LOCAL if b >= today]

def finder_html(lang):
    t = TXT[lang]
    D = json.dumps(data(), ensure_ascii=False)
    loc = {"fr": "fr-FR", "es": "es-ES"}.get(lang, "en-GB")
    CL = '<p class="evcta"><a class="btn ghost" href="/classements/">🏅 Voir les classements FFT</a></p>' if lang == "fr" else ""
    return f'''<section class="finder" id="recherche"><h2 style="margin-top:0">{t["h"]}</h2>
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
const M=document.getElementById('fm');M.hidden=x.length<=N;M.textContent=T.more+' ('+(x.length-N)+')';L.innerHTML=x.slice(0,N).map(o=>`<li><div class="td"><b>${{esc(fd(o.s))}}</b>${{o.e!==o.s?'<span> → '+esc(fd(o.e))+'</span>':''}}</div><div class="ti"><span class="lv">${{esc(o.l)}}</span><strong>${{esc(o.n)}}</strong><span class="meta">${{esc(o.c)}} (${{esc(o.d)}})${{o.k!=null?(P[3]?' · '+T.pres+' '+esc(P[2]):' · '+Math.round(o.k)+' '+T.km):''}}</span>${{o.st?`<a class="tfi" href="/fiche/${{encodeURIComponent(cid(o.n+' '+o.s,o.d))}}" onclick="window.pbj&&pbj('fiche_tournoi',this.dataset.n)" data-n="${{esc(o.n)}}">${{T.fiche}} →</a> `:''}}${{o.u?`<a class="tins" href="${{esc(o.u)}}" rel="nofollow noopener" target="_blank" onclick="window.pbj&&pbj('clic_inscription_tournoi',this.dataset.n)" data-n="${{esc(o.n)}}">${{T.src}} ↗</a>`:''}}</div></li>`).join('')}}
async function geo(v){{try{{const j=await fetch('https://api-adresse.data.gouv.fr/search/?type=municipality&limit=1&q='+encodeURIComponent(v)).then(x=>x.json());const f=j.features&&j.features[0];if(!f){{S.textContent=T.notfound;return}}P=[f.geometry.coordinates[1],f.geometry.coordinates[0],f.properties.city];draw()}}catch(e){{S.textContent=T.notfound}}}}
document.getElementById('ff').addEventListener('submit',e=>{{e.preventDefault();const v=q.value.trim();if(v){{geo(v);window.pbj&&pbj('recherche_tournoi',v)}}}});
document.getElementById('fme').addEventListener('click',()=>{{if(!navigator.geolocation){{S.textContent=T.geo_err;return}}window.pbj&&pbj('autour_de_moi','');navigator.geolocation.getCurrentPosition(p=>{{P=[p.coords.latitude,p.coords.longitude,''];draw()}},()=>{{S.textContent=T.geo_err}},{{timeout:8000}})}});
r.addEventListener('change',()=>{{N=12;draw()}});document.getElementById('fm').addEventListener('click',()=>{{N+=12;draw()}});
const AG=g=>{{if(P||!g||!isFinite(g.la))return 0;P=[g.la,g.lo,g.v||{json.dumps(t.get("near", "près de chez vous"), ensure_ascii=False)},1];for(const v of ['100','200','0']){{r.value=v;if(!+v||D.some(o=>km(P[0],P[1],o.la,o.lo)<=+v))break}}if(g.v&&!q.value)q.value=g.v;window.pbj&&pbj('tournoi_proche','page');return 1}};
try{{AG(JSON.parse(sessionStorage.getItem('pbj_geo')||'null'))}}catch(e){{}}
window.addEventListener('load',()=>{{if(!P&&window.pbjGeo)pbjGeo().then(g=>{{if(AG(g)){{N=12;draw()}}}}).catch(()=>{{}})}});
draw();
fetch('{API}/events/publics').then(x=>{{if(!x.ok)throw 0;return x.json()}}).then(j=>{{const td=new Date().toISOString().slice(0,10);(j.events||[]).forEach(v=>{{if(v.la&&v.lo&&(v.fin||v.debut)>=td)D.push({{s:v.debut,e:v.fin||v.debut,n:v.nom+(v.club&&v.nom.indexOf(v.club)<0?', '+v.club:''),c:v.ville,d:v.dept||'',l:v.niveau||T.lv[v.type]||'Club',la:+v.la,lo:+v.lo,u:v.url||''}})}});draw()}}).catch(()=>{{}});}}</script>'''
