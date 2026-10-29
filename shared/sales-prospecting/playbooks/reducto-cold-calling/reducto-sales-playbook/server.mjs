import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { pathToFileURL } from 'node:url';

const publicDirectory = new URL('./public/', import.meta.url);
const assets = new Map([
  ['/', ['index.html', 'text/html; charset=utf-8']],
  ['/index.html', ['index.html', 'text/html; charset=utf-8']],
  ['/styles.css', ['styles.css', 'text/css; charset=utf-8']],
  ['/app.js', ['app.js', 'text/javascript; charset=utf-8']],
]);

export function normalizeBasePath(value = '/') {
  const result = value.replace(/\/+$/, '') || '/';
  if (result !== '/' && !/^\/[a-zA-Z0-9_-]+(?:\/[a-zA-Z0-9_-]+)*$/.test(result)) {
    throw new Error('BASE_PATH must be / or a path such as /sales/cold-call-playbook');
  }
  return result;
}

// Authentication is provided by the host platform or reverse proxy, not this server.
// Only the explicit public asset allowlist can be served; source and tests stay private.
export function createAppServer({ basePath = '/' } = {}) {
  const base = normalizeBasePath(basePath);
  return http.createServer(async (request, response) => {
    response.setHeader('X-Content-Type-Options', 'nosniff');
    response.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
    response.setHeader('X-Robots-Tag', 'noindex, nofollow');
    response.setHeader('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; form-action 'none'");
    response.setHeader('Cache-Control', 'no-cache');

    const reply = (status, body, contentType = 'text/plain; charset=utf-8') => {
      const bytes = Buffer.isBuffer(body) ? body : Buffer.from(body);
      response.writeHead(status, { 'Content-Type': contentType, 'Content-Length': bytes.length });
      response.end(request.method === 'HEAD' ? undefined : bytes);
    };

    if (!['GET', 'HEAD'].includes(request.method)) {
      response.setHeader('Allow', 'GET, HEAD');
      return reply(405, 'Method not allowed');
    }

    let url;
    let pathname;
    try {
      url = new URL(request.url, 'http://localhost');
      pathname = decodeURIComponent(url.pathname);
    } catch {
      return reply(400, 'Bad request');
    }

    if (pathname === '/healthz' || (base !== '/' && pathname === `${base}/healthz`)) {
      return reply(200, '{"status":"ok"}', 'application/json; charset=utf-8');
    }

    if (base !== '/') {
      if (pathname === base) {
        response.writeHead(308, { Location: `${base}/${url.search}` });
        return response.end();
      }
      if (!pathname.startsWith(`${base}/`)) return reply(404, 'Not found');
      pathname = pathname.slice(base.length);
    }
    const asset = assets.get(pathname);
    if (!asset) return reply(404, 'Not found');
    try {
      const [filename, contentType] = asset;
      return reply(200, await readFile(new URL(filename, publicDirectory)), contentType);
    } catch (error) {
      console.error('Unable to read public asset:', error.code ?? 'unknown error');
      return reply(500, 'Unable to load the playbook');
    }
  });
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url) {
  const port = Number(process.env.PORT || 3000);
  if (!Number.isInteger(port) || port < 1 || port > 65535) throw new Error('PORT must be an integer from 1 to 65535');
  const host = process.env.HOST || '127.0.0.1';
  const basePath = normalizeBasePath(process.env.BASE_PATH || '/');
  const server = createAppServer({ basePath });
  server.listen(port, host, () => {
    console.log(`Local: http://localhost:${port}${basePath === '/' ? '/' : basePath + '/'}`);
  });
  for (const signal of ['SIGINT', 'SIGTERM']) {
    process.once(signal, () => server.close(() => process.exit(0)));
  }
}
