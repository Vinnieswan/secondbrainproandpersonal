import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const p='/tmp/marsh_individual_research_20261111';
const m=JSON.parse(await fs.readFile(p+'/master.json','utf8'));
const wb=Workbook.create(), links={};
let sheetCount=0;
function sheet(name,title,subtitle,headers,rows,widths,heights=92){
 const s=wb.worksheets.add(name);s.showGridLines=false;s.tabColor='#17324D';
 s.getRange('A2').values=[[title]];s.getRange('A2').format.font={name:'Arial',size:17,bold:true,color:'#17324D'};
 s.getRange('A3').values=[[subtitle]];s.getRange('A3').format.font={name:'Arial',size:10,color:'#526474'};
 const area=s.getRangeByIndexes(4,0,rows.length+1,headers.length);area.values=[headers,...rows];
 area.format.font={name:'Arial',size:10,color:'#243746'};area.format.wrapText=true;area.format.verticalAlignment='center';
 s.getRangeByIndexes(4,0,1,headers.length).format={fill:'#17324D',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},rowHeight:34,wrapText:true,verticalAlignment:'center'};
 rows.forEach((r,i)=>{s.getRangeByIndexes(i+5,0,1,headers.length).format.rowHeight=heights;if(i%2)s.getRangeByIndexes(i+5,0,1,headers.length).format.fill='#F0F5F8';});
 widths.forEach((w,i)=>s.getRangeByIndexes(4,i,rows.length+1,1).format.columnWidth=w);
 s.tables.add('A5:'+String.fromCharCode(64+headers.length)+(rows.length+5),true,'ResearchTable'+(++sheetCount)).showFilterButton=true;
 s.freezePanes.freezeRows(5);s.freezePanes.freezeColumns(3);return s;
}
const s=sheet('50 researched contacts','Marsh | 50 researched claims prospects','20 sourced work rationales · 12 practice-based · 18 title-only · all individually checked November 11, 2026',
 ['#','Name / LinkedIn','Title / verification note','Evidence','Why this person','Source / date','Affiliation','Atlas / Document Agent hypothesis','Discovery question'],
 m.selected.map((r,i)=>[i+1,r.name,r.current_title,r.evidence_class,r.seller_why,r.evidence_url?(r.source_label+'\n'+(r.evidence_date||'Undated; checked Nov 11')):'No personal-work source found',r.current_employer_status==='corroborated'?'Public affiliation corroborated':'Verify current affiliation',r.atlas_fit_hypothesis,r.outreach_question]),
 [5,26,42,18,70,40,28,65,65],110);
links[1]=m.selected.flatMap((r,i)=>[['B'+(i+6),r.linkedin_url],...(r.evidence_url?[['F'+(i+6),r.evidence_url]]:[])]);
m.selected.slice(0,10).forEach((r,i)=>s.getRange('B'+(i+6)).format.font.bold=true);
const rsh=sheet('Individual research','What the research actually supports','Current affiliation and exact title are separate checks. Historical work and prior employers stay labeled.',
 ['#','Name','Individual research summary','Known facts / source scope','Role and unit caveats','Reason to retain','Queries attempted','Provider provenance'],
 m.selected.map((r,i)=>[i+1,r.name,r.research_summary,r.person_facts.map(f=>f.fact+' ['+f.evidence_scope+']').join('\n\n'),r.business_unit+'\n'+r.seniority_status,r.reason,r.queries.join('\n'),r.fresh_deepline?'Fresh Deepline + public research':'Inherited provider discovery + public research']),
 [5,27,80,100,64,60,65,36],210);
links[2]=m.selected.map((r,i)=>['B'+(i+6),r.linkedin_url]);
const sr=m.selected.flatMap(r=>r.person_facts.map(f=>[r.name,f.fact,f.source_title,f.source_date||'Unknown / undated',f.evidence_scope,f.url]));
sheet('Sources','Source ledger | facts and limits','Each source supports the adjacent fact. A practice source does not prove personal responsibility.',
 ['Person','Supported fact','Publication / page','Source date','Evidence scope','Source URL'],sr,[27,95,58,32,65,70],100);
links[3]=sr.map((r,i)=>['F'+(i+6),r[5]]);
sheet('Held and reserves','Two removed contacts + two researched reserves','The main list replaces employer-conflict rows with Fazal Abbas G. and Dimitri Verret.',
 ['Name','Decision','Research outcome','Source','Atlas hypothesis / next check'],
 [...m.holds,...m.reserve].map(r=>[r.name,m.holds.includes(r)?'Hold — employer conflict':'Reserve',r.research_summary,r.person_facts[0]?.url||'',r.atlas_fit_hypothesis]),[28,28,100,65,80],140);
links[4]=[...m.holds,...m.reserve].map((r,i)=>['D'+(i+6),r.person_facts[0].url]);
const notes=[
 ['Research coverage','50 original contacts checked individually; 2 replaced; 50 final + 2 held + 2 reserves = 54 researched people.'],
 ['Evidence grades','20 sourced individual-work rationales, 12 researched-practice connections, 18 title-only. All ten ranked contacts are sourced.'],
 ['Current affiliation','46 public affiliations corroborated; 4 remain provider-only. This does not verify the exact title or live employment.'],
 ['What is still unproven','No current personal document workflow, buying authority or live Atlas initiative was established. Product hypotheses are exploratory.'],
 ['Deepline','13 selected contacts have fresh Deepline observations. Other discovery is inherited and separately labeled. 0.90 credits on original run; 0 additional credits on correction.'],
 ['Nooks','Checked all 50 locally against 41 Marsh-account prospects, prior 22 contacts and the supplied six. No outreach, enrollment or CRM writes.'],
 ['Your AI contacts','Keep Bandi Sriraj, Srinivasa Sunil, Matt Gosden, Dipanjan Paul, Luis Ticas and Clive Foley as technical/product partners. Pair them with a claims practitioner.'],
 ['Existing outreach','Dipanjan Paul and Clive Foley are active in Nooks. Katy Ortega, Zhaklin Kurta and Dennis Tierney are also active; coordinate through existing records.'],
 ['Suggested first step','Pick a recurring claim packet with the practitioner, identify exact checks and exceptions, then involve the relevant AI/product partner.'],
 ['Historical evidence','Andrei/Garanta, Meredith/J.S. Held, Mazreen/Crawford, Adrián/HDI, Alison/2019–2020 Marsh guides and Dimitri/Van Dessel are explicitly historical.'],
 ['Source dates','Unknown publication dates are labeled unknown. A November 11 retrieval date is not a publication date.'],
 ['Relevant customer example','Elysian: claim audits up to 16x faster. Published Reducto customer result; not an Atlas-specific deployment metric or Marsh forecast.']
];
sheet('Read first','Marsh | use this list with its evidence grades','The workbook supersedes the earlier title-heavy shortlist. Full per-contact narrative is in the accompanying Markdown dossier.',
 ['Topic','What to know'],notes,[28,130],68);
links[5]=[['B17','https://reducto.ai/blog/reducto-elysian-case-study']];
wb.recalculate();
console.log((await wb.inspect({kind:'table',range:"'50 researched contacts'!A5:F10",include:'values',tableMaxRows:6,tableMaxCols:6,maxChars:3500})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10},maxChars:1000})).ndjson);
for(const [name,range,file] of [['50 researched contacts','A2:F11','workbook-preview.png'],['Individual research','A5:D7','research-preview.png']]){
 const b=await wb.render({sheetName:name,range,scale:1,format:'png'});await fs.writeFile(p+'/'+file,new Uint8Array(await b.arrayBuffer()));
}
await(await SpreadsheetFile.exportXlsx(wb)).save(p+'/marsh_50_researched.xlsx');
await fs.writeFile(p+'/native-links.json',JSON.stringify(links));
console.log('Exported 5-sheet workbook.');
