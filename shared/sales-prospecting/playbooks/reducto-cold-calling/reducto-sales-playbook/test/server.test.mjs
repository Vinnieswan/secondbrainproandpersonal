import test from 'node:test';
import assert from 'node:assert/strict';
import { once } from 'node:events';
import { createAppServer, normalizeBasePath } from '../server.mjs';

async function withServer(basePath, fn) {
  const server = createAppServer({ basePath });
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  try {
    await fn(`http://127.0.0.1:${server.address().port}`);
  } finally {
    await new Promise(resolve => server.close(resolve));
  }
}

test('root hosting delivers the complete playbook and external assets', async () => {
  await withServer('/', async origin => {
    const response = await fetch(origin);
    assert.equal(response.status, 200);
    const html = await response.text();
    assert.equal((html.match(/class="objection"/g) || []).length, 40);
    for (const id of ['live', 'alignment', 'angles', 'products', 'objections', 'voicemail', 'prep', 'sources']) {
      assert.ok(html.includes(`id="${id}"`));
    }
    assert.match(html, /checking it row by row/);
    assert.match(html, /The file just sits there/);
    assert.ok(!/<(?:script|style)>/.test(html), 'No inline executable scripts/styles');
    for (const [file, type] of [['app.js', 'text/javascript'], ['styles.css', 'text/css']]) {
      const asset = await fetch(`${origin}/${file}`);
      assert.equal(asset.status, 200);
      assert.ok(asset.headers.get('content-type').startsWith(type));
    }
    assert.ok(response.headers.get('content-security-policy').includes("script-src 'self'"));
    const head = await fetch(origin, { method: 'HEAD' });
    assert.equal(head.status, 200);
    assert.equal(await head.text(), '');
  });
});

test('subpath hosting redirects, resolves assets, and exposes health checks', async () => {
  await withServer('/sales/cold-call-playbook/', async origin => {
    const bare = await fetch(`${origin}/sales/cold-call-playbook?view=team`, { redirect: 'manual' });
    assert.equal(bare.status, 308);
    assert.equal(bare.headers.get('location'), '/sales/cold-call-playbook/?view=team');
    for (const path of ['/sales/cold-call-playbook/', '/sales/cold-call-playbook/app.js', '/sales/cold-call-playbook/styles.css']) {
      assert.equal((await fetch(origin + path)).status, 200);
    }
    for (const path of ['/healthz', '/sales/cold-call-playbook/healthz']) {
      assert.deepEqual(await (await fetch(origin + path)).json(), { status: 'ok' });
    }
    assert.equal((await fetch(`${origin}/app.js`)).status, 404);
  });
});

test('source files, malformed paths, writes, and traversal are not served', async () => {
  await withServer('/', async origin => {
    for (const path of ['/server.mjs', '/package.json', '/README.md', '/.env', '/%2e%2e%2fserver.mjs', '/missing']) {
      assert.equal((await fetch(origin + path)).status, 404);
    }
    assert.equal((await fetch(`${origin}/%invalid`)).status, 400);
    const post = await fetch(origin, { method: 'POST', body: 'test' });
    assert.equal(post.status, 405);
    assert.equal(post.headers.get('allow'), 'GET, HEAD');
  });
});

test('base path rejects unsafe configuration', () => {
  assert.equal(normalizeBasePath('/sales/playbook/'), '/sales/playbook');
  for (const value of ['https://example.com', '/..', '/foo?bar', '/foo#bar', '//host']) {
    assert.throws(() => normalizeBasePath(value));
  }
});
