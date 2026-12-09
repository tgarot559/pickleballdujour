// Isolated D1 preview API. No provider calls; no live sending.
// Bind only a disposable database. Do not deploy before access review.
import {planImport} from './import.mjs';
import {persistSynthetic,prepareHeld,suppressSynthetic} from './storage.mjs';
function json(data,status=200){return new Response(JSON.stringify(data),{status,headers:{'Content-Type':'application/json','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});}
export default {async fetch(req,env){
 if(env.PREVIEW_ONLY!=='true'||!env.PREVIEW_TOKEN||!env.DB)return json({error:'disabled'},503);
 if(req.headers.get('Authorization')!=='Bearer '+env.PREVIEW_TOKEN)return json({error:'unauthorized'},401);
 const url=new URL(req.url);
 if(req.method==='GET'&&url.pathname==='/status')return json({mode:'preview',gmail:false,brevo:false,dispatch:false});
 if(req.method==='GET'&&url.pathname==='/counts'){
 const result=await env.DB.prepare("SELECT status, COUNT(*) AS n FROM subscriber GROUP BY status").all();
 return json({counts:result.results,dispatch:false});
 }
 if(req.method==='GET'&&url.pathname==='/contacts'){
 const result=await env.DB.prepare("SELECT id,email_norm,display_name,status,welcome_state FROM subscriber WHERE email_norm LIKE '%@example.invalid' ORDER BY id DESC LIMIT 100").all();return json({contacts:result.results,dispatch:false});
 }
 if(req.method==='GET'&&url.pathname==='/campaigns'){
 const result=await env.DB.prepare("SELECT edition,subject,state,approved_at,content_digest FROM campaign ORDER BY edition DESC LIMIT 100").all();return json({campaigns:result.results,dispatch:false});
 }
 if(req.method==='GET'&&url.pathname==='/queue'){
 const result=await env.DB.prepare('SELECT kind,state,COUNT(*) AS n FROM outbox GROUP BY kind,state').all();return json({counts:result.results,dispatch:false});
 }
 if(req.method==='POST'&&['/import/preview','/import/apply','/queue/welcome','/queue/newsletter','/unsubscribe','/campaign/draft','/campaign/approve','/signup/test'].includes(url.pathname)){
 if(!req.headers.get('Content-Type')?.startsWith('application/json'))return json({error:'content_type'},415);
 const reader=req.body?.getReader();if(!reader)return json({error:'body'},400);
 let length=0;const chunks=[];while(true){const {done,value}=await reader.read();if(done)break;length+=value.byteLength;if(length>262144){await reader.cancel();return json({error:'too_large'},413);}chunks.push(value);}
 const bytes=new Uint8Array(length);let off=0;for(const c of chunks){bytes.set(c,off);off+=c.length;}
 let rows;try{rows=JSON.parse(new TextDecoder().decode(bytes));}catch{return json({error:'invalid_json'},400);}
 if(url.pathname==='/signup/test'){
 const email=typeof rows?.email==='string'?rows.email.trim().toLowerCase():'';
 if(!/^[a-z0-9._+-]+@example\.invalid$/.test(email)||rows.consent!==true)return json({error:'synthetic_consent_required'},400);
 const result=await env.DB.prepare("INSERT OR IGNORE INTO subscriber(email_norm,display_name,status,source,consent_at,consent_evidence,welcome_state) SELECT ?,?,'active',?,CURRENT_TIMESTAMP,'preview_form_v1','not_sent' WHERE NOT EXISTS(SELECT 1 FROM suppression WHERE email_norm=?)").bind(email,String(rows.name??'').slice(0,100),String(rows.source??'preview').slice(0,100),email).run();
 return json({created:(result.meta?.changes??0)>0,dispatch:false});
 }
 if(url.pathname==='/campaign/draft'||url.pathname==='/campaign/approve'){
 if(!/^\d{4}-\d{2}-\d{2}$/.test(rows?.edition??'')||typeof rows?.subject!=='string'||!rows.subject.trim()||rows.subject.length>200||typeof rows?.body!=='string'||!rows.body.trim()||rows.body.length>40000)return json({error:'invalid_campaign'},400);
 const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(JSON.stringify([rows.subject,rows.body])))),b=>b.toString(16).padStart(2,'0')).join('');
 if(url.pathname==='/campaign/draft'){const result=await env.DB.prepare("INSERT INTO campaign(edition,subject,content_digest,state) VALUES(?,?,?,'draft') ON CONFLICT(edition) DO UPDATE SET subject=excluded.subject,content_digest=excluded.content_digest WHERE campaign.state='draft'").bind(rows.edition,rows.subject,hash).run();return json({changed:result.meta?.changes??0,content_digest:hash,dispatch:false});}
 const result=await env.DB.prepare("UPDATE campaign SET state='approved',approved_at=CURRENT_TIMESTAMP WHERE edition=? AND state='draft' AND content_digest=?").bind(rows.edition,hash).run();return json({changed:result.meta?.changes??0,dispatch:false});
 }
 if(url.pathname==='/queue/welcome')return json(await prepareHeld(env.DB,'welcome','initial'));
 if(url.pathname==='/queue/newsletter'){if(!/^\d{4}-\d{2}-\d{2}$/.test(rows?.edition??''))return json({error:'edition'},400);return json(await prepareHeld(env.DB,'newsletter',rows.edition));}
 if(url.pathname==='/unsubscribe'){if(typeof rows?.email!=='string'||!/^\S+@example\.invalid$/i.test(rows.email))return json({error:'synthetic_rows_only'},400);return json(await suppressSynthetic(env.DB,rows.email));}
 if(!Array.isArray(rows)||rows.length>500||rows.some(r=>!r||typeof r!=='object'||Array.isArray(r)||typeof (r.email_norm??r.email)!=='string'||!/@example\.invalid$/i.test((r.email_norm??r.email).trim())))return json({error:'synthetic_rows_only'},400);
 if(url.pathname==='/import/apply'){if(rows.length>100)return json({error:'batch_limit'},400);return json(await persistSynthetic(env.DB,rows));}
 const p=planImport(rows);return json({counts:p.counts,rejected:p.rejected.length,dispatch:false,persisted:false});
 }
 return json({error:'not_found'},404);
}};
