import json
import re
import importlib.util
from pathlib import Path
from datetime import datetime, timezone
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT

BASE = Path(__file__).resolve().parents[1]
MD = BASE / 'outputs/2026-11-23-deep-account-dossier.md'
RUN = BASE / 'outputs/Reducto Account POVs/Plante Moran (2026-11-23)'
SKILL = Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/.agents/skills/reducto-account-pov')
now = datetime.now(timezone.utc).isoformat()
text = MD.read_text()
urls = list(dict.fromkeys(re.findall(r'\]\((https?://[^)]+)\)', text)))
dates = {
 'from-ai-excitement-to-ai-value':'2026-06-30',
 'clawing-out-of-the-ai-budgeting-bog':'2026-08-21',
 'inside-our-approach-to-scaling-ai-responsibly':'2026-09-01',
 'thomson-reuters-cocounsel-at-plante-moran':'2025-11-20',
 'how-plante-moran-is-bringing-people-processes-and-technology-together':'2026-07-08',
 'ja-del-rio-becomes-a-plante-moran-firm':'2026-05-06; announced effective 2026-07-01',
 'pm-celebrates-28-years-on-fortune-100-best-companies-to-work-for':'2026-04-01',
 'how-plante-moran-strengthened-its-digital-backbone-to-accelerate-growth':'2024-10-10',
 'benchmark-case-study':'2025-06-18',
 'credit-usage':'Prices effective 2026-09-01'
}
sources=[]
for i,u in enumerate(urls,1):
 d=next((v for k,v in dates.items() if k in u),None)
 sources.append({'id':f'P{i:02}', 'provider':'web search/open', 'url':u, 'publication_or_event_date':d, 'retrieved_at':now, 'coverage':'Reviewed web text or first-party indexed page. Linked in dossier; not a full copyrighted-page archive. Undated career listings show current responsibilities, not verified launch or posting dates.'})
registry={'account':'plante-moran','as_of':'2026-11-23 America/New_York','retrieved_at':now,'public_sources':sources,
 'permitted_source_excerpts':[
  {'url':'https://www.plantemoran.com/services/audit','excerpts':['risks in data and documentation','system of quality management','SOC-1 and SOC-2 reports']},
  {'url':'https://careers.plantemoran.com/ai-data-engineer/job/8E736DCABBE5EE1B1B7B363DA0A2E59F','excerpts':['governed solutions']}
 ],
 'internal_evidence':[
  {'provider':'Gmail','source_id':'1a20a2aa77be657e','event_date':'2026-11-23T15:48:05-05:00','coverage':'Full returned plain-text body saved separately; seller-authored, no customer reply','path':'sources/email/1a20a2aa77be657e.json'},
  {'provider':'Gmail','source_id':'1a1d6f6003185f1f','event_date':'2026-11-13','coverage':'Previously preserved original SDR readout, secondhand account characterization','path':'sources/email/1a1d6f6003185f1f.md'},
  {'provider':'Nooks','source_id':'5ad84387-941e-464f-996c-6e23a3bcf88d','event_date':'2026-11-12','coverage':'Previously saved AI summary only; full transcript unavailable','path':'sources/nooks/2026-11-12-booking-call.md'}
 ],
 'fresh_source_checks':{'gmail':{'query':'"Plante Moran" OR from:plantemoran.com OR to:plantemoran.com','results':5,'pagination_exhausted':True,'customer_reply_or_sample_found':False},'gong':{'provider':'gong_reducto_mcp','account_filter':'Plante','participant_filter':'fred.deletter@plantemoran.com','limit':100,'offset':0,'both_results':[],'coverage':'Empty returned listings; no transcript claimed.'}},
 'limitations':['No customer documents inspected','No full customer transcript retrieved','Incumbent, actual volume, budget and buying authority unknown','Proposed workflows, ROI and stakeholder buying roles are inferences','No native Reducto Microsoft connector verified','r-1 mini does not process spreadsheets']}
(BASE/'sources/deep-dossier-2026-11-23.json').write_text(json.dumps(registry,indent=2)+'\n')

use_cases=['Accurately parse and extract financial statements for audit evidence preparation.','Preserve table relationships and source references across scanned audit evidence.','Prepare tax packets for workpapers with fields reviewers can verify.']
r={
 'company':'Plante Moran','domain':'plantemoran.com','vertical':'Audit, tax, consulting and wealth management','headcount':'4,500+ in May 2026 expansion announcement','buyer_type':'INTERNAL','fit':'HOT',
 'fit_reason':'HOT for strategic prioritization: document AI, accuracy and audit requirements observed; complex files and volume inferred; June 30 technology investment plan is a current strategic signal. Commercially unqualified: incumbent satisfactory, exact workflow, spend and evaluation owner unknown.',
 'overview':'Private professional services firm. Primary opportunity is internal document infrastructure for service delivery; secondary hypothesis is reusable ingestion for client AI consulting.',
 'documents':'Audit documentation, contracts, internal documents/templates and tax workpapers supported. Financial statements, invoices, bank evidence, K-1/1099 packets and Excel diligence schedules are proposed discovery examples, not inspected customer inputs.',
 'edge_cases':'Hypotheses: poor scans, cross-page tables, repeated headers, financial footnotes, entity/year associations, mixed packets and merged spreadsheet cells.',
 'volume':'Institutional scale inferred from 4,500+ professionals and recurring practice work; no measured page or file volume.',
 'ai_use_case':'Observed audit AI; current roles describe Fabric/Azure governed data platform and Copilot Studio/Power Platform agent delivery. Northstar exists; its ingestion architecture is unknown.',
 'current_approach':'Unnamed satisfactory extraction provider per Nooks AI summary and SDR email. CoCounsel audit AI confirmed separately. Microsoft platform direction does not identify Azure Document Intelligence as incumbent.',
 'consequences':'Hypotheses: incorrect entity, year, amount or source could contaminate workpapers or downstream AI and add review effort; no observed failure in current extraction.',
 'top_signals':['ai_ml_on_documents observed 20','complex_documents inferred 7','accuracy_requirements observed 13','high_document_volume inferred 7','ai_ml_usage_general observed 10','compliance_audit observed 6','Total 63/75'],
 'situational_events':['2026-06-30: firm states multiyear technology investment intention exceeding $500M; not an AI budget','2026-08-21: CIO interview details AI spend governance','2026-07-08: tax workflow modernization case summary','2026-11-23: current engineering and practice product roles observed; posting dates unverified'],
 'biggest_pain':'Inferred: extending reliable document processing to more workflows while keeping total cost and engineering effort predictable.',
 'where_it_breaks':'Investigate conversion of client source material into accepted downstream data. No confirmed current failure.',
 'consequence_if_unfixed':'If cost or review constrains expansion, useful professional capacity and AI business cases may suffer. This hypothesis may fail if current quality and costs are excellent.',
 'why_reducto':'Compare layout-preserving Parse, schema Extract, splitting and citations on one approved workflow. Use configured current pricing; r-1 mini cannot process spreadsheets. No performance superiority demonstrated.',
 'recommended_angle':'Start with Frederique and the existing workflow owner; compare equivalent quality and total cost, then engage the relevant practice sponsor. Keep consulting expansion a separate discovery path.',
 'use_cases':use_cases,'use_case_why':['Audit evidence is a confirmed service context; files and need require discovery.','Validate row, period and source relationships with an actual reviewer.','Test reviewer effort and completeness without substituting for tax calculations.'],
 'leader_opener':'Where does document processing become expensive as AI usage grows? Asking because your CIO has described consumption costs and business cases as priorities for scaling AI.',
 'doer_opener':'What output and evidence would a new parser need to match? Asking because keeping downstream behavior stable matters when the current extraction already works.',
 'trigger_event':'June technology investment plan and August AI cost-governance comments, not a confirmed purchase deadline.',
 'peer_proof':'Benchmark provides relevant mixed-file diligence context; its outcomes are not forecasts for Plante Moran.',
 'insight_line':'If extraction is satisfactory, compare the cost of an accepted downstream result.',
 'value_hypothesis':'Preserve document quality while lowering the cost of approved AI workflows.',
 'subject_lines':['Document cost at scale','A comparable extraction test','Evidence for the next AI workflow'],
 'linkedin_example':text.split('**Example LinkedIn message to adapt:** ')[1].split('\n')[0],
 'email_example':text.split('**Example email to adapt:**\n\n')[1].split('\n## Evidence coverage')[0].strip(),
 'sources':urls}
assert all(len(x.split())<=12 for x in use_cases)
assert len(r['leader_opener'].split())<=35 and len(r['doer_opener'].split())<=35
assert len(r['linkedin_example'])<300
RUN.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('pov_renderer',SKILL/'scripts/render_outputs.py')
renderer=importlib.util.module_from_spec(spec); spec.loader.exec_module(renderer)
renderer.write_csv([r],RUN/'Plante Moran - Reducto POV.csv')
(RUN/'source').mkdir(exist_ok=True)
(RUN/'source/results.json').write_text(json.dumps([r],indent=2)+'\n')
renderer.write_md([r],RUN/'source/Plante Moran - Reducto POV.md','2026-11-23','Reducto Account POV Plante Moran')

# The complete requested analysis is the Word deliverable, rather than only the CSV summary.
doc=Document(); section=doc.sections[0]
section.page_width=Inches(8.5); section.page_height=Inches(11)
section.top_margin=section.bottom_margin=Inches(.7)
section.left_margin=section.right_margin=Inches(.7)
normal=doc.styles['Normal']; normal.font.name='Calibri'; normal.font.size=Pt(11)
normal.paragraph_format.space_after=Pt(5)
normal.paragraph_format.line_spacing=1.05
for name,size in [('Title',25),('Subtitle',11),('Heading 1',16),('Heading 2',12)]:
 s=doc.styles[name]; s.font.name='Calibri'; s.font.size=Pt(size); s.font.color.rgb=RGBColor(0,0,0)
 s.paragraph_format.keep_with_next=True
 if name.startswith('Heading'): s.paragraph_format.space_before=Pt(12); s.paragraph_format.space_after=Pt(6)

def inline(p,s):
 # Markdown inline tokens become native hyperlinks and bold text.
 pattern=r'(\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*)'
 pos=0
 for m in re.finditer(pattern,s):
  p.add_run(s[pos:m.start()])
  if m.group(2):
   link=OxmlElement('w:hyperlink'); target=m.group(3)
   if not target.startswith('http'): target=str((MD.parent/target).resolve())
   rid=p.part.relate_to(target,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
   link.set(qn('r:id'),rid); run=OxmlElement('w:r'); rp=OxmlElement('w:rPr')
   col=OxmlElement('w:color'); col.set(qn('w:val'),'184F78'); rp.append(col); run.append(rp)
   txt=OxmlElement('w:t'); txt.text=m.group(2); run.append(txt); link.append(run); p._p.append(link)
  else:p.add_run(m.group(4)).bold=True
  pos=m.end()
 p.add_run(s[pos:])

def make_table(lines):
 rows=[[x.strip() for x in l.strip().strip('|').split('|')] for l in lines]
 rows=[r for r in rows if not all(re.fullmatch(r'[-: ]+',x) for x in r)]
 n=len(rows[0]); t=doc.add_table(rows=0,cols=n); t.autofit=False
 widths=([.45,2.05,2.05,2.55] if n==4 and rows[0][0]=='Priority' else [7.1/n]*n)
 if n==4 and rows[0][0]=='Workflow':widths=[1.15,2.2,2.05,1.7]
 if n==4 and rows[0][0]=='Hypothesis':widths=[1.45,1.8,2.1,1.75]
 if n==4 and rows[0][0]=='ICP signal':widths=[1.55,1.15,.6,3.8]
 for c,w in zip(t.columns,widths):c.width=Inches(w)
 for ri,vals in enumerate(rows):
  cells=t.add_row().cells
  trpr=cells[0]._tc.getparent().get_or_add_trPr()
  cant=OxmlElement('w:cantSplit');trpr.append(cant)
  if ri==0:
   repeat=OxmlElement('w:tblHeader');trpr.append(repeat)
  for ci,(cell,val) in enumerate(zip(cells,vals)):
   cell.width=Inches(widths[ci]); cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   pr=cell._tc.get_or_add_tcPr(); borders=OxmlElement('w:tcBorders')
   for edge in ['top','left','bottom','right']:
    el=OxmlElement('w:'+edge);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'4');el.set(qn('w:color'),'D9D9D9');borders.append(el)
   pr.append(borders)
   margins=OxmlElement('w:tcMar')
   for edge in ['top','left','bottom','right']:
    el=OxmlElement('w:'+edge);el.set(qn('w:w'),'85');el.set(qn('w:type'),'dxa');margins.append(el)
   pr.append(margins)
   shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'E4EAF0' if ri==0 else ('F7F8FA' if ri%2==0 else 'FFFFFF'));pr.append(shade)
   if ri==0 and val=='Priority':val='Rank'
   p=cell.paragraphs[0];p.paragraph_format.space_after=Pt(3);p.paragraph_format.space_before=Pt(3);inline(p,val)
   for run in p.runs:run.font.size=Pt(9.5);run.bold=ri==0
   if ri==0:p.paragraph_format.keep_with_next=True
 doc.add_paragraph().paragraph_format.space_after=Pt(0)

lines=text.splitlines();i=0
while i<len(lines):
 l=lines[i]
 if l.startswith('|'):
  buf=[]
  while i<len(lines) and lines[i].startswith('|'):buf.append(lines[i]);i+=1
  make_table(buf);continue
 if not l.strip():i+=1;continue
 if l.startswith('# '):inline(doc.add_paragraph(style='Title'),l[2:])
 elif l.startswith('## '):inline(doc.add_paragraph(style='Heading 1'),l[3:])
 elif l.startswith('### '):inline(doc.add_paragraph(style='Heading 2'),l[4:])
 elif re.match(r'^\d+\. ',l):inline(doc.add_paragraph(),l)
 elif l.startswith('- '):inline(doc.add_paragraph(style='List Bullet'),l[2:])
 else:inline(doc.add_paragraph(),l.strip())
 i+=1
for tree in [doc.styles.element,doc.element]:
 for border in list(tree.xpath('.//w:pBdr')):border.getparent().remove(border)
doc.core_properties.title='Plante Moran account dossier and Reducto opportunity analysis'
doc.core_properties.author='Reducto'
doc.core_properties.subject='Business, stakeholders, late 2026 AI initiatives, and Reducto opportunities'
out=RUN/'Plante Moran - Reducto POV.docx';doc.save(out)
print(json.dumps({'docx':str(out),'csv':str(RUN/'Plante Moran - Reducto POV.csv'),'public_sources':len(urls),'words':len(text.split()),'validation':'Use-case and opener word caps and LinkedIn length passed'},indent=2))
