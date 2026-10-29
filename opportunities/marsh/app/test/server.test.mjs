import test from 'node:test';
import assert from 'node:assert/strict';
import { once } from 'node:events';
import http from 'node:http';
import { createServer } from '../server.mjs';

async function withServer(basePath, run) {
  const server = createServer({ basePath });
  server.listen(0, '127.0.0.1'); await once(server, 'listening');
  try { await run(`http://127.0.0.1:${server.address().port}`); }
  finally { server.closeAllConnections(); await new Promise(resolve => server.close(resolve)); }
}

function rawRequest(origin, target) {
  return new Promise((resolve, reject) => {
    const request = http.get(origin + '/', { path: target }, response => {
      response.resume(); response.on('end', () => resolve(response.statusCode));
    });
    request.on('error', reject);
  });
}

test('serves the app, data, local fonts and original Word export', async () => {
  await withServer('', async origin => {
    for (const resource of ['/', '/workspace.js', '/fonts/geist-latin-400-normal.woff2']) {
      const response = await fetch(origin + resource);
      assert.equal(response.status, 200);
      assert.ok(Number(response.headers.get('content-length')) > 100);
    }
    const doc = await fetch(origin + '/files/exports/Marsh%20Atlas%20-%20Reducto%20POV.docx');
    assert.equal(doc.status, 200);
    assert.match(doc.headers.get('content-type'), /wordprocessingml/);
    assert.equal(Buffer.from(await doc.arrayBuffer()).subarray(0, 2).toString(), 'PK');
  });
});

test('supports an internal platform mounting the app under a path', async () => {
  await withServer('/accounts/marsh', async origin => {
    const redirect = await fetch(origin + '/accounts/marsh', { redirect: 'manual' });
    assert.equal(redirect.status, 308);
    assert.equal(redirect.headers.get('location'), '/accounts/marsh/');
    assert.equal((await fetch(origin + '/accounts/marsh/')).status, 200);
    assert.equal((await fetch(origin + '/accounts/marsh/app.js')).status, 200);
    assert.equal((await fetch(origin + '/app.js')).status, 404);
  });
});

test('rejects source-code access, traversal, malformed URLs and writes', async () => {
  await withServer('', async origin => {
    for (const target of ['/server.mjs', '/package.json', '/%2e%2e%2fserver.mjs', '/.git/config', '/files/%5c..%5cserver.mjs', '/missing']) {
      assert.equal(await rawRequest(origin, target), 404, target);
    }
    assert.equal(await rawRequest(origin, '/%ZZ'), 400);
    assert.equal((await fetch(origin + '/', { method: 'POST' })).status, 405);
    const head = await fetch(origin + '/app.js', { method: 'HEAD' });
    assert.equal(head.status, 200);
    assert.equal(await head.text(), '');
    assert.equal(head.headers.get('x-content-type-options'), 'nosniff');
  });
});
