import fs from 'node:fs/promises';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';

const base='/private/tmp/reducto_hrblock_20261112';
const output='/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/h-r-block/outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40';
const data=JSON.parse(await fs.readFile(output+'/hrblock-research-master.json','utf8'));
const people=data.selected;
const workbook=Workbook.create();
const contacts=workbook.worksheets.add('Contacts');
const research=workbook.worksheets.add('Research');
const headers=['Priority','Name','Title (basis in Research)','Conversation','Why reach out','Opening angle (draft)','Discovery question','Evidence','Primary source','LinkedIn','Nooks context','Next check'];
const body=people.map(c=>[c.priority,c.name,c.title,c.lane,c.why_reach_out,c.opening_angle,c.discovery_question,c.icp_evidence,'','',c.nooks_status,c.outreach_status]);
const rh=['Priority','Name','Evidence','Research findings','Source date / access','Role and evidence caveats','Primary source','Supporting sources','Location','Nooks prospect ID'];
const rb=people.map(c=>[c.priority,c.name,c.icp_evidence,c.work_evidence,c.source_date,c.caveats,'',(c.additional_sources||[]).map(s=>(s.date||'Undated')+'\n'+(s.url||s.path||'')).join('\n\n'),c.location||'Not established',c.nooks_id||'']);

function prepare(sheet,heads,rows,widths){
  const end=String.fromCharCode(64+heads.length);
  sheet.showGridLines=false;
  sheet.tabColor='#4B163D';
  sheet.getRange('A2').values=[[sheet.name==='Contacts'?'H&R Block prospecting contacts':'H&R Block contact research']];
  sheet.getRange('A2').format.font={name:'Arial',size:16,bold:true,color:'#291322'};
  sheet.getRange('A3').values=[[sheet.name==='Contacts'?'November 12, 2026. 50 contacts. 48 sourced, 1 title + product, 1 title only.':'Facts and role caveats. Opening angles are discovery hypotheses. Publication dates and access dates are distinct.']];
  sheet.getRange('A3').format.font={name:'Arial',size:10,color:'#59515A'};
  sheet.getRange(`A5:${end}5`).values=[heads];
  sheet.getRange(`A6:${end}${rows.length+5}`).values=rows;
  sheet.tables.add(`A5:${end}${rows.length+5}`,true,sheet.name+'Table');
  sheet.getRange(`A5:${end}${rows.length+5}`).format.font={name:'Arial',size:10,color:'#242124'};
  sheet.getRange(`A5:${end}${rows.length+5}`).format.verticalAlignment='top';
  sheet.getRange(`A5:${end}${rows.length+5}`).format.wrapText=true;
  sheet.getRange(`A5:${end}5`).format={fill:'#4B163D',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},horizontalAlignment:'center',verticalAlignment:'center',wrapText:true,rowHeight:36};
  sheet.getRange(`A6:${end}${rows.length+5}`).format.fill='#FFFFFF';
  sheet.getRange(`A6:${end}${rows.length+5}`).format.rowHeight=sheet.name==='Contacts'?76:140;
  widths.forEach((width,i)=>sheet.getRangeByIndexes(0,i,rows.length+5,1).format.columnWidth=width);
  sheet.getRange(`A6:A${rows.length+5}`).format.horizontalAlignment='right';
  sheet.freezePanes.freezeRows(5);
  sheet.freezePanes.freezeColumns(2);
  for(let i=0;i<rows.length;i++){
    if(i%2===1)sheet.getRangeByIndexes(i+5,0,1,heads.length).format.fill='#F5F1F4';
    if(i<10)sheet.getRangeByIndexes(i+5,1,1,1).format.font.bold=true;
  }
}
prepare(contacts,headers,body,[8,27,44,25,55,64,60,18,18,16,46,34]);
prepare(research,rh,rb,[8,27,18,87,30,90,20,110,28,40]);
const nativeLinks={Contacts:[],Research:[]};
function sourceUrl(c){
  if(c.source_url?.startsWith('/'))return 'https://github.com/vinnie-reducto/reducto-sales-project/blob/main/opportunities/h-r-block/research/stakeholder-audit-relationships-2026-10-26.md';
  return c.source_url||'';
}
people.forEach((c,i)=>{
  const row=i+6;const url=sourceUrl(c);
  if(url){
    contacts.getRange(`I${row}`).values=[['Evidence']];
    research.getRange(`G${row}`).values=[['Evidence']];
    nativeLinks.Contacts.push({cell:`I${row}`,url});
    nativeLinks.Research.push({cell:`G${row}`,url});
  } else contacts.getRange(`I${row}`).values=[['No work source']];
  if(c.linkedin_url){contacts.getRange(`J${row}`).values=[['Profile']];nativeLinks.Contacts.push({cell:`J${row}`,url:c.linkedin_url});}
  else contacts.getRange(`J${row}`).values=[['Not found']];
  if(c.icp_evidence!=='sourced')contacts.getRange(`H${row}`).format.fill='#FFF0C7';
  const support=(rb[i][7]||'').length;
  research.getRange(`A${row}:J${row}`).format.rowHeight=Math.min(300,Math.max(125,Math.ceil(support/130)*12+35));
});
contacts.getRange('I6:J55').format.font.color='#24579A';
research.getRange('G6:G55').format.font.color='#24579A';
workbook.recalculate();
const preview1=await workbook.render({sheetName:'Contacts',range:'A1:F9',scale:1,format:'png'});
await fs.writeFile(base+'/contacts-preview.png',new Uint8Array(await preview1.arrayBuffer()));
const preview2=await workbook.render({sheetName:'Research',range:'A1:F9',scale:1,format:'png'});
await fs.writeFile(base+'/research-preview.png',new Uint8Array(await preview2.arrayBuffer()));
console.log((await workbook.inspect({kind:'table',range:'Contacts!A5:D9',include:'values,formulas',tableMaxRows:5,tableMaxCols:4,maxChars:3000})).ndjson);
console.log((await workbook.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:30},maxChars:1500})).ndjson);
const xlsx=await SpreadsheetFile.exportXlsx(workbook);
await xlsx.save(output+'/hrblock-50-contacts.xlsx');
await fs.writeFile(base+'/native-links.json',JSON.stringify(nativeLinks));
console.log(JSON.stringify({saved:output+'/hrblock-50-contacts.xlsx',contacts:people.length,sheets:2}));
