"""Carte du pickleball : tournois à venir, clubs et cours/profs, sur fond OpenStreetMap (Leaflet)."""
import json
import re
import unicodedata
from finder import data as tourneys
from content.profs import LIST as PROFS
from content.clubs import CLUBS
from content.fiche_photos import ph
from content.pays import pays, NOMS, VUE

LEAFLET = "/vendor/leaflet/"


def club_id(name, dep):
    """Identifiant stable d'un club pour le lien direct /carte/?club=<id> (repris dans les e-mails aux clubs)."""
    t = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") + "-" + str(dep).lower()

TXT = {
    "fr": {"t": "Tournois", "c": "Clubs", "p": "Cours et profs", "me": "Autour de moi", "ph": "Ville ou code postal", "go": "Aller",
           "geo_err": "Position indisponible. Tapez plutôt une ville.", "notfound": "Ville introuvable. Essayez un code postal.",
           "link": "Voir la fiche", "fix": "Infos à corriger ?", "fixu": "/declarer-un-club/", "from": "du", "to": "au", "on": "le", "count": "points sur la carte", "pays": "Tous les pays"},
    "en": {"t": "Tournaments", "c": "Clubs", "p": "Lessons and coaches", "me": "Near me", "ph": "Town or postcode", "go": "Go",
           "geo_err": "Location unavailable. Type a town instead.", "notfound": "Town not found. Try a postcode.",
           "link": "See details", "fix": "Something to correct?", "fixu": "/en/list-your-club/", "from": "from", "to": "to", "on": "on", "count": "places on the map", "pays": "All countries"},
    "es": {"t": "Torneos", "c": "Clubes", "p": "Clases y profesores", "me": "Cerca de mí", "ph": "Ciudad o código postal", "go": "Ir",
           "geo_err": "Ubicación no disponible. Escribe una ciudad.", "notfound": "Ciudad no encontrada. Prueba con un código postal.",
           "link": "Ver la ficha", "fix": "¿Algo que corregir?", "fixu": "/es/declarar-un-club/", "from": "del", "to": "al", "on": "el", "count": "puntos en el mapa", "pays": "Todos los países"}
}


def points(lang):
    pts = [dict(y=pays(e["d"]), k="t", n=e["n"], c=e["c"], d=e["d"], la=e["la"], lo=e["lo"], s=e["s"], e=e["e"], l=e["l"], u=e["u"]) for e in tourneys()]
    for (n, t, c, d, la, lo, fr, en, u) in PROFS:
        pts.append(dict(y=pays(d), k="p" if t == "cours" else "c", n=n, c=c, d=d, la=la, lo=lo, x=fr if lang == "fr" else en, u=u, i=club_id(n, d), ph=ph(n)))
    seen = {(d, n.lower()) for (n, t, c, d, *_r) in PROFS}
    for (n, t, c, d, la, lo, fr, en, u, *_src) in CLUBS:
        if (d, n.lower()) in seen:
            continue
        seen.add((d, n.lower()))
        pts.append(dict(y=pays(d), k="p" if t == "cours" else "c", n=n, c=c, d=d, la=la, lo=lo, x=fr if lang == "fr" else en, u=u, i=club_id(n, d), ph=ph(n)))
    return pts


def map_html(lang, api, center=None):
    t = TXT[lang]
    D = json.dumps(points(lang), ensure_ascii=False)
    loc = {"fr": "fr-FR", "es": "es-ES"}.get(lang, "en-GB")
    chips = "".join(f'<label class="mchip mk-{k}"><input type="checkbox" data-k="{k}" checked><i></i>{t[k]}</label>' for k in ("t", "c", "p"))
    pays_opts = "".join(f'<option value="{k}">{v[lang]}</option>' for k, v in NOMS.items())
    t = dict(t, pn={k: v[lang] for k, v in NOMS.items()}, vue={k: list(v) for k, v in VUE.items()})
    return f'''<link rel="stylesheet" href="{LEAFLET}leaflet.css">
<section class="mapbox"><div class="ffrow mapbar"><form id="mf" class="ffrow" role="search"><label class="sr" for="mq">{t["ph"]}</label><input id="mq" type="search" placeholder="{t["ph"]}" autocomplete="address-level2"><button class="btn" type="submit">{t["go"]}</button></form>
<button class="btn ghost" id="mme" type="button">◎ {t["me"]}</button></div>
<div class="chips mapchips">{chips}</div>
<div class="ffrow"><label class="sr" for="mpays">{t["pays"]}</label><select id="mpays"><option value="">{t["pays"]}</option>{pays_opts}</select></div><p class="meta" id="ms" aria-live="polite"></p>
<div id="map" role="region" aria-label="{t["t"]}, {t["c"]}, {t["p"]}"></div></section>
<script src="{LEAFLET}leaflet.js"></script>
<script>(()=>{{const D={D};const T={json.dumps(t, ensure_ascii=False)};const A='{api}';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
const safe=u=>/^https?:\\/\\//i.test(u||'')?u:'';
const fd=s=>new Date(s+'T12:00:00').toLocaleDateString('{loc}',{{day:'numeric',month:'short'}});
const COL={{t:'#d6f03f',c:'#1f5fbf',p:'#e8590c'}};
if(!window.L){{document.getElementById('map').textContent='';return}}
const m=L.map('map',{{scrollWheelZoom:false}}).setView({json.dumps(list(center[:2])) if center else '[46.6,2.4]'},{center[2] if center else 5});
L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:18,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}}).addTo(m);
const QS=new URLSearchParams(location.search),FOC=QS.get('club');try{{const r=(QS.get('r')||'').split(',').map(Number);if(r.length===3&&r.every(isFinite))m.setView([r[0],r[1]],r[2])}}catch(x){{}}
const G={{t:L.layerGroup().addTo(m),c:L.layerGroup().addTo(m),p:L.layerGroup().addTo(m)}};
const MK={{}};function add(e){{const when=e.k==='t'?(e.s===e.e?T.on+' '+fd(e.s):T.from+' '+fd(e.s)+' '+T.to+' '+fd(e.e)):'';
const u=safe(e.u);const h=`${{e.ph?`<img src="/img/fiches/${{esc(e.ph)}}" alt="" style="display:block;width:220px;height:130px;object-fit:cover;border-radius:8px;margin-bottom:6px">`:''}}<b>${{esc(e.n)}}</b><br>${{e.k==='t'?esc(e.l)+' · '+when+'<br>':''}}${{esc(e.c)}}${{e.d&&/^[0-9]/.test(e.d)?' ('+esc(e.d)+')':(e.d?' ('+esc(e.d.replace(/^[A-Z]{{2}}-?/,'')||T.pn[e.y||'FR'])+')':'')}}${{e.x?'<br><span class="mx">'+esc(e.x)+'</span>':''}}${{u?`<br><a href="${{esc(u)}}" target="_blank" rel="nofollow noopener" onclick="window.pbj&&pbj('clic_carte','${{e.k}}')">${{T.link}} ↗</a>`:''}}`;
const mk=L.circleMarker([e.la,e.lo],{{radius:e.k==='t'?8:7,color:'#0f1c2e',weight:2,fillColor:COL[e.k],fillOpacity:.95}}).bindPopup(h+(e.k!=='t'?`<br><a class="mfix" href="${{T.fixu}}?club=${{encodeURIComponent(e.n)}}" style="font-size:12px">${{T.fix}}</a>`:'')).addTo(G[e.k]);MK[e.n]=[mk,e.k];if(e.i&&e.i===FOC){{m.setView([e.la,e.lo],13);setTimeout(()=>mk.openPopup(),300)}}}}
D.forEach(add);
const S=document.getElementById('ms');const cnt=()=>{{let n=0;document.querySelectorAll('.mapchips input').forEach(i=>{{if(i.checked)n+=G[i.dataset.k].getLayers().length}});S.textContent=n+' '+T.count}};cnt();
document.querySelectorAll('.mapchips input').forEach(i=>i.addEventListener('change',()=>{{i.checked?G[i.dataset.k].addTo(m):m.removeLayer(G[i.dataset.k]);cnt()}}));
document.getElementById('mf').addEventListener('submit',async ev=>{{ev.preventDefault();const v=document.getElementById('mq').value.trim();if(!v)return;window.pbj&&pbj('recherche_carte',v);
try{{const j=await fetch('https://api-adresse.data.gouv.fr/search/?type=municipality&limit=1&q='+encodeURIComponent(v)).then(x=>x.json());const f=j.features&&j.features[0];if(!f){{const n=await fetch('https://nominatim.openstreetmap.org/search?format=json&limit=1&q='+encodeURIComponent(v)).then(x=>x.json());if(!n[0]){{S.textContent=T.notfound;return}}m.setView([+n[0].lat,+n[0].lon],9);return}}m.setView([f.geometry.coordinates[1],f.geometry.coordinates[0]],9)}}catch(x){{S.textContent=T.notfound}}}});
document.getElementById('mme').addEventListener('click',()=>{{if(!navigator.geolocation){{S.textContent=T.geo_err;return}}window.pbj&&pbj('autour_de_moi','carte');navigator.geolocation.getCurrentPosition(p=>{{m.setView([p.coords.latitude,p.coords.longitude],9);L.circleMarker([p.coords.latitude,p.coords.longitude],{{radius:6,color:'#fff',weight:3,fillColor:'#0f1c2e',fillOpacity:1}}).addTo(m)}},()=>{{S.textContent=T.geo_err}},{{timeout:8000}})}});
document.getElementById('mpays').addEventListener('change',ev=>{{const v=ev.target.value;if(v&&T.vue[v]){{const w=T.vue[v];m.setView([w[0],w[1]],w[2]);window.pbj&&pbj('pays_carte',v)}}}});
if(QS.get('moi')==='1')setTimeout(()=>document.getElementById('mme').click(),600);
fetch(A+'/events/publics').then(x=>{{if(!x.ok)throw 0;return x.json()}}).then(j=>{{const td=new Date().toISOString().slice(0,10);(j.events||[]).forEach(v=>{{if(v.la&&v.lo&&(v.fin||v.debut)>=td)add({{k:'t',n:v.nom,c:v.ville,d:v.dept||'',la:+v.la,lo:+v.lo,s:v.debut,e:v.fin||v.debut,l:v.niveau||v.club||'',u:v.url||'',x:v.club||''}})}});cnt()}}).catch(()=>{{}});
fetch(A+'/profs/publics').then(x=>{{if(!x.ok)throw 0;return x.json()}}).then(j=>{{(j.profs||[]).forEach(p=>{{if(p.maj&&MK[p.maj]){{G[MK[p.maj][1]].removeLayer(MK[p.maj][0]);delete MK[p.maj]}}if(p.la&&p.lo&&p.type!=='boutique')add({{k:(p.type==='club'||p.type==='salle')?'c':'p',n:p.maj||p.nom,c:p.ville,d:p.dept||'',la:+p.la,lo:+p.lo,x:[p.texte,p.niveaux].filter(Boolean).join(' · '),u:p.url}})}});cnt()}}).catch(()=>{{}});
}})()</script>'''
