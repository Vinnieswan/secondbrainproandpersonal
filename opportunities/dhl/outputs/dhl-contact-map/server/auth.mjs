import { createHash, createHmac, randomBytes, timingSafeEqual } from 'node:crypto';

const digest = value => createHash('sha256').update(value).digest();
export function equalSecret(a, b) { return timingSafeEqual(digest(String(a)), digest(String(b))); }
const COOKIE = 'dhl_session';
export const SESSION_SECONDS = 60 * 60 * 24 * 7;

export function validateConfig(env = process.env) {
  const mode = env.AUTH_MODE || 'password';
  if (!['password', 'proxy', 'development'].includes(mode)) throw new Error('Unsupported AUTH_MODE');
  if (mode === 'development' && (env.NODE_ENV === 'production' || !['127.0.0.1', 'localhost'].includes(env.HOST))) {
    throw new Error('Development access is permitted only on a loopback host outside production');
  }
  if (mode === 'password' && ((env.ACCESS_PASSWORD || '').length < 16 || (env.SESSION_SECRET || '').length < 32)) {
    throw new Error('Password access requires ACCESS_PASSWORD (16+ characters) and SESSION_SECRET (32+ characters)');
  }
  if (mode === 'proxy' && ((env.PROXY_SHARED_SECRET || '').length < 32 || !env.ALLOWED_USERS)) {
    throw new Error('Proxy access requires PROXY_SHARED_SECRET (32+ characters) and ALLOWED_USERS');
  }
  if (mode !== 'development') {
    const origin = new URL(env.PUBLIC_ORIGIN || '');
    if (env.NODE_ENV === 'production' && origin.protocol !== 'https:') throw new Error('Production requires an HTTPS PUBLIC_ORIGIN');
    if (origin.origin !== env.PUBLIC_ORIGIN) throw new Error('PUBLIC_ORIGIN must be an origin without a trailing slash or path');
    if (env.NODE_ENV === 'production' && env.COOKIE_SECURE === 'false') throw new Error('Production cookies must be secure');
  }
  return {
    mode, password: env.ACCESS_PASSWORD || '', sessionSecret: env.SESSION_SECRET || '',
    proxySecret: env.PROXY_SHARED_SECRET || '',
    allowedUsers: (env.ALLOWED_USERS || '').split(',').map(x => x.trim().toLowerCase()).filter(Boolean),
    publicOrigin: env.PUBLIC_ORIGIN || 'http://127.0.0.1:5173',
    secureCookie: env.COOKIE_SECURE !== 'false',
  };
}

export function issueCookie(config) {
  const value = Buffer.from(JSON.stringify({ actor: 'James / SDR workspace', expires: Date.now()+SESSION_SECONDS*1000,
    nonce: randomBytes(16).toString('hex') })).toString('base64url');
  const signature = createHmac('sha256', config.sessionSecret).update(value).digest('base64url');
  return `${COOKIE}=${value}.${signature}; HttpOnly; SameSite=Strict; Path=/; Max-Age=${SESSION_SECONDS}${config.secureCookie ? '; Secure' : ''}`;
}

export function clearCookie(config) {
  return `${COOKIE}=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0${config.secureCookie ? '; Secure' : ''}`;
}

export function identify(request, config) {
  if (config.mode === 'development') return 'James / local development';
  if (config.mode === 'proxy') {
    const user = String(request.headers['x-forwarded-user'] || '').toLowerCase();
    if (equalSecret(request.headers['x-internal-auth-secret'] || '', config.proxySecret) && config.allowedUsers.includes(user)) return user;
    return null;
  }
  const cookie = String(request.headers.cookie || '').split(';').map(x => x.trim()).find(x => x.startsWith(`${COOKIE}=`));
  if (!cookie) return null;
  const [value, signature] = cookie.slice(COOKIE.length+1).split('.');
  if (!value || !signature || !equalSecret(createHmac('sha256', config.sessionSecret).update(value).digest('base64url'), signature)) return null;
  try {
    const payload = JSON.parse(Buffer.from(value, 'base64url').toString());
    return payload.expires > Date.now() && typeof payload.actor === 'string' ? payload.actor : null;
  } catch { return null; }
}

export function verifyOrigin(request, config) {
  return request.headers.origin === config.publicOrigin && request.headers['sec-fetch-site'] !== 'cross-site';
}
