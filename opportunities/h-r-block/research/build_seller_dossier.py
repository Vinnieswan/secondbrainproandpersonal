from pathlib import Path
import json, sys

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / 'Reducto Account POVs' / 'H&R Block (2026-10-22)'
SRC = RUN / 'source'
SRC.mkdir(parents=True, exist_ok=True)

sources = [
 ('1', 'H&R Block customer call', 'June 25 2026', 'https://notes.granola.ai/d/955af9cf-3625-4649-8a49-87d9350f73c7', 'Azure incumbent, document mix, channel constraints; full transcript reviewed.'),
 ('2', 'H&R Block workflow reconnect', 'July 30 2026', 'https://notes.granola.ai/d/fbda0523-1e29-4b1c-802b-520dfa539557', 'Payload, review, integration, director and historical implementation window.'),
 ('3', 'Bob Crawford evaluation pause', 'September 2 2026', 'https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a06246210da6cd8', 'Latest customer response located; explicit bandwidth pause.'),
 ('4', 'Internal closed lost forecast', 'September 4 2026', 'https://reductoai.slack.com/archives/C0BMY7VU84X/p1788549491410249', 'Corroborates CRM disposition and historical seller estimate.'),
 ('5', 'FY2026 earnings transcript', 'August 11 2026', 'https://investors.hrblock.com/static-files/7da5a5ad-c5aa-4b26-87e2-c6772d5a2702', 'Consultative pilot expansion, operating model and automation investments.'),
 ('6', 'FY2026 Form 10 K', 'Filed August 14 2026', 'https://www.sec.gov/Archives/edgar/data/12659/000001265926000026/hrb-20260630.htm', 'Business structure, financial scale, employees and seasonality.'),
 ('7', 'Block Advisors year end readiness service', 'Accessed October 22 2026', 'https://www.blockadvisors.com/small-business-tax-preparation/tax-pro-services/year-end-tax-filing-readiness-service/', 'Documents organized and service outputs; not evidence of inefficiency.'),
 ('8', 'Wave receipt automation', 'Accessed October 22 2026', 'https://www.waveapps.com/receipts', 'Existing receipt OCR and bookkeeping automation.'),
 ('9', 'H&R Block Tax Notice Services', 'Accessed October 22 2026', 'https://www.hrblock.com/tax-notice-services/', 'Service exists; queue size and workflow performance unverified.'),
 ('10', 'Current Atlas guide', 'Updated October 21 2026', 'https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65', 'Documented UI, processing, review, export and data behavior.'),
 ('11', 'Internal Atlas guide', 'Updated September 6 2026', 'https://app.notion.com/p/3ab4a78a1c87810db1a5ec9e98ad71a9', 'Product scope, limitations, integration and retention boundaries.'),
 ('12', 'Atlas API roadmap', 'Updated October 16 2026', 'https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1', 'Broader API and embedded review remain selected-partner scope.'),
 ('13', 'H&R Block executive directory', 'Accessed October 22 2026', 'https://www.hrblock.com/tax-center/hr-block-executives/', 'Current executive roles; detailed official biographies linked in project.'),
 ('14', 'Internal qualification review', 'August 5 2026', 'https://notes.granola.ai/d/dc6b1713-3ddd-42ec-8d25-973c299d3b55', 'Unresolved business metrics, authority and purchase path.'),
]

r = {
 'company':'H&R Block', 'domain':'hrblock.com', 'vertical':'Tax preparation and small-business services',
 'headcount':'4,600 regular full-time associates; approximately 73,400 at FY2026 seasonal peak [6]',
 'buyer_type':'INTERNAL', 'classification':'INTERNAL with PRODUCT opportunities in DIY and embedded workflows', 'fit':'HOT',
 'fit_reason':'HOT structural Reducto fit: document AI, difficult brokerage packets, consequential accuracy, institutional scale, AI adoption and explicit security review observed; announced plans for FY2027 automation investment provide timing context. Atlas commercial readiness remains unqualified: prior opportunity Closed Lost for Timing, with no validated budget or renewed priority.',
 'overview':'H&R Block combines company/franchise assisted tax, virtual services, DIY software, Block Advisors, Wave and adjacent financial products. FY2026 revenue was $3.945 billion. Start with the existing assisted-tax relationship; requalify a bounded exception workflow before building another demo. [1-6]',
 'documents':'Consumer tax: W-2, 1098, 1099-INT, 1099-R and consolidated brokerage 1099. Small business: receipts, statements, income/expense records. Notices: authority letters and supporting case evidence. [1,2,7,9]',
 'edge_cases':'Brokerage packages combine multiple 1099 types and transaction tables. Corrected versions, duplicate summary/detail totals, missing pages and cross-year packets are evaluation cases to confirm. W-2 handling was described as solved; K-1s were not high-volume for the interviewed team. [1]',
 'volume':'FY2026 included 11.3 million U.S. assisted returns; this measures business scale, not eligible packets, pages or Atlas volume. Document counts, eligible share, review workload and peak throughput remain unvalidated. [6]',
 'ai_use_case':'Verified Azure Document Intelligence and Content Understanding in extraction; public AI Tax Assist and professional tools are separate capabilities. Do not infer AI Tax Assist reads every uploaded document. [1,6]',
 'current_approach':'Bob reported Azure Document Intelligence plus Content Understanding, direct Microsoft collaboration, favorable pricing and escalation. Extraction feeds existing tax-preparation experiences; tax pros validate, find gaps and seek client information. Existing tax-law rules remain in H&R Block systems. [1,2]',
 'consequences':'Hypothesis: residual document exceptions add review and client re-contact work. An incorrect field can create downstream risk if existing software and professional checks fail; no error-to-filing failure chain, savings or error rate was established.',
 'top_signals':[
  'ai_ml_on_documents: observed; customer confirms Azure extraction [1]',
  'complex_documents: observed; brokerage packages containing several 1099 types are difficult [1]',
  'accuracy_requirements: observed; customer prioritizes accuracy and describes validation [1,2]',
  'high_document_volume: observed institutional scale; 11.3 million assisted returns, not document volume [6]',
  'ai_ml_usage_general: observed; enterprise AI tools and automation investment [5,6]',
  'compliance_audit: observed; security review and scrutiny of client data leaving systems [2]'],
 'situational_events':['2026-08-11: plans to expand five-office consultative pilot to full designated market area in tax season 2027 [5]','2026-09-02: customer pauses evaluation for bandwidth; opportunity Closed Lost for Timing [3,4]'],
 'biggest_pain':'Hypothesis: hard brokerage packets still require material checking and re-contact after the extraction already in place.',
 'where_it_breaks':'Potential gap between extracted document fields and a reviewed, consolidated payload in assisted tax. Current burden and ownership must be confirmed.',
 'consequence_if_unfixed':'Possible continued professional effort on mechanical checks during seasonal capacity pressure; magnitude unknown.',
 'why_reducto':'Atlas can add configured comparisons, aggregation, cited exceptions and reviewed handoff around Reducto extraction. It must demonstrate incremental value versus Azure plus current tools. If only extraction is missing, direct APIs are the cleaner route. [10-12]',
 'recommended_angle':'Vinnie requalifies Bob Crawford; seek Mike Brown and assisted-tax outcome owner if interest returns. Ask what changed since the pause and inspect one unresolved brokerage packet. Do not assume a new UI or production window.',
 'use_cases':['Accurately parse and extract data from brokerage 1099s for assisted review.','Compare brokerage summaries and transaction tables under explicit reconciliation rules.','Give tax professionals cited exceptions before they exercise tax judgment.'],
 'use_case_why':['Brokerage documents were directly identified as harder than standard forms. [1]','Tests whether Atlas adds value beyond the incumbent extraction endpoint. [2,10]','Keeps factual preparation separate from advice, calculation and filing. [2]'],
 'leader_opener':'Does document checking limit the consultative pilot? Asking because the August expansion plan puts professional time at the center, while extraction already exists.',
 'doer_opener':'Which brokerage packets still need manual repair after Azure extraction? Asking because you described that tail as harder, while W-2 handling already works.',
 'trigger_event':'The August 11 earnings call plans a broader consultative pilot for tax season 2027. Confirm whether residual document work is on that program and whether an evaluation slot remains.',
 'peer_proof':'',
 'insight_line':'A complete set of uploaded documents is not the same as complete client information.',
 'value_hypothesis':'Reduce the work between extracted brokerage facts and a professional-ready case, if a measured residual gap remains.',
 'subject_lines':['the brokerage packet handoff','revisiting the September pause','document work in the consultative pilot'],
 'linkedin_example':'Bob, has the bandwidth picture changed since September? You described brokerage packets as the harder tail. I would value comparing one current case and the checks after extraction before revisiting a broader workflow.',
 'email_example':"Subject: the brokerage packet handoff\n\nHi Bob,\n\nHas the bandwidth picture changed since we paused in September?\n\nYou described brokerage packets as the harder tail, with tax pros still finding gaps after extraction. The August plan to expand the consultative pilot makes me curious whether that work is now a priority for your team.\n\nI propose a short working session around one current example: what Azure returns, what the professional repairs, and the structured handoff you want. That would tell us whether an API change or a small Atlas workflow is worth testing.\n\nWould that be useful?\n\nVinnie",
 'sources':[x[3] for x in sources],
 'source_register':[dict(zip(['id','title','date','url','supports'],x)) for x in sources],
 'commercial_status':{'opportunity':'H&R Block Land','stage':'Closed Lost','reason':'Timing','closed':'2026-09-02','owner':'Vinnie Vaswani','historic_amount':'$400,000 seller estimate only; not verified budget'},
 'ranked_hypotheses':[
  {'rank':1,'workflow':'Assisted brokerage packet checks','importance':5,'evidence':'5 difficulty / 3 burden','atlas_fit':3,'entry':4,'route':'Requalify Bob; compare current Atlas orchestration with direct API baseline','reject':'No measurable residual work or timing remains blocked'},
  {'rank':2,'workflow':'Block Advisors readiness and bookkeeping exceptions','importance':4,'evidence':3,'atlas_fit':5,'entry':2,'route':'Separate operations discovery; strongest potential Atlas reviewer cohort','reject':'Existing suite solves it, UI adds work, or faster work harms economics'},
  {'rank':3,'workflow':'Tax notice evidence assembly','importance':3,'evidence':2,'atlas_fit':4,'entry':2,'route':'Verify repeatable factual intake; professional validates all deadlines','reject':'Low volume or interpretation dominates'},
  {'rank':4,'workflow':'Corporate invoice and support checks','importance':2,'evidence':1,'atlas_fit':3,'entry':1,'route':'Park until named owner demonstrates unmet packet review','reject':'ERP/AP incumbent already solves it'},
  {'rank':5,'workflow':'DIY hard document fallback','importance':5,'evidence':5,'atlas_fit':1,'entry':3,'route':'Direct API inside existing product; test cost and tail latency','reject':'Atlas adds runtime or UI cost without needed orchestration'}],
 'research_date':'2026-10-22',
 'supersedes':'July 2 2026 POV conclusions on unconfirmed incumbent, W-2 pain and extraction-to-litigation causality; see research/prior-pov-corrections.md.'
}

data_path = ROOT / 'research' / 'seller-results.json'
if '--data' in sys.argv:
 data_path.write_text(json.dumps([r], indent=2, ensure_ascii=False))
 print(data_path)
 raise SystemExit

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT

doc=Document()
sec=doc.sections[0]
sec.top_margin=Inches(.65); sec.bottom_margin=Inches(.65)
sec.left_margin=Inches(.7); sec.right_margin=Inches(.7)
sec.page_width=Inches(8.5); sec.page_height=Inches(11)
for n in ['Normal','Title','Subtitle','Heading 1','Heading 2','Heading 3']:
 s=doc.styles[n]; s.font.name='Arial'; s.font.color.rgb=RGBColor(0,0,0)
 s.paragraph_format.space_after=Pt(7)
 if n=='Normal': s.font.size=Pt(10); s.paragraph_format.line_spacing=1.06
 if n=='Title': s.font.size=Pt(25); s.paragraph_format.space_after=Pt(8)
 if n=='Subtitle': s.font.size=Pt(11)
 if n=='Heading 1': s.font.size=Pt(16); s.paragraph_format.space_before=Pt(10)
 if n=='Heading 2': s.font.size=Pt(11.5); s.paragraph_format.space_before=Pt(8)
for s in ['List Bullet','List Number']:
 doc.styles[s].font.name='Arial'; doc.styles[s].font.size=Pt(10)
 doc.styles[s].paragraph_format.space_after=Pt(5)

def p(text, label=None, style=None):
 x=doc.add_paragraph(style=style)
 if label: x.add_run(label+(' ' if label.endswith('.') else ': ')).bold=True
 x.add_run(text)
 return x
def h(text): doc.add_heading(text, level=1)
def h2(text): doc.add_heading(text, level=2)
def page(): doc.add_page_break()
def table(headers,rows,widths,font=9.4):
 t=doc.add_table(rows=1,cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
 for col,w in zip(t.columns,widths): col.width=Inches(w)
 for j,v in enumerate(headers): t.cell(0,j).text=v
 for row in rows:
  cells=t.add_row().cells
  for j,v in enumerate(row): cells[j].text=str(v)
 for i,row in enumerate(t.rows):
  trPr=row._tr.get_or_add_trPr(); no=OxmlElement('w:cantSplit'); trPr.append(no)
  if i==0: repeat=OxmlElement('w:tblHeader'); trPr.append(repeat)
  for j,c in enumerate(row.cells):
   c.width=Inches(widths[j]); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   tcPr=c._tc.get_or_add_tcPr(); mar=OxmlElement('w:tcMar')
   for side in ['top','left','bottom','right']:
    a=OxmlElement('w:'+side); a.set(qn('w:w'),'85'); a.set(qn('w:type'),'dxa'); mar.append(a)
   tcPr.append(mar)
   borders=OxmlElement('w:tcBorders')
   for edge in ['top','left','bottom','right']:
    e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');borders.append(e)
   tcPr.append(borders)
   sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'24374B' if i==0 else ('F2F5F7' if i%2 else 'FFFFFF'));tcPr.append(sh)
   for para in c.paragraphs:
    para.paragraph_format.space_after=Pt(2);para.paragraph_format.line_spacing=1.02
    if j==0 and len(headers)>3: para.alignment=WD_ALIGN_PARAGRAPH.CENTER
    for run in para.runs:
     run.font.name='Arial';run.font.size=Pt(font)
     if i==0:run.bold=True;run.font.color.rgb=RGBColor(255,255,255)
 doc.add_paragraph().paragraph_format.space_after=Pt(1)
 return t
def link(para,label,url):
 rid=para.part.relate_to(url,RT.HYPERLINK,is_external=True)
 hl=OxmlElement('w:hyperlink');hl.set(qn('r:id'),rid)
 rr=OxmlElement('w:r');pr=OxmlElement('w:rPr');color=OxmlElement('w:color');color.set(qn('w:val'),'24527A');pr.append(color);rr.append(pr)
 tt=OxmlElement('w:t');tt.text=label;rr.append(tt);hl.append(rr);para._p.append(hl)

doc.core_properties.title='H&R Block account POV for Reducto Atlas'
doc.core_properties.subject='Account research and conditional workflow opportunity'
doc.core_properties.author='Reducto'

# Page 1
doc.add_paragraph('H&R Block account POV',style='Title')
doc.add_paragraph('Reducto Atlas   |   October 22 2026',style='Subtitle')
p('Requalify the existing assisted-tax relationship around a bounded brokerage-document exception workflow. Atlas earns a place only if it reduces work after extraction and fits H&R Block\'s existing interface.', 'Recommendation')
p('HOT structural Reducto fit. Commercial status: Closed Lost for Timing; Atlas readiness remains unqualified. This distinction governs the next action.', 'Fit and readiness')
h2('Start with the relationship already established')
p('Vinnie Vaswani owns the account and the H&R Block Land opportunity. Bob Crawford, the document-extraction engineering manager, paused evaluation on September 2 because of bandwidth. Mike Brown was named as his director; his participation and purchasing authority remain unconfirmed. The historical $400,000 CRM estimate is not a verified budget. [1-4,14]')
h2('The business context')
p('H&R Block serves customers through company and franchise offices, virtual assisted tax, DIY software, Block Advisors and Wave. FY2026 revenue was $3.945 billion; U.S. assisted preparation contributed $2.561 billion. Its 11.3 million U.S. assisted returns indicate institutional scale, not addressable Atlas volume. The company reports one operating segment. [6]')
p('Management plans to expand a five-office consultative pilot to a designated market area for tax season 2027, with technology taking collection and entry work off professionals. This gives the hypothesis strategic relevance; it does not establish that Bob owns the program or that an evaluation window remains. [5]')
h2('The strongest evidence and its limits')
p('Bob described W-2s as solved and brokerage packages containing multiple 1099 types as harder. Azure Document Intelligence and Content Understanding already work, with favorable Microsoft economics and a direct escalation relationship. Tax professionals validate extracted data, identify gaps and return to clients. Documents alone do not contain every required client fact. [1,2]')
p('The July Atlas demo explored a consolidated data payload. Bob preferred APIs and a completion webhook into existing systems, rather than a new spreadsheet experience. Tax calculations in the mock demo were seller assumptions, not a validated production capability or agreed scope. [2]')
h2('Why change and why Atlas')
p('If residual checks consume material professional time, use cited facts, explicit comparisons and a reviewed handoff to reduce that effort. Atlas adds workflow configuration, aggregation and review around the same underlying extraction models. If only extraction needs to improve, evaluate the direct APIs. No savings, budget or production timeline is established. [10-12]')

# Page 2
page();h('Ranked workflows and product route')
p('All five workflows are hypotheses. Scores are qualitative: importance / evidence / Atlas fit / practical entry, each out of five. They are not a forecast or ROI estimate.')
table(['Rank and workflow','Scores','Proposed entry and route','Reason to stop'],[
 ('1  Assisted brokerage packet checks','5/5*/3/4','Requalify Bob; compare direct API baseline with scoped Atlas orchestration.','Timing stays blocked or checks already work well.'),
 ('2  Block Advisors readiness and bookkeeping','4/3/5/2','Find service owner; test one entity-period packet with a willing review cohort.','Existing suite covers the tail; extra UI or lost billable work offsets value.'),
 ('3  Tax notice evidence assembly','3/2/4/2','Validate recurring factual intake; specialist reviews dates, evidence and next action.','Low volume or tax/legal interpretation dominates.'),
 ('4  Corporate invoice support checks','2/1/3/1','Park until an AP owner shows material manual packet checking.','ERP or AP automation already solves it.'),
 ('5  DIY hard document fallback','5/5/1/3','Direct API within existing product; benchmark cost and tail latency.','Atlas runtime or UI adds work without incremental value.')],[2.0,.65,2.45,2.0],9.1)
p('*H1 evidence is five for document difficulty and three for the size of the exception burden. H2 fit assumes reviewers will use Atlas; its pain is unmeasured. Service evidence: [7-9]. Customer evidence: [1,2].')
h2('Bound the first workflow')
p('Inputs: approved sample packet, authoritative case ID and year, expected inventory and explicit checking rules. Extract source-cited raw values; compare agreed totals and identities; flag ambiguous versions, missing expected sections and unsupported types. A reviewer verifies the facts before a structured handoff. Tax advice, tax calculation, client questions and filing remain with H&R Block.')
p('Do not treat one completed row as a complete packet. Specify a packet manifest, completion rules, failed-row handling, corrected-document versions and idempotent delivery. Missing-document checks only compare against an approved expected list; they cannot prove unseen information does not exist.')
h2('Choose a supported deployment')
p('Validate current Atlas API intake and webhook output with human review in H&R Block\'s application. A small team using Atlas review is a separate option. Broader workflow API/SDK and Atlas-managed embedded review were still selected design-partner scope in the October 16 roadmap. No general-availability date or tax-season launch should be promised. [10-12]')
p('Atlas stores documents and history for review. Confirm Atlas-specific retention, audit controls, deployment, accessibility, security and peak-load commitments; do not carry over API deletion or deployment promises. [10,11]')

# Page 3
page();h('People and the next decision')
p('Begin with the known technical relationship. Executive names below are verified roles or dated meeting references, not evidence of sponsorship or budget authority. Current public roles were checked October 22. [1,2,13]')
table(['Person','Verified role or relationship','Proposed relevance'],[
 ('Vinnie Vaswani','Reducto CRM account and deal owner','Coordinate requalification and all account touches.'),
 ('Bob Crawford','Engineering manager owning document extraction; June 25 customer call','Technical evaluator; confirm current remit and bandwidth.'),
 ('Mike Brown','Bob\'s director, identified July 30','Possible sponsor; exact title, participation and authority unconfirmed.'),
 ('Mark Darling','Chief Retail Officer','Route to assisted process owner and consultative operating metrics.'),
 ('Piritta van Rijn','Chief Product Officer','Product ownership for existing customer and professional experiences.'),
 ('Scott Manuel','Chief Strategy and Operations Officer','AI, engineering, operations, data science and customer care context.'),
 ('Dara Redler','Chief Legal and Administrative Officer','Security, enterprise risk and professional-governance stakeholders.'),
 ('Tiffany Mason','Chief Financial Officer','Financial scrutiny once a measured business case exists.')],[1.5,2.65,2.95],9.2)
p('Nicole Chang and Nathan Rigney were part of the earlier NDA/testing thread. Reconfirm roles before using this route. Adit sent Chris Linderwell product outreach in July; outbound activity does not prove engagement. The full project map retains these relationship details.')
h2('Questions that determine whether to invest')
for text in [
 'Has the September constraint changed, and what current priority would this support? Who owns the assisted-tax outcome and the purchasing decision?',
 'Show one current brokerage packet, current extraction and final accepted result. Which checks or client questions remain, and what do they cost in active reviewer time?',
 'What comes only from client interviews? Which case key, expected inventory and source-precedence rules define a correct handoff?',
 'Where must review happen, and which intake, output, security and packet-completion requirements are non-negotiable?',
 'What real test and release windows remain? If a comparison succeeds, what approval and funding process follows?']:
 p(text,style='List Number')
h2('Measure the complete process')
p('Use representative ordinary and difficult cases, with a separate holdout. Agree critical-field correctness, false-ready rate, exception precision/recall, active review minutes, callbacks, latency and total cost per accepted case. Count integration and duplicate handling. Advance only with a named owner, capacity and measurable incremental value; otherwise choose API-only, nurture or reject.')

# Page 4
page();h('Seller conversation material')
p('Examples to adapt in Vinnie\'s voice after confirming the account plan. These are drafting material, not sent outreach. Lead with the explicit pause and the remaining work, not generic AI enthusiasm.')
h2('Three concrete use case ideas')
for i,(uc,why) in enumerate(zip(r['use_cases'],r['use_case_why'])):
 p(uc, str(i+1)+'.')
 p(why)
h2('Openers')
p(r['leader_opener'],'Leader')
p(r['doer_opener'],'Doer')
p(r['insight_line'],'Insight')
p('The consultative expansion is a relevant trigger, but the buyer\'s pause is stronger evidence about near-term capacity. Do not substitute a company-level initiative for a confirmed workflow priority. [3,5]')
h2('Example LinkedIn message')
p(r['linkedin_example'])
h2('Example email')
for block in r['email_example'].split('\n\n'): p(block)
h2('What the seller should not claim')
p('No assertion that H&R Block lacks OCR, that W-2 photos are the central problem, that AI Tax Assist reads every upload, or that extraction caused a filing error or legal complaint. No transfer of API security terms to Atlas, no promised savings, and no implied $400,000 customer budget.')

# Page 5
page();h('Evidence and source links')
p('Numbered references throughout this dossier identify the evidence below. Public sources and internal account/product sources serve different purposes. Hypotheses, proposed buyers and success measures remain unvalidated until confirmed with H&R Block.')
for num,title,date,url,supports in sources:
 para=doc.add_paragraph();para.paragraph_format.space_after=Pt(6)
 para.add_run(num+'  ').bold=True;link(para,title,url)
 para.add_run('  |  '+date+'. '+supports)
 for run in para.runs:run.font.size=Pt(9.3)
h2('Account evidence and research coverage')
p('Attio account and opportunity records were read October 22. The opportunity is H&R Block Land, record e2947e5c-7cbf-4f4d-93e8-de0dfcfe89c7. Search coverage included 74 Attio email records, selected full threads, public Slack, meeting notes and both customer-call transcripts. Gong was unavailable; private Slack was not searched. No later customer response was located, which is not proof that none exists elsewhere.')
p('The ongoing project holds full research, ranked hypotheses, stakeholder verification, open questions, source snapshots and corrections to the July 2 POV. Update the current status only from new evidence; preserve the September pause and prior claims as history.')

out=RUN/'H&R Block - Reducto POV.docx'
for border in list(doc.styles.element.iter(qn('w:pBdr'))):
 border.getparent().remove(border)
for border in list(doc.element.iter(qn('w:pBdr'))):
 border.getparent().remove(border)
doc.save(out)
print(out)
