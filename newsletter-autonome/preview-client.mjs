// Same-origin preview client. No token in URLs, storage or logs.
export function previewClient(token,fetcher=fetch){
 if(typeof token!=='string'||!token.trim())throw Error('Jeton de préproduction requis');
 return async(path,body)=>{
 if(!/^\/(status|counts|contacts|campaigns|queue|journal|run|brevo\/check|import\/(preview|apply)|queue\/(welcome|newsletter)|unsubscribe|campaign\/(draft|approve)|signup\/test)$/.test(path))throw Error('Route non autorisée');
 const r=await fetcher('/api'+path,{method:body===undefined?'GET':'POST',headers:{Authorization:'Bearer '+token,'Content-Type':'application/json'},cache:'no-store',redirect:'error',...(body===undefined?{}:{body:JSON.stringify(body)})});
 if(!r.ok)throw Error('Préproduction : HTTP '+r.status);
 const data=await r.json();if(data.dispatch!==false)throw Error('Transport non verrouillé');return data;
 };
}
