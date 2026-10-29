import http from 'node:http';
import { readFile, realpath, stat } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('./public/', import.meta.url));
const mime = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.md': 'text/plain; charset=utf-8', '.csv': 'text/csv; charset=utf-8',
  '.tsv': 'text/tab-separated-values; charset=utf-8', '.woff2': 'font/woff2',
  '.svg': 'image/svg+xml', '.png': 'image/png',
  '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
};

export function createServer({ basePath = process.env.BASE_PATH || '' } = {}) {
  const base = basePath === '/' ? '' : '/' + basePath.split('/').filter(Boolean).join('/');
  const prefix = base === '/' ? '' : base;
  return http.createServer(async (req, res) => {
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('Referrer-Policy', 'no-referrer');
    res.setHeader('Cache-Control', 'private, no-cache');
    if (!['GET', 'HEAD'].includes(req.method)) {
      res.writeHead(405, { Allow: 'GET, HEAD' }).end(); return;
    }
    let requested;
    try { requested = decodeURIComponent(new URL(req.url, 'http://localhost').pathname); }
    catch { res.writeHead(400).end('Invalid URL'); return; }
    if (prefix && requested === prefix) {
      res.writeHead(308, { Location: prefix + '/' }).end(); return;
    }
    if (!requested.startsWith(prefix + '/') || requested.includes('\0') || requested.includes('\\')) {
      res.writeHead(404).end('Not found'); return;
    }
    const relative = requested.slice(prefix.length + 1) || 'index.html';
    if (relative.split('/').some(part => part.startsWith('.'))) {
      res.writeHead(404).end('Not found'); return;
    }
    try {
      const filename = await realpath(path.resolve(root, relative));
      if (!filename.startsWith(root) || !(await stat(filename)).isFile()) {
        res.writeHead(404).end('Not found'); return;
      }
      const body = await readFile(filename);
      res.writeHead(200, { 'Content-Type': mime[path.extname(filename)] || 'application/octet-stream', 'Content-Length': body.length });
      res.end(req.method === 'HEAD' ? undefined : body);
    } catch { res.writeHead(404).end('Not found'); }
  });
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const port = Number(process.env.PORT || 3000);
  const host = process.env.HOST || '127.0.0.1';
  createServer().listen(port, host, () => console.log(`Marsh workspace: http://${host}:${port}${process.env.BASE_PATH || ''}/`));
}
