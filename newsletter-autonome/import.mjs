// Import planning only. No storage or network. Input: parsed export rows.
// Missing consent evidence never becomes consent; suppression wins over active records.
export function planImport(rows, existing=[]){
 const map=new Map(), rejected=[];
 for(const raw of [...existing,...rows]){
  const email=String(raw.email_norm??raw.email??'').trim().toLowerCase();
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){rejected.push({reason:'invalid_email'});continue;}
  const old=map.get(email);
  const blocked=[raw.status,old?.status].some(s=>s==='unsubscribed'||s==='suppressed');
  const consent=raw.consent_at&&raw.consent_evidence?raw:old;
  const active=!blocked&&consent?.consent_at&&consent?.consent_evidence&&(raw.status==='active'||old?.status==='active');
  const history=[old?.welcome_state,raw.welcome_state];
  const welcome=history.includes('delivered')?'delivered':history.includes('sent')?'sent':old&&history.includes('unknown')?'unknown':raw.welcome_state==='not_sent'&&(!old||old.welcome_state==='not_sent')?'not_sent':'unknown';
  map.set(email,{email_norm:email,display_name:String(raw.display_name??old?.display_name??'').slice(0,200),language:['fr','en','es'].includes(raw.language)?raw.language:old?.language??'fr',status:blocked?'suppressed':active?'active':'pending',consent_at:consent?.consent_at??null,consent_evidence:consent?.consent_evidence??null,welcome_state:welcome,source:raw.source??old?.source??'import'});
 }
 const records=[...map.values()];
 return {records,rejected,counts:{total:records.length,active:records.filter(r=>r.status==='active').length,pending:records.filter(r=>r.status==='pending').length,suppressed:records.filter(r=>r.status==='suppressed').length},dispatch:false};
}
