import test from 'node:test';
import assert from 'node:assert/strict';
import {previewClient} from './preview-client.mjs';
test('same origin and no secret in URL',async()=>{const c=previewClient('fixture',async(url,opts)=>{assert.equal(url,'/api/status');assert.equal(opts.headers.Authorization,'Bearer fixture');return Response.json({dispatch:false});});await c('/status');});
test('unknown route blocked',async()=>{await assert.rejects(previewClient('fixture',()=>{throw Error('network');})('/send'),/Route/);});
test('unlocked response blocked',async()=>{await assert.rejects(previewClient('fixture',async()=>Response.json({dispatch:true}))('/status'),/verrouillé/);});
