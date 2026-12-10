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
    pts = [dict(y=pays(e["d"]), k="t", n=e["n"], c=e["c"], d=e["d"], la=e["la"], lo=e["lo"], s=e["s"], e=e["e"], l=e["l"], u=e["u"], i=club_id(e["n"] + " " + e["s"], e["d"])) for e in tourneys()]
    for (n, t, c, d, la, lo, fr, en, u) in PROFS:
        pts.append(dict(y=pays(d), k="p" if t == "cours" else "c", n=n, c=c, d=d, la=la, lo=lo, x=fr if lang == "fr" else en, u=u, i=club_id(n, d), ph=ph(n)))
    seen = {(d, n.lower()) for (n, t, c, d, *_r) in PROFS}
    for (n, t, c, d, la, lo, fr, en, u, *_src) in CLUBS:
        if (d, n.lower()) in seen:
            continue
        seen.add((d, n.lower()))
        pts.append(dict(y=pays(d), k="p" if t == "cours" else "c", n=n, c=c, d=d, la=la, lo=lo, x=fr if lang == "fr" else en, u=u, i=club_id(n, d), ph=ph(n)))
    return pts


# Textes ajoutés pour la carte à pastilles (10/12/2026)
TXT2 = {
    "fr": {"all": "Tout", "c2": "Clubs", "t2": "Tournois", "p2": "Profs", "zone": "Dans cette zone", "res": "Résultats pour", "lieux": "lieux", "lieu": "lieu",
           "more": "Et {n} autres : zoomez pour affiner.", "empty": "Aucun lieu ici pour l'instant. Dézoomez ou changez de filtre.", "lc": "Club", "lt": "Tournoi", "lp": "Cours et profs",
           "full": "Fiche complète", "back": "Retour à la liste", "iti": "Itinéraire", "site": "Site du club", "siteT": "Site de l'organisateur", "share": "Partager", "copied": "Lien copié", "near": "À proximité", "voir": "Voir la fiche", "dates": "Dates", "km": "km", "ph2": "Ville, club ou code postal", "cours": "cours", "gp": "{n} lieux : {c} clubs, {t} tournois, {p} profs"},
    "en": {"all": "All", "c2": "Clubs", "t2": "Tournaments", "p2": "Coaches", "zone": "In this area", "res": "Results for", "lieux": "places", "lieu": "place",
           "more": "And {n} more: zoom in to narrow down.", "empty": "Nothing here yet. Zoom out or change the filter.", "lc": "Club", "lt": "Tournament", "lp": "Lessons and coaches",
           "full": "Full details", "back": "Back to the list", "iti": "Directions", "site": "Club website", "siteT": "Organiser's website", "share": "Share", "copied": "Link copied", "near": "Nearby", "voir": "See details", "dates": "Dates", "km": "km", "ph2": "Town, club or postcode", "cours": "lessons", "gp": "{n} places: {c} clubs, {t} tournaments, {p} coaches"},
    "es": {"all": "Todo", "c2": "Clubes", "t2": "Torneos", "p2": "Profes", "zone": "En esta zona", "res": "Resultados para", "lieux": "lugares", "lieu": "lugar",
           "more": "Y {n} más: acerca el mapa para afinar.", "empty": "Todavía no hay nada aquí. Aleja el mapa o cambia el filtro.", "lc": "Club", "lt": "Torneo", "lp": "Clases y profesores",
           "full": "Ficha completa", "back": "Volver a la lista", "iti": "Cómo llegar", "site": "Web del club", "siteT": "Web del organizador", "share": "Compartir", "copied": "Enlace copiado", "near": "Cerca", "voir": "Ver la ficha", "dates": "Fechas", "km": "km", "ph2": "Ciudad, club o código postal", "cours": "clases", "gp": "{n} lugares: {c} clubes, {t} torneos, {p} profesores"},
}

CARTE_JS = r"""
(()=>{const D=__D__;const T=__T__;const A='__A__';const LOC='__LOC__';const C0=__C0__;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const safe=u=>/^https?:\/\//i.test(u||'')?u:'';
const fdp=s=>{const d=new Date(s+'T12:00:00');return [d.getDate(),d.toLocaleDateString(LOC,{month:'short'}).replace('.','')]};
const fd=s=>new Date(s+'T12:00:00').toLocaleDateString(LOC,{day:'numeric',month:'short'});
const norm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const IC={c:'<rect x="9" y="2.5" width="11" height="12.5" rx="5.2" transform="rotate(40 14.5 8.75)"/><path d="M9.8 14.2L4.5 19.5"/><circle cx="19" cy="19" r="2.2"/>',
t:'<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M9 20h6l-1-3h-4z"/>',
p:'<circle cx="9" cy="14" r="5"/><path d="M12 10l8-4v4l-6 2M9 14h.01"/>'};
const FILL={c:'#1F5FBF',t:'#D6F03F',p:'#E8590C'},INK={c:'#fff',t:'#142A4C',p:'#fff'},LAB={c:T.lc,t:T.lt,p:T.lp};
const el=document.getElementById('map');if(!window.L){el.textContent='';return}
const map=L.map('map',{zoomSnap:.5,minZoom:4,maxZoom:18,scrollWheelZoom:false});
map.attributionControl.setPrefix('');
const QS=new URLSearchParams(location.search),FOC=QS.get('club');
map.fitBounds([[42.2,-4.9],[51.2,8.4]]);
if(C0)map.setView([C0[0],C0[1]],C0[2]);
try{const r=(QS.get('r')||'').split(',').map(Number);if(r.length===3&&r.every(isFinite))map.setView([r[0],r[1]],r[2])}catch(x){}
/* fond : terres dessinées (Natural Earth) + plan OpenStreetMap pâle en zoomant */
const OSM=L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:18,className:'cpale',attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(map);
fetch('/carte-fond.json').then(x=>{if(!x.ok)throw 0;return x.json()}).then(E=>{const pane=map.createPane('land');pane.style.zIndex=250;pane.style.pointerEvents='none';const bt=()=>pane.style.display=map.getZoom()>=9?'none':'';map.on('zoomend',bt);bt();const R=L.svg({padding:.5,pane:'land'});
E.forEach(c=>L.polygon(c.p.map(poly=>poly.map(r=>r.map(([x,y])=>[y,x]))),{renderer:R,pane:'land',className:'cland'+(c.n==='France'?' home':''),interactive:false}).addTo(map));
map.attributionControl.addAttribution('Natural Earth')}).catch(()=>{OSM.options.minZoom=0;OSM.redraw();map.fire('zoomend')});
let F='all',sel=null,Q='';const P=[],M=[];
const pinHTML=k=>`<div class="cpin"><svg viewBox="0 0 30 38" aria-hidden="true"><path d="M15 37c-1-4-13-13-13-22a13 13 0 0 1 26 0c0 9-12 18-13 22z" fill="${FILL[k]}" stroke="${k==='t'?'#142A4C':'#fff'}" stroke-width="2"/><g transform="translate(7.5 7) scale(.62)" fill="none" stroke="${INK[k]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${IC[k]}</g></svg></div>`;
const ICONS={};for(const k in FILL)ICONS[k]=L.divIcon({html:pinHTML(k),className:'',iconSize:[30,38],iconAnchor:[15,37],popupAnchor:[0,-34]});
const lieu=e=>esc(e.c)+(e.d&&/^[0-9]/.test(e.d)?' ('+esc(e.d)+')':(e.d?' ('+esc(e.d.replace(/^[A-Z]{2}-?/,'')||T.pn[e.y||'FR'])+')':''));
function pop(e){const w=e.k==='t'?(e.s===e.e?T.on+' '+fd(e.s):T.from+' '+fd(e.s)+' '+T.to+' '+fd(e.e)):'';
return `${e.ph?`<img class="cph" src="/img/fiches/${esc(e.ph)}" alt="" loading="lazy">`:''}<span class="cpk ${e.k}">${LAB[e.k]}</span><p class="cpn">${esc(e.n)}</p><p class="cpv">${lieu(e)}</p>${w?`<p class="cpv"><b>${esc(w)}</b>${e.l?' · '+esc(e.l):''}</p>`:''}${e.i?`<a class="cpb" href="/fiche/${encodeURIComponent(e.i)}" onclick="window.pbj&&pbj('fiche_page','${e.k}')">${T.voir}</a>`:`<button type="button" class="cpb" data-fi="${e.ix}">${T.voir}</button>`}`}
function add(e){e.ix=P.length;P.push(e);const m=L.marker([e.la,e.lo],{icon:ICONS[e.k],keyboard:false,title:e.n});m.bindPopup(pop(e),{maxWidth:280,autoPanPadding:[40,40]});m.p=e;
m.on('popupopen',()=>mark(e.ix,true));m.on('popupclose',()=>mark(e.ix,false));M.push(m);return m}
function drop(n){for(let i=0;i<P.length;i++)if(P[i]&&P[i].n===n){P[i]=null;M[i]=null}}
function mark(i,on){sel=on?i:null;const m=M[i],x=m&&m.getElement();x&&x.firstChild.classList.toggle('on',on);document.querySelectorAll('.cit').forEach(b=>b.classList.toggle('on',+b.dataset.i===sel))}
/* regroupement en pastilles, recalculé à chaque zoom */
const LG=L.layerGroup().addTo(map);
function cluster(){const kp=sel!=null?M[sel]:null;cluster0();if(kp&&LG.hasLayer(kp))kp.openPopup()}
function cluster0(){LG.clearLayers();const z=map.getZoom(),act=M.filter(m=>m&&(F==='all'||m.p.k===F));
if(z>=10.5){act.forEach(m=>LG.addLayer(m));return}
const g=z<6?110:z<8?90:70,cells=new Map();act.forEach(m=>{const pt=map.project([m.p.la,m.p.lo],z),key=Math.floor(pt.x/g)+':'+Math.floor(pt.y/g);(cells.get(key)||cells.set(key,[]).get(key)).push(m)});
const G=[...cells.values()].map(a=>({a,pt:a.reduce((s,m)=>s.add(map.project([m.p.la,m.p.lo],z)),L.point(0,0)).divideBy(a.length)}));
const rad=n=>n===1?18:Math.min(64,30+Math.sqrt(n)*4.2)/2+4;let mg=true;
while(mg){mg=false;for(let i=0;i<G.length&&!mg;i++)for(let j=i+1;j<G.length;j++){const A=G[i],B=G[j];if(A.pt.distanceTo(B.pt)<rad(A.a.length)+rad(B.a.length)){const a=A.a.concat(B.a);G[i]={a,pt:A.pt.multiplyBy(A.a.length).add(B.pt.multiplyBy(B.a.length)).divideBy(a.length)};G.splice(j,1);mg=true;break}}}
G.forEach(o=>{const arr=o.a;if(arr.length===1){LG.addLayer(arr[0]);return}
const n={c:0,t:0,p:0};arr.forEach(m=>n[m.p.k]++);const N=arr.length,s=Math.round(Math.min(64,30+Math.sqrt(N)*4.2)),a=n.c/N*100,b=(n.c+n.t)/N*100;
const ic=L.divIcon({html:`<div class="cclu" style="--s:${s}px;--a:${a}%;--b:${b}%"><span>${N}</span></div>`,className:'',iconSize:[s,s],iconAnchor:[s/2,s/2]});
const cm=L.marker(map.unproject(o.pt,z),{icon:ic,title:T.gp.replace('{n}',N).replace('{c}',n.c).replace('{t}',n.t).replace('{p}',n.p)});
cm.on('click',()=>{const bb=L.latLngBounds(arr.map(m=>[m.p.la,m.p.lo]));if(bb.getNorthEast().equals(bb.getSouthWest()))map.setView(bb.getCenter(),Math.min(13,z+3));else map.fitBounds(bb.pad(.3),{maxZoom:12})});
LG.addLayer(cm)})}
/* fiche ouverte dans le panneau : le visiteur reste sur le site */
const fic=document.getElementById('cfic');let FI=null;
function setUrl(id){try{const u=new URL(location.href);id?u.searchParams.set('club',id):u.searchParams.delete('club');history.replaceState(null,'',u)}catch(x){}}
function fiche(ix){const e=P[ix];if(!e)return;FI=ix;window.pbj&&pbj('fiche_carte',e.k);const u=safe(e.u);
const w=e.k==='t'?(e.s===e.e?T.on+' '+fd(e.s):T.from+' '+fd(e.s)+' '+T.to+' '+fd(e.e)):'';
const near=P.filter(p=>p&&p!==e).map(p=>[p,L.latLng(e.la,e.lo).distanceTo([p.la,p.lo])]).sort((a,b)=>a[1]-b[1]).slice(0,4);
fic.innerHTML=`<button type="button" class="cback" id="cback">‹ ${T.back}</button>${e.ph?`<img class="cfph" src="/img/fiches/${esc(e.ph)}" alt="">`:''}<div class="cfb"><span class="cpk ${e.k}">${LAB[e.k]}</span>${e.i?`<a class="cfull" href="/fiche/${encodeURIComponent(e.i)}">${T.full} →</a>`:''}<h3 class="cfn">${esc(e.n)}</h3><p class="cfl">${lieu(e)}</p>
${w?`<p class="cfw"><b>${esc(w)}</b>${e.l?'<br>'+esc(e.l):''}</p>`:''}${e.x?`<p class="cfx">${esc(e.x)}</p>`:''}
<div class="cfa">${e.i?`<a class="cfgo" href="/fiche/${encodeURIComponent(e.i)}#itineraire" onclick="window.pbj&&pbj('itineraire_carte','${e.k}')">${T.iti}</a>`:`<a class="cfgo" href="https://www.google.com/maps/dir/?api=1&destination=${e.la},${e.lo}" target="_blank" rel="noopener" onclick="window.pbj&&pbj('itineraire_carte','${e.k}')">${T.iti}</a>`}<button type="button" class="cfsh" id="cfsh">${T.share}</button></div>
${u?`<a class="cfsite" href="${esc(u)}" target="_blank" rel="nofollow noopener" onclick="window.pbj&&pbj('clic_carte','${e.k}')">${e.k==='t'?T.siteT:T.site} ↗</a>`:''}
${e.k!=='t'?`<a class="cfix" href="${T.fixu}?club=${encodeURIComponent(e.n)}">${T.fix}</a>`:''}
${near.length?`<h4 class="cfnh">${T.near}</h4>${near.map(([p,d])=>row(p).replace('</button>',`<span class="cfd">${d<10000?(d/1000).toFixed(1).replace('.',LOC==='en-GB'?'.':','):Math.round(d/1000)} ${T.km}</span></button>`)).join('')}`:''}</div>`;
document.querySelector('.carte').classList.add('cfo');fic.scrollTop=0;if(e.i)setUrl(e.i);
if(matchMedia('(max-width:760px)').matches)fic.scrollIntoView({behavior:'smooth',block:'start'});
document.getElementById('cback').onclick=closeF;
document.getElementById('cfsh').onclick=async ev=>{const url=e.i?location.origin+location.pathname+'?club='+encodeURIComponent(e.i):location.href;window.pbj&&pbj('partage_carte',e.k);
try{if(navigator.share){await navigator.share({title:e.n,url});return}await navigator.clipboard.writeText(url);ev.target.textContent=T.copied}catch(x){}}}
function closeF(){FI=null;document.querySelector('.carte').classList.remove('cfo');setUrl(null);list()}
fic.addEventListener('click',ev=>{const b=ev.target.closest('.cit');if(!b)return;const m=M[+b.dataset.i];if(!m)return;map.setView([m.p.la,m.p.lo],Math.max(map.getZoom(),12),{animate:false});cluster();fiche(m.p.ix);setTimeout(()=>m.openPopup(),60)});
el.addEventListener('click',ev=>{const b=ev.target.closest('button.cpb');if(b){ev.preventDefault();fiche(+b.dataset.fi)}});
/* liste qui suit la carte */
const ls=document.getElementById('cls'),zs=document.getElementById('czs'),zt=document.getElementById('czt');
function row(p){const dt=p.k==='t'?(()=>{const[d,m]=fdp(p.s);return `<span class="cdt"><em>${d}</em>${esc(m)}</span>`})():'';
return `<button type="button" class="cit k-${p.k}${p.ix===sel?' on':''}" data-i="${p.ix}"><span class="cic"><svg viewBox="0 0 24 24" aria-hidden="true">${IC[p.k]}</svg></span><span class="ctx"><b>${esc(p.n)}</b><span>${lieu(p)}${p.k==='p'?' · '+T.cours:''}</span></span>${dt}</button>`}
function list(){const b=map.getBounds(),c=map.getCenter();let arr=P.filter(p=>p&&(F==='all'||p.k===F));
if(Q){const q=norm(Q);arr=arr.filter(p=>norm(p.n).includes(q)||norm(p.c).includes(q)||String(p.d)===Q);zt.innerHTML=T.res+' <b>'+esc(Q)+'</b>'}
else{arr=arr.filter(p=>b.contains([p.la,p.lo]));zt.textContent=T.zone}
arr.sort((x,y)=>(x.k==='t'&&y.k==='t'?x.s.localeCompare(y.s):0)||(c.distanceTo([x.la,x.lo])-c.distanceTo([y.la,y.lo])));
zs.innerHTML='<b>'+arr.length+'</b> '+(arr.length>1?T.lieux:T.lieu);
ls.innerHTML=arr.length?arr.slice(0,60).map(row).join('')+(arr.length>60?`<p class="cmore">${T.more.replace('{n}',arr.length-60)}</p>`:''):`<p class="cempty">${T.empty}</p>`}
ls.addEventListener('click',ev=>{const b=ev.target.closest('.cit');if(!b)return;const m=M[+b.dataset.i];if(!m)return;window.pbj&&pbj('liste_carte',m.p.k);
map.setView([m.p.la,m.p.lo],Math.max(map.getZoom(),11),{animate:false});cluster();setTimeout(()=>m.openPopup(),60);fiche(m.p.ix)});
function counts(){['all','c','t','p'].forEach(k=>{const x=document.getElementById('cn-'+k);if(x)x.textContent=P.filter(p=>p&&(k==='all'||p.k===k)).length})}
function refresh(){counts();cluster();list()}
document.querySelectorAll('.cseg button').forEach(b=>b.addEventListener('click',()=>{F=b.dataset.f;document.querySelectorAll('.cseg button').forEach(x=>x.setAttribute('aria-pressed',x===b));map.closePopup();window.pbj&&pbj('filtre_carte',F);cluster();list()}));
const S=document.getElementById('cmsg');const say=t=>{S.textContent=t;S.hidden=!t};
document.getElementById('cpays').addEventListener('change',ev=>{const v=ev.target.value;if(v&&T.vue[v]){const w=T.vue[v];Q='';q.value='';map.setView([w[0],w[1]],w[2]);window.pbj&&pbj('pays_carte',v)}});
const q=document.getElementById('cq');q.addEventListener('input',()=>{Q=q.value.trim();say('');list()});
document.getElementById('cf').addEventListener('submit',async ev=>{ev.preventDefault();const v=q.value.trim();if(!v)return;window.pbj&&pbj('recherche_carte',v);
const n=norm(v),own=P.filter(p=>p&&norm(p.n).includes(n));
const go=(la,lo,z)=>{Q='';q.value='';map.setView([la,lo],z)};
try{const j=await fetch('https://api-adresse.data.gouv.fr/search/?type=municipality&limit=1&q='+encodeURIComponent(v)).then(x=>x.json());const f=j.features&&j.features[0];
if(f&&!(own.length&&f.properties.score<.6)){go(f.geometry.coordinates[1],f.geometry.coordinates[0],10);return}
if(own.length){const bb=L.latLngBounds(own.map(p=>[p.la,p.lo]));Q='';q.value='';own.length===1?map.setView(bb.getCenter(),12):map.fitBounds(bb.pad(.4),{maxZoom:11});return}
const r=await fetch('https://nominatim.openstreetmap.org/search?format=json&limit=1&q='+encodeURIComponent(v)).then(x=>x.json());if(!r[0]){say(T.notfound);return}go(+r[0].lat,+r[0].lon,10)}catch(x){say(T.notfound)}});
document.getElementById('cme').addEventListener('click',()=>{if(!navigator.geolocation){say(T.geo_err);return}window.pbj&&pbj('autour_de_moi','carte');
navigator.geolocation.getCurrentPosition(p=>{Q='';q.value='';say('');map.setView([p.coords.latitude,p.coords.longitude],10);L.circleMarker([p.coords.latitude,p.coords.longitude],{radius:7,color:'#fff',weight:3,fillColor:'#142A4C',fillOpacity:1}).addTo(map)},()=>say(T.geo_err),{timeout:8000})});
map.on('zoomend',cluster);map.on('moveend',()=>{if(!Q)list()});
D.forEach(add);refresh();
if(FOC){const m=M.find(m=>m&&m.p.i===FOC);if(m){map.setView([m.p.la,m.p.lo],13,{animate:false});cluster();list();setTimeout(()=>m.openPopup(),200);fiche(m.p.ix)}}
if(QS.get('moi')==='1')setTimeout(()=>document.getElementById('cme').click(),600);
fetch(A+'/events/publics').then(x=>{if(!x.ok)throw 0;return x.json()}).then(j=>{const td=new Date().toISOString().slice(0,10);(j.events||[]).forEach(v=>{if(v.la&&v.lo&&(v.fin||v.debut)>=td)add({k:'t',n:v.nom,c:v.ville,d:v.dept||'',la:+v.la,lo:+v.lo,s:v.debut,e:v.fin||v.debut,l:v.niveau||v.club||'',u:v.url||'',x:v.club||''})});refresh()}).catch(()=>{});
fetch(A+'/profs/publics').then(x=>{if(!x.ok)throw 0;return x.json()}).then(j=>{(j.profs||[]).forEach(p=>{if(p.maj)drop(p.maj);if(p.la&&p.lo&&p.type!=='boutique')add({k:(p.type==='club'||p.type==='salle')?'c':'p',n:p.maj||p.nom,c:p.ville,d:p.dept||'',la:+p.la,lo:+p.lo,x:[p.texte,p.niveaux].filter(Boolean).join(' · '),u:p.url})});refresh()}).catch(()=>{});
})()
"""


def map_html(lang, api, center=None):
    """Carte à pastilles (refonte du 10/12/2026) : liste à gauche qui suit la carte, lieux regroupés, fond épuré."""
    t = dict(TXT[lang], **TXT2[lang])
    pts = points(lang)
    loc = {"fr": "fr-FR", "es": "es-ES"}.get(lang, "en-GB")
    present = {p["y"] for p in pts}
    pays_opts = "".join(f'<option value="{k}">{v[lang]}</option>' for k, v in NOMS.items() if k in present)
    t = dict(t, pn={k: v[lang] for k, v in NOMS.items()}, vue={k: list(v) for k, v in VUE.items()})
    seg = (f'<button type="button" data-f="all" aria-pressed="true"><b id="cn-all"></b>{t["all"]}</button>'
           f'<button type="button" data-f="c" aria-pressed="false"><b id="cn-c"></b><span><i class="cdot c"></i>{t["c2"]}</span></button>'
           f'<button type="button" data-f="t" aria-pressed="false"><b id="cn-t"></b><span><i class="cdot t"></i>{t["t2"]}</span></button>'
           f'<button type="button" data-f="p" aria-pressed="false"><b id="cn-p"></b><span><i class="cdot p"></i>{t["p2"]}</span></button>')
    js = (CARTE_JS.replace("__D__", json.dumps(pts, ensure_ascii=False).replace("</", "<\\/"))
          .replace("__T__", json.dumps(t, ensure_ascii=False).replace("</", "<\\/"))
          .replace("__A__", api).replace("__LOC__", loc)
          .replace("__C0__", json.dumps(list(center)) if center else "null"))
    return f'''<link rel="stylesheet" href="{LEAFLET}leaflet.css">
<section class="carte" aria-label="{t["t"]}, {t["c"]}, {t["p"]}"><aside class="cside"><div class="chead">
<form class="csrch" id="cf" role="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><label class="sr" for="cq">{t["ph2"]}</label><input id="cq" type="search" placeholder="{t["ph2"]}" autocomplete="off"><button type="submit">{t["go"]}</button></form>
<div class="cseg" role="group" aria-label="{t["t"]}, {t["c"]}, {t["p"]}">{seg}</div>
<div class="crow"><button type="button" class="cme" id="cme"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="8"/><path d="M12 1v3M12 20v3M1 12h3M20 12h3"/></svg>{t["me"]}</button><label class="sr" for="cpays">{t["pays"]}</label><select id="cpays"><option value="">{t["pays"]}</option>{pays_opts}</select></div>
<p class="cmsg" id="cmsg" aria-live="polite" hidden></p></div>
<div class="czone" aria-live="polite"><span id="czt">{t["zone"]}</span><span id="czs"></span></div><div class="clist" id="cls"></div><div class="cfic" id="cfic" aria-live="polite"></div></aside>
<div class="cmapw"><div id="map" role="region" aria-label="{t["t"]}, {t["c"]}, {t["p"]}"></div></div></section>
<script src="{LEAFLET}leaflet.js"></script>
<script>{js}</script>'''
