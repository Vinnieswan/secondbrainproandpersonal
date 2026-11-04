import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';
import { createApp } from './app.mjs';
import { validateConfig } from './auth.mjs';
import { createStore } from './store.mjs';

const root = fileURLToPath(new URL('../', import.meta.url));
const auth = validateConfig();
const snapshot = JSON.parse(readFileSync(resolve(root, 'data/dhl.json'), 'utf8'));
if (snapshot.contacts.length !== 123 || new Set(snapshot.contacts.map(person => person.id)).size !== 123) {
  throw new Error('The DHL snapshot must contain all 123 unique contacts');
}
const store = createStore(resolve(process.env.STATE_DIR || resolve(root, '.data'), 'activity.sqlite'));
const server = createApp({ snapshot, store, auth, distDir: resolve(root, 'dist'), evidenceDir: resolve(root, 'data/evidence') });
const port = Number(process.env.PORT || 3000);
const host = process.env.HOST || '0.0.0.0';
server.listen(port, host, () => console.log(`DHL contact map listening on ${host}:${port}`));
function stop() { server.close(() => { store.close(); process.exit(0); }); }
process.on('SIGTERM', stop);
process.on('SIGINT', stop);
