"""Page « Déclarer un tournoi ou un événement » : formulaire public pour les clubs.
Les déclarations arrivent en attente dans la console (onglet Événements) ; rien n'est publié sans validation.
Une fois publiées, elles apparaissent dans « Trouver un tournoi » et sur la carte (chargées en direct depuis le worker /events/publics)."""
import json

PATH = {"fr": "/declarer-un-tournoi/", "en": "/en/submit-an-event/", "es": "/es/declarar-un-torneo/"}

TXT = {
    "fr": {
        "h1": "Déclarez votre tournoi ou votre événement de pickleball",
        "title": "Déclarer un tournoi de pickleball gratuitement · Pickleball du Jour",
        "desc": "Clubs, associations, salles : annoncez gratuitement votre tournoi, votre initiation ou vos portes ouvertes de pickleball sur la carte et l'agenda de Pickleball du Jour.",
        "intro": "<p>Vous organisez un tournoi, une initiation, des portes ouvertes ou une rencontre amicale ? Remplissez ce formulaire : après une vérification rapide, votre événement apparaît dans <a href=\"/tournois-pickleball/#recherche\">Trouver un tournoi</a> et sur <a href=\"/carte/\">la carte du pickleball en France</a>. C'est gratuit, sans commission, et vous recevez un e-mail de confirmation dès la mise en ligne.</p>",
        "why": "<ul><li>Visible par les joueurs qui cherchent un tournoi près de chez eux</li><li>Cité dans la lettre du dimanche quand il approche</li><li>Votre lien d'inscription mis en avant</li></ul>",
        "ev": "Nom de l'événement", "ev_ph": "Ex. : Tournoi de Noël du club", "type": "Type d'événement",
        "types": [("tournoi", "Tournoi homologué FFT (K25, K50, K100…)"), ("club", "Tournoi de club ou tournoi amical"), ("initiation", "Initiation ou portes ouvertes"), ("stage", "Stage ou clinic"), ("autre", "Autre rencontre")],
        "niv": "Catégorie ou niveau", "niv_ph": "Ex. : K25, double mixte, tous niveaux",
        "d1": "Date de début", "d2": "Date de fin", "d2_n": "si plusieurs jours",
        "club": "Club ou organisateur", "lieu": "Lieu (salle, adresse)", "lieu_ph": "Ex. : Gymnase municipal, 12 rue des Sports",
        "ville": "Ville", "cp": "Code postal", "url": "Lien d'inscription ou d'information", "url_ph": "Ten'Up, HelloAsso, site du club, page Facebook…",
        "email": "Votre e-mail", "email_n": "pour la confirmation, jamais publié",
        "msg": "Infos utiles", "msg_ph": "Horaires, tarif, nombre de terrains, matériel prêté…",
        "ok": "J'accepte que ces informations (sauf l'e-mail) soient publiées sur Pickleball du Jour.",
        "send": "Déclarer l'événement",
        "thanks": "Merci ! Votre événement est bien reçu. Il sera en ligne après vérification, et vous recevrez un e-mail de confirmation.",
        "e_ev": "Indiquez le nom de l'événement.", "e_d1": "Indiquez la date de début (à venir).", "e_d2": "La date de fin doit suivre la date de début.",
        "e_ville": "Indiquez la ville.", "e_mail": "Indiquez une adresse e-mail valide.", "e_ok": "Cochez la case d'accord pour envoyer.",
        "err": "L'envoi n'a pas abouti. Réessayez, ou écrivez à contact@pickleballdujour.fr.",
        "after": "<p class=\"note\">Une question ou un changement de date ? Écrivez à <a href=\"mailto:contact@pickleballdujour.fr\">contact@pickleballdujour.fr</a>. Vous avez un site ? Le <a href=\"/widget/\">widget « conseil du jour »</a> est aussi gratuit.</p>",
    },
    "en": {
        "h1": "Submit your pickleball tournament or event",
        "title": "List a pickleball event in France for free · Pickleball du Jour",
        "desc": "Clubs and venues in France: list your pickleball tournament, taster session or open day for free on the Pickleball du Jour map and calendar.",
        "intro": "<p>Running a tournament, a taster session, an open day or a friendly meet-up in France? Fill in this form: after a quick check, your event appears in <a href=\"/en/pickleball-tournaments/#recherche\">Find a tournament</a> and on <a href=\"/en/map/\">the pickleball map of France</a>. It's free, no commission, and you get a confirmation e-mail as soon as it's live.</p>",
        "why": "<ul><li>Seen by players looking for a tournament near them</li><li>Mentioned in the Sunday letter as it gets closer</li><li>Your entry link front and centre</li></ul>",
        "ev": "Event name", "ev_ph": "E.g. Club Christmas tournament", "type": "Event type",
        "types": [("tournoi", "FFT-sanctioned tournament (K25, K50, K100…)"), ("club", "Club or friendly tournament"), ("initiation", "Taster session or open day"), ("stage", "Clinic or camp"), ("autre", "Other meet-up")],
        "niv": "Category or level", "niv_ph": "E.g. K25, mixed doubles, all levels",
        "d1": "Start date", "d2": "End date", "d2_n": "if several days",
        "club": "Club or organiser", "lieu": "Venue (hall, address)", "lieu_ph": "E.g. Town sports hall, 12 rue des Sports",
        "ville": "Town", "cp": "Postcode", "url": "Entry or info link", "url_ph": "Ten'Up, HelloAsso, club website, Facebook page…",
        "email": "Your e-mail", "email_n": "for the confirmation, never published",
        "msg": "Useful details", "msg_ph": "Times, fee, number of courts, paddles available…",
        "ok": "I agree that this information (except the e-mail) may be published on Pickleball du Jour.",
        "send": "Submit the event",
        "thanks": "Thank you! Your event has been received. It will go live after a quick check, and you'll get a confirmation e-mail.",
        "e_ev": "Please enter the event name.", "e_d1": "Please enter an upcoming start date.", "e_d2": "The end date must come after the start date.",
        "e_ville": "Please enter the town.", "e_mail": "Please enter a valid e-mail address.", "e_ok": "Please tick the consent box.",
        "err": "Sending failed. Please try again, or write to contact@pickleballdujour.fr.",
        "after": "<p class=\"note\">A question or a date change? Write to <a href=\"mailto:contact@pickleballdujour.fr\">contact@pickleballdujour.fr</a>. Got a website? The <a href=\"/en/widget/\">tip-of-the-day widget</a> is free too.</p>",
    },
    "es": {
        "h1": "Declara tu torneo o evento de pickleball",
        "title": "Anunciar un torneo de pickleball en Francia gratis · Pickleball du Jour",
        "desc": "Clubes y centros en Francia: anuncia gratis tu torneo, iniciación o jornada de puertas abiertas de pickleball en el mapa y la agenda de Pickleball du Jour.",
        "intro": "<p>¿Organizas un torneo, una iniciación, una jornada de puertas abiertas o un encuentro amistoso en Francia? Rellena este formulario: tras una comprobación rápida, tu evento aparecerá en <a href=\"/es/torneos-pickleball/#recherche\">Encontrar un torneo</a> y en <a href=\"/es/mapa/\">el mapa del pickleball en Francia</a>. Es gratis, sin comisión, y recibirás un e-mail de confirmación en cuanto esté publicado.</p>",
        "why": "<ul><li>Visible para los jugadores que buscan un torneo cerca</li><li>Citado en la carta del domingo cuando se acerque</li><li>Tu enlace de inscripción bien destacado</li></ul>",
        "ev": "Nombre del evento", "ev_ph": "Ej.: Torneo de Navidad del club", "type": "Tipo de evento",
        "types": [("tournoi", "Torneo homologado FFT (K25, K50, K100…)"), ("club", "Torneo de club o amistoso"), ("initiation", "Iniciación o puertas abiertas"), ("stage", "Cursillo o clinic"), ("autre", "Otro encuentro")],
        "niv": "Categoría o nivel", "niv_ph": "Ej.: K25, dobles mixtos, todos los niveles",
        "d1": "Fecha de inicio", "d2": "Fecha de fin", "d2_n": "si dura varios días",
        "club": "Club u organizador", "lieu": "Lugar (pabellón, dirección)", "lieu_ph": "Ej.: Polideportivo municipal, 12 rue des Sports",
        "ville": "Ciudad", "cp": "Código postal", "url": "Enlace de inscripción o información", "url_ph": "Ten'Up, HelloAsso, web del club, página de Facebook…",
        "email": "Tu e-mail", "email_n": "para la confirmación, nunca se publica",
        "msg": "Información útil", "msg_ph": "Horarios, precio, número de pistas, palas prestadas…",
        "ok": "Acepto que esta información (salvo el e-mail) se publique en Pickleball du Jour.",
        "send": "Declarar el evento",
        "thanks": "¡Gracias! Hemos recibido tu evento. Se publicará tras una comprobación y recibirás un e-mail de confirmación.",
        "e_ev": "Indica el nombre del evento.", "e_d1": "Indica una fecha de inicio próxima.", "e_d2": "La fecha de fin debe ser posterior a la de inicio.",
        "e_ville": "Indica la ciudad.", "e_mail": "Indica un e-mail válido.", "e_ok": "Marca la casilla de aceptación.",
        "err": "No se ha podido enviar. Inténtalo de nuevo o escribe a contact@pickleballdujour.fr.",
        "after": "<p class=\"note\">¿Una pregunta o un cambio de fecha? Escribe a <a href=\"mailto:contact@pickleballdujour.fr\">contact@pickleballdujour.fr</a>. ¿Tienes web? El <a href=\"/es/widget/\">widget del consejo del día</a> también es gratis.</p>",
    },
}


def event_body(lang, api):
    t = TXT[lang]
    opts = "".join(f'<option value="{k}">{v}</option>' for k, v in t["types"])
    msgs = {k: t[k] for k in ("thanks", "e_ev", "e_d1", "e_d2", "e_ville", "e_mail", "e_ok", "err")}
    return f'''{t["intro"]}{t["why"]}
<form id="evf" class="avisform proform evform" novalidate style="display:grid;gap:12px;max-width:640px">
<label>{t["ev"]} <input name="nom" maxlength="100" required placeholder="{t["ev_ph"]}"></label>
<div class="avrow"><label>{t["type"]} <select name="type">{opts}</select></label><label>{t["niv"]} <input name="niveau" maxlength="60" placeholder="{t["niv_ph"]}"></label></div>
<div class="avrow"><label>{t["d1"]} <input name="debut" type="date" required></label><label>{t["d2"]} <span class="opt">{t["d2_n"]}</span><input name="fin" type="date"></label></div>
<label>{t["club"]} <input name="club" maxlength="80" autocomplete="organization"></label>
<label>{t["lieu"]} <input name="lieu" maxlength="120" placeholder="{t["lieu_ph"]}"></label>
<div class="avrow"><label>{t["ville"]} <input name="ville" maxlength="60" autocomplete="address-level2" required></label><label>{t["cp"]} <input name="cp" maxlength="5" inputmode="numeric" autocomplete="postal-code"></label></div>
<label>{t["url"]} <input name="url" type="url" maxlength="200" inputmode="url" placeholder="{t["url_ph"]}"></label>
<label>{t["email"]} <span class="opt">{t["email_n"]}</span><input name="email" type="email" maxlength="120" autocomplete="email" inputmode="email" required></label>
<label>{t["msg"]} <textarea name="texte" rows="3" maxlength="500" placeholder="{t["msg_ph"]}"></textarea></label>
<input name="site" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<label class="chk"><input type="checkbox" name="accord" required> {t["ok"]}</label>
<button class="btn" type="submit">{t["send"]}</button><p class="avmsg" id="evmsg" aria-live="polite"></p>
</form>{t["after"]}
<script>{{const F=document.getElementById('evf'),M=document.getElementById('evmsg'),T={json.dumps(msgs, ensure_ascii=False)},A='{api}';
const today=new Date().toISOString().slice(0,10);F.elements.debut.min=today;F.elements.fin.min=today;
F.elements.debut.addEventListener('change',()=>{{F.elements.fin.min=F.elements.debut.value||today}});
F.addEventListener('submit',async e=>{{e.preventDefault();const f=new FormData(F);const d=Object.fromEntries(['nom','type','niveau','debut','fin','club','lieu','ville','cp','url','email','texte','site'].map(k=>[k,(f.get(k)||'').trim()]));d.accord=!!f.get('accord');d.lang=document.documentElement.lang;
if(!d.fin)d.fin=d.debut;
if(d.nom.length<3){{M.textContent=T.e_ev;return}}if(!d.debut||d.debut<today){{M.textContent=T.e_d1;return}}if(d.fin<d.debut){{M.textContent=T.e_d2;return}}
if(d.ville.length<2){{M.textContent=T.e_ville;return}}if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(d.email)){{M.textContent=T.e_mail;return}}if(!d.accord){{M.textContent=T.e_ok;return}}
M.textContent='…';
try{{const j=await fetch('https://api-adresse.data.gouv.fr/search/?type=municipality&limit=1&q='+encodeURIComponent((d.cp?d.cp+' ':'')+d.ville)).then(x=>x.json());const g=j.features&&j.features[0];if(g){{d.la=g.geometry.coordinates[1];d.lo=g.geometry.coordinates[0];d.dept=(g.properties.context||'').split(',')[0].trim();if(!d.cp)d.cp=g.properties.postcode||''}}}}catch(x){{}}
try{{const x=await fetch(A+'/events',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});if(!x.ok)throw 0;F.reset();M.textContent=T.thanks;window.pbj&&pbj('declaration_evenement',d.type)}}
catch(err){{M.textContent=T.err}}}});}}</script>'''
