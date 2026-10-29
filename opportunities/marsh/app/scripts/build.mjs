import { readFile, writeFile, readdir, mkdir, copyFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import { Marked } from 'marked';

const root = fileURLToPath(new URL('../', import.meta.url));
const filesRoot = path.join(root, 'public/files');
const manifest = JSON.parse(await readFile(path.join(root, 'manifest.json'), 'utf8'));
const esc = value => String(value).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const encodePath = value => value.split('/').map(encodeURIComponent).join('/');
const slug = value => value.toLowerCase().replace(/<[^>]*>/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

export function parseCSV(text) {
  const rows = []; let row = [], cell = '', quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (c === '"') {
      if (quoted && text[i + 1] === '"') { cell += '"'; i++; }
      else quoted = !quoted;
    } else if (c === ',' && !quoted) { row.push(cell); cell = ''; }
    else if ((c === '\n' || c === '\r') && !quoted) {
      if (c === '\r' && text[i + 1] === '\n') i++;
      row.push(cell); if (row.some(Boolean)) rows.push(row); row = []; cell = '';
    } else cell += c;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  const [headers, ...values] = rows;
  return values.map(cells => Object.fromEntries(headers.map((key, i) => [key.replace(/^\uFEFF/, ''), cells[i] || ''])));
}

const relativeFiles = [];
async function walk(dir, prefix = '') {
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const rel = prefix + entry.name;
    if (entry.isDirectory()) await walk(path.join(dir, entry.name), rel + '/');
    else if (entry.isFile()) relativeFiles.push(rel);
  }
}
await walk(filesRoot);
const known = new Set(relativeFiles);
const docPaths = new Set(manifest.documents.map(d => d.path));
const unresolved = [];
const documents = [];
for (const document of manifest.documents) {
  const markdown = await readFile(path.join(filesRoot, document.path), 'utf8');
  const headings = [];
  const usedIds = new Map();
  const renderer = {
    html({ text }) { return esc(text); },
    image({ text }) { return esc(text); },
    heading({ tokens, depth }) {
      const text = this.parser.parseInline(tokens);
      const key = slug(text); const count = usedIds.get(key) || 0; usedIds.set(key, count + 1);
      const id = key + (count ? '-' + count : '');
      if (depth === 1) return '';
      if (depth === 2) headings.push({ id, text: text.replace(/<[^>]*>/g, '') });
      return `<h${depth} id="${id}">${text}</h${depth}>`;
    },
    link({ href, tokens }) {
      const label = this.parser.parseInline(tokens);
      if (/^(https?:|mailto:)/i.test(href)) return `<a href="${esc(href)}" target="_blank" rel="noopener noreferrer">${label}</a>`;
      if (/^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith('//')) return label;
      let decoded;
      try { decoded = decodeURIComponent(href); } catch { return label; }
      const [raw, fragment] = decoded.split('#');
      let resolved;
      const oldRoot = '/workspace/reducto-sales-project/accounts/marsh/';
      if (raw.startsWith(oldRoot)) resolved = raw.slice(oldRoot.length);
      else if (!raw) resolved = document.path;
      else resolved = path.posix.normalize(path.posix.join(path.posix.dirname(document.path), raw));
      if (docPaths.has(resolved)) return `<a href="#doc=${encodeURIComponent(resolved)}${fragment ? '&anchor=' + encodeURIComponent(fragment) : ''}">${label}</a>`;
      if (known.has(resolved)) return `<a href="files/${encodePath(resolved)}" target="_blank" rel="noopener noreferrer">${label}</a>`;
      unresolved.push({ document: document.path, href });
      return `<span title="Referenced source is not part of this snapshot">${label}</span>`;
    },
  };
  const html = new Marked({ gfm: true, renderer }).parse(markdown);
  documents.push({ ...document, html, text: markdown, headings, download: 'files/' + encodePath(document.path) });
}
const contacts = parseCSV(await readFile(path.join(filesRoot, 'research/imports/2026-10-26_marsh_contacts_enriched.csv'), 'utf8'));
const hypotheses = documents.find(d => d.path === 'hypotheses.md').text;
const hypothesis = hypotheses.match(/\*\*Account hypothesis[^\n]+?\*\*\s*([^\n]+)/)?.[1] || '';
const data = {
  ...manifest, documents, contacts, hypothesis,
  files: relativeFiles.map(file => ({ name: path.posix.basename(file), path: file, url: 'files/' + encodePath(file) })),
};
await writeFile(path.join(root, 'public/workspace.js'), 'window.MARSH_WORKSPACE = ' + JSON.stringify(data).replace(/</g, '\\u003c') + ';\n');
await mkdir(path.join(root, 'public/fonts'), { recursive: true });
for (const weight of [400, 500, 600]) {
  const name = `geist-latin-${weight}-normal.woff2`;
  await copyFile(path.join(root, 'node_modules/@fontsource/geist/files', name), path.join(root, 'public/fonts', name));
}
await copyFile(path.join(root, 'node_modules/@fontsource/geist/LICENSE'), path.join(root, 'public/fonts/LICENSE.txt'));
await writeFile(path.join(root, 'content-manifest.json'), JSON.stringify({ source: manifest.source, packagedDate: manifest.packagedDate, documentCount: documents.length, contactCount: contacts.length, originalFiles: relativeFiles, omittedUnavailableLinks: unresolved }, null, 2) + '\n');
console.log(`Built ${documents.length} documents, ${contacts.length} contacts, ${relativeFiles.length} original files.`);
