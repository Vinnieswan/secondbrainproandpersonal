from pathlib import Path
import json,re
from docx import Document
BASE=Path(__file__).parent
result=json.loads((BASE.parent/'final-project-determinations.json').read_text())['rows'][0]['result']
catalog=json.loads((BASE/'source-catalog-for-edit.json').read_text())
m={'project_name':result['project_permit'].split(' | ')[0],'project_context':'NextEra project example  |  Oregon site certificate  |  Public approval documents','determination':result['determination'],'summary':result['summary'],'next_action':result['next_action'],'document_count':str(result['document_count']),'candidate_count':str(result['candidate_requirement_count']),'question_count':str(len(result['unresolved_questions'])),'packet_limitations':result['packet_limitations']}
for i,o in enumerate(result['priority_requirements'],1):
 m.update({f'req_{i}_heading':f'Requirement {i}',f'req_{i}_action':o['provision']+'  '+o['required_action'],f'req_{i}_timing':o['trigger_and_timing'],f'req_{i}_scope':o['applicability_and_qualifications'],f'req_{i}_evidence':(o.get('required_evidence') or 'No completion evidence specified.')+' Responsible party: '+(o.get('responsible_party') or 'Not stated.'),f'req_{i}_source':o['source_document']+'; '+o['source_locator']})
for i,q in enumerate(result['unresolved_questions'],1):
 m.update({f'question_{i}_heading':f'Question {i}',f'question_{i}_text':q['question_for_specialist'],f'question_{i}_evidence':q['source_evidence'],f'question_{i}_next':q['suggested_next_step']})
for i,d in enumerate(result['source_documents'],1):
 c=catalog.get(d['file_name'],{});m.update({f'source_{i}_title':d['document_title'],f'source_{i}_metadata':str(c.get('issuer',d['issuer']))+' | '+str(c.get('date','Date not specified'))+' | '+d['document_status'],f'source_{i}_coverage':str(c.get('coverage','Complete supplied document.')),f'source_{i}_link':'Official source document'})
doc=Document(BASE/'NextEra_Permit_Determination_Template.docx')
paras=list(doc.paragraphs)+[p for t in doc.tables for row in t.rows for c in row.cells for p in c.paragraphs]
for p in paras:
 keys=re.findall(r'\{\{([^}]+)\}\}',p.text)
 if keys and all(k not in m for k in keys):
  p._element.getparent().remove(p._element);continue
 for run in p.runs:
  run.text=re.sub(r'\{\{([^}]+)\}\}',lambda mt:m.get(mt.group(1),''),run.text)
path=Path('/tmp/nextera-template-filled-preview.docx');doc.save(path);print(path)
