"""Reproducible local copies from the same template and determinations supplied to Atlas Edit.
These are not downloads of the native Atlas outputs. No LLM or extraction rerun.
"""
from pathlib import Path
import json,re,hashlib
from docx import Document
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
BASE=Path(__file__).parent
catalog=json.loads((BASE/'source-catalog-for-edit.json').read_text())
rows=json.loads((BASE.parent/'final-project-determinations.json').read_text())['rows']
projects=[('Wheatridge_III','NextEra subsidiary project example  |  Oregon site certificate'),('Wagon_Trail_Solar','NextEra subsidiary project example  |  Oregon site certificate'),('Wagon_Trail_Solar_II','NextEra subsidiary project example  |  Oregon site certificate'),('Sunstone_Solar','Comparable public project  |  Oregon Solar 1 LLC and Amazon transfer record'),('Boardman_Hemingway','Comparable public project  |  Idaho Power certificate holder')]
def link(p,label,url):
 h=OxmlElement('w:hyperlink');h.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True));r=OxmlElement('w:r');pr=OxmlElement('w:rPr');c=OxmlElement('w:color');c.set(qn('w:val'),'006AA6');pr.append(c);r.append(pr);t=OxmlElement('w:t');t.text=label;r.append(t);h.append(r);p._p.append(h)
manifest=[]
import sys
for row,(stem,context) in zip(rows,projects):
 if len(sys.argv)>1 and stem!=sys.argv[1]:continue
 result=row['result'];m={'project_name':result['project_permit'].split(' | ')[0],'project_context':context,'determination':result['determination'],'summary':result['summary'],'next_action':result['next_action'],'document_count':str(result['document_count']),'candidate_count':str(result['candidate_requirement_count']),'question_count':str(len(result['unresolved_questions'])),'packet_limitations':result['packet_limitations']};urls={}
 for i,o in enumerate(result['priority_requirements'],1):
  m.update({f'req_{i}_heading':f'Requirement {i}',f'req_{i}_action':o['provision']+'  '+o['required_action'],f'req_{i}_timing':o['trigger_and_timing'],f'req_{i}_scope':o['applicability_and_qualifications'],f'req_{i}_evidence':(o.get('required_evidence') if str(o.get('required_evidence','')).strip().lower() not in ('null','none','') else 'Not specified in the extracted requirement.')+' Responsible party: '+(o.get('responsible_party') if str(o.get('responsible_party','')).strip().lower() not in ('null','none','') else 'Not stated.'),f'req_{i}_source':o['source_document']+'; '+o['source_locator']})
  source=next((s for s in result['source_documents'] if s['document_title']==o['source_document'] or o['source_document'].startswith(s['file_name'])),None)
  if source:urls[f'req_{i}_source']=catalog.get(source['file_name'],{}).get('url')
 for i,q in enumerate(result['unresolved_questions'],1):
  m.update({f'question_{i}_heading':f'Question {i}',f'question_{i}_text':q['question_for_specialist'],f'question_{i}_evidence':q['source_evidence'],f'question_{i}_next':q['suggested_next_step']})
 for i,d in enumerate(result['source_documents'],1):
  c=catalog.get(d['file_name'],{});m.update({f'source_{i}_title':d['document_title'],f'source_{i}_metadata':str(c.get('issuer',d['issuer']))+' | '+str(c.get('date','Date not specified'))+' | '+d['document_status'],f'source_{i}_coverage':str(c.get('coverage','Complete supplied document.')),f'source_{i}_link':'Official source document'});urls[f'source_{i}_link']=c.get('url')
 doc=Document(BASE/'NextEra_Permit_Determination_Template.docx')
 if stem=='Wagon_Trail_Solar':
  for style in ('Normal','Body Text','Caption'):doc.styles[style].paragraph_format.space_after=Pt(5)
  doc.styles['Heading 2'].paragraph_format.space_before=Pt(10)
 paras=list(doc.paragraphs)+[p for t in doc.tables for row in t.rows for c in row.cells for p in c.paragraphs]
 for p in paras:
  keys=re.findall(r'\{\{([^}]+)\}\}',p.text)
  if keys and all(k not in m for k in keys):p._element.getparent().remove(p._element);continue
  url_key=next((k for k in keys if urls.get(k)),None)
  if url_key and url_key.startswith('source_'):
   p.clear();link(p,'Open official source document',urls[url_key]);continue
  for run in p.runs:run.text=re.sub(r'\{\{([^}]+)\}\}',lambda mt:m.get(mt.group(1),''),run.text)
  if url_key:p.add_run('  ');link(p,'Official document',urls[url_key])
  if keys and any(k.startswith('question_') and not k.endswith('_next') for k in keys):p.paragraph_format.keep_with_next=True
  if keys and any(k.startswith('source_') and not k.endswith('_link') for k in keys):p.paragraph_format.keep_with_next=True
 for para in doc.paragraphs:
  if stem=='Wagon_Trail_Solar' and para.text.startswith('Full register and source files:'):
   para._element.getparent().remove(para._element);continue
  if para.text in ('Questions and amendment relationships','Source documents and coverage'):para.paragraph_format.page_break_before=False;para.paragraph_format.space_before=Pt(20)
 for table in doc.tables:
  borders=OxmlElement('w:tblBorders')
  for edge in ('top','left','bottom','right','insideH','insideV'):
   e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');borders.append(e)
  table._tbl.tblPr.append(borders)
 doc.core_properties.title=result['project_permit'].split(' | ')[0]+' permit requirements determination'
 doc.core_properties.comments='Local report copy generated from the same structured determination and template used by the completed Atlas Edit node.'
 out=BASE/'reports'/(stem+'_Permit_Determination.docx');out.parent.mkdir(exist_ok=True);doc.save(out)
 manifest.append({'file':out.name,'project':m['project_name'],'origin':'Local reproducible copy from Atlas determination input and shared Word template; not a download of native Edit output','sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size})
 print(out)
if len(sys.argv)>1:
 prior=json.loads((BASE/'local-report-manifest.json').read_text());manifest=[next((m for m in manifest if m['file']==old['file']),old) for old in prior]
(BASE/'local-report-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
