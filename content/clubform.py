"""Page « Déclarer ou corriger un club » : un club, une association, une salle ou un prof ajoute sa fiche ou corrige la sienne.
Envoi au même circuit que l'annuaire (worker /profs, onglet Profs de la console, champ « maj » pour une correction).
Lien de correction direct : /declarer-un-club/?club=<nom exact de la fiche>."""
import json
from content.profs import FORM, LIST as PROFS
from content.clubs import CLUBS

PATH = {"fr": "/declarer-un-club/", "en": "/en/list-your-club/", "es": "/es/declarar-un-club/"}

TXT = {
    "fr": {"h1": "Déclarez votre club, ou corrigez sa fiche",
           "title": "Ajouter ou corriger un club de pickleball sur la carte · Pickleball du Jour",
           "desc": "Clubs, associations, salles et profs de pickleball : ajoutez gratuitement votre fiche sur la carte de Pickleball du Jour, ou corrigez-la si une information n'est plus juste.",
           "intro": "<p>Votre club, votre association ou votre salle n'est pas encore sur <a href=\"/carte/\">la carte du pickleball en France</a> ? Ou une information n'est plus juste (créneaux, lieu, lien) ? Remplissez ce formulaire : la fiche est relue puis mise en ligne, et vous recevez un e-mail de confirmation. C'est gratuit et sans commission.</p>",
           "fixh": "Correction de la fiche", "fixp": "Les informations actuelles sont pré-remplies : modifiez ce qui n'est plus juste, puis envoyez.",
           "ev": "<p class=\"note\">Vous organisez un tournoi ou une initiation ? <a href=\"/declarer-un-tournoi/\">Déclarez-le ici</a>, c'est gratuit aussi.</p>"},
    "en": {"h1": "List your club, or correct its listing",
           "title": "Add or correct a pickleball club on the map of France · Pickleball du Jour",
           "desc": "Pickleball clubs, associations, venues and coaches in France: add your listing to the Pickleball du Jour map for free, or correct it if something has changed.",
           "intro": "<p>Is your club, association or venue in France missing from <a href=\"/en/map/\">the pickleball map</a>? Or has something changed (sessions, venue, link)? Fill in this form: the listing is checked, then published, and you get a confirmation e-mail. Free, no commission.</p>",
           "fixh": "Correcting the listing", "fixp": "The current details are filled in: change what is no longer right, then send.",
           "ev": "<p class=\"note\">Running a tournament or a taster session? <a href=\"/en/submit-an-event/\">Submit it here</a>, it's free too.</p>"},
    "es": {"h1": "Declara tu club o corrige su ficha",
           "title": "Añadir o corregir un club de pickleball en el mapa de Francia · Pickleball du Jour",
           "desc": "Clubes, asociaciones, centros y profesores de pickleball en Francia: añade gratis tu ficha al mapa de Pickleball du Jour, o corrígela si algo ha cambiado.",
           "intro": "<p>¿Tu club, asociación o centro en Francia no aparece en <a href=\"/es/mapa/\">el mapa del pickleball</a>? ¿O algo ha cambiado (horarios, lugar, enlace)? Rellena este formulario: la ficha se revisa, se publica y recibes un e-mail de confirmación. Gratis y sin comisión.</p>",
           "fixh": "Corrección de la ficha", "fixp": "Los datos actuales están rellenados: cambia lo que ya no es correcto y envía.",
           "ev": "<p class=\"note\">¿Organizas un torneo o una iniciación? <a href=\"/es/declarar-un-torneo/\">Decláralo aquí</a>, también es gratis.</p>"},
}


def known(lang):
    out = {}
    for (n, t, c, d, la, lo, fr, en, u) in PROFS:
        out[n] = dict(t="club" if t == "club" else "prof", c=c, d=d, x=fr if lang == "fr" else en, u=u)
    for (n, t, c, d, la, lo, fr, en, u, *_r) in CLUBS:
        out.setdefault(n, dict(t="club", c=c, d=d, x=fr if lang == "fr" else en, u=u))
    return out


def club_body(lang, api):
    t, f = TXT[lang], FORM[lang]
    K = json.dumps(known(lang), ensure_ascii=False)
    msgs = {k: f[k] for k in ("thanks", "err", "e_nom", "e_ville", "e_mail", "e_ok")}
    return f'''{t["intro"]}
<p class="note" id="clfix" hidden style="font-weight:700"></p>
<form id="clf" class="avisform proform" novalidate style="display:grid;gap:12px;max-width:640px">
<label>{f["nom"]} <input name="nom" maxlength="80" required></label>
<label>{f["type"]} <select name="type"><option value="club">{f["t2"]}</option><option value="salle">{f["t3"]}</option><option value="prof">{f["t1"]}</option></select></label>
<div class="avrow"><label>{f["ville"]} <input name="ville" maxlength="60" autocomplete="address-level2" required></label><label>{f["cp"]} <input name="cp" maxlength="5" inputmode="numeric" autocomplete="postal-code"></label></div>
<label>{f["url"]} <input name="url" type="url" maxlength="200" inputmode="url" placeholder="https://"></label>
<label>{f["email"]} <span class="opt">{f["email_n"]}</span><input name="email" type="email" maxlength="120" autocomplete="email" inputmode="email" required></label>
<label>{f["niv"]} <input name="niveaux" maxlength="120" placeholder="{f["niv_ph"]}"></label>
<label>{f["msg"]} <textarea name="texte" rows="4" maxlength="500" placeholder="{f["msg_ph"]}"></textarea></label>
<input name="site" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<label class="chk"><input type="checkbox" name="accord" required> {f["ok"]}</label>
<button class="btn" type="submit">{f["send"]}</button><p class="avmsg" id="clmsg" aria-live="polite"></p>
</form>{t["ev"]}
<script>{{const F=document.getElementById('clf'),M=document.getElementById('clmsg'),T={json.dumps(msgs, ensure_ascii=False)},K={K},A='{api}';let MAJ='';
try{{const c=new URLSearchParams(location.search).get('club');if(c){{const e=K[c];MAJ=c;F.elements.nom.value=c;const X=document.getElementById('clfix');X.hidden=false;X.textContent={json.dumps(t["fixh"], ensure_ascii=False)}+' : '+c+'. '+{json.dumps(t["fixp"], ensure_ascii=False)};
if(e){{F.elements.ville.value=(e.c||'').replace(/\\s*\\(.*\\)$/,'');F.elements.url.value=e.u||'';F.elements.texte.value=e.x||'';F.elements.type.value=e.t==='prof'?'prof':'club'}}}}}}catch(x){{}}
F.addEventListener('submit',async e=>{{e.preventDefault();const f=new FormData(F);const d=Object.fromEntries(['nom','type','ville','cp','url','email','niveaux','texte','site'].map(k=>[k,(f.get(k)||'').trim()]));d.accord=!!f.get('accord');d.maj=MAJ;
if(d.nom.length<2){{M.textContent=T.e_nom;return}}if(d.ville.length<2){{M.textContent=T.e_ville;return}}if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(d.email)){{M.textContent=T.e_mail;return}}if(!d.accord){{M.textContent=T.e_ok;return}}
M.textContent='…';
try{{const j=await fetch('https://api-adresse.data.gouv.fr/search/?type=municipality&limit=1&q='+encodeURIComponent((d.cp?d.cp+' ':'')+d.ville)).then(x=>x.json());const g=j.features&&j.features[0];if(g){{d.la=g.geometry.coordinates[1];d.lo=g.geometry.coordinates[0];d.dept=(g.properties.context||'').split(',')[0].trim()}}}}catch(x){{}}
try{{const x=await fetch(A+'/profs',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});if(!x.ok)throw 0;F.reset();MAJ='';M.textContent=T.thanks;window.pbj&&pbj('inscription_prof',d.type+(d.maj?'_maj':''))}}
catch(err){{M.textContent=T.err}}}});}}</script>'''
