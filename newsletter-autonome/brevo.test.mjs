import test from 'node:test';
import assert from 'node:assert/strict';
import {checkBrevo} from './brevo.mjs';
import worker from './preview-worker.mjs';

test('Brevo utilise uniquement GET /v3/account et ne retourne aucune donnée de compte', async () => {
  const result = await checkBrevo('fixture', async (url, options) => {
    assert.equal(url,'https://api.brevo.com/v3/account');
    assert.equal(options.method,'GET');
    assert.equal(options.headers['api-key'],'fixture');
    assert.equal(options.redirect,'error');
    return Response.json({email:'fake@example.invalid'});
  });
  assert.deepEqual(result,{connected:true,status:'ok'});
});

test('Brevo distingue clé absente, accès refusé et indisponibilité', async () => {
  assert.deepEqual(await checkBrevo(),{connected:false,status:'not_configured'});
  assert.deepEqual(await checkBrevo('fixture',async()=>new Response(null,{status:403})),{connected:false,status:'access_denied'});
  assert.deepEqual(await checkBrevo('fixture',async()=>{throw new Error('timeout');}),{connected:false,status:'unavailable'});
});

test('le contrôle Brevo nécessite un jeton de préproduction et ne dispatch rien', async () => {
  const env = {PREVIEW_ONLY:'true',PREVIEW_TOKEN:'fixture',DB:{}};
  const url = 'https://preview.example.invalid/api/brevo/check';
  assert.equal((await worker.fetch(new Request(url),env)).status,401);
  const response = await worker.fetch(new Request(url,{headers:{Authorization:'Bearer fixture'}}),env);
  assert.deepEqual(await response.json(),{connected:false,status:'not_configured',dispatch:false});
});
