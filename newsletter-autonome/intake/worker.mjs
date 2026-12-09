const consentVersion = 'lettre-du-dimanche-v1';
const lifetime = 30 * 24 * 60 * 60 * 1000;
const headers = {
  'Cache-Control':'no-store',
  'X-Content-Type-Options':'nosniff',
  'Referrer-Policy':'no-referrer',
};

function json(data, status=200) {
  return Response.json(data,{status,headers});
}

function hex(bytes) {
  return Array.from(bytes,byte=>byte.toString(16).padStart(2,'0')).join('');
}

async function digest(token) {
  return hex(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(token))));
}

async function readJson(request) {
  if (request.headers.get('Content-Type')?.split(';')[0].trim()!=='application/json' || !request.body) return null;
  const reader=request.body.getReader();
  const decoder=new TextDecoder();
  let bytes=0;
  let text='';
  try {
    while (true) {
      const {value,done}=await reader.read();
      if (done) return JSON.parse(text+decoder.decode());
      bytes+=value.byteLength;
      if (bytes>4096) {
        await reader.cancel();
        return null;
      }
      text+=decoder.decode(value,{stream:true});
    }
  } catch {
    return null;
  }
}

async function verifyChallenge(env, token, hostname, fetcher) {
  const body=new URLSearchParams({secret:env.TURNSTILE_SECRET,response:token});
  const response=await fetcher('https://challenges.cloudflare.com/turnstile/v0/siteverify',{
    method:'POST',body,redirect:'manual',signal:AbortSignal.timeout(8000),
  });
  if (!response.ok) throw new Error('Verification unavailable');
  const proof=await response.json();
  return proof.success===true && proof.hostname===hostname && proof.action==='newsletter_signup';
}

export async function handle(request, env, fetcher=fetch, now=Date.now()) {
  const url=new URL(request.url);
  const testMode=env.INTAKE_ENABLED==='test';
  if ((!testMode && env.INTAKE_ENABLED!=='true') || url.hostname!==env.INTAKE_HOST || !env.INTAKE_DB) {
    return json({error:'indisponible'},503);
  }
  if (request.method==='GET') {
    if (url.pathname==='/api/config') {
      return env.TURNSTILE_SITEKEY && env.TURNSTILE_SECRET ?
        json({sitekey:env.TURNSTILE_SITEKEY,testMode}) : json({error:'indisponible'},503);
    }
    if (['/','/form.js','/form.css'].includes(url.pathname) && env.ASSETS) {
      const asset=await env.ASSETS.fetch(request);
      const secured=new Response(asset.body,asset);
      for (const [name,value] of Object.entries(headers)) secured.headers.set(name,value);
      secured.headers.set('X-Robots-Tag','noindex');
      secured.headers.set('Content-Security-Policy',"default-src 'self'; img-src 'self' https://pickleballdujour.fr; script-src 'self' https://challenges.cloudflare.com; frame-src https://challenges.cloudflare.com; connect-src 'self' https://challenges.cloudflare.com; frame-ancestors 'none'; form-action 'none'; base-uri 'none'");
      return secured;
    }
  }
  if (request.method!=='POST' || !['/api/signup','/api/withdraw'].includes(url.pathname)) {
    return json({error:'introuvable'},404);
  }
  if (request.headers.get('Origin')!==url.origin) return json({error:'origine'},403);
  const data=await readJson(request);
  if (!data || typeof data!=='object' || Array.isArray(data)) return json({error:'formulaire'},400);
  if (url.pathname==='/api/withdraw') {
    if (typeof data.receipt!=='string' || !/^[a-f0-9]{64}$/.test(data.receipt)) {
      return json({error:'recu'},400);
    }
    await env.INTAKE_DB.prepare('DELETE FROM newsletter_request WHERE withdrawal_hash=?')
      .bind(await digest(data.receipt)).run();
    return json({withdrawn:true});
  }

  const email=typeof data.email==='string' ? data.email.trim().toLowerCase() : '';
  if (testMode && !email.endsWith('@example.invalid')) return json({error:'adresse_de_test'},400);
  if (data.consent!==true || email.length>254 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) ||
      typeof data.challenge!=='string' || !data.challenge || data.challenge.length>2048) {
    return json({error:'formulaire'},400);
  }
  if (!env.TURNSTILE_SECRET || !env.TURNSTILE_SITEKEY) return json({error:'indisponible'},503);
  if (!(await verifyChallenge(env,data.challenge,url.hostname,fetcher))) return json({error:'verification'},403);

  const receipt=hex(crypto.getRandomValues(new Uint8Array(32)));
  // Return the same response shape for new requests and duplicates.
  await env.INTAKE_DB.prepare(`INSERT INTO newsletter_request(email,consent_version,requested_at,withdrawal_hash,expires_at)
    VALUES(?,?,?,?,?) ON CONFLICT(email) DO UPDATE SET consent_version=excluded.consent_version,
    requested_at=excluded.requested_at, withdrawal_hash=excluded.withdrawal_hash, expires_at=excluded.expires_at
    WHERE newsletter_request.expires_at<=excluded.requested_at`)
    .bind(email,consentVersion,now,await digest(receipt),now+lifetime).run();
  return json({received:true,receipt},202);
}

export default {
  async fetch(request,env) {
    try { return await handle(request,env); }
    catch { return json({error:'indisponible'},503); }
  },
  async scheduled(controller,env) {
    if (['true','test'].includes(env.INTAKE_ENABLED) && env.INTAKE_DB) {
      await env.INTAKE_DB.prepare('DELETE FROM newsletter_request WHERE expires_at<=?')
        .bind(controller.scheduledTime).run();
    }
  },
};
