"""Rubrique « Où acheter son matériel de pickleball » : boutiques en ligne et magasins, carte + liste + fiche à compléter."""
import json
from content.fiche_photos import ph

CHECKED = "2026-11-29"

# (nom, mode, ville, dept, lat, lon, détail FR, détail EN, lien)
# mode : "ligne" = boutique en ligne, "magasin" = magasin physique, "les2" = magasin + en ligne, "marque" = marque qui vend en direct
LIST = [
    ("Boutique Pickleball", "ligne", "Montpellier", "34", 43.6108, 3.8767, "Boutique 100 % pickleball : raquettes, balles, filets et kits, sélectionnés et testés par des joueurs, expédiés depuis la France.", "100% pickleball shop: paddles, balls, nets and kits, tested by players, shipped from France.", "https://www.boutique-pickleball.fr/"),
    ("MyPickleShop", "ligne", "Laval", "53", 48.0707, -0.7734, "Boutique française 100 % pickleball, stock à Laval : raquettes, balles, filets et accessoires.", "French 100% pickleball shop with stock in Laval: paddles, balls, nets, accessories.", "https://mypickleshop.com/"),
    ("Riposte Pickleball", "marque", "Laval", "53", 48.0720, -0.7660, "Marque française de raquettes et de kits de pickleball, du débutant au joueur confirmé.", "French brand of pickleball paddles and kits, beginner to advanced.", "https://ripostepickleball.com/fr/"),
    ("Univers Pickle", "ligne", "Hauts-de-France", "59", 50.6292, 3.0573, "Boutique française en ligne : grandes marques (HEAD…), livraison rapide en point relais.", "French online shop: major brands (HEAD…), fast relay-point delivery.", "https://universpickle.com/"),
    ("Le Pickleball", "ligne", "", "", None, None, "Raquettes, balles, kits et filets, avec des modèles pour enfants. Livraison en France.", "Paddles, balls, kits and nets, including kids' models. Delivery in France.", "https://le-pickleball.fr/"),
    ("Pickle Master", "ligne", "Yves", "17", 46.0200, -1.0480, "Revendeur agréé Joysent en France : raquettes dès 39 €, dont quatre homologuées USA Pickleball, packs pour débuter à deux, balles, sacs et textile Li-Ning. Livraison suivie, offerte dès 65 €.", "Authorised Joysent dealer in France: paddles from €39, four of them USA Pickleball approved, two-player starter packs, balls, bags and Li-Ning apparel. Tracked delivery, free from €65.", ""),
    ("Pickleball Eurosphere", "ligne", "Montauroux", "83", 43.6180, 6.7650, "Boutique 100 % pickleball basée dans le Var : raquettes, balles, filets et équipement pour les clubs, grandes marques (Selkirk, JOOLA, HEAD, Franklin, Onix…), livraison en France et en Europe. Également vendeur sur le Proshop FFT.", "100% pickleball shop based in the Var: paddles, balls, nets and club equipment from major brands (Selkirk, JOOLA, HEAD, Franklin, Onix…), delivery across France and Europe. Also sells on the FFT Proshop.", "https://pickleballeurosphere.com/fr/"),
    ("PickleBall Store", "ligne", "", "", None, None, "Boutique française du pickleball : raquettes, balles, filets, chaussures et packs pour les clubs.", "French pickleball shop: paddles, balls, nets, shoes and club packs.", "https://www.pickleball-store.fr/"),
    ("Pickleball Passion", "ligne", "Talant (Dijon)", "21", 47.3370, 5.0060, "Boutique et site d'information sur le pickleball : balles, accessoires, protections de raquette.", "Pickleball shop and news site: balls, accessories, paddle guards.", "https://www.pickleball-passion.fr/"),
    ("Le Troisième Coup", "marque", "Côte d'Azur", "06", 43.7000, 7.2600, "Marque de raquettes au design inspiré du sud de la France, livraison offerte en France.", "Paddle brand with designs inspired by the south of France, free delivery in France.", "https://www.letroisiemecoup.com/"),
    ("ProTennis", "les2", "Nîmes", "30", 43.8367, 4.3601, "Spécialiste des sports de raquette depuis 2003 : rayon pickleball (raquettes, filets, balles), magasin à Nîmes et vente en ligne.", "Racket sports specialist since 2003: pickleball section, shop in Nîmes and online.", "https://www.protennis.fr/"),
    ("Tennisphère", "magasin", "Irigny (Lyon)", "69", 45.6730, 4.8220, "Magasin de tennis, padel, badminton et pickleball : raquettes et balles pour débuter, conseils en boutique.", "Tennis, padel, badminton and pickleball shop: paddles and balls, in-store advice.", "https://tennisphere.fr/"),
    ("Atlantik Padel", "magasin", "Anglet", "64", 43.4850, -1.5150, "Magasin avec un petit terrain pour essayer les raquettes : HEAD, Firestorm, ProKennex, balles, filets.", "Shop with a small court to test paddles: HEAD, Firestorm, ProKennex, balls, nets.", "https://www.atlantik-padel.com/raquette-pickleball/"),
    ("Tennis Warehouse Europe", "ligne", "", "", None, None, "Grand site de sports de raquette : HEAD, Selkirk, JOOLA, Gamma, balles et filets, conseils par téléphone.", "Large racket-sports retailer: HEAD, Selkirk, JOOLA, Gamma, balls and nets.", "https://www.tenniswarehouse-europe.com/catpage-PICKLEBA-FR.html"),
    ("Decathlon", "les2", "Partout en France", "", None, None, "Raquettes, balles et filets à petit prix en ligne, et dans de nombreux magasins (rayon selon le magasin).", "Budget paddles, balls and nets online and in many stores (range varies by store).", "https://www.decathlon.fr/tous-les-sports/pickleball"),
    ("JOOLA France", "marque", "", "", None, None, "Boutique officielle de la marque : raquettes loisir et compétition, balles, filets.", "Official brand shop: recreational and pro paddles, balls, nets.", "https://joola.fr/collections/pickleball-fr"),
    ("Babolat", "marque", "Lyon", "69", 45.7480, 4.8460, "Marque lyonnaise : raquettes, sacs et chaussures de pickleball.", "Lyon-based brand: pickleball paddles, bags and shoes.", "https://www.babolat.com/fr/pickleball.html"),
]

TXT = {
 "fr": {"h": "Trouver une boutique", "all": "Tout", "ligne": "En ligne", "magasin": "Magasins", "marque": "Marques", "near": "Autour de moi", "ph": "Ville ou code postal", "go": "Chercher",
        "lab": {"ligne": "En ligne", "magasin": "Magasin", "les2": "Magasin + en ligne", "marque": "Marque"}, "see": "Voir la boutique", "km": "km", "found": "adresses",
        "none": "Aucune adresse avec ce filtre.", "fix": "C'est votre boutique ? Fiche incomplète : complétez-la ici", "fixh": "Compléter la fiche", "fixp": "Corrigez ou complétez les informations ci-dessous : la fiche sera mise à jour une fois validée.",
        "note": "Pickleball du Jour ne touche aucune commission : cette liste est indépendante et gratuite pour les boutiques. Votre position reste sur votre téléphone.", "checked": "Liste vérifiée le",
        "geo_err": "Position indisponible. Tapez plutôt une ville.", "notfound": "Ville introuvable. Essayez un code postal.", "map": "Carte des boutiques et magasins de pickleball en France", "online_only": "Boutique en ligne, livraison partout en France"},
 "en": {"h": "Find a shop", "all": "All", "ligne": "Online", "magasin": "Stores", "marque": "Brands", "near": "Near me", "ph": "Town or postcode (France)", "go": "Search",
        "lab": {"ligne": "Online", "magasin": "Store", "les2": "Store + online", "marque": "Brand"}, "see": "Visit the shop", "km": "km", "found": "places",
        "none": "No place with this filter.", "fix": "Your shop? Listing incomplete: update it here", "fixh": "Update this listing", "fixp": "Correct or complete the details below: the listing will be updated once approved.",
        "note": "Pickleball du Jour takes no commission: this list is independent and free for shops. Your location stays on your phone.", "checked": "List checked on",
        "geo_err": "Location unavailable. Type a town instead.", "notfound": "Town not found. Try a postcode.", "map": "Map of pickleball shops and stores in France", "online_only": "Online shop, delivers across France"},
 "es": {"h": "Encuentra una tienda", "all": "Todo", "ligne": "Online", "magasin": "Tiendas físicas", "marque": "Marcas", "near": "Cerca de mí", "ph": "Ciudad o código postal (Francia)", "go": "Buscar",
        "lab": {"ligne": "Online", "magasin": "Tienda física", "les2": "Tienda + online", "marque": "Marca"}, "see": "Ver la tienda", "km": "km", "found": "direcciones",
        "none": "Ninguna dirección con este filtro.", "fix": "¿Es tu tienda? Ficha incompleta: complétala aquí", "fixh": "Actualizar esta ficha", "fixp": "Corrige o completa los datos: la ficha se actualizará después de revisarla.",
        "note": "Pickleball du Jour no cobra ninguna comisión: esta lista es independiente y gratuita para las tiendas. Tu ubicación se queda en tu teléfono.", "checked": "Lista revisada el",
        "geo_err": "Ubicación no disponible. Escribe una ciudad.", "notfound": "Ciudad no encontrada. Prueba con un código postal.", "map": "Mapa de tiendas de pickleball en Francia", "online_only": "Tienda online, envíos a toda Francia"}
}

FORM = {
 "fr": {"h": "Vous vendez du matériel de pickleball ? Ajoutez votre boutique", "p": "C'est gratuit. Chaque fiche est relue avant d'apparaître sur la carte.",
        "nom": "Nom de la boutique", "mode": "Vous êtes", "m1": "Boutique en ligne", "m2": "Magasin", "m3": "Magasin + en ligne", "m4": "Marque",
        "ville": "Ville (magasin ou siège)", "cp": "Code postal", "url": "Site de la boutique", "email": "E-mail de contact", "email_n": "jamais publié : seulement pour vous joindre",
        "msg": "Ce que vous vendez", "msg_ph": "Raquettes JOOLA et HEAD, balles, filets, essai en magasin…",
        "ok": "Je confirme que ces informations sont exactes et j'accepte qu'elles soient publiées (sauf l'e-mail).", "send": "Envoyer ma fiche",
        "thanks": "Merci ! Votre fiche sera publiée après relecture.", "e_nom": "Indiquez le nom de la boutique.", "e_ville": "Indiquez la ville.", "e_mail": "Indiquez un e-mail valide pour qu'on puisse vous joindre.", "e_ok": "Cochez la case de confirmation."},
 "en": {"h": "Do you sell pickleball gear? Add your shop", "p": "It's free. Every listing is checked before it appears on the map.",
        "nom": "Shop name", "mode": "You are", "m1": "Online shop", "m2": "Store", "m3": "Store + online", "m4": "Brand",
        "ville": "Town (store or head office)", "cp": "Postcode", "url": "Shop website", "email": "Contact e-mail", "email_n": "never published: only to reach you",
        "msg": "What you sell", "msg_ph": "JOOLA and HEAD paddles, balls, nets, in-store testing…",
        "ok": "I confirm this information is accurate and agree to its publication (except the e-mail).", "send": "Send my listing",
        "thanks": "Thank you! Your listing will go live after review.", "e_nom": "Enter the shop name.", "e_ville": "Enter the town.", "e_mail": "Enter a valid e-mail so we can reach you.", "e_ok": "Tick the confirmation box."},
 "es": {"h": "¿Vendes material de pickleball? Añade tu tienda", "p": "Es gratis. Cada ficha se revisa antes de aparecer en el mapa.",
        "nom": "Nombre de la tienda", "mode": "Eres", "m1": "Tienda online", "m2": "Tienda física", "m3": "Tienda + online", "m4": "Marca",
        "ville": "Ciudad (tienda o sede)", "cp": "Código postal", "url": "Web de la tienda", "email": "E-mail de contacto", "email_n": "nunca se publica: solo para contactarte",
        "msg": "Qué vendes", "msg_ph": "Palas JOOLA y HEAD, pelotas, redes, prueba en tienda…",
        "ok": "Confirmo que estos datos son correctos y acepto que se publiquen (salvo el e-mail).", "send": "Enviar mi ficha",
        "thanks": "¡Gracias! Tu ficha se publicará después de revisarla.", "e_nom": "Indica el nombre de la tienda.", "e_ville": "Indica la ciudad.", "e_mail": "Indica un e-mail válido para poder contactarte.", "e_ok": "Marca la casilla de confirmación."}
}


# Avantages réservés aux lecteurs (validés par la boutique) : affichés sur la fiche.
PROMO = {
    "Pickle Master": {"fr": "Avantage abonnés de la lettre du dimanche : -10 % sur toute la boutique, code envoyé dans la lettre", "en": "Newsletter subscribers get 10% off the whole shop, code sent in the letter", "es": "Los suscriptores de la carta tienen -10 % en toda la tienda, código enviado en la carta"},
}
# Fiches dont le texte a été validé par e-mail avec la boutique : une mise à jour via le formulaire ne les écrase pas.
LOCK = {"Pickle Master"}


def data(lang):
    return [dict(n=n, m=m, c=c, d=d, la=la, lo=lo, x=(fr if lang == "fr" else en), u=u, p=PROMO.get(n, {}).get(lang, ""), lk=(n in LOCK), ph=ph(n))
            for (n, m, c, d, la, lo, fr, en, u) in LIST]


def boutiques_html(lang, api):
    t, f = TXT[lang], FORM[lang]
    D = json.dumps(data(lang), ensure_ascii=False)
    d = CHECKED.split("-")
    chk = f"{d[2]}/{d[1]}/{d[0]}"
    return f'''<link rel="stylesheet" href="/vendor/leaflet/leaflet.css">
<section class="finder" id="recherche"><h2 style="margin-top:0">{t["h"]}</h2>
<div class="bfilt" role="group" aria-label="Filtre"><button type="button" data-f="" class="on">{t["all"]}</button><button type="button" data-f="ligne">{t["ligne"]}</button><button type="button" data-f="magasin">{t["magasin"]}</button><button type="button" data-f="marque">{t["marque"]}</button></div>
<div id="bmap" class="bmap" role="region" aria-label="{t["map"]}"></div>
<form id="bf" class="ffrow" role="search"><label class="sr" for="bq">{t["ph"]}</label><input id="bq" type="search" inputmode="search" autocomplete="address-level2" placeholder="{t["ph"]}"><button class="btn" type="submit">{t["go"]}</button><button class="btn ghost" id="bme" type="button">◎ {t["near"]}</button></form>
<p class="meta" id="bs" aria-live="polite"></p><ul class="tlist plist" id="bl"></ul>
<p class="note">{t["note"]} {t["checked"]} {chk}.</p></section>
<details class="avisform proform" id="inscription"><summary>{f["h"]}</summary><p class="note" style="margin-top:8px">{f["p"]}</p>
<form id="brf" novalidate>
<label>{f["nom"]} <input name="nom" maxlength="80" required></label>
<label>{f["mode"]} <select name="mode"><option value="ligne">{f["m1"]}</option><option value="magasin">{f["m2"]}</option><option value="les2">{f["m3"]}</option><option value="marque">{f["m4"]}</option></select></label>
<div class="avrow"><label>{f["ville"]} <input name="ville" maxlength="60" autocomplete="address-level2" required></label><label>{f["cp"]} <input name="cp" maxlength="5" inputmode="numeric" autocomplete="postal-code"></label></div>
<label>{f["url"]} <input name="url" type="url" maxlength="200" inputmode="url" placeholder="https://"></label>
<label>{f["email"]} <span class="opt">{f["email_n"]}</span><input name="email" type="email" maxlength="120" autocomplete="email" inputmode="email" required></label>
<label>{f["msg"]} <textarea name="texte" rows="3" maxlength="500" placeholder="{f["msg_ph"]}"></textarea></label>
<input name="site" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<label class="chk"><input type="checkbox" name="accord" required> {f["ok"]}</label>
<button class="btn" type="submit">{f["send"]}</button><p class="avmsg" id="brmsg" aria-live="polite"></p>
</form></details>
<script src="/vendor/leaflet/leaflet.js"></script>
<script>{{const D={D};const T={json.dumps(t, ensure_ascii=False)};const F={json.dumps(f, ensure_ascii=False)};const A='{api}';let P=null,FL='';
const L=document.getElementById('bl'),S=document.getElementById('bs');
const km=(a,b,c,d)=>{{const R=6371,x=(c-a)*Math.PI/180,y=(d-b)*Math.PI/180,h=Math.sin(x/2)**2+Math.cos(a*Math.PI/180)*Math.cos(c*Math.PI/180)*Math.sin(y/2)**2;return 2*R*Math.asin(Math.sqrt(h))}};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
const safe=u=>/^https?:\\/\\//i.test(u||'')?u:'';
const ok=e=>!FL||(FL==='magasin'?(e.m==='magasin'||e.m==='les2'):FL==='ligne'?(e.m==='ligne'||e.m==='les2'):e.m===FL);
let M=null,G=null;try{{M=L&&window.L?window.L.map('bmap',{{scrollWheelZoom:false,attributionControl:true}}).setView([46.6,2.4],5):null;if(M){{window.L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:18,attribution:'&copy; OpenStreetMap'}}).addTo(M);G=window.L.layerGroup().addTo(M)}}}}catch(e){{}}
const ico=m=>window.L.divIcon({{className:'bpin bpin-'+(m==='magasin'||m==='les2'?'mag':'web'),html:'<span></span>',iconSize:[22,22],iconAnchor:[11,11]}});
function draw(){{let x=D.filter(ok).map(e=>({{...e,k:P&&e.la!=null?km(P[0],P[1],e.la,e.lo):null}}));
x.sort((a,b)=>{{if(P){{if(a.k==null)return 1;if(b.k==null)return -1;return a.k-b.k}}const r=z=>z.m==='magasin'||z.m==='les2'?0:z.m==='ligne'?1:2;return r(a)-r(b)||a.n.localeCompare(b.n)}});
S.textContent=x.length?x.length+' '+T.found+(P&&P[2]?' · '+P[2]:''):T.none;
L.innerHTML=x.map(e=>`<li${{e.ph?' class="hasph"':''}}>${{e.ph?`<img class="fph" src="/img/fiches/${{esc(e.ph)}}" alt="" loading="lazy" width="900" height="600">`:''}}<div class="ti"><span class="lv ${{e.m==='magasin'||e.m==='les2'?'':'lvc'}}">${{T.lab[e.m]||e.m}}</span><strong>${{esc(e.n)}}</strong><span class="meta">${{e.c?esc(e.c)+(e.d?' ('+esc(e.d)+')':''):T.online_only}}${{e.k!=null?' · '+Math.round(e.k)+' '+T.km:''}}</span><span>${{esc(e.x)}}</span>${{e.p?`<span class="promo">🎁 ${{esc(e.p)}}</span>`:''}}${{safe(e.u)?`<a href="${{esc(safe(e.u))}}" rel="noopener" target="_blank" onclick="window.pbj&&pbj('clic_boutique',this.dataset.n)" data-n="${{esc(e.n)}}">${{T.see}} →</a>`:''}}<button type="button" class="pfix" data-n="${{esc(e.n)}}">${{T.fix}}</button></div></li>`).join('');
if(G){{G.clearLayers();x.filter(e=>e.la!=null).forEach(e=>window.L.marker([e.la,e.lo],{{icon:ico(e.m),title:e.n}}).bindPopup(`<b>${{esc(e.n)}}</b><br>${{esc(T.lab[e.m]||'')}} · ${{esc(e.c)}}${{safe(e.u)?`<br><a href="${{esc(safe(e.u))}}" target="_blank" rel="noopener">${{T.see}} →</a>`:''}}`).addTo(G));if(P)M.setView([P[0],P[1]],7)}}}}
document.querySelector('.bfilt').addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;FL=b.dataset.f;document.querySelectorAll('.bfilt button').forEach(z=>z.classList.toggle('on',z===b));draw()}});
async function geo(v){{try{{const j=await fetch('https://api-adresse.data.gouv.fr/search/?type=municipality&limit=1&q='+encodeURIComponent(v)).then(x=>x.json());const f=j.features&&j.features[0];if(!f)return null;return [f.geometry.coordinates[1],f.geometry.coordinates[0],f.properties.city,f.properties.context]}}catch(e){{return null}}}}
document.getElementById('bf').addEventListener('submit',async e=>{{e.preventDefault();const v=document.getElementById('bq').value.trim();if(!v)return;window.pbj&&pbj('recherche_boutique',v);const g=await geo(v);if(!g){{S.textContent=T.notfound;return}}P=g;draw()}});
/*pbjq*/try{{const u=new URLSearchParams(location.search).get('q');if(u){{document.getElementById('bq').value=u;document.getElementById('bf').requestSubmit()}}}}catch(x){{}}
document.getElementById('bme').addEventListener('click',()=>{{if(!navigator.geolocation){{S.textContent=T.geo_err;return}}navigator.geolocation.getCurrentPosition(p=>{{P=[p.coords.latitude,p.coords.longitude,''];draw()}},()=>{{S.textContent=T.geo_err}},{{timeout:8000}})}});
draw();
fetch(A+'/profs/publics').then(x=>{{if(!x.ok)throw 0;return x.json()}}).then(j=>{{(j.profs||[]).filter(p=>p.type==='boutique').forEach(p=>{{if(p.maj){{const k=D.findIndex(z=>z.n===p.maj);if(k>=0&&D[k].lk)return;if(k>=0)D.splice(k,1)}}const md=(String(p.niveaux||'').match(/^mode:(\\w+)/)||[])[1]||'ligne';D.push({{n:p.maj||p.nom,m:md,c:p.ville,d:p.dept||'',la:p.la!=null?+p.la:null,lo:p.lo!=null?+p.lo:null,x:p.texte||'',u:p.url}})}});draw()}}).catch(()=>{{}});
const PF=document.getElementById('brf'),PM=document.getElementById('brmsg'),PD=document.getElementById('inscription'),PS=PD.querySelector('summary'),S0=PS.textContent,PN=PD.querySelector('p.note'),N0=PN.textContent;let MAJ='';
L.addEventListener('click',ev=>{{const b=ev.target.closest('.pfix');if(!b)return;const e=D.find(z=>z.n===b.dataset.n);if(!e)return;MAJ=e.n;PF.reset();PF.elements.nom.value=e.n;PF.elements.ville.value=e.c;PF.elements.url.value=e.u||'';PF.elements.mode.value=e.m;PF.elements.texte.value=e.x||'';PS.textContent=T.fixh+' : '+e.n;PN.textContent=T.fixp;PN.style.fontWeight='600';PM.textContent='';PD.open=true;PD.scrollIntoView({{behavior:'smooth',block:'start'}});window.pbj&&pbj('maj_fiche',e.n)}});
PF.addEventListener('submit',async e=>{{e.preventDefault();const f=new FormData(PF);const d=Object.fromEntries(['nom','ville','cp','url','email','texte','site'].map(k=>[k,(f.get(k)||'').trim()]));d.accord=!!f.get('accord');d.maj=MAJ;d.type='boutique';d.niveaux='mode:'+(f.get('mode')||'ligne');
if(d.nom.length<2){{PM.textContent=F.e_nom;return}}if(d.ville.length<2){{PM.textContent=F.e_ville;return}}if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(d.email)){{PM.textContent=F.e_mail;return}}if(!d.accord){{PM.textContent=F.e_ok;return}}
PM.textContent='…';const g=await geo((d.cp?d.cp+' ':'')+d.ville);if(g){{d.la=g[0];d.lo=g[1];d.dept=(g[3]||'').split(',')[0].trim()}}
try{{const x=await fetch(A+'/profs',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});if(!x.ok)throw 0;PF.reset();MAJ='';PS.textContent=S0;PN.textContent=N0;PN.style.fontWeight='';PM.textContent=F.thanks;window.pbj&&pbj('inscription_boutique',d.niveaux)}}
catch(err){{const b=Object.entries(d).filter(([k])=>!['site','accord'].includes(k)).map(([k,v])=>k+' : '+v).join('\\n');location.href='mailto:contact@pickleballdujour.fr?subject='+encodeURIComponent('Boutique : '+d.nom)+'&body='+encodeURIComponent(b);PM.textContent=F.thanks}}}});
}}</script>'''
