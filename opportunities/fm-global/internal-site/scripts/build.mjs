import { cp, readdir, readFile, rm, stat, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { dirname, join, relative, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const source = join(root, 'public');
const destination = join(root, 'dist');

async function collect(directory) {
  const results = [];
  for (const item of await readdir(directory, { withFileTypes: true })) {
    if (item.name.startsWith('.')) throw new Error(`Hidden entry is not allowed in the public bundle: ${item.name}`);
    const location = join(directory, item.name);
    if (item.isSymbolicLink()) throw new Error(`Symlinks are not allowed in the public bundle: ${location}`);
    if (item.isDirectory()) results.push(...await collect(location));
    else if (item.isFile()) results.push(location);
    else throw new Error(`Unsupported entry in public bundle: ${location}`);
  }
  return results;
}

const files = await collect(source);
for (const required of ['index.html', 'app.js', 'styles.css', 'data/account.json', 'data/stakeholders.json', 'data/sources.json', 'data/activity.json', 'data/documents.json']) {
  if (!(await stat(join(source, required))).isFile()) throw new Error(`Missing required file: ${required}`);
}
for (const file of files.filter(file => file.endsWith('.json'))) {
  try { JSON.parse(await readFile(file, 'utf8')); }
  catch (error) { throw new Error(`Invalid JSON: ${relative(source, file)} (${error.message})`); }
}

const documents = JSON.parse(await readFile(join(source, 'data/documents.json'), 'utf8'));
if (!Array.isArray(documents)) throw new Error('data/documents.json must be an array.');
for (const document of documents) {
  if (typeof document.path !== 'string' || /^(?:[a-z]+:|\/|\\)/i.test(document.path)) throw new Error(`Document must have a relative local path: ${document.id}`);
  const target = resolve(source, document.path);
  if (!target.startsWith(source + sep) || !(await stat(target)).isFile()) throw new Error(`Document not found inside public: ${document.path}`);
}

// The destination is a fixed child of this project, never a caller-supplied path.
await rm(destination, { recursive: true, force: true });
await cp(source, destination, { recursive: true, force: false, errorOnExist: true });
const manifest = [];
for (const file of files.sort()) {
  const bytes = await readFile(file);
  manifest.push({ path: relative(source, file).split(sep).join('/'), bytes: bytes.length, sha256: createHash('sha256').update(bytes).digest('hex') });
}
await writeFile(join(destination, 'BUILD_INFO.json'), JSON.stringify({
  application: 'FM account workspace',
  builtAt: new Date().toISOString(),
  mode: 'static snapshot',
  authentication: 'Provided by the internal hosting platform for every route and asset',
  files: manifest,
}, null, 2) + '\n');
console.log(`Built ${manifest.length} files into dist/. No runtime dependencies or external asset downloads.`);
