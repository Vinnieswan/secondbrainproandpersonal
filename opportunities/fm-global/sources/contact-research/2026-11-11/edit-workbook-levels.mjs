import fs from 'node:fs/promises';
import path from 'node:path';
import { Workbook, SpreadsheetFile, FileBlob } from '@oai/artifact-tool';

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


const canonicalWorkbook = '/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/fm-global/deliverables/2026-11-11-contact-hunt/fm-global-50-contacts.xlsx';
if (process.argv.includes('--inspect-existing')) {
  const reference = await SpreadsheetFile.importXlsx(await FileBlob.load(canonicalWorkbook));
  await fs.mkdir(path.join(root, 'outputs', 'seniority-edit'), {recursive:true});
  console.log(reference.help('table.resize', {include:'index,examples,notes',maxChars:3000}).ndjson);
  console.log((await reference.inspect({kind:'table',range:'Prospects!A6:H9',include:'values,formulas',tableMaxRows:4,tableMaxCols:8,maxChars:4000})).ndjson);
  console.log((await reference.inspect({kind:'formula',sheetId:'Prospects',range:'N7:P7',maxChars:1600,options:{maxResults:3}})).ndjson);
  const blob = await reference.render({sheetName:'Prospects',range:'A1:F9',scale:1,format:'png'});
  await fs.writeFile(path.join(root,'outputs','seniority-edit','before-prospects.png'),new Uint8Array(await blob.arrayBuffer()));
  process.exit(0);
}


if (process.argv.includes('--classify')) {
  const mappingPath = process.argv[process.argv.indexOf('--classify') + 1];
  if (!mappingPath) throw new Error('Classification file is required after --classify.');
  const rawMapping = JSON.parse(await fs.readFile(mappingPath, 'utf8'));
  const mappingRows = Array.isArray(rawMapping) ? rawMapping : (rawMapping.prospects || rawMapping.contacts || rawMapping.mapping || rawMapping);
  const map = new Map((Array.isArray(mappingRows) ? mappingRows : Object.entries(mappingRows).map(([name, value]) => ({name, ...(typeof value === 'string' ? {level:value} : value)}))).map(r => {
    const rawLevel = String(r.level || r.seniority_level || '').toLowerCase().replace(/ level$/, '').trim();
    if (!['low','mid','high'].includes(rawLevel)) throw new Error(`Invalid level for ${r.name}: ${rawLevel}`);
    return [r.name, {level:rawLevel[0].toUpperCase()+rawLevel.slice(1), reason:r.level_reason || r.level_rationale || r.classification_rationale || '',status:r.level_status || ''}];
  }));
  const edited = await SpreadsheetFile.importXlsx(await FileBlob.load(canonicalWorkbook));
  const master = edited.worksheets.getItem('Prospects');
  const originalAudit = edited.worksheets.getItem('Audit');
  const originalMasterValues = master.getRange('A6:Y56').values;
  const originalMasterFormulas = master.getRange('A6:Y56').formulas;
  const originalAuditValues = originalAudit.getRange('A1:Q146').values;
  const originalAuditFormulas = originalAudit.getRange('A1:Q146').formulas;
  const names = master.getRange('B7:B56').values.map(r => r[0]);
  if (map.size !== 50 || names.some(name => !map.has(name))) throw new Error('Mapping must classify each of the 50 original contacts exactly once.');
  const grouped = Object.fromEntries(['Low','Mid','High'].map(level => [level, names.map((name,i) => ({name,sourceRow:i+7,...map.get(name)})).filter(r => r.level === level)]));
  const groupCounts = Object.fromEntries(Object.entries(grouped).map(([k,v])=>[k,v.length]));
  if (rawMapping.counts && Object.entries(groupCounts).some(([k,v])=>rawMapping.counts[k]!==v)) throw new Error('Classification counts do not match the approved mapping.');
  const groupDefinitions = rawMapping.definitions || {
    Low:'Individual contributors and hands-on specialists; level does not indicate weak prospect fit.',
    Mid:'Working managers, product owners and functional leaders closest to operating workflows.',
    High:'Enterprise or division leaders and senior sponsors with broader organizational scope.'
  };
  const editDir = path.join(root,'outputs','seniority-edit');
  await fs.mkdir(editDir,{recursive:true});
  master.getRange('Z6:AB56').copyFrom(master.getRange('L6:N56'),'all');
  master.getRange('Z6:AB6').values = [['Level','Level rationale','Level status']];
  master.getRange('Z7:AB56').values = names.map(name => [map.get(name).level,map.get(name).reason,map.get(name).status]);
  master.getRange('Z1:Z56').format.columnWidth = 16;
  master.getRange('AA1:AA56').format.columnWidth = 75;
  master.getRange('AB1:AB56').format.columnWidth = 68;
  master.getRange('Z7:AB56').format.font = {name:'Arial',size:10,color:'#142A3B'};
  master.getRange('Z7:AB56').format.wrapText = true;
  master.getRange('Z7:AB56').format.verticalAlignment = 'top';
  names.forEach((name,i) => {
    const level = map.get(name).level;
    master.getRange(`Z${i+7}`).format.fill = {Low:'#EAF1F8',Mid:'#E5F4EF',High:'#EEE8F6'}[level];
    master.getRange(`Z${i+7}`).format.font = {name:'Arial',size:10,bold:true,color:'#193B52'};
  });
  // Replace only the directly affected table with the same name and native settings,
  // extending its filter range to the two added classification columns.
  const oldTable = master.tables.items.find(t => t.name === 'FMProspects');
  if (!oldTable) throw new Error('Original FMProspects table was not found.');
  const oldTableSettings = {name:oldTable.name,style:oldTable.style,showHeaders:oldTable.showHeaders,showTotals:oldTable.showTotals,showBandedColumns:oldTable.showBandedColumns,showFilterButton:oldTable.showFilterButton};
  oldTable.delete();
  const expanded = master.tables.add('A6:AB56',true,oldTableSettings.name);
  if (typeof oldTableSettings.style === 'string') expanded.style = oldTableSettings.style;
  expanded.showHeaders = oldTableSettings.showHeaders;
  expanded.showTotals = oldTableSettings.showTotals;
  expanded.showBandedColumns = oldTableSettings.showBandedColumns;
  expanded.showFilterButton = oldTableSettings.showFilterButton;
  master.getRange('A5').values = [[`Level views: ${groupCounts.Low} Low · ${groupCounts.Mid} Mid · ${groupCounts.High} High. Original priority order is retained within each view.`]];
  master.getRange('A5').format.font = {name:'Arial',size:10,color:'#526579'};
  master.getRange('A5').format.rowHeight = 20;
  for (const level of ['Low','Mid','High']) {
    const rows = grouped[level];
    const sheet = edited.worksheets.add(level+' level');
    sheet.showGridLines = false;
    sheet.tabColor = {Low:'#557C9F',Mid:'#087E7B',High:'#7956A3'}[level];
    sheet.getRange('A1:AB6').copyFrom(master.getRange('A1:AB6'),'all');
    sheet.getRange('A2').values = [[`FM | ${level} level contacts`]];
    sheet.getRange('A3').values = [[`${rows.length} contacts · Individual research and original prospecting rank retained · 11 Nov 2026`]];
    sheet.getRange('A4').values = [[groupDefinitions[level]]];
    sheet.getRange('A5').values = [['Full research, Atlas discovery hypotheses, source links and caveats are preserved.']];
    for (let c=0;c<28;c++) {
      const col=columnName(c);
      sheet.getRange(`${col}1:${col}${rows.length+6}`).format.columnWidth = master.getRange(`${col}1`).format.columnWidth;
    }
    for (let r=1;r<=6;r++) sheet.getRange(`A${r}`).format.rowHeight = master.getRange(`A${r}`).format.rowHeight;
    rows.forEach((contact,i) => {
      const target=i+7;
      sheet.getRange(`A${target}:AB${target}`).copyFrom(master.getRange(`A${contact.sourceRow}:AB${contact.sourceRow}`),'all');
      sheet.getRange(`A${target}`).format.rowHeight = master.getRange(`A${contact.sourceRow}`).format.rowHeight;
    });
    const table=sheet.tables.add(`A6:AB${rows.length+6}`,true,`FM${level}Level`);
    if (typeof oldTableSettings.style === 'string') table.style = oldTableSettings.style;
    table.showFilterButton=true;
    sheet.freezePanes.freezeRows(6);
    sheet.freezePanes.freezeColumns(3);
  }
  edited.recalculate();
  const equals = (a,b) => JSON.stringify(a)===JSON.stringify(b);
  if (!equals(master.getRange('A6:Y56').values,originalMasterValues) || !equals(master.getRange('A6:Y56').formulas,originalMasterFormulas)) throw new Error('Existing master research or formulas changed.');
  if (!equals(originalAudit.getRange('A1:Q146').values,originalAuditValues) || !equals(originalAudit.getRange('A1:Q146').formulas,originalAuditFormulas)) throw new Error('Original audit contents or formulas changed.');
  const observed=[];
  for (const level of ['Low','Mid','High']) {
    const sheet=edited.worksheets.getItem(level+' level');
    const values=sheet.getRange(`A7:AB${grouped[level].length+6}`).values;
    values.forEach(row => {
      if (map.get(row[1]).level!==level || row[25]!==level) throw new Error('Misclassified grouped contact: '+row[1]);
      const original=originalMasterValues[names.indexOf(row[1])+1];
      if (!equals(row.slice(0,25),original)) throw new Error('Grouped research mismatch: '+row[1]);
      observed.push(row[1]);
    });
  }
  if (observed.length!==50 || new Set(observed).size!==50) throw new Error('Grouped views must contain exactly 50 unique contacts.');
  const inspections={counts:groupCounts, originalMasterPreserved:true, originalAuditPreserved:true, uniqueContacts:50};
  inspections.errors=(await edited.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!|not implemented',options:{useRegex:true,maxResults:100}})).ndjson;
  for (const name of ['Prospects','Audit','Low level','Mid level','High level']) {
    const range=name==='Prospects'?'Z6:AB10':name==='Audit'?'A1:F9':'A1:F9';
    inspections[name]=(await edited.inspect({kind:'table',range:`'${name}'!${range}`,include:'values,formulas',tableMaxRows:8,tableMaxCols:6,maxChars:3000})).ndjson;
    const imageRange=name==='Prospects'?'Z6:AB10':name==='Audit'?'A1:F9':'A1:F9';
    const blob=await edited.render({sheetName:name,range:imageRange,scale:1,format:'png'});
    await fs.writeFile(path.join(editDir,name.replaceAll(' ','-').toLowerCase()+'.png'),new Uint8Array(await blob.arrayBuffer()));
  }
  await fs.writeFile(path.join(editDir,'edit-verification.json'),JSON.stringify(inspections,null,2));
  console.log(JSON.stringify(inspections));
  if (!process.argv.includes('--preview-only')) {
    const exported=await SpreadsheetFile.exportXlsx(edited);
    await exported.save(path.join(root,'fm-global-50-contacts.xlsx'));
    console.log(JSON.stringify({output:path.join(root,'fm-global-50-contacts.xlsx'),counts:groupCounts}));
  }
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
