// Isolated D1 preview API. Provider checks are read-only.
import {checkBrevo} from './brevo.mjs';
// Bind only a disposable database. Do not deploy before access review.
import {runPreparation, saveCampaign, approveCampaign} from './schedule.mjs';
import {planImport} from './import.mjs';
import {persistSynthetic,prepareHeld,suppressSynthetic} from './storage.mjs';
function json(data,status=200){return new Response(JSON.stringify(data),{status,headers:{'Content-Type':'application/json','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});}
const enabled = env => env.PREVIEW_ONLY === 'true' && Boolean(env.PREVIEW_TOKEN && env.DB);
const assets = new Set(['/','/index.html','/ui.mjs','/demo.mjs','/dispatch.mjs','/preview-client.mjs','/signup.html','/signup.mjs']);

export default {
 async scheduled(controller, env) {
  if (enabled(env)) await runPreparation(env.DB, new Date(controller.scheduledTime));
 },
 async fetch(req, env) {
  try {
   return await handle(req, env);
  } catch {
   return json({error:'preview_unavailable'},503);
  }
 },
};

async function handle(req,env){
 if(!enabled(env))return json({error:'disabled'},503);
 const url=new URL(req.url);
 const assetPath = url.pathname.replace(/^\/admin\/communication-preview\//, '/');
 if (req.method === 'GET' && assets.has(assetPath) && env.ASSETS) {
  const assetUrl = new URL(assetPath === '/' ? '/index.html' : assetPath, url);
  return env.ASSETS.fetch(new Request(assetUrl, req));
 }
 if (url.pathname === '/api/signup' && req.method === 'POST') {
  if (req.headers.get('Origin') !== url.origin) return json({error:'invalid_origin'},403);
  if (!env.ASSETS) return json({error:'disabled'},503);
  url.pathname = '/signup/test';
 } else {
  if(req.headers.get('Authorization')!=='Bearer '+env.PREVIEW_TOKEN)return json({error:'unauthorized'},401);
  if (url.pathname.startsWith('/api/')) url.pathname = url.pathname.slice(4);
 }
 if (req.method === 'GET' && url.pathname === '/journal') {
  const {results} = await env.DB.prepare('SELECT triggered_at,welcome_added,newsletter_added FROM preview_job ORDER BY id DESC LIMIT 50').all();
  return json({runs:results,dispatch:false});
 }
 if(req.method==='GET'&&url.pathname==='/status')return json({mode:'preview',gmail:false,brevo:false,brevo_configured:Boolean(env.BREVO_API_KEY),dispatch:false});
 if(req.method==='GET'&&url.pathname==='/brevo/check')return json({...(await checkBrevo(env.BREVO_API_KEY)),dispatch:false});
 if(req.method==='GET'&&url.pathname==='/counts'){
 const result=await env.DB.prepare("SELECT status, COUNT(*) AS n FROM subscriber GROUP BY status").all();
 return json({counts:result.results,dispatch:false});
 }
 if(req.method==='GET'&&url.pathname==='/contacts'){
 const result=await env.DB.prepare("SELECT id,email_norm,display_name,status,welcome_state FROM subscriber WHERE email_norm LIKE '%@example.invalid' ORDER BY id DESC LIMIT 100").all();return json({contacts:result.results,dispatch:false});
 }
 if(req.method==='GET'&&url.pathname==='/campaigns'){
 const result=await env.DB.prepare("SELECT c.edition,c.subject,c.state,c.approved_at,c.content_digest,d.body,d.scheduled_at FROM campaign c LEFT JOIN campaign_content d USING(edition) ORDER BY c.edition DESC LIMIT 100").all();return json({campaigns:result.results,dispatch:false});
 }
 if(req.method==='GET'&&url.pathname==='/queue'){
 const result=await env.DB.prepare('SELECT kind,state,COUNT(*) AS n FROM outbox GROUP BY kind,state').all();return json({counts:result.results,dispatch:false});
 }
 if(req.method==='POST'&&['/import/preview','/import/apply','/queue/welcome','/queue/newsletter','/unsubscribe','/campaign/draft','/campaign/approve','/signup/test','/run'].includes(url.pathname)){
 if(!req.headers.get('Content-Type')?.startsWith('application/json'))return json({error:'content_type'},415);
 const reader=req.body?.getReader();if(!reader)return json({error:'body'},400);
 let length=0;const chunks=[];while(true){const {done,value}=await reader.read();if(done)break;length+=value.byteLength;if(length>262144){await reader.cancel();return json({error:'too_large'},413);}chunks.push(value);}
 const bytes=new Uint8Array(length);let off=0;for(const c of chunks){bytes.set(c,off);off+=c.length;}
 let rows;try{rows=JSON.parse(new TextDecoder().decode(bytes));}catch{return json({error:'invalid_json'},400);}
 if(url.pathname==='/run')return json(await runPreparation(env.DB,new Date()));
 if(url.pathname==='/signup/test'){
 const email=typeof rows?.email==='string'?rows.email.trim().toLowerCase():'';
 if(!/^[a-z0-9._+-]+@example\.invalid$/.test(email)||email.length>254||rows.consent!==true)return json({error:'synthetic_consent_required'},400);
 const result=await env.DB.prepare("INSERT OR IGNORE INTO subscriber(email_norm,display_name,status,source,consent_at,consent_evidence,welcome_state) SELECT ?,?,'active',?,CURRENT_TIMESTAMP,'preview_form_v1','not_sent' WHERE NOT EXISTS(SELECT 1 FROM suppression WHERE email_norm=?)").bind(email,typeof rows.name==='string'?rows.name.trim().slice(0,100):'','preview',email).run();
 return json({created:(result.meta?.changes??0)>0,dispatch:false});
 }
 if(url.pathname==='/campaign/draft'||url.pathname==='/campaign/approve'){
 try {
  const result = await (url.pathname === '/campaign/draft' ? saveCampaign : approveCampaign)(env.DB, rows);
  return json({...result,dispatch:false},result.changed ? 200 : 409);
 } catch (error) {
  if (error instanceof RangeError) return json({error:'invalid_campaign'},400);
  throw error;
 }
 }
 if(url.pathname==='/queue/welcome')return json(await prepareHeld(env.DB,'welcome','initial'));
 if(url.pathname==='/queue/newsletter'){if(!/^\d{4}-\d{2}-\d{2}$/.test(rows?.edition??''))return json({error:'edition'},400);return json(await prepareHeld(env.DB,'newsletter',rows.edition));}
 if(url.pathname==='/unsubscribe'){if(typeof rows?.email!=='string'||!/^\S+@example\.invalid$/i.test(rows.email))return json({error:'synthetic_rows_only'},400);return json(await suppressSynthetic(env.DB,rows.email));}
 if(!Array.isArray(rows)||rows.length>500||rows.some(r=>!r||typeof r!=='object'||Array.isArray(r)||typeof (r.email_norm??r.email)!=='string'||!/@example\.invalid$/i.test((r.email_norm??r.email).trim())))return json({error:'synthetic_rows_only'},400);
 if(url.pathname==='/import/apply'){if(rows.length>100)return json({error:'batch_limit'},400);return json(await persistSynthetic(env.DB,rows));}
 const p=planImport(rows);return json({counts:p.counts,rejected:p.rejected.length,dispatch:false,persisted:false});
 }
 return json({error:'not_found'},404);
}
