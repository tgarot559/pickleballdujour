import test from 'node:test';
import assert from 'node:assert/strict';
import {makeDemo,saveDraft,suppress,prepareWelcome,prepareEdition} from './demo.mjs';
import {planMessage} from './dispatch.mjs';
test('welcome excludes unknown and unsubscribed, no duplicate',()=>{const s=makeDemo();assert.equal(prepareWelcome(s,planMessage),1);assert.equal(prepareWelcome(s,planMessage),0);assert.equal(s.queue[0].state,'held');});
test('unsubscribe cancels pending messages',()=>{const s=makeDemo();prepareWelcome(s,planMessage);suppress(s,1);assert.equal(s.queue[0].state,'cancelled');assert.equal(prepareWelcome(s,planMessage),0);});
test('real recipient blocked',()=>{const s=makeDemo();assert.throws(()=>saveDraft(s,{to:'person@example.com',subject:'test',body:'test'}));});
test('draft stays draft',()=>{const s=makeDemo();assert.equal(saveDraft(s,{to:'club@example.invalid',subject:'test',body:'test'}).state,'draft');});
test('edition requires approval and is deduplicated',()=>{const s=makeDemo();const c={edition:'2026-12-13',state:'draft'};assert.equal(prepareEdition(s,planMessage,c),0);Object.assign(c,{state:'approved',approved_at:'2026-12-09',content_digest:'simulation'});assert.equal(prepareEdition(s,planMessage,c),2);assert.equal(prepareEdition(s,planMessage,c),0);});
