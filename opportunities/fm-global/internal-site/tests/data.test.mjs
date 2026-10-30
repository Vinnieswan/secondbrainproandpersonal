import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile, readdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('../public/', import.meta.url));
const json = async name => JSON.parse(await readFile(path.join(root, 'data', `${name}.json`), 'utf8'));
const [account, people, sources, activity, docs, manifest] = await Promise.all(['account','stakeholders','sources','activity','documents','manifest'].map(json));

test('snapshot counts and references agree with actual data', () => {
  assert.equal(manifest.counts.workflows, account.workflows.length);
  assert.equal(manifest.counts.stakeholders, people.length);
  assert.equal(manifest.counts.sources, sources.length);
  assert.equal(manifest.counts.documents, docs.length);
  assert.equal(manifest.counts.aiInitiatives, activity.aiInitiatives.length);
  assert.equal(new Set(people.map(p => p.id)).size, people.length);
  assert.equal(new Set(sources.map(s => s.url)).size, sources.length);
  for (const s of sources) assert.ok(['http:', 'https:'].includes(new URL(s.url).protocol));
});

test('each hypothesis includes evidence, ownership, alternatives and rejection questions', () => {
  const ranks = account.workflows.map(w => w.rank);
  assert.deepEqual(ranks, [...ranks].sort((a,b) => a-b));
  for (const w of account.workflows) {
    for (const key of ['id','title','status','businessProblem','evidence','currentProcess','documents','atlasSteps','outputs','humanReview','owners','metrics','whyNow','alternatives','poorFit','questions','sources']) {
      assert.ok(w[key] && (typeof w[key] !== 'object' || Object.keys(w[key]).length), `${w.id} needs ${key}`);
    }
    assert.ok(w.sources.every(url => sources.some(s => s.url === url)), `Missing catalog source for ${w.id}`);
  }
  assert.match(account.workflows[0].title, /claim/i);
});

test('gift nomination and unverified contact details retain their meaning', () => {
  const gifts = people.filter(p => p.giftNominated);
  assert.deepEqual(gifts.map(p => p.id), ['jeevan-pendli']);
  assert.equal(gifts[0].giftTier, 'Yes');
  assert.equal(gifts[0].email, '');
  assert.match(gifts[0].title, /reported/i);
  assert.ok(people.filter(p=>p.giftTier==='Yes').length > gifts.length);
  for (const p of people) assert.ok(p.giftMeaning, `${p.id} needs priority qualification`);
});

test('every download exists inside the public documents folder', async () => {
  for (const doc of docs) {
    assert.ok(doc.path.startsWith('documents/'));
    const resolved = path.resolve(root, doc.path);
    assert.ok(resolved.startsWith(path.resolve(root, 'documents') + path.sep));
    assert.ok((await readFile(resolved)).length > 0, doc.path);
    assert.ok(doc.coverage && doc.originalPath, `${doc.path} needs provenance`);
  }
});

test('podcast download is byte-identical to the original supplied transcript', async () => {
  const original = await readFile(path.join(root,'documents/fm-claims-podcast-user-transcript-2026-10-26.txt'));
  assert.equal(createHash('sha256').update(original).digest('hex'), '960c3791f4d8148b5fe28655aaaf855ea3c96e14565326d29ca6af4e0cc67523');
});

test('financial scenario remains illustrative and revenue components reconcile', () => {
  assert.match(JSON.stringify(account.scenario), /illustrative|hypothetical|assum/i);
  const f=account.business.financials;
  const total=f.find(f=>f.label==='Consolidated revenue').valueUsd;
  assert.equal(f.filter(f=>f.label!=='Consolidated revenue').reduce((sum,f)=>sum+f.valueUsd,0),total);
  assert.match(JSON.stringify(account.coverage), /unverified|not verified|missing|unvalidated/i);
});

test('public text excludes common credential and signed-access URL patterns', async () => {
  async function files(dir) {
    const out=[];
    for (const entry of await readdir(dir, {withFileTypes:true})) {
      const p=path.join(dir,entry.name);
      if(entry.isDirectory())out.push(...await files(p));else out.push(p);
    }
    return out;
  }
  for(const file of await files(root)) {
    if(!/\.(json|txt|md|html|css)$/.test(file))continue;
    const content=await readFile(file,'utf8');
    assert.doesNotMatch(content, /(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{25,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)/, file);
    assert.doesNotMatch(content, /https?:\/\/[^\s"<>]*[?&](?:X-Amz-Signature|X-Goog-Signature|access_token|csrfPreventionSalt|sig)=[^\s"<>]+/i, file);
  }
});
