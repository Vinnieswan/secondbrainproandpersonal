import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';

const root='/tmp/fm-ranked-2026-11-12';
const original='/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/fm-global/deliverables/2026-11-11-contact-hunt/fm-global-50-contacts.xlsx';
const workbook=await SpreadsheetFile.importXlsx(await FileBlob.load(original));
await fs.mkdir(path.join(root,'outputs'),{recursive:true});
if(process.argv.includes('--help-position')){ console.log(workbook.help('worksheet.position', {include:'index,notes,examples', maxChars:2000}).ndjson); process.exit(0); }
if(process.argv.includes('--inspect')){
  const inspection=await workbook.inspect({kind:'workbook,sheet,table',maxChars:5000,tableMaxRows:2,tableMaxCols:4});
  await fs.writeFile(path.join(root,'outputs','original-inspection.json'),inspection.ndjson);
  const preview=await workbook.render({sheetName:'Prospects',range:'A1:F9',scale:1,format:'png'});
  await fs.writeFile(path.join(root,'outputs','original-preview.png'),new Uint8Array(await preview.arrayBuffer()));
  console.log(inspection.ndjson);
  process.exit(0);
}

const payload=JSON.parse(await fs.readFile(path.join(root,'ranked-50.json'),'utf8'));
const contacts=(Array.isArray(payload)?payload:payload.contacts).slice().sort((a,b)=>a.outreach_rank-b.outreach_rank);
if(contacts.length!==50||new Set(contacts.map(r=>r.name)).size!==50)throw new Error('Exactly 50 unique contacts required.');
if(contacts.some((r,i)=>r.outreach_rank!==i+1))throw new Error('Ranks must be contiguous 1 through 50.');
const ranges={'Prospects':'A1:AB56','Audit':'A1:Q146','Low level':'A1:AB23','Mid level':'A1:AB27','High level':'A1:AB18'};
const originalStates=Object.fromEntries(Object.entries(ranges).map(([name,range])=>{
 const s=workbook.worksheets.getItem(name);return [name,{values:s.getRange(range).values,formulas:s.getRange(range).formulas,tables:s.tables.items.map(t=>({name:t.name,style:t.style,showHeaders:t.showHeaders,showTotals:t.showTotals,showFilterButton:t.showFilterButton}))}];
}));
const masterNames=workbook.worksheets.getItem('Prospects').getRange('B7:B56').values.map(r=>r[0]);
if(contacts.some(r=>!masterNames.includes(r.name)))throw new Error('Ranked contact not present in original master.');
const definitions=[
 ['Outreach rank',10],['Contact',26],['Level',10],['Current role',43],['Outreach wave',26],
 ['Why this priority',86],['First discussion',74],['Outreach action',77],['Current Nooks status',68],
 ['Research confidence',58],['LinkedIn',47],['Evidence source 1',49],['Evidence source 2',49],['All evidence links',88],
 ['Existing caveat',86],['Research order',12]
];
const rows=contacts.map(r=>[
 r.outreach_rank,r.name,r.level,r.title,r.wave,r.priority_reason,r.discussion_angle,r.outreach_action,r.current_nooks_status,
 r.confidence,r.linkedin_url||'Unresolved',r.source_urls?.[0]||'',r.source_urls?.[1]||'',(r.source_urls||[]).join('\n'),r.caveat||'',r.rank
]);
for(const r of contacts)for(const field of ['wave','priority_reason','discussion_angle','outreach_action','current_nooks_status'])if(!r[field])throw new Error(r.name+' missing '+field);
function col(i){let s='';for(let n=i+1;n;n=Math.floor((n-1)/26))s=String.fromCharCode(65+(n-1)%26)+s;return s;}
const s=workbook.worksheets.add('Outreach priority');
s.showGridLines=false;s.tabColor='#087E7B';
s.getRange('A1:P56').format.font={name:'Arial',size:10,color:'#142A3B'};
s.getRange('A1:P56').format.verticalAlignment='top';
s.getRange('A2').values=[['FM outreach priority']];
s.getRange('A2').format.font={name:'Arial',size:16,bold:true,color:'#193B52'};
s.getRange('A1').format.rowHeight=10;s.getRange('A2').format.rowHeight=26;
s.getRange('A3').values=[['Ranked 12 Nov 2026. Claims workflow relevance, evidence, pilot path and current outreach coordination.']];
s.getRange('A4').values=[['Qualitative outreach judgment. Level does not establish buying authority. Existing research and level views are preserved.']];
s.getRange('A5').values=[['Open the Nooks action before contacting anyone. Active enrollments require coordination and replies or bounces require review.']];
s.getRange('A3:A5').format.font={name:'Arial',size:10,color:'#526579'};
s.getRange('A3:A5').format.rowHeight=22;
s.getRange('A5:P5').format.borders={bottom:{style:'thin',color:'#D7E1E7'}};
s.getRange('A6:P6').values=[definitions.map(c=>c[0])];
s.getRange('A7:P56').values=rows;
s.getRange('A6:P6').format={fill:'#193B52',font:{name:'Arial',size:10,color:'#FFFFFF',bold:true},wrapText:true,verticalAlignment:'center',horizontalAlignment:'center',rowHeight:34};
s.getRange('A7:P56').format.wrapText=true;
definitions.forEach(([,width],i)=>s.getRange(col(i)+'1:'+col(i)+'56').format.columnWidth=width);
s.getRange('A7:A56').setNumberFormat('0');
s.getRange('P7:P56').setNumberFormat('0');
s.getRange('B7:B56').format.font={name:'Arial',size:10,bold:true,color:'#142A3B'};
rows.forEach((row,i)=>{
 const r=i+7;
 let lines=2;row.forEach((v,c)=>{const chars=Math.max(6,Math.floor(definitions[c][1]*1.06));lines=Math.max(lines,String(v??'').split('\n').reduce((n,t)=>n+Math.max(1,Math.ceil(t.length/chars)),0));});
 s.getRange('A'+r+':P'+r).format.rowHeight=Math.max(72,Math.min(340,lines*14+14));
 if(i%2===1)s.getRange('A'+r+':P'+r).format.fill='#F5F8FA';
 s.getRange('A'+r+':P'+r).format.borders={bottom:{style:'thin',color:'#E6ECEF'}};
});
const table=s.tables.add('A6:P56',true,'FMOutreachPriority');table.showFilterButton=true;
s.freezePanes.freezeRows(6);s.freezePanes.freezeColumns(2);
let addedHyperlinks=0;
for(const c of [10,11,12]){
 rows.forEach((r,i)=>{
  const url=r[c];if(typeof url!=='string'||!/^https?:\/\//.test(url))return;
  const quoted=url.replace(/"/g,'""');const cell=s.getRange(col(c)+(i+7));
  cell.formulas=[['=IFERROR(HYPERLINK("'+quoted+'","'+quoted+'"),"'+quoted+'")']];
  cell.format.font={name:'Arial',size:10,color:'#165FA5'};addedHyperlinks++;
 });
}
workbook.recalculate();
const equals=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
for(const [name,range]of Object.entries(ranges)){
 const sh=workbook.worksheets.getItem(name);const old=originalStates[name];
 if(!equals(sh.getRange(range).values,old.values)||!equals(sh.getRange(range).formulas,old.formulas))throw new Error('Source sheet changed: '+name);
 const ts=sh.tables.items.map(t=>({name:t.name,style:t.style,showHeaders:t.showHeaders,showTotals:t.showTotals,showFilterButton:t.showFilterButton}));
 if(!equals(ts,old.tables))throw new Error('Source tables changed: '+name);
}
if(!equals(s.getRange('A7:P56').values,rows))throw new Error('Ranking table values differ from source.');
const errors=(await workbook.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!|not implemented',options:{useRegex:true,maxResults:50}})).ndjson;
const inspection=(await workbook.inspect({kind:'table',range:"'Outreach priority'!A6:J10",include:'values,formulas',tableMaxRows:5,tableMaxCols:10,tableMaxCellChars:180,maxChars:5000})).ndjson;
const checks={contacts:50,uniqueContacts:50,rankSequence:'1–50',sourceSheetsPreserved:Object.keys(ranges),addedHyperlinks,errors,inspection};
await fs.writeFile(path.join(root,'outputs','verification.json'),JSON.stringify(checks,null,2));
for(const [range,name]of [['A1:F10','priority-overview'],['F6:J9','priority-rationale-actions'],['K6:N8','priority-citations'],['A52:J56','priority-tail']]){
 const img=await workbook.render({sheetName:'Outreach priority',range,scale:1,format:'png'});
 await fs.writeFile(path.join(root,'outputs',name+'.png'),new Uint8Array(await img.arrayBuffer()));
}
const output=await SpreadsheetFile.exportXlsx(workbook);
await output.save(path.join(root,'fm-global-50-outreach-ranked.xlsx'));
console.log(JSON.stringify({output:path.join(root,'fm-global-50-outreach-ranked.xlsx'),contacts:50,originalSheetsPreserved:5,addedHyperlinks,errors}));
