import { spawn } from 'node:child_process';

const env = { ...process.env, NODE_ENV: 'development', HOST: '127.0.0.1', AUTH_MODE: 'development', PORT: '3001',
  PUBLIC_ORIGIN: 'http://127.0.0.1:5173', COOKIE_SECURE: 'false' };
const children = [spawn(process.execPath, ['server/index.mjs'], { env, stdio: 'inherit' }),
  spawn(process.execPath, ['node_modules/vite/bin/vite.js'], { env, stdio: 'inherit' })];
function stop() { for (const child of children) child.kill('SIGTERM'); }
process.on('SIGINT', stop);
process.on('SIGTERM', stop);
for (const child of children) child.on('exit', code => { stop(); process.exitCode = code || 0; });
