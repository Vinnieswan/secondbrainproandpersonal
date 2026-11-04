import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const state = mkdtempSync(join(tmpdir(),'dhl-browser-state-'));
const server=spawn(process.execPath,['server/index.mjs'],{stdio:'inherit',env:{...process.env,
  NODE_ENV:'test',HOST:'127.0.0.1',PORT:'4173',AUTH_MODE:'password',
  ACCESS_PASSWORD:'browser-tests-only-do-not-deploy',SESSION_SECRET:'browser-tests-only-session-secret-not-for-deployment',
  PUBLIC_ORIGIN:'http://127.0.0.1:4173',COOKIE_SECURE:'false',STATE_DIR:state}});
function stop(){server.kill('SIGTERM');}
process.on('SIGINT',stop);process.on('SIGTERM',stop);
server.on('exit',code=>{rmSync(state,{recursive:true,force:true});process.exitCode=code||0;});
