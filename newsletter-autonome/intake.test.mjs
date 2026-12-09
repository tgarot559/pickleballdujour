import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {DatabaseSync} from 'node:sqlite';
import worker,{handle} from './intake/worker.mjs';

const origin='https://inscriptions.example.invalid';
const proof=async()=>Response.json({success:true,hostname:new URL(origin).hostname,action:'newsletter_signup'});
const signup={email:'  JOUEUR@example.org ',consent:true,challenge:'challenge-test'};

function fixture(t) {
  const db=new DatabaseSync(':memory:');
  t.after(()=>db.close());
  db.exec(readFileSync(new URL('./intake/schema.sql',import.meta.url),'utf8'));
  const env={
    INTAKE_ENABLED:'true',INTAKE_HOST:new URL(origin).hostname,
    TURNSTILE_SITEKEY:'test-sitekey',TURNSTILE_SECRET:'test-secret',
    INTAKE_DB:{prepare(sql){return {bind(...args){return {run:()=>db.prepare(sql).run(...args)};}};}},
  };
  return {db,env};
}

function post(path,data,requestOrigin=origin) {
  return new Request(origin+path,{
    method:'POST',headers:{Origin:requestOrigin,'Content-Type':'application/json'},body:JSON.stringify(data),
  });
}

test('adresse réelle, consentement, doublon discret et retrait par le reçu original',async t=>{
  const {db,env}=fixture(t);
  const first=await handle(post('/api/signup',signup),env,proof,1000);
  assert.equal(first.status,202);
  const {receipt}=await first.json();
  const row=db.prepare('SELECT * FROM newsletter_request').get();
  assert.equal(row.email,'joueur@example.org');
  assert.equal(row.consent_version,'lettre-du-dimanche-v1');
  assert.equal(row.requested_at,1000);
  assert.notEqual(row.withdrawal_hash,receipt);
  const duplicate=await handle(post('/api/signup',signup),env,proof,1001);
  assert.equal(duplicate.status,202);
  await handle(post('/api/withdraw',{receipt:(await duplicate.json()).receipt}),env,proof);
  assert.equal(db.prepare('SELECT COUNT(*) AS n FROM newsletter_request').get().n,1);
  for(let i=0;i<2;i++) {
    const withdrawal=await handle(post('/api/withdraw',{receipt}),env,proof);
    assert.deepEqual(await withdrawal.json(),{withdrawn:true});
  }
  assert.equal(db.prepare('SELECT COUNT(*) AS n FROM newsletter_request').get().n,0);
});

test('la collecte reste verrouillée sans activation, consentement, origine ou preuve valide',async t=>{
  const {db,env}=fixture(t);
  const blockedCases=[
    [post('/api/signup',signup),{...env,INTAKE_ENABLED:'false'},proof,503],
    [post('/api/signup',{...signup,consent:false}),env,proof,400],
    [post('/api/signup',signup,'https://other.invalid'),env,proof,403],
    [post('/api/signup',signup),env,async()=>Response.json({success:true,hostname:'other.invalid',action:'newsletter_signup'}),403],
    [post('/api/signup',{...signup,challenge:'x'.repeat(4096)}),env,proof,400],
  ];
  for(const [req,settings,verify,status] of blockedCases) assert.equal((await handle(req,settings,verify)).status,status);
  assert.equal(db.prepare('SELECT COUNT(*) AS n FROM newsletter_request').get().n,0);
});

test('les demandes expirées peuvent être renouvelées et sont supprimées par le job',async t=>{
  const {db,env}=fixture(t);
  const duration=30*24*60*60*1000;
  await handle(post('/api/signup',signup),env,proof,1000);
  await handle(post('/api/signup',signup),env,proof,1000+duration);
  assert.equal(db.prepare('SELECT requested_at FROM newsletter_request').get().requested_at,1000+duration);
  await worker.scheduled({scheduledTime:1000+2*duration-1},env);
  assert.equal(db.prepare('SELECT COUNT(*) AS n FROM newsletter_request').get().n,1);
  await worker.scheduled({scheduledTime:1000+2*duration},env);
  assert.equal(db.prepare('SELECT COUNT(*) AS n FROM newsletter_request').get().n,0);
});
