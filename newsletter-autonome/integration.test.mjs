import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { DatabaseSync } from 'node:sqlite';
import worker from './preview-worker.mjs';

function fixture(t) {
  const sqlite = new DatabaseSync(':memory:');
  t.after(() => sqlite.close());
  sqlite.exec(readFileSync(new URL('./schema.sql', import.meta.url), 'utf8'));
  const DB = {
    prepare(sql) {
      function bind(...args) {
        const statement = sqlite.prepare(sql);
        return {
          run: () => ({meta:{changes:statement.run(...args).changes}}),
          all: () => ({results:statement.all(...args)}),
        };
      }
      return {...bind(),bind};
    },
    batch(statements) {
      sqlite.exec('BEGIN');
      try {
        const results = statements.map(statement => statement.run());
        sqlite.exec('COMMIT');
        return results;
      } catch (error) {
        sqlite.exec('ROLLBACK');
        throw error;
      }
    },
  };
  const origin = 'https://preview.example.invalid';
  const env = {
    DB, PREVIEW_ONLY:'true', PREVIEW_TOKEN:'fixture-token',
    ASSETS:{ fetch: () => new Response('asset') },
  };
  async function call(path, body, { auth=true, requestOrigin=origin, status=200 }={}) {
    const headers = { 'Content-Type':'application/json', Origin:requestOrigin };
    if (auth) headers.Authorization = 'Bearer fixture-token';
    const response = await worker.fetch(new Request(origin + '/api' + path, {
      method:body===undefined?'GET':'POST', headers,
      body:body===undefined?undefined:JSON.stringify(body),
    }), env);
    const data = await response.json();
    assert.equal(response.status,status,JSON.stringify(data));
    if (response.ok) assert.equal(data.dispatch,false);
    return data;
  }
  return {call,env};
}

test('formulaire, consentement, doublon, suppression persistante et annulation', async t => {
  const {call,env} = fixture(t);
  const contact = {email:'entrant@example.invalid',consent:true};
  await call('/contacts',undefined,{auth:false,status:401});
  await call('/signup',contact,{auth:false,requestOrigin:'https://other.invalid',status:403});
  await call('/signup',{...contact,email:'real@example.com'},{auth:false,status:400});
  await call('/signup',{...contact,consent:false},{auth:false,status:400});
  assert.equal((await call('/signup',contact,{auth:false})).created,true);
  assert.equal((await call('/signup',contact,{auth:false})).created,false);
  await worker.scheduled({scheduledTime:Date.parse('2026-12-13T07:25:00Z')},env);
  assert.deepEqual((await call('/queue')).counts,[{kind:'welcome',state:'held',n:1}]);
  await call('/unsubscribe',{email:contact.email});
  assert.equal((await call('/signup',contact,{auth:false})).created,false);
  assert.deepEqual((await call('/queue')).counts,[{kind:'welcome',state:'cancelled',n:1}]);
  const blocked = 'suppression-anterieure@example.invalid';
  await call('/unsubscribe',{email:blocked});
  await call('/import/apply',[{
    email:blocked,status:'active',consent_at:'2026-12-09',consent_evidence:'synthetic',welcome_state:'not_sent',
  }]);
  assert.equal((await call('/contacts')).contacts.find(contact=>contact.email_norm===blocked).status,'suppressed');
});

test('brouillon conservé, validation liée au contenu et échéance à Paris été/hiver', async t => {
  const {call,env} = fixture(t);
  const draft = {edition:'2026-12-13',subject:'La lettre',body:'Version originale'};
  await call('/signup/test',{email:'entrant@example.invalid',consent:true});
  await call('/campaign/draft',{...draft,edition:'2026-02-30'},{status:400});
  assert.equal((await call('/campaign/draft',draft)).scheduled_at,'2026-12-13T07:23:00.000Z');
  assert.equal((await call('/campaign/draft',{...draft,edition:'2026-07-12'})).scheduled_at,'2026-07-12T06:23:00.000Z');
  assert.equal((await call('/campaigns')).campaigns.find(c=>c.edition===draft.edition).body,draft.body);
  await call('/campaign/approve',{...draft,body:'Version différente'},{status:409});
  await call('/campaign/approve',draft);
  await call('/campaign/draft',{...draft,body:'Retouche'},{status:409});
  await worker.scheduled({scheduledTime:Date.parse('2026-12-13T07:22:00Z')},env);
  assert.equal((await call('/queue')).counts.some(row=>row.kind==='newsletter'),false);
  for (const minute of [25,30]) await worker.scheduled({scheduledTime:Date.parse('2026-12-13T07:'+minute+':00Z')},env);
  assert.deepEqual((await call('/queue')).counts,[{kind:'newsletter',state:'held',n:1},{kind:'welcome',state:'held',n:1}]);
  assert.deepEqual((await call('/journal')).runs.map(run=>run.newsletter_added),[0,1,0]);
});
