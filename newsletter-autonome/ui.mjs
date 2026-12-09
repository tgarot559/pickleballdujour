import {previewClient} from './preview-client.mjs';
import {makeDemo,saveDraft,suppress,prepareWelcome,prepareEdition} from './demo.mjs';
import {planMessage,transportStatus} from './dispatch.mjs';
const state=makeDemo(), $=id=>document.getElementById(id);
let previewToken = '';
let active='Serveur de test', campaign={edition:'2026-12-13',subject:'La lettre du dimanche · Variez le rythme de vos dinks',state:'draft'};
const tabs=['Serveur de test','Réception','Brouillons','Contacts','Newsletter','Bienvenue','File d’attente','Journal','Paramètres'];
function node(tag,text,parent){const n=document.createElement(tag);if(text!=null)n.textContent=text;if(parent)parent.append(n);return n;}
function btn(parent,label,fn,primary=false){const b=node('button',label,parent);b.type='button';if(primary)b.className='primary';b.addEventListener('click',async()=>{try{await fn();}catch(e){$('status').textContent=e.message;}});return b;}
function card(parent,title){const c=node('div',null,parent);c.className='card';node('h3',title,c);return c;}
function table(parent,headers,rows){const wrap=node('div',null,parent);wrap.className='scroll';const t=node('table',null,wrap),h=node('tr',null,node('thead',null,t));headers.forEach(x=>node('th',x,h));const body=node('tbody',null,t);rows.forEach(row=>{const tr=node('tr',null,body);row.forEach(x=>{const td=node('td',null,tr);if(typeof x==='function')x(td);else td.textContent=x??'—';});});}
function go(tab){active=tab;render();}
function render(){
 $('nav').replaceChildren();tabs.forEach(t=>{const b=btn($('nav'),t,()=>go(t));b.setAttribute('aria-selected',String(t===active));});
 $('kpis').replaceChildren();[[state.inbox.filter(x=>!x.read).length,'Non lus (démo)'],[state.contacts.filter(x=>x.status==='active').length,'Contacts actifs (démo)'],[state.drafts.length,'Brouillons'],[state.queue.filter(x=>x.state==='held').length,'En attente']].forEach(([n,l])=>{const c=card($('kpis'),'');c.classList.add('kpi');node('b',String(n),c);node('span',l,c);});
 const v=$('view');v.replaceChildren();node('h2',active,v);
 if(active==='Serveur de test'){
 const c=card(v,'API de préproduction — données fictives');
 node('p','Gérez les données fictives de la base D1.',c);
 const l=node('label','Jeton de test',c),token=node('input',null,l);token.type='password';token.autocomplete='off';token.value=previewToken;
 token.addEventListener('input',()=>{previewToken=token.value;});
 const result=node('pre',null,v);result.setAttribute('role','status');result.style.whiteSpace='pre-wrap';
 async function call(path,body){const data=await previewClient(token.value)(path,body);result.textContent=JSON.stringify(data,null,2);}
 btn(c,'Vérifier la connexion',()=>call('/status'),true);
 btn(c,'Vérifier Brevo en lecture seule',async()=>{
   const {status,http_status,cause}=await previewClient(previewToken)('/brevo/check');
   result.textContent={
     ok:'Brevo confirme l’accès au compte en lecture seule.',
     not_configured:'La clé Brevo est absente du Worker.',
     access_denied:'Brevo a refusé la clé ou ses permissions.',
     unavailable:http_status ? 'Brevo a répondu HTTP '+http_status+'.' :
       cause==='timeout' ? 'Brevo n’a pas répondu dans le délai prévu.' : 'La requête du Worker vers Brevo a échoué.',
   }[status]??'Statut Brevo inconnu.';
 });
 btn(c,'Inscrire un contact fictif',()=>call('/signup/test',{email:'test@example.invalid',name:'Test',consent:true}));
 btn(c,'Consulter les contacts',()=>call('/contacts'));
 btn(c,'Préparer les bienvenues',()=>call('/queue/welcome',{}));
 btn(c,'Consulter la file',()=>call('/queue'));
 const operations=card(v,'Contacts fictifs');
 const signup=node('a','Ouvrir le formulaire d’inscription de test',operations);signup.href='/signup.html';
 const email=node('input',null,node('label','Adresse fictive à désinscrire',operations));email.type='email';
 btn(operations,'Désinscrire',()=>call('/unsubscribe',{email:email.value.trim()}));
 const imported=node('textarea',null,node('label','Import JSON de contacts fictifs',operations));
 btn(operations,'Prévisualiser l’import',()=>call('/import/preview',JSON.parse(imported.value)));
 btn(operations,'Appliquer l’import de test',()=>call('/import/apply',JSON.parse(imported.value)));
 const editor=card(v,'Campagne newsletter');
 const edition=node('input',null,node('label','Date de l’édition (dimanche)',editor));edition.type='date';
 const subject=node('input',null,node('label','Objet',editor));subject.maxLength=200;
 const body=node('textarea',null,node('label','Contenu',editor));body.maxLength=40000;
 const draft=()=>({edition:edition.value,subject:subject.value,body:body.value});
 btn(editor,'Enregistrer le brouillon',()=>call('/campaign/draft',draft()),true);
 btn(editor,'Valider cette version',()=>call('/campaign/approve',draft()));
 btn(editor,'Consulter les campagnes',async()=>{
   const data=await previewClient(previewToken)('/campaigns');
   const list=node('div',null,result.parentNode);
   const previous=document.getElementById('campaign-list');previous?.remove();list.id='campaign-list';
   table(list,['Édition','Objet','État','Date prévue','Action'],data.campaigns.map(c=>[c.edition,c.subject,c.state,c.scheduled_at,td=>{
     btn(td,'Ouvrir',()=>{edition.value=c.edition;subject.value=c.subject;body.value=c.body??'';});
   }]));
 });
 const jobs=card(v,'Préparation automatique');
 node('p','Bienvenue et éditions validées arrivent en file d’attente. Publication prévue le dimanche à 8 h 23, heure de Paris.',jobs);
 btn(jobs,'Lancer la préparation de test',()=>call('/run',{}));
 btn(jobs,'Consulter le journal',()=>call('/journal'));
 }
 if(active==='Réception'){state.inbox.forEach(m=>{const c=card(v,m.subject);node('p',m.from,c);node('p',m.body,c);btn(c,'Répondre (brouillon)',()=>{m.read=true;go('Brouillons');$('to').value=m.from;$('subject').value='Re: '+m.subject;});});}
 if(active==='Brouillons'){const c=card(v,'Nouveau message');[['to','Destinataire fictif'],['subject','Objet'],['body','Message']].forEach(([id,label])=>{const l=node('label',label,c),el=node(id==='body'?'textarea':'input',null,l);el.id=id;});btn(c,'Enregistrer le brouillon',()=>{saveDraft(state,{to:$('to').value,subject:$('subject').value,body:$('body').value});render();$('status').textContent='Brouillon enregistré, aucun envoi.';},true);const b=btn(c,'Envoyer — indisponible',()=>{});b.disabled=true;table(v,['À','Objet','État'],state.drafts.map(d=>[d.to,d.subject,d.state]));}
 if(active==='Contacts'){table(v,['Nom','E-mail fictif','Statut','Bienvenue','Action'],state.contacts.map(c=>[c.name,c.email,c.status,c.welcome_state,td=>{if(c.status==='active')btn(td,'Désinscrire (test)',()=>{suppress(state,c.id);render();});}]));}
 if(active==='Newsletter'){const c=card(v,campaign.subject);node('p','Édition du 13 décembre 2026 · dimanche 8 h 23 · simulation',c);node('p','Statut : '+campaign.state,c);btn(c,'Valider pour le test',()=>{campaign={...campaign,state:'approved',approved_at:'2026-12-09',content_digest:'simulation'};render();},true);btn(c,'Préparer la file de test',()=>{$('status').textContent=prepareEdition(state,planMessage,campaign)+' préparé(s), aucun envoi.';render();});}
 if(active==='Bienvenue'){const c=card(v,'Rattrapage des messages');node('p','Historique inconnu ou désinscrit : exclu automatiquement.',c);btn(c,'Simuler la préparation',()=>{$('status').textContent=prepareWelcome(state,planMessage)+' préparé(s), aucun envoi.';render();},true);}
 if(active==='File d’attente'){table(v,['Contact fictif','Type','État'],state.queue.map(q=>[state.contacts.find(c=>c.id===q.contactId)?.name,q.kind,q.state]));}
 if(active==='Journal'){const c=card(v,'Historique de cette session');state.journal.forEach(x=>node('p',x,c));}
 if(active==='Paramètres'){const c=card(v,'Connexions');node('p','Gmail : non connecté',c);btn(c,'Vérifier Brevo',()=>go('Serveur de test'));node('p','Transport actif : '+transportStatus().enabled,c);}
}
render();
