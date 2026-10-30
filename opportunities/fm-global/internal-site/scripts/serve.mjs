import { createServer } from 'node:http';
import { createReadStream } from 'node:fs';
import { realpath, stat } from 'node:fs/promises';
import { dirname, extname, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const projectRoot = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const types = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.txt': 'text/plain; charset=utf-8',
  '.md': 'text/plain; charset=utf-8', '.csv': 'text/csv; charset=utf-8',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.ico': 'image/x-icon',
  '.woff': 'font/woff', '.woff2': 'font/woff2', '.otf': 'font/otf',
  '.ttf': 'font/ttf', '.pdf': 'application/pdf', '.zip': 'application/zip',
};

export function normalizeBasePath(value = '/') {
  if (!value.startsWith('/') || value.includes('..') || /[?#\\\s]/.test(value)) throw new Error('BASE_PATH must be an absolute URL path such as / or /accounts/fm/.');
  return value === '/' ? '/' : value.replace(/\/+$/, '') + '/';
}

export async function createStaticServer({ directory, basePath = '/' }) {
  const root = await realpath(directory);
  const prefix = normalizeBasePath(basePath);
  if (!(await stat(resolve(root, 'index.html'))).isFile()) throw new Error('Missing index.html. Run npm run build first.');
  return createServer(async (request, response) => {
    response.setHeader('X-Content-Type-Options', 'nosniff');
    response.setHeader('Referrer-Policy', 'no-referrer');
    response.setHeader('Cache-Control', 'no-store');
    response.setHeader('X-Robots-Tag', 'noindex, nofollow, noarchive');
    if (!['GET', 'HEAD'].includes(request.method)) {
      response.setHeader('Allow', 'GET, HEAD');
      response.writeHead(405); response.end('Method not allowed'); return;
    }
    try {
      const url = new URL(request.url, 'http://localhost');
      const path = decodeURIComponent(url.pathname);
      if (path.includes('\0') || path.includes('\\')) { response.writeHead(400); response.end('Invalid path'); return; }
      if (prefix !== '/' && path === prefix.slice(0, -1)) {
        response.writeHead(308, { Location: prefix + url.search }); response.end(); return;
      }
      if (!path.startsWith(prefix)) { response.writeHead(404); response.end('Not found'); return; }
      const local = path.slice(prefix.length);
      if (local.split('/').some(part => part.startsWith('.'))) { response.writeHead(404); response.end('Not found'); return; }
      const candidate = resolve(root, local || 'index.html');
      if (candidate !== root && !candidate.startsWith(root + sep)) { response.writeHead(404); response.end('Not found'); return; }
      const actual = await realpath(candidate);
      if (!actual.startsWith(root + sep)) { response.writeHead(404); response.end('Not found'); return; }
      const details = await stat(actual);
      if (!details.isFile()) { response.writeHead(404); response.end('Not found'); return; }
      response.writeHead(200, { 'Content-Type': types[extname(actual).toLowerCase()] || 'application/octet-stream', 'Content-Length': details.size });
      if (request.method === 'HEAD') { response.end(); return; }
      createReadStream(actual).on('error', () => response.destroy()).pipe(response);
    } catch (error) {
      response.writeHead(error instanceof URIError ? 400 : ['ENOENT', 'ENOTDIR'].includes(error.code) ? 404 : 500);
      response.end(error instanceof URIError ? 'Invalid path' : ['ENOENT', 'ENOTDIR'].includes(error.code) ? 'Not found' : 'Unable to serve file');
    }
  });
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const port = Number(process.env.PORT || 8080);
  if (!Number.isInteger(port) || port < 1 || port > 65535) throw new Error('PORT must be an integer between 1 and 65535.');
  const hostname = process.env.HOST || '127.0.0.1';
  const basePath = normalizeBasePath(process.env.BASE_PATH || '/');
  const directory = process.env.SITE_DIR ? resolve(process.env.SITE_DIR) : resolve(projectRoot, process.argv.includes('--source') ? 'public' : 'dist');
  const server = await createStaticServer({ directory, basePath });
  server.listen(port, hostname, () => console.log(`FM workspace: http://${hostname}:${port}${basePath}\nServing ${directory}\nLocal preview only; internal hosting must enforce authentication.`));
  for (const signal of ['SIGINT', 'SIGTERM']) process.on(signal, () => server.close(() => process.exit(0)));
}
