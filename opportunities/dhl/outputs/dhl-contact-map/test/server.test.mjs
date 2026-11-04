import test from 'node:test';
import assert from 'node:assert/strict';
import { randomBytes } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { createApp } from '../server/app.mjs';
import { createStore } from '../server/store.mjs';
import { validateConfig } from '../server/auth.mjs';

const snapshot = JSON.parse(readFileSync(new URL('../data/dhl.json',import.meta.url)));
const password = randomBytes(24).toString('hex');
const auth = validateConfig({AUTH_MODE:'password',ACCESS_PASSWORD:password,SESSION_SECRET:randomBytes(48).toString('hex'),PUBLIC_ORIGIN:'http://localhost',COOKIE_SECURE:'false'});
const store=createStore(':memory:');
const app=createApp({snapshot,store,auth,distDir:fileURLToPath(new URL('../dist',import.meta.url)),evidenceDir:fileURLToPath(new URL('../data/evidence',import.meta.url))});
await new Promise(resolve=>app.listen(0,'127.0.0.1',resolve));
const base=`http://127.0.0.1:${app.address().port}`;
const origin=auth.publicOrigin;
const request=(path,options={})=>fetch(base+path,options);
test.after(async()=>{await new Promise(resolve=>app.close(resolve));store.close();});

test('unauthenticated callers cannot fetch contacts, activity or original screenshots',async()=>{
  for(const path of ['/api/snapshot','/api/activity','/api/evidence/page-07.png']) assert.equal((await request(path)).status,401);
  for(const path of ['/data/dhl.json','/data/evidence/page-07.png']) assert.equal((await request(path)).status,404);
  const health=await request('/healthz');assert.equal(health.status,200);assert.deepEqual(await health.json(),{status:'ok'});
});

test('login requires the workspace origin and accepts only the configured credential',async()=>{
  assert.equal((await request('/api/login',{method:'POST',headers:{'Content-Type':'application/json',Origin:'https://other.example'},body:JSON.stringify({password})})).status,403);
  const bad=await request('/api/login',{method:'POST',headers:{'Content-Type':'application/json',Origin:origin},body:JSON.stringify({password:'incorrect'})});assert.equal(bad.status,401);
  const good=await request('/api/login',{method:'POST',headers:{'Content-Type':'application/json',Origin:origin},body:JSON.stringify({password})});
  assert.equal(good.status,200);assert.match(good.headers.get('set-cookie'),/HttpOnly/);
});

test('authorized API returns every contact, persists plans, rejects stale and unsafe writes',async()=>{
  const login=await request('/api/login',{method:'POST',headers:{'Content-Type':'application/json',Origin:origin},body:JSON.stringify({password})});
  const cookie=login.headers.get('set-cookie').split(';')[0];
  const response=await request('/api/snapshot',{headers:{Cookie:cookie}});assert.equal(response.status,200);assert.equal((await response.json()).contacts.length,123);assert.equal(response.headers.get('cache-control'),'no-store');
  const image=await request('/api/evidence/page-07.png',{headers:{Cookie:cookie}});assert.equal(image.status,200);assert.equal(image.headers.get('content-type'),'image/png');
  const person=snapshot.contacts.find(person=>person.affiliation==='supported');
  const path='/api/activity/'+encodeURIComponent(person.id);
  const headers={Cookie:cookie,Origin:origin,'Content-Type':'application/json'};
  const value={status:'planned',pinned:true,notes:'Confirm the operating sponsor.',nextCall:'2026-11-06',version:0};
  const saved=await request(path,{method:'PUT',headers,body:JSON.stringify(value)});assert.equal(saved.status,200);assert.equal((await saved.json()).version,1);
  assert.equal((await request(path,{method:'PUT',headers,body:JSON.stringify(value)})).status,409);
  assert.equal((await request(path,{method:'PUT',headers:{...headers,Origin:'https://other.example'},body:JSON.stringify(value)})).status,403);
  assert.equal((await request(path,{method:'PUT',headers,body:JSON.stringify({...value,version:1,nextCall:'2026-02-30'})})).status,400);
  const former=snapshot.contacts.find(person=>person.affiliation==='former');
  assert.equal((await request('/api/activity/'+encodeURIComponent(former.id),{method:'PUT',headers,body:JSON.stringify(value)})).status,400);
  assert.equal((await request('/api/activity/not-in-roster',{method:'PUT',headers,body:JSON.stringify(value)})).status,404);
});

test('spoofed proxy identity alone cannot grant access',async()=>{
  const proxyAuth=validateConfig({AUTH_MODE:'proxy',PROXY_SHARED_SECRET:randomBytes(40).toString('hex'),ALLOWED_USERS:'james@example.test',PUBLIC_ORIGIN:'http://localhost'});
  const proxy=createApp({snapshot,store,auth:proxyAuth,distDir:'.',evidenceDir:'.'});
  await new Promise(resolve=>proxy.listen(0,'127.0.0.1',resolve));
  try {
    const address=`http://127.0.0.1:${proxy.address().port}/api/snapshot`;
    assert.equal((await fetch(address,{headers:{'X-Forwarded-User':'james@example.test'}})).status,401);
    assert.equal((await fetch(address,{headers:{'X-Forwarded-User':'james@example.test','X-Internal-Auth-Secret':proxyAuth.proxySecret}})).status,200);
    assert.equal((await fetch(address,{headers:{'X-Forwarded-User':'other@example.test','X-Internal-Auth-Secret':proxyAuth.proxySecret}})).status,401);
  } finally {await new Promise(resolve=>proxy.close(resolve));}
});
