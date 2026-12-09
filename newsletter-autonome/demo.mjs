// Offline prototype: no network or persistent storage. Never enter real personal data.
export function makeDemo(){
 return {contacts:[{id:1,name:'Camille (démo)',email:'camille@example.invalid',status:'active',consent_at:'2026-12-01',consent_evidence:'simulation',welcome_state:'not_sent'},{id:2,name:'Alex (démo)',email:'alex@example.invalid',status:'unsubscribed',welcome_state:'unknown'},{id:3,name:'Morgan (démo)',email:'morgan@example.invalid',status:'active',consent_at:'2026-12-01',consent_evidence:'simulation',welcome_state:'unknown'}],inbox:[{id:1,from:'club@example.invalid',subject:'Découverte du pickleball',body:'Bonjour, comment déclarer notre club sur la carte ?',read:false}],drafts:[],queue:[],journal:[]};
}
export function saveDraft(state,draft){
 if(!draft.to?.trim()||!draft.subject?.trim()||!draft.body?.trim())throw Error('Destinataire, objet et message obligatoires.');
 if(!/^[^\s@]+@example\.invalid$/i.test(draft.to.trim()))throw Error('Mode test : adresses example.invalid uniquement.');
 const row={...draft,id:state.drafts.length+1,to:draft.to.trim(),state:'draft'};
 state.drafts.push(row);state.journal.push('Brouillon enregistré en mémoire');return row;
}
export function suppress(state,id){
 const c=state.contacts.find(x=>x.id===id);if(!c)throw Error('Contact inconnu');
 c.status='unsubscribed';for(const q of state.queue)if(q.contactId===id)q.state='cancelled';
 state.journal.push('Désinscription simulée');
}
export function prepareWelcome(state,planMessage){
 let added=0;for(const c of state.contacts){
 const p=planMessage({subscriber:c,kind:'welcome',edition:'initial'});
 if(p.eligible&&!state.queue.some(q=>q.key===p.deduplicationKey)){state.queue.push({key:p.deduplicationKey,contactId:c.id,kind:'welcome',state:'held'});added++;}
 }state.journal.push(added+' bienvenue(s) préparée(s), aucun envoi');return added;
}
export function prepareEdition(state,planMessage,campaign){
 let added=0;for(const c of state.contacts){
 const p=planMessage({subscriber:c,kind:'newsletter',edition:campaign.edition,campaign});
 if(p.eligible&&!state.queue.some(q=>q.key===p.deduplicationKey)){state.queue.push({key:p.deduplicationKey,contactId:c.id,kind:'newsletter',state:'held'});added++;}
 }state.journal.push(added+' newsletter(s) préparée(s), aucun envoi');return added;
}
