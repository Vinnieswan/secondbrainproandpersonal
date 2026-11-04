import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { defaultFilters, filterContacts, makeSearch, readLocation, exportContacts, csvCell } from '../src/contacts.ts';
import { createStore } from '../server/store.mjs';
import { validateConfig } from '../server/auth.mjs';

const snapshot = JSON.parse(readFileSync(new URL('../data/dhl.json', import.meta.url)));

test('every roster identity has an explicit organization, reason, hypothesis and evidence', () => {
  assert.equal(snapshot.contacts.length, 123);
  assert.equal(new Set(snapshot.contacts.map(person => person.id)).size, 123);
  for (const person of snapshot.contacts) {
    assert.ok(person.organization && person.whyCall && person.hypothesis && person.discoveryQuestion);
    assert.ok(person.sources.length);
    assert.equal(person.phone, null);
    assert.equal(person.emailValidated, false);
  }
  assert.equal(snapshot.contacts.filter(person => person.category === 'gpam').length, 8);
  assert.equal(snapshot.contacts.filter(person => person.category === 'gsc').length, 10);
  assert.equal(snapshot.countryCoverage.length, 250);
  assert.equal(snapshot.meta.coverageComplete, false);
});

test('affiliation, GPAM ambiguity and former identities remain visible without invented reporting lines', () => {
  assert.equal(snapshot.contacts.filter(person=>person.affiliation==='supported').length, 49);
  assert.equal(snapshot.contacts.filter(person=>person.affiliation==='unverified').length, 70);
  assert.equal(snapshot.contacts.filter(person=>person.affiliation==='former').length, 4);
  const ardian = snapshot.contacts.find(person=>person.name==='Ardian Halili');
  assert.match(ardian.organizationNote, /inferred/);
  assert.ok(!ardian.organization.endsWith('GPAM'));
  const matt = snapshot.contacts.find(person=>person.name==='Matt Davies');
  assert.match(matt.title,/Digital Customer Interaction/);
  assert.equal(matt.affiliation,'unverified');
  const former = snapshot.contacts.find(person=>person.name==='Alexandre Bertolino');
  assert.equal(former.affiliation,'former');
  assert.equal(former.email,null);
  assert.match(former.nextAction,/Keep out/);
});

test('search is accent-insensitive and country filtering uses explicit assignments only', () => {
  const found = filterContacts(snapshot.contacts,{...defaultFilters,q:'schuler'});
  assert.ok(found.some(person=>person.name==='Frank Schüler'));
  const country = filterContacts(snapshot.contacts,{...defaultFilters,country:'IN'});
  assert.ok(country.length);
  assert.ok(country.every(person=>person.countries.some(country=>country.code==='IN')));
  assert.ok(!country.some(person=>person.name==='Oscar de Bok'));
  const gpam = filterContacts(snapshot.contacts,{...defaultFilters,org:'gpam'});
  assert.equal(gpam.length,8);
});

test('saved filters and person links round-trip with non-ASCII names and IDs', () => {
  const filters={...defaultFilters,q:'Björn Müller',country:'DE',org:'gpam'};
  const id='nooks:7b8427e1-e3ef-4dce-adaf-fababa91647c';
  assert.deepEqual(readLocation(makeSearch(filters,'list',id)),{filters,view:'list',selectedId:id});
});

test('call list includes explicit saved contacts and plans, not the entire roster', () => {
  const [first,second] = snapshot.contacts;
  const result = filterContacts(snapshot.contacts,defaultFilters,{[first.id]:{pinned:true},[second.id]:{status:'follow_up'}},'list');
  assert.equal(result.length,2);
  assert.ok(result.some(person=>person.id===first.id));
});

test('CSV quotes text safely and neutralizes spreadsheet formulas', () => {
  assert.equal(csvCell('=HYPERLINK("https://example.com")'),'"\'=HYPERLINK(""https://example.com"")"');
  assert.equal(csvCell('plain, "quoted"'),'"plain, ""quoted"""');
  const csv=exportContacts(snapshot.contacts);
  assert.ok(csv.includes('Working hypothesis'));
  assert.ok(csv.includes('Emtiaz Ahamed Emon'));
  assert.ok(csv.includes('Former DHL'));
});

test('call plans survive server storage reopening and stale updates cannot overwrite them', () => {
  const dir=mkdtempSync(join(tmpdir(),'dhl-store-')); const filename=join(dir,'activity.sqlite');
  try {
    let store=createStore(filename);
    const value={status:'follow_up',pinned:true,notes:'Ask about customs exceptions.',nextCall:'2026-11-06',version:0};
    const saved=store.save('contact-1',value,'James');
    assert.equal(saved.version,1);
    assert.throws(()=>store.save('contact-1',{...value,notes:'Stale edit'},'Other device'),{status:409});
    store.close(); store=createStore(filename);
    assert.equal(store.all()['contact-1'].notes,value.notes);
    assert.equal(store.all()['contact-1'].nextCall,'2026-11-06');
    store.close();
  } finally { rmSync(dir,{recursive:true,force:true}); }
});

test('production cannot accidentally start with anonymous development access or weak credentials', () => {
  assert.throws(()=>validateConfig({AUTH_MODE:'development',NODE_ENV:'production',HOST:'127.0.0.1'}));
  assert.throws(()=>validateConfig({AUTH_MODE:'development',HOST:'0.0.0.0'}));
  assert.throws(()=>validateConfig({AUTH_MODE:'password',ACCESS_PASSWORD:'short'}));
  assert.throws(()=>validateConfig({AUTH_MODE:'proxy',PROXY_SHARED_SECRET:'x'.repeat(32)}));
  assert.throws(()=>validateConfig({AUTH_MODE:'password',ACCESS_PASSWORD:'x'.repeat(20),SESSION_SECRET:'x'.repeat(32),PUBLIC_ORIGIN:'http://internal.example',NODE_ENV:'production'}));
});
