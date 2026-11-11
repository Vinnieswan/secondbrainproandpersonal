import fs from 'node:fs/promises';
import path from 'node:path';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';

// Sole authoring entry point. Caller runs the operation-started marker exactly once.
const root = '/tmp/fm-hunt-2026-11-11';
const input = process.argv[2] || path.join(root, 'final-50.json');
const outputDir = path.join(root, 'outputs', 'fm-2026-11-11');
const outputFile = path.join(outputDir, 'FM-Global-50-Contacts.xlsx');

const flatten = (value) => {
  if (value == null) return '';
  if (Array.isArray(value)) return value.map(flatten).filter(Boolean).join('\n\n');
  if (typeof value === 'object') {
    if (value.text || value.fact || value.description || value.evidence) return flatten(value.text || value.fact || value.description || value.evidence);
    return Object.entries(value).filter(([, v]) => v != null && v !== '').map(([k, v]) => `${k}: ${flatten(v)}`).join('\n');
  }
  return String(value);
};

function columnName(index) {
  let label = '';
  for (let n = index + 1; n; n = Math.floor((n - 1) / 26)) label = String.fromCharCode(65 + ((n - 1) % 26)) + label;
  return label;
}

function safeText(value) {
  const text = flatten(value);
  return text.startsWith('=') ? `'${text}` : text;
}

function sourcesOf(row) {
  let raw = row.source_urls ?? row.sources ?? row.source_url ?? row.source ?? [];
  if (!Array.isArray(raw)) raw = [raw];
  const links = raw.flatMap((source) => {
    if (typeof source === 'string') {
      const urls = source.match(/https?:\/\/[^\s<>"\]]+/g) || [];
      return urls.map((url) => ({ url: url.replace(/[),.;]+$/, ''), title: source === url ? '' : source, date: '' }));
    }
    if (!source || typeof source !== 'object') return [];
    return [{ url: source.url || source.source_url || source.link || '', title: source.title || source.name || source.label || '', date: source.date || source.published_at || source.source_date || '' }];
  }).filter((source) => /^https?:\/\//.test(source.url));
  return [...new Map(links.map((source) => [source.url, source])).values()];
}

function evidenceOf(row) {
  const main = row.research_note ?? row.individual_evidence ?? row.research ?? row.evidence ?? row.facts ?? '';
  const background = row.professional_background ?? row.background ?? '';
  const text = flatten(main);
  return [text, background && !text.includes(flatten(background)) ? `Professional background\n${flatten(background)}` : ''].filter(Boolean).join('\n\n');
}

// Dataset-specific authoring routine is appended once the final schema is ready.

if (process.argv.includes('--api-help')) {
  const workbook = Workbook.create();
  console.log(workbook.help('fx.HYPERLINK', { include: 'index,examples,notes', maxChars: 3000 }).ndjson);
  process.exit(0);
}

const payload = JSON.parse(await fs.readFile(input, 'utf8'));
const prospects = Array.isArray(payload) ? payload : payload.prospects;
const audit = JSON.parse(await fs.readFile(path.join(root, 'audit.json'), 'utf8'));
const summary = JSON.parse(await fs.readFile(path.join(root, 'summary.json'), 'utf8'));
if (!Array.isArray(prospects) || prospects.length !== 50) throw new Error('Expected exactly 50 prospects.');
if (new Set(prospects.map(r => r.name.toLowerCase())).size !== 50) throw new Error('Duplicate names in final dataset.');
for (const r of prospects) {
  for (const field of ['name', 'title', 'research_note', 'atlas_hypothesis', 'discovery_question']) if (!r[field]) throw new Error(`${r.name}: missing ${field}`);
  if (!sourcesOf(r).length) throw new Error(`${r.name}: missing source URL`);
}
await fs.mkdir(outputDir, { recursive: true });
const workbook = Workbook.create();
const palette = { ink: '#142A3B', muted: '#526579', navy: '#193B52', teal: '#087E7B', paleTeal: '#E5F4EF', amber: '#FFF0D1', line: '#D7E1E7', blue: '#165FA5', white: '#FFFFFF' };
const prospectColumns = [
  ['Rank', 7], ['Contact', 25], ['Current role', 42], ['Lane', 25], ['Priority', 22],
  ['Evidence level', 19], ['Individual research — sourced facts', 92], ['Atlas hypothesis — unconfirmed', 76],
  ['Discovery question', 70], ['Nooks status', 55], ['Existing work email', 37],
  ['Confidence', 54], ['Caveat / qualification', 88], ['LinkedIn', 48],
  ['Evidence source 1', 48], ['Evidence source 2', 48], ['Evidence source 3', 48], ['Evidence source 4', 48], ['Evidence source 5', 48],
  ['Source provenance', 49], ['Source dates / recency', 68], ['Research checked', 16],
  ['Current role check', 66], ['Research depth', 70], ['CRM contact', 48]
];
const prospectRows = prospects.map(r => {
  const s = sourcesOf(r);
  return [
    r.rank, r.name, r.title, r.lane, r.priority, r.evidence_tag,
    r.research_note, r.atlas_hypothesis, r.discovery_question, r.nooks_status,
    r.existing_work_email, r.confidence, r.caveat, r.linkedin_url || 'Unresolved',
    ...Array.from({length:5}, (_, i) => s[i]?.url || ''),
    r.source_label || r.source, r.source_date, new Date((r.research_date || r.retrieved_at || '2026-11-11').slice(0,10) + 'T12:00:00Z'),
    r.current_role_check, r.research_depth, r.crm_url
  ].map(v => v instanceof Date || typeof v === 'number' ? v : safeText(v));
});
const auditColumns = [
  ['Candidate', 26], ['Current / last reported role', 46], ['Selection / exclusion decision', 56],
  ['Rank if selected', 10], ['Evidence level', 20], ['Research / exclusion evidence', 100],
  ['Confidence / qualification', 90], ['Nooks status', 56], ['LinkedIn', 48],
  ['Evidence source 1', 48], ['Evidence source 2', 48], ['Evidence source 3', 48], ['Evidence source 4', 48], ['Evidence source 5', 48],
  ['Source dates / provenance', 78], ['Current role check', 66], ['Atlas hypothesis — unconfirmed', 76]
];
const auditRows = audit.map(r => {
  const s = sourcesOf(r);
  const evidence = r.research_note || r.reason || evidenceOf(r) || r.research_depth || 'No full individual work-evidence research retained for this bench candidate.';
  return [
    r.name, r.title || r.old_title || '', r.status || r.exclusion_reason || '', r.rank || '',
    r.evidence_tag || '', evidence,
    [r.confidence || r.current_employer_confidence, r.caveat].filter(Boolean).join('\n\n'),
    r.nooks_status || '', r.linkedin_url || '', ...Array.from({length:5}, (_, i) => s[i]?.url || ''),
    [r.source_label || r.source, r.source_date || r.retrieved_at].filter(Boolean).join('\n\n'),
    r.current_role_check || '', r.atlas_hypothesis || r.relevance_hypothesis || ''
  ].map(v => typeof v === 'number' ? v : safeText(v));
});

function estimateHeight(row, cols) {
  let max = 2;
  row.forEach((cell, i) => {
    if (cell instanceof Date) return;
    const chars = Math.max(6, Math.floor(cols[i][1] * 1.06));
    const lines = flatten(cell).split('\n').reduce((sum, part) => sum + Math.max(1, Math.ceil(part.length / chars)), 0);
    max = Math.max(max, lines);
  });
  return Math.max(58, Math.min(380, max * 14 + 14));
}

function makeSheet(name, title, subtitle, legend, columns, rows, tableName) {
  const sheet = workbook.worksheets.add(name);
  const lastCol = columnName(columns.length - 1);
  const lastRow = rows.length + 6;
  sheet.showGridLines = false;
  sheet.tabColor = name === 'Prospects' ? palette.teal : palette.navy;
  const all = sheet.getRange(`A1:${lastCol}${lastRow}`);
  all.format.font = { name: 'Arial', size: 10, color: palette.ink };
  all.format.verticalAlignment = 'top';
  sheet.getRange('A1:A1').format.rowHeight = 10;
  sheet.getRange('A2').values = [[title]];
  sheet.getRange('A2').format.font = { name: 'Arial', size: 16, bold: true, color: palette.navy };
  sheet.getRange('A2:A2').format.rowHeight = 26;
  sheet.getRange('A3').values = [[subtitle]];
  sheet.getRange('A3').format.font = { name: 'Arial', size: 10, color: palette.muted };
  sheet.getRange('A3:A3').format.rowHeight = 23;
  sheet.getRange('A4').values = [[legend]];
  sheet.getRange('A4').format.font = { name: 'Arial', size: 10, color: palette.muted };
  sheet.getRange('A4:A4').format.rowHeight = 22;
  sheet.getRange(`A4:${lastCol}4`).format.borders = { bottom: { style: 'thin', color: palette.line } };
  sheet.getRange('A5:A5').format.rowHeight = 8;
  sheet.getRange(`A6:${lastCol}6`).values = [columns.map(([header]) => header)];
  sheet.getRange(`A7:${lastCol}${lastRow}`).values = rows;
  const table = sheet.tables.add(`A6:${lastCol}${lastRow}`, true, tableName);
  table.showFilterButton = true;
  sheet.getRange(`A6:${lastCol}6`).format = {
    fill: palette.navy,
    font: { name: 'Arial', size: 10, color: palette.white, bold: true },
    wrapText: true,
    verticalAlignment: 'center',
    horizontalAlignment: 'center',
    rowHeight: 32
  };
  sheet.getRange(`A7:${lastCol}${lastRow}`).format.wrapText = true;
  sheet.getRange(`A7:${lastCol}${lastRow}`).format.fill = palette.white;
  columns.forEach(([, width], i) => sheet.getRange(`${columnName(i)}1:${columnName(i)}${lastRow}`).format.columnWidth = width);
  rows.forEach((row, i) => {
    const r = i + 7;
    sheet.getRange(`A${r}:${lastCol}${r}`).format.rowHeight = estimateHeight(row, columns);
    if (i % 2 === 1) sheet.getRange(`A${r}:${lastCol}${r}`).format.fill = '#F5F8FA';
    sheet.getRange(`A${r}:${lastCol}${r}`).format.borders = { bottom: {style:'thin', color:'#E6ECEF'} };
  });
  sheet.freezePanes.freezeRows(6);
  sheet.freezePanes.freezeColumns(3);
  return sheet;
}

const evidenceSummary = Object.entries(summary.evidence).map(([k,v]) => `${v} ${k}`).join(' · ');
const pSheet = makeSheet(
  'Prospects', 'FM | 50 contacts for Atlas & document agents',
  `Researched 11 Nov 2026 · ${summary.lanes['Claims support / product'] + summary.lanes['Claims / operations']} claims / product · ${summary.lanes['AI / technology']} AI / technology · ${summary.lanes['Engineering / underwriting sponsor']} engineering / underwriting sponsors`,
  `${evidenceSummary} · Facts, inferred discovery angles and caveats are separate columns.`,
  prospectColumns, prospectRows, 'FMProspects'
);
pSheet.getRange('A7:A56').setNumberFormat('0');
pSheet.getRange('V7:V56').setNumberFormat('yyyy-mm-dd');
pSheet.getRange('B7:B56').format.font = { name: 'Arial', size: 10, bold: true, color: palette.ink };
prospects.forEach((row, i) => {
  const r = i + 7;
  pSheet.getRange(`F${r}`).format.fill = row.evidence_tag === 'sourced' ? palette.paleTeal : palette.amber;
  if (row.priority === 'Start here') {
    pSheet.getRange(`E${r}`).format.fill = palette.paleTeal;
    pSheet.getRange(`E${r}`).format.font = { name: 'Arial', size: 10, bold: true, color: palette.teal };
  }
  if (/ACTIVE|bounce/i.test(row.nooks_status || '')) pSheet.getRange(`J${r}`).format.fill = palette.amber;
});
const aSheet = makeSheet(
  'Audit', 'FM | candidate selection audit',
  `${audit.length} candidate records · Selected 50, additional bench, duplicates and exclusions · Research snapshot 11 Nov 2026`,
  'Filter the decision column to review exclusions. Bench records do not imply completed individual research.',
  auditColumns, auditRows, 'FMCandidateAudit'
);
aSheet.getRange(`B7:B${audit.length + 6}`).format.font = { name: 'Arial', size: 10, color: palette.ink };
aSheet.getRange(`D7:D${audit.length + 6}`).setNumberFormat('0');
audit.forEach((row, i) => {
  const r = i + 7;
  if (/^Exclude/.test(row.status || '')) aSheet.getRange(`C${r}`).format.fill = '#FBE4E1';
  else if (row.status === 'Selected 50') aSheet.getRange(`C${r}`).format.fill = palette.paleTeal;
});

let hyperlinkCount = 0;
function linkColumns(sheet, rows, indices) {
  for (const index of indices) {
    const col = columnName(index);
    rows.forEach((row, i) => {
      const url = row[index];
      if (typeof url !== 'string' || !/^https?:\/\//.test(url)) return;
      const quoted = url.replace(/"/g, '""');
      const range = sheet.getRange(`${col}${i + 7}`);
      range.formulas = [[`=IFERROR(HYPERLINK("${quoted}","${quoted}"),"${quoted}")`]];
      range.format.font = { name: 'Arial', size: 10, color: palette.blue };
      hyperlinkCount++;
    });
  }
}
linkColumns(pSheet, prospectRows, [13,14,15,16,17,18,24]);
linkColumns(aSheet, auditRows, [8,9,10,11,12,13]);

workbook.recalculate();
const actualProspects = pSheet.getRange('A7:Y56').values;
for (let i = 0; i < prospects.length; i++) {
  if (actualProspects[i][1] !== prospects[i].name || actualProspects[i][6] !== prospects[i].research_note || actualProspects[i][7] !== prospects[i].atlas_hypothesis || actualProspects[i][8] !== prospects[i].discovery_question) throw new Error(`Prospect content mismatch at row ${i + 7}`);
  for (const j of [13,14,15,16,17,18,24]) {
    const expected = prospectRows[i][j];
    if (typeof expected === 'string' && /^https?:/.test(expected) && actualProspects[i][j] !== expected) throw new Error(`Citation display mismatch at ${columnName(j)}${i + 7}: ${actualProspects[i][j]}`);
  }
}
const inspections = {};
inspections.contentCheck = 'All 50 names, complete research notes, hypotheses, questions and prospect citation displays exactly match the final dataset.';
for (const name of ['Prospects', 'Audit']) {
  inspections[name] = (await workbook.inspect({kind:'table',range:`${name}!A6:H10`,include:'values,formulas',tableMaxRows:5,tableMaxCols:8,tableMaxCellChars:100,maxChars:4500})).ndjson;
}
inspections.errors = (await workbook.inspect({
  kind: 'match', searchTerm: '#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!|not implemented',
  options: { useRegex: true, maxResults: 100 }, summary: 'Final formula error scan'
})).ndjson;
await fs.writeFile(path.join(outputDir, 'inspection.json'), JSON.stringify(inspections, null, 2));
console.log(JSON.stringify({prospects:prospects.length, audit:audit.length, hyperlinks:hyperlinkCount, errorScan:inspections.errors}));
const previews = [
  ['Prospects', 'A1:F10', 'prospects-overview.png'],
  ['Prospects', 'F6:I10', 'prospects-research.png'],
  ['Prospects', 'J6:M10', 'prospects-status-caveats.png'],
  ['Prospects', 'N6:P9', 'prospects-citations.png'],
  ['Audit', 'A1:F10', 'audit-overview.png'],
  ['Audit', `A${Math.max(6,audit.length + 2)}:G${audit.length + 6}`, 'audit-exclusions.png']
];
for (const [sheetName, range, file] of previews) {
  const blob = await workbook.render({sheetName,range,scale:1,format:'png'});
  await fs.writeFile(path.join(outputDir,file),new Uint8Array(await blob.arrayBuffer()));
}
if (!process.argv.includes('--preview-only')) {
  const exported = await SpreadsheetFile.exportXlsx(workbook);
  await exported.save(path.join(root, 'fm-global-50-contacts.xlsx'));
  console.log(JSON.stringify({output:path.join(root, 'fm-global-50-contacts.xlsx')}));
}
