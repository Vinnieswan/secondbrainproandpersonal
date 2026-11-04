import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { resolve, extname, sep } from 'node:path';
import { identify, issueCookie, clearCookie, equalSecret, verifyOrigin } from './auth.mjs';

const statuses = new Set(['not_started', 'planned', 'contacted', 'follow_up', 'not_relevant']);
const mime = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.woff': 'font/woff' };

async function readBody(request) {
  if (!String(request.headers['content-type']).startsWith('application/json')) {
    throw Object.assign(new Error('Use a JSON request body'), { status: 415 });
  }
  let raw = '';
  for await (const chunk of request) {
    raw += chunk;
    if (Buffer.byteLength(raw) > 24_000) throw Object.assign(new Error('Request is too large'), { status: 413 });
  }
  try { return JSON.parse(raw); } catch { throw Object.assign(new Error('Invalid JSON'), { status: 400 }); }
}

export function validateActivity(value) {
  if (!value || typeof value !== 'object' || !statuses.has(value.status) || typeof value.pinned !== 'boolean' ||
      typeof value.notes !== 'string' || value.notes.length > 10_000 || typeof value.nextCall !== 'string' ||
      !Number.isSafeInteger(value.version) || value.version < 0) {
    throw Object.assign(new Error('Invalid contact activity'), { status: 400 });
  }
  if (value.nextCall) {
    const match = /^\d{4}-\d{2}-\d{2}$/.test(value.nextCall);
    const date = new Date(value.nextCall + 'T12:00:00Z');
    if (!match || !Number.isFinite(date.getTime()) || date.toISOString().slice(0,10) !== value.nextCall) {
      throw Object.assign(new Error('Use a valid follow-up date'), { status: 400 });
    }
  }
  return { status: value.status, pinned: value.pinned, notes: value.notes, nextCall: value.nextCall, version: value.version };
}

export function createApp({ snapshot, store, auth, distDir, evidenceDir }) {
  const contactIds = new Set(snapshot.contacts.map(contact => contact.id));
  const evidenceFiles = new Set(snapshot.screenshots.map(shot => shot.file));
  const loginAttempts = new Map();
  return createServer(async (request, response) => {
    response.setHeader('X-Content-Type-Options', 'nosniff');
    response.setHeader('Referrer-Policy', 'no-referrer');
    response.setHeader('X-Frame-Options', 'SAMEORIGIN');
    response.setHeader('Permissions-Policy', 'camera=(), microphone=(), geolocation=()');
    response.setHeader('Cache-Control', 'no-store');
    response.setHeader('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'self'; base-uri 'none'; form-action 'self'; object-src 'none'");
    const json = (status, body) => {
      response.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8' });
      response.end(JSON.stringify(body));
    };
    try {
      const url = new URL(request.url, 'http://local');
      const path = url.pathname;
      if (path === '/healthz' && request.method === 'GET') return json(200, { status: 'ok' });
      if (['POST', 'PUT', 'PATCH', 'DELETE'].includes(request.method) && !verifyOrigin(request, auth)) {
        return json(403, { error: 'This change must come from the workspace origin.' });
      }
      if (path === '/api/login' && request.method === 'POST' && auth.mode === 'password') {
        const ip = request.socket.remoteAddress || 'unknown';
        const now = Date.now();
        for (const [key, value] of loginAttempts) if (now > value.until) loginAttempts.delete(key);
        const attempt = loginAttempts.get(ip) || { count: 0, until: now+10*60_000 };
        if (attempt.count >= 8) { response.setHeader('Retry-After', '600'); return json(429, { error: 'Too many attempts. Try again in ten minutes.' }); }
        const body = await readBody(request);
        if (typeof body?.password !== 'string' || !equalSecret(body.password, auth.password)) {
          attempt.count++;
          loginAttempts.set(ip, attempt);
          return json(401, { error: 'That password was not accepted.' });
        }
        loginAttempts.delete(ip);
        response.setHeader('Set-Cookie', issueCookie(auth));
        return json(200, { ok: true });
      }
      if (path === '/api/logout' && request.method === 'POST') {
        response.setHeader('Set-Cookie', clearCookie(auth));
        return json(200, { ok: true });
      }
      const actor = identify(request, auth);
      if (path === '/api/session' && request.method === 'GET') {
        return json(actor ? 200 : 401, { authenticated: Boolean(actor), actor, mode: auth.mode });
      }
      if (path.startsWith('/api/')) {
        if (!actor) return json(401, { error: 'Sign in to open this workspace.' });
        if (path === '/api/snapshot' && request.method === 'GET') return json(200, snapshot);
        if (path === '/api/activity' && request.method === 'GET') return json(200, store.all());
        if (path.startsWith('/api/activity/') && request.method === 'PUT') {
          const id = decodeURIComponent(path.slice('/api/activity/'.length));
          if (!contactIds.has(id)) return json(404, { error: 'Contact not found.' });
          const value = validateActivity(await readBody(request));
          const person = snapshot.contacts.find(contact => contact.id === id);
          if (person.affiliation === 'former' && (value.pinned || ['planned', 'follow_up'].includes(value.status))) {
            return json(400, { error: 'This person has newer employer evidence. Keep them out of the DHL call list.' });
          }
          return json(200, store.save(id, value, actor));
        }
        if (path.startsWith('/api/evidence/') && request.method === 'GET') {
          const filename = path.slice('/api/evidence/'.length);
          if (!evidenceFiles.has(filename)) return json(404, { error: 'Evidence not found.' });
          response.writeHead(200, { 'Content-Type': 'image/png' });
          return response.end(readFileSync(resolve(evidenceDir, filename)));
        }
        return json(404, { error: 'Not found.' });
      }
      if (!['GET', 'HEAD'].includes(request.method)) return json(405, { error: 'Method not allowed.' });
      const root = resolve(distDir);
      const file = resolve(root, '.' + decodeURIComponent(path));
      if (file !== root && !file.startsWith(root+sep)) return json(404, { error: 'Not found.' });
      let contents, extension;
      try {
        extension = extname(file);
        if (!mime[extension]) throw new Error('SPA route');
        contents = readFileSync(file);
      } catch {
        if (extname(path)) return json(404, { error: 'Not found.' });
        extension = '.html';
        contents = readFileSync(resolve(root, 'index.html'));
      }
      response.writeHead(200, { 'Content-Type': mime[extension],
        'Cache-Control': path.startsWith('/assets/') ? 'public, max-age=31536000, immutable' : 'no-store' });
      response.end(request.method === 'HEAD' ? undefined : contents);
    } catch (error) {
      const status = error.status || 500;
      if (status === 500) console.error('Request failed:', error.code || error.name);
      if (!response.headersSent) json(status, { error: status === 500 ? 'The workspace could not complete this request. Please retry.' : error.message });
      else response.end();
    }
  });
}
