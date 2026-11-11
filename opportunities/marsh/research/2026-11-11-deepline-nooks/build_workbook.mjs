import fs from "node:fs/promises";
import {Workbook,SpreadsheetFile} from "@oai/artifact-tool";
const p='/tmp/reducto_marsh_deepline_20261111';
const m=JSON.parse(await fs.readFile(p+'/master.json','utf8'));
const wb=Workbook.create();
const s=wb.worksheets.add('50 prospects');
s.showGridLines=false;s.tabColor='#17324D';
s.getRange('A2').values=[['Marsh claims prospects']];
s.getRange('A2').format.font={name:'Arial',size:16,bold:true,color:'#17324D'};
s.getRange('A3').values=[['50 additional contacts. Global scope. Claims managers, specialists and working AVPs/VPs. As of November 11, 2026.']];
s.getRange('A3').format.font={name:'Arial',size:10,color:'#526474'};
const headers=['#','Name / LinkedIn','Current role','Location','Track','Evidence','Discovery question','Existing contact check','Source','Role verification','Check before outreach'];
s.getRange('A5:K55').values=[headers,...m.selected.map((r,i)=>[i+1,r.name,r.title,r.location,r.segment,r.evidence,r.question,'No match: Nooks 41, prior 22, supplied 6',r.source_url?'Evidence':'—',r.public_role_corroborated?'Public role corroboration':'Provider-reported',
(r.name==='Dianne Willoughby'?'Marsh Commercial profile. Confirm operating unit and current senior title.':r.name.startsWith('Rodrigo')?'Confirm VP innovation title versus Senior Claims Specialist wording.':r.name==='Nanki Arora'?'Official article AVP; provider VP. Confirm level.':r.name==='Meredith Cheong'?'2026 Marsh FACS role. AI/accounting presentation was at prior employer.':r.name==='Andrei Bodianschi'?'Previous insurer duties are not current Marsh responsibilities.':r.name==='Sowmya Yelamanchili'?'AI/NLP dashboard work does not establish document workflow ownership.':r.name==='Juan Stone'?'Provider location conflicts with older official biography.':r.public_role_corroborated?'Confirm exact team and workflow before outreach.':'Confirm title and operating unit before outreach.')])];
s.getRange('A5:K55').format.font={name:'Arial',size:10,color:'#243746'};
s.getRange('A5:K55').format.verticalAlignment='center';
s.getRange('A5:K55').format.wrapText=true;
s.getRange('A5:K5').format={fill:'#17324D',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},rowHeight:34,verticalAlignment:'center',horizontalAlignment:'center',wrapText:true};
s.getRange('A6:K55').format.rowHeight=68;
const widths=[6,27,47,27,29,18,57,31,15,26,53];
widths.forEach((w,i)=>s.getRangeByIndexes(4,i,51,1).format.columnWidth=w);
for(let i=0;i<50;i++){
 const r=m.selected[i],row=i+6;
 if(i%2===1)s.getRange('A'+row+':K'+row).format.fill='#F1F5F8';
 s.getRange('B'+row).values=[[r.name]];
 s.getRange('B'+row).format.font={name:'Arial',size:10,color:'#126A98',bold:i<5};
 if(r.source_url)s.getRange('I'+row).values=[['View evidence']];
}
s.tables.add('A5:K55',true,'MarshProspects').showFilterButton=true;
s.freezePanes.freezeRows(5);s.freezePanes.freezeColumns(2);
const e=wb.worksheets.add('Existing six');
e.showGridLines=false;
e.getRange('A2').values=[['How to use your existing AI contacts']];
e.getRange('A2').format.font={name:'Arial',size:16,bold:true,color:'#17324D'};
e.getRange('A3').values=[['Keep these as technical and product partners alongside the claims-led campaign. Titles below come from your screenshot.']];
e.getRange('A3').format.font={name:'Arial',size:10,color:'#526474'};
const erows=[
['Bandi Sriraj','AI/ML Engineer; multi-agent RAG and GenAI','Technical evaluator','Pair with the process owner when a workflow needs document understanding or integrations.','No match in this Marsh Nooks account'],
['Srinivasa Sunil Chipp…','Enterprise Data & AI Platform Architect','Architecture partner','Discuss intake, output and enterprise integration after a claims use case is identified.','Full surname truncated in screenshot'],
['Matt Gosden','Head of AI Product','Product sponsor / routing contact','Identify the claims product or operations counterpart. Head title may exceed midlevel scope.','No match in this Marsh Nooks account'],
['Dipanjan Paul','Director AI and ML','Technical leader','Coordinate with current outreach before adding another sequence.','Already active in Nooks'],
['Luis Ticas','Principal, Product Lead, Data and AI Capabilities','Product and AI partner','Validate the claims product connection; no specific claims ownership established.','No match in this Marsh Nooks account'],
['Clive Foley','Director of AI Engineering','Engineering partner','Coordinate with current outreach, then discuss integration of the selected workflow.','Already active in Nooks']
];
e.getRange('A5:E11').values=[['Name','Screenshot title','Campaign role','Suggested approach','Nooks / identity check'],...erows];
e.getRange('A5:E11').format.font={name:'Arial',size:10,color:'#243746'};
e.getRange('A5:E11').format.wrapText=true;e.getRange('A5:E11').format.verticalAlignment='center';
e.getRange('A5:E5').format={fill:'#17324D',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},wrapText:true,horizontalAlignment:'center',rowHeight:32};
[28,48,30,68,40].forEach((w,i)=>e.getRangeByIndexes(4,i,7,1).format.columnWidth=w);
e.getRange('A6:E11').format.rowHeight=58;
e.getRange('A14').values=[['Claims contacts already active in Nooks']];
e.getRange('A14').format.font={name:'Arial',size:12,bold:true,color:'#17324D'};
e.getRange('A15:E18').values=[
['Name','Current Nooks title','Status','Suggested approach','Source'],
['Katy Ortega','Claims Advocate, Vice President','Active sequence','Use the existing record and coordinate outreach.','Nooks, Nov 11, 2026'],
['Zhaklin Kurta','Claims Advocacy Professional / FINPRO, VP','Active sequence','Use the existing record and coordinate outreach.','Nooks, Nov 11, 2026'],
['Dennis Tierney','National Director of Workers Compensation Claims','Active sequence','Useful routing contact; senior to target scope.','Nooks, Nov 11, 2026']];
e.getRange('A15:E18').format.font={name:'Arial',size:10,color:'#243746'};
e.getRange('A15:E18').format.wrapText=true;e.getRange('A15:E18').format.rowHeight=46;
e.getRange('A15:E15').format.fill='#E2EAF0';e.getRange('A15:E15').format.font.bold=true;
e.getRange('A21').values=[['Relevant proof point']];
e.getRange('A21').format.font={name:'Arial',size:12,bold:true,color:'#17324D'};
e.getRange('A22').values=[['Claim audits up to 16x faster']];
e.getRange('A22').format.font={name:'Arial',size:10,bold:true};
e.getRange('B22').values=[['Elysian, published Reducto customer result.']];
e.getRange('C22').values=[['Read case study']];
e.getRange('D22').values=[['This is not an Atlas deployment metric or a forecast for Marsh.']];
e.getRange('A22:E22').format.rowHeight=36;e.getRange('A22:E22').format.wrapText=true;
wb.recalculate();
const check=await wb.inspect({kind:'table',range:"'50 prospects'!A5:F10",include:'values,formulas',tableMaxRows:6,tableMaxCols:6,maxChars:2500});
console.log(check.ndjson);
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:20},maxChars:1500});console.log(errors.ndjson);
for(const [sheet,range,name] of [['50 prospects','A2:F12','prospects-preview.png'],['Existing six','A2:E18','existing-preview.png']]){
 const b=await wb.render({sheetName:sheet,range,scale:1.2,format:'png'});
 await fs.writeFile(p+'/'+name,new Uint8Array(await b.arrayBuffer()));
}
await(await SpreadsheetFile.exportXlsx(wb)).save(p+'/marsh_50_prospecting.xlsx');
console.log('Saved 50 contacts, 2 sheets, clickable LinkedIn and evidence links.');

