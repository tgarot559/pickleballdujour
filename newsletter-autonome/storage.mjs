// Provider-independent persistence for a disposable D1 database.
// All mutations are preview only; no transport exists here.
import {planImport} from './import.mjs';
export async function persistSynthetic(db, rows){
 if(!Array.isArray(rows)||rows.length>100||rows.some(r=>!r||typeof r!=='object'||!/^\S+@example\.invalid$/i.test(String(r.email_norm??r.email??'').trim())))throw Error('Synthetic rows only');
 const current=(await db.prepare("SELECT * FROM subscriber").all()).results;
 if(current.some(r=>!/@example\.invalid$/i.test(r.email_norm)))throw Error('Not a disposable database');
 const p=planImport(rows,current);
 const statements=p.records.map(r=>db.prepare(`
  INSERT INTO subscriber(email_norm,display_name,language,status,source,consent_at,consent_evidence,welcome_state)
  VALUES(?,?,?,CASE WHEN EXISTS(SELECT 1 FROM suppression WHERE email_norm=?)
    THEN 'suppressed' ELSE ? END,?,?,?,?)
  ON CONFLICT(email_norm) DO UPDATE SET
    display_name=excluded.display_name,language=excluded.language,
    status=CASE WHEN subscriber.status IN ('unsubscribed','suppressed') THEN subscriber.status ELSE excluded.status END,
    source=excluded.source,
    consent_at=COALESCE(excluded.consent_at,subscriber.consent_at),
    consent_evidence=COALESCE(excluded.consent_evidence,subscriber.consent_evidence),
    welcome_state=CASE WHEN subscriber.welcome_state IN ('sent','delivered') THEN subscriber.welcome_state ELSE excluded.welcome_state END
 `).bind(r.email_norm,r.display_name,r.language,r.email_norm,r.status,r.source,r.consent_at,r.consent_evidence,r.welcome_state));
 if(statements.length)await db.batch(statements);
 return {counts:p.counts,persisted:true,dispatch:false};
}
export async function prepareHeld(db,kind,edition){
 if(!['welcome','newsletter'].includes(kind)||typeof edition!=='string'||!edition)throw Error('Invalid campaign');
 if(kind==='welcome'&&edition!=='initial')throw Error('Welcome edition must be initial');
 const r=await db.prepare("INSERT OR IGNORE INTO outbox(subscriber_id,kind,edition,state) SELECT s.id,?,?,'held' FROM subscriber s WHERE s.email_norm LIKE '%@example.invalid' AND s.status='active' AND s.consent_at IS NOT NULL AND s.consent_evidence IS NOT NULL AND NOT EXISTS(SELECT 1 FROM suppression x WHERE x.email_norm=s.email_norm) AND ((?='welcome' AND s.welcome_state='not_sent') OR (?='newsletter' AND EXISTS(SELECT 1 FROM campaign c WHERE c.edition=? AND c.state='approved' AND c.approved_at IS NOT NULL AND c.content_digest IS NOT NULL)))").bind(kind,edition,kind,kind,edition).run();
 return {added:r.meta?.changes??0,dispatch:false};
}
export async function suppressSynthetic(db,email){
 if(!/^\S+@example\.invalid$/i.test(email))throw Error('Synthetic rows only');
 email=email.toLowerCase();
 await db.batch([db.prepare("INSERT OR IGNORE INTO suppression(email_norm,reason) VALUES(?,'preview_unsubscribe')").bind(email),db.prepare("UPDATE subscriber SET status='unsubscribed' WHERE email_norm=?").bind(email),db.prepare("UPDATE outbox SET state='cancelled' WHERE state IN ('held','ready') AND subscriber_id IN (SELECT id FROM subscriber WHERE email_norm=?)").bind(email)]);
 return {dispatch:false};
}
