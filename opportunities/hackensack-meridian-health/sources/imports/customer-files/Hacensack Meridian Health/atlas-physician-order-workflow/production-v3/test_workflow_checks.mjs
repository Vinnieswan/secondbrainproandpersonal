import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
const root=path.dirname(fileURLToPath(import.meta.url));
const read=n=>JSON.parse(fs.readFileSync(path.join(root,n),'utf8'));
const ext=read('before-extract.json');
const row=read('before-values.json')[0];
const data=Object.fromEntries(ext.fields.map(f=>[f.name,row.values[f._id]]));
const prep=read('prepare-formulas.json'), build=read('build-formulas.json'), quality=read('quality-formulas.json');
const evaluate=(fields,ctx)=>Object.fromEntries(fields.map(f=>{
 const expr=f.expression.replace(/@"([^"]+)"\.([A-Za-z_][A-Za-z_0-9]*)/g,(_,n,k)=>`ctx[${JSON.stringify(n)}][${JSON.stringify(k)}]`);
 return [f.name,Function('ctx','return ('+expr+');')(ctx)];
}));
let ctx={'Extract Physician Order Values':structuredClone(data)};
ctx['Check Extraction and Prepare Order']=evaluate(prep,ctx);
ctx['Validate and Build Draft Sections']=evaluate(build,ctx);
const p=ctx['Check Extraction and Prepare Order'], b=ctx['Validate and Build Draft Sections'];
assert.equal(p.profile_supported,true);
assert.equal(p.unresolved_topic_count,13);
assert.equal(b.can_generate_draft,false,'Old incomplete extraction must be blocked');
assert.ok(b.blocking_issues.some(s=>s.includes('duration')));
assert.ok(b.blocking_issues.some(s=>s.includes('requirement links')));
const drugs=p.instruction_manifest.filter(x=>x.section==='Drug Administration').map(x=>x.text).join('\n');
assert.ok(drugs.includes('intravenous') && drugs.includes('AiBW') && drugs.includes('120 minutes'));
assert.equal(p.instruction_manifest.filter(x=>x.section==='Dose Modification').length,8);
assert.ok(p.instruction_manifest.some(x=>x.section==='Treatment Recommendations' && x.text.includes('5-HT3')));
const badProfile=structuredClone(ctx);badProfile['Extract Physician Order Values'].study.protocol_number.value='OTHER-STUDY';
assert.equal(evaluate(prep,badProfile).profile_supported,false);

// Synthetic faithful document verifies gating logic, not the model or clinical correctness.
const text='DRAFT — FOR REVIEW\nUnresolved Items for Review\n'+p.instruction_manifest.map(x=>x.text).join('\n')+'\n'+p.review_notes;
ctx['Read Back Generated Order']={rendered_order_text:text,draft_label_present:true,review_appendix_present:true,placeholder_occurrences:[],document_protocol_number:'BG-C0979-101'};
ctx['Audit Generated Order Content']={document_readable:true,review_notes_complete:true,patient_fields_blank:true,unexpected_instructions:[],item_checks:p.instruction_manifest.map(x=>({instruction_id:x.id,outcome:'present',observed_quote:x.text,explanation:'Fixture copies the expected statement.'}))};
assert.equal(evaluate(quality,ctx).document_fidelity_passed,true);
assert.equal(evaluate(quality,ctx).ready_for_human_approval,false);
assert.equal(evaluate(quality,ctx).order_status,'Needs customer input');
const resolved=structuredClone(ctx);
resolved['Check Extraction and Prepare Order'].unresolved_topic_count=0;
resolved['Extract Physician Order Values'].unresolved_fields=[];
for(const q of Object.values(resolved['Extract Physician Order Values'].review_questions)){
 q.status='resolved_from_supplied_evidence';q.resolution='Synthetic fixture resolution, not a clinical decision.';q.sources=[{document_id:'protocol'}];
}
assert.equal(evaluate(quality,resolved).ready_for_human_approval,true,'Supported resolution enum must reach human approval, never automatic approval');
const missingQuestions=structuredClone(resolved);missingQuestions['Extract Physician Order Values'].review_questions={};
assert.equal(evaluate(quality,missingQuestions).ready_for_human_approval,false,'Missing review questions cannot vacuously pass');
const cases=[
 ['missing instruction',c=>c['Audit Generated Order Content'].item_checks.pop()],
 ['changed instruction',c=>c['Audit Generated Order Content'].item_checks[0].outcome='changed'],
 ['fabricated quote',c=>c['Audit Generated Order Content'].item_checks[0].observed_quote='THIS QUOTE IS NOT IN THE DOCUMENT'],
 ['duplicate IDs',c=>c['Audit Generated Order Content'].item_checks[1].instruction_id=c['Audit Generated Order Content'].item_checks[0].instruction_id],
 ['placeholder',c=>c['Read Back Generated Order'].rendered_order_text+=' [Drug name]'],
 ['unreadable file',c=>c['Audit Generated Order Content'].document_readable=false],
 ['missing review appendix',c=>c['Read Back Generated Order'].review_appendix_present=false],
 ['wrong protocol',c=>c['Read Back Generated Order'].document_protocol_number='OTHER-STUDY'],
 ['unsupported addition',c=>c['Audit Generated Order Content'].unexpected_instructions.push({text:'Invented rule'})],
 ['invented patient data',c=>c['Audit Generated Order Content'].patient_fields_blank=false],
];
for(const [name,mutate] of cases){const c=structuredClone(ctx);mutate(c);assert.equal(evaluate(quality,c).document_fidelity_passed,false,name);}
const result={baseline_instructions:p.instruction_manifest.length,baseline_blocking_issues:b.blocking_issues,unresolved_topics:p.unresolved_topic_count,synthetic_rejection_cases:cases.map(x=>x[0]),passed:true,limitation:'Formula regression tests do not validate clinical facts or actual Edit/Extract/Agent fidelity.'};
fs.writeFileSync(path.join(root,'formula-test-results.json'),JSON.stringify(result,null,2));
console.log(JSON.stringify(result,null,2));
