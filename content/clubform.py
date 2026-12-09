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


AV = {
    "fr": {"h": "C'est envoyé, merci ! Votre fiche sera mise à jour après relecture, dans tous les cas.",
           "p": "Pendant que vous êtes là, une faveur : que pensez-vous du site ? Votre avis, même en une phrase, aide d'autres clubs et joueurs à nous découvrir. C'est facultatif et ça prend 30 secondes.",
           "pre": "Votre prénom", "note": "Votre note", "txt": "Votre avis", "ph": "Ce que le site apporte à vos adhérents, ce qui leur manquerait…",
           "ok": "J'accepte que cet avis soit publié avec mon prénom et le nom du club.", "send": "Publier mon avis", "no": "Non merci",
           "e1": "Indiquez votre prénom.", "e2": "Choisissez une note.", "e3": "Votre avis doit faire au moins 20 caractères.", "e4": "Cochez la case d'accord pour la publication.",
           "done": "Merci beaucoup ! Votre avis sera publié après relecture.", "err": "L'envoi n'a pas fonctionné, réessayez dans un instant.", "lvl": ""},
    "en": {"h": "Sent, thank you! Your listing will be updated after review, whatever you do next.",
           "p": "While you're here, a small favour: what do you think of the site? Your review, even one sentence, helps other clubs and players find us. It's optional and takes 30 seconds.",
           "pre": "Your first name", "note": "Your rating", "txt": "Your review", "ph": "What the site brings your members, what they would miss…",
           "ok": "I agree that this review may be published with my first name and the club's name.", "send": "Publish my review", "no": "No thanks",
           "e1": "Enter your first name.", "e2": "Choose a rating.", "e3": "Your review must be at least 20 characters.", "e4": "Tick the box to agree to publication.",
           "done": "Thank you very much! Your review will be published after moderation.", "err": "Sending failed, please try again in a moment.", "lvl": ""},
    "es": {"h": "¡Enviado, gracias! Tu ficha se actualizará después de revisarla, en cualquier caso.",
           "p": "Ya que estás aquí, un favor: ¿qué te parece el sitio? Tu opinión, aunque sea una frase, ayuda a otros clubes y jugadores a descubrirnos. Es opcional y lleva 30 segundos.",
           "pre": "Tu nombre", "note": "Tu nota", "txt": "Tu opinión", "ph": "Lo que el sitio aporta a tus socios, lo que echarían de menos…",
           "ok": "Acepto que esta opinión se publique con mi nombre y el nombre del club.", "send": "Publicar mi opinión", "no": "No, gracias",
           "e1": "Indica tu nombre.", "e2": "Elige una nota.", "e3": "Tu opinión debe tener al menos 20 caracteres.", "e4": "Marca la casilla para aceptar la publicación.",
           "done": "¡Muchas gracias! Tu opinión se publicará después de revisarla.", "err": "El envío ha fallado, inténtalo de nuevo en un momento.", "lvl": ""},
}


PL = {"fr": "Pays", "en": "Country", "es": "País"}
PN = {"fr": ("Belgique", "Suisse", "Espagne"), "en": ("Belgium", "Switzerland", "Spain"), "es": ("Bélgica", "Suiza", "España")}


def club_body(lang, api):
    t, f, a = TXT[lang], FORM[lang], AV[lang]
    AJ = json.dumps(a, ensure_ascii=False)
    K = json.dumps(known(lang), ensure_ascii=False)
    msgs = {k: f[k] for k in ("thanks", "err", "e_nom", "e_ville", "e_mail", "e_ok")}
    return f'''{t["intro"]}
<p class="note" id="clfix" hidden style="font-weight:700"></p>
<form id="clf" class="avisform proform" novalidate style="display:grid;gap:12px;max-width:640px">
<label>{f["nom"]} <input name="nom" maxlength="80" required></label>
<label>{f["type"]} <select name="type"><option value="club">{f["t2"]}</option><option value="salle">{f["t3"]}</option><option value="prof">{f["t1"]}</option></select></label>
<div class="avrow"><label>{f["ville"]} <input name="ville" maxlength="60" autocomplete="address-level2" required></label><label>{f["cp"]} <input name="cp" maxlength="5" inputmode="numeric" autocomplete="postal-code"></label></div>
<label>{PL[lang]} <select name="pays"><option value="FR">France</option><option value="BE">{PN[lang][0]}</option><option value="CH">{PN[lang][1]}</option><option value="LU">Luxembourg</option><option value="ES">{PN[lang][2]}</option></select></label>
<label>{f["url"]} <input name="url" type="url" maxlength="200" inputmode="url" placeholder="https://"></label>
<label>{f["email"]} <span class="opt">{f["email_n"]}</span><input name="email" type="email" maxlength="120" autocomplete="email" inputmode="email" required></label>
<label>{f["niv"]} <input name="niveaux" maxlength="120" placeholder="{f["niv_ph"]}"></label>
<label>{f["msg"]} <textarea name="texte" rows="4" maxlength="500" placeholder="{f["msg_ph"]}"></textarea></label>
<input name="site" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<label class="chk"><input type="checkbox" name="accord" required> {f["ok"]}</label>
<button class="btn" type="submit">{f["send"]}</button><p class="avmsg" id="clmsg" aria-live="polite"></p>
</form>
<div id="clav" class="clav" hidden tabindex="-1"><p class="clav-h">{a["h"]}</p><p>{a["p"]}</p>
<form id="clavf" class="avisform proform" novalidate style="display:grid;gap:10px">
<label>{a["pre"]} <input name="nom" maxlength="40" autocomplete="given-name" required></label>
<fieldset class="clstars"><legend>{a["note"]}</legend>{"".join(f'<label><input type="radio" name="note" value="{i}"><span aria-hidden="true">★</span><b class="sr">{i}/5</b></label>' for i in range(1, 6))}</fieldset>
<label>{a["txt"]} <textarea name="texte" rows="3" minlength="20" maxlength="600" placeholder="{a["ph"]}"></textarea></label>
<label class="chk"><input type="checkbox" name="accord"> {a["ok"]}</label>
<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><button class="btn" type="submit">{a["send"]}</button><button type="button" class="btn ghost" id="clavno">{a["no"]}</button></div>
<p class="avmsg" id="clavm" aria-live="polite"></p></form></div>{t["ev"]}
<script>{{const F=document.getElementById('clf'),M=document.getElementById('clmsg'),T={json.dumps(msgs, ensure_ascii=False)},K={K},A='{api}';let MAJ='';
try{{const c=new URLSearchParams(location.search).get('club');if(c){{const e=K[c];MAJ=c;F.elements.nom.value=c;const X=document.getElementById('clfix');X.hidden=false;X.textContent={json.dumps(t["fixh"], ensure_ascii=False)}+' : '+c+'. '+{json.dumps(t["fixp"], ensure_ascii=False)};
if(e){{F.elements.ville.value=(e.c||'').replace(/\\s*\\(.*\\)$/,'');F.elements.url.value=e.u||'';F.elements.texte.value=e.x||'';F.elements.type.value=e.t==='prof'?'prof':'club'}}}}}}catch(x){{}}
F.addEventListener('submit',async e=>{{e.preventDefault();const f=new FormData(F);const d=Object.fromEntries(['nom','type','ville','cp','pays','url','email','niveaux','texte','site'].map(k=>[k,(f.get(k)||'').trim()]));d.accord=!!f.get('accord');d.maj=MAJ;
if(d.nom.length<2){{M.textContent=T.e_nom;return}}if(d.ville.length<2){{M.textContent=T.e_ville;return}}if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(d.email)){{M.textContent=T.e_mail;return}}if(!d.accord){{M.textContent=T.e_ok;return}}
M.textContent='…';
if(d.pays&&d.pays!=='FR'){{d.dept=d.pays;d.texte=(d.texte+' ['+d.pays+']').trim()}}else try{{const j=await fetch('https://api-adresse.data.gouv.fr/search/?type=municipality&limit=1&q='+encodeURIComponent((d.cp?d.cp+' ':'')+d.ville)).then(x=>x.json());const g=j.features&&j.features[0];if(g){{d.la=g.geometry.coordinates[1];d.lo=g.geometry.coordinates[0];d.dept=(g.properties.context||'').split(',')[0].trim()}}}}catch(x){{}}
try{{const x=await fetch(A+'/profs',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});if(!x.ok)throw 0;F.reset();MAJ='';M.textContent='';window.pbj&&pbj('inscription_prof',d.type+(d.maj?'_maj':''));CLUB={{n:d.nom,e:d.email}};F.hidden=true;const P=document.getElementById('clav');P.hidden=false;P.focus();P.scrollIntoView({{behavior:'smooth',block:'start'}});window.pbj&&pbj('avis_club','vu')}}
catch(err){{M.textContent=T.err}}}});
let CLUB={{n:'',e:''}};const V={AJ},G=document.getElementById('clavf'),VM=document.getElementById('clavm');
document.getElementById('clavno').onclick=()=>{{G.hidden=true;VM.textContent='';document.querySelector('#clav p:nth-of-type(2)').hidden=true;window.pbj&&pbj('avis_club','non')}};
G.addEventListener('submit',async e=>{{e.preventDefault();const f=new FormData(G);const d={{nom:(f.get('nom')||'').trim(),email:CLUB.e,ville:CLUB.n.slice(0,40),niveau:V.lvl,note:+f.get('note')||0,texte:(f.get('texte')||'').trim(),site:'',accord:!!f.get('accord'),source:'fiche-club'}};
if(d.nom.length<2){{VM.textContent=V.e1;return}}if(!d.note){{VM.textContent=V.e2;return}}if(d.texte.length<20){{VM.textContent=V.e3;return}}if(!d.accord){{VM.textContent=V.e4;return}}
VM.textContent='…';try{{const r=await fetch(A+'/avis',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});if(!r.ok)throw 0;G.hidden=true;VM.textContent='';document.querySelector('#clav p:nth-of-type(2)').textContent=V.done;window.pbj&&pbj('avis_envoye','fiche-club')}}catch(x){{VM.textContent=V.err}}}});}}</script>'''
