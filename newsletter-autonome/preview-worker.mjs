// Isolated D1 preview API. No provider calls; no live sending.
// Bind only a disposable database. Do not deploy before access review.
import {planImport} from './import.mjs';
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
 if(req.method==='POST'&&url.pathname==='/import/preview'){
 if(!req.headers.get('Content-Type')?.startsWith('application/json'))return json({error:'content_type'},415);
 const reader=req.body?.getReader();if(!reader)return json({error:'body'},400);
 let length=0;const chunks=[];while(true){const {done,value}=await reader.read();if(done)break;length+=value.byteLength;if(length>262144){await reader.cancel();return json({error:'too_large'},413);}chunks.push(value);}
 const bytes=new Uint8Array(length);let off=0;for(const c of chunks){bytes.set(c,off);off+=c.length;}
 let rows;try{rows=JSON.parse(new TextDecoder().decode(bytes));}catch{return json({error:'invalid_json'},400);}
 if(!Array.isArray(rows)||rows.length>500||rows.some(r=>!r||typeof r!=='object'||Array.isArray(r)||typeof (r.email_norm??r.email)!=='string'||!/@example\.invalid$/i.test((r.email_norm??r.email).trim())))return json({error:'synthetic_rows_only'},400);
 const p=planImport(rows);return json({counts:p.counts,rejected:p.rejected.length,dispatch:false,persisted:false});
 }
 return json({error:'not_found'},404);
}};
