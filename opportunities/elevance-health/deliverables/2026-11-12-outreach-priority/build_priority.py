from pathlib import Path
from datetime import datetime, timezone
import json, csv, textwrap
from collections import Counter
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

HERE=Path(__file__).resolve().parent
ACCOUNT=HERE.parents[1]
source=ACCOUNT/'deliverables/2026-11-11-atlas-prospecting/elevance-health-50-contacts.json'
contacts=json.loads(source.read_text())['contacts']
by_name={r['name']:r for r in contacts}
# Outreach order: a judgment about the next useful conversation, not a probability of reply or purchase.
spec='''Matt Glynos|Best first operating-sponsor candidate: official material connects his payment-integrity role to medical-record summaries, contract-data preparation and human audits. That gives Atlas a concrete administrative workflow to investigate.|Ask which difficult record packets still require manual evidence preparation after existing summarization.
Jing Xu|Strongest technical entry into the payment-integrity theme: her own hiring post describes her team working with claims, medical records, policies and appeals using GenAI. More direct workflow evidence than a generic AI-platform title.|Discuss one evidence-ingestion evaluation; discover the actual workflow owner and any existing connection to Glynos rather than assume a reporting line.
Madeline Nevermann (Glasheen)|Strong connection between AI product delivery and utilization-management documents, supported by provider detail, a current committee listing and authorization-related inventions. A plausible champion for moving a bounded workflow into use.|Explore packet completeness, source-linked answers and reviewer exceptions around existing authorization AI; confirm exact title and current project.
Marla Wilson|Best operating entry for the provider-data theme: documented responsibility for provider-data integrity, capabilities and contract operations. Clearer Atlas business-process fit than enterprise-wide AI sponsorship.|Ask where rosters and supporting documents still disagree, and who owns the correction queue.
Billy Oropallo|His own posts describe production GenAI/RAG platform work, vector systems and secure healthcare tooling. Strong route to an engineer who can evaluate the document layer, although the exact corporate title remains unresolved.|Propose a small comparison on difficult document ingestion; qualify whether he needs an embedded component or an operations review workflow.
Venus Garg|Published professional work explicitly covers enterprise LLM integration and agentic workflows. Strong technical champion potential for evidence provenance and bounded document actions; no specific operating queue is established.|Lead with source-backed agent outputs, uncertainty and human handoff; ask which document use case is active.
Justin Vincent|Clinical AI leadership plus co-inventorship on a patient-file/guideline GenAI review application makes him a direct technical counterpart for the clinical-document theme. Inventorship demonstrates relevant work, not deployment or budget.|Discuss how clinical facts are prepared and grounded before guideline reasoning; coordinate with Madeline only after confirming their current relationship.
Brian Maher|Documented leadership of AI/ML/GenAI platforms and reusable AI services makes him a potential platform sponsor. He is broader than Billy, so use him for architecture and introductions after a concrete ingestion issue is identified.|Ask where reusable document tools could fit existing platform services; avoid duplicating approaches to Billy with the same message.
Abhimanyu Dhar|The named AI roster-automation and provider-data role closely matches Marla's operating theme. Personal implementation details are less well evidenced, so treat him as a targeted discovery contact rather than an established document owner.|Confirm the role, then ask which roster/supporting-document exceptions current automation does not resolve.
Jennifer Bellcour|Prepayment data-mining and review-operations evidence puts her closer to a measurable operational problem than most enterprise executives. The missing fact is how much of the work still depends on document preparation.|Ask what evidence staff assemble before prepayment review and which exception type merits a pilot.
Beth Franke|An official SIU role and her own AI business-change recruitment provide a specific operational AI context. Strong sponsor candidate, but investigation workflows are a separate hypothesis from routine payment-integrity review.|Explore investigator evidence assembly and source validation; establish which operational team owns the work.
Darvin Moonjely|His profile describes leading automation, with corroborating provider role evidence and relevant administrative-system history. Useful implementation contact, though current queue scope and legacy Anthem labeling need confirmation.|Ask which document-driven exceptions still break automation and require a person to reconcile the case.
Reddi Gudla|Explicit historical insurance-document OCR and PDF-retrieval work gives a stronger document-processing hook than a senior engineering title alone. The evidence is older; the prior Nooks call did not reach him.|Confirm current responsibility and contact route with the previous caller, then discuss the remaining document long tail.
Anamika Gopal|Own posts discuss authoritative policies, authorization context, supporting documentation and low-confidence human review. This supports relevant product thinking, with less proof of deployed ownership than the first group.|Ask which of those issues is an active product requirement and how source evidence reaches reviewers.
Matt Monyhan|Operations/strategy responsibility in subrogation offers a distinct case-preparation workflow and a potential route to hands-on operators. Exact promoted title is unresolved.|Validate correspondence and supporting-record reconciliation in one recovery queue before pitching a broader agent.
Carl Cook|Current payment-integrity digital-solutions scope is relevant, and past claims-editing/denial-system work supports domain experience. The projects are historical, so current document responsibility needs checking.|Establish the present digital-solutions backlog and whether evidence preparation is still a bottleneck.
Mary Lynn Bushman|Direct attachment-implementation evidence and a product/standards role make her valuable for discovering the boundary between electronic exchange and usable document content. Wellpoint Federal is a different operating business.|Use a separate federal attachment-product conversation; do not assume access to Anthem Commercial queues.
Christol Green|Documented attachment and clinical-data-exchange experience makes her a useful specialist and routing contact. Exact current title and buying authority are less certain.|Ask where exchanged attachments still require interpretation or completeness checks and request the responsible operational introduction.
Chris Huber Reitz|Enterprise GenAI scaling and human-AI information-flow work establish a relevant AI leader, but the evidence is less tied to a specific document queue than the first group.|Use a concrete administrative document task to identify the delegated builder and process owner.
Gino Tesei|An Enterprise AI Platform principal-engineer role and healthcare AI research support technical evaluation. There is no direct proof he owns document ingestion.|Ask whether his platform team owns document services and which existing benchmark would justify a new component.
Jeffrey Eaton|His publicly described Health OS and interoperability responsibilities link him to reducing fax-based information exchange. Broad product leadership makes him useful for sponsorship or routing after a specific gap is found.|Discuss residual unstructured evidence in an otherwise connected workflow, then identify the delegated product owner.
Aaron Browder|Official payment-integrity leadership and subrogation context create a credible sponsor route. Broader scope makes him less suitable than Glynos or an operating director for first discovery.|Seek sponsorship for a validated recovery-document problem and an introduction to its operator.
Sangeetha Somayajula|AI strategy and healthcare-AI hiring establish a relevant technical leader. Stronger available evidence concerns member engagement rather than a specific document operation.|Qualify whether the team has an active document/RAG requirement before detailed Atlas positioning.
Bryce Ott|His own Enterprise AI Platform recruiting activity supports technical relevance. Nooks records a brief busy conversation with no established interest or booked follow-up.|Have the previous caller coordinate a fresh, specific technical approach; do not describe the contact as warm.
Aditya Raj|Self-authored fax-to-claims work explicitly addresses Textract confidence, validation, retries and review. High practitioner relevance, with less buying authority and uncertain attribution of that pipeline to Carelon.|Use technical discovery to identify failure modes and seek an introduction to the business/platform owner.
Hema Bandari|A self-reported claims-assistant project covers EOB PDFs, prior-authorization documents, policies and RAG. Highly specific technical interest, but employer sponsorship and production status are unconfirmed.|First establish whether the project relates to her current Elevance role; then discuss extraction and citation quality.
Craig Hunter|Oncology/genetics program leadership offers a specific specialty-document context. There is no direct evidence of ownership of intake or packet-preparation tooling.|Identify the operating leader for pathology, molecular-testing and treatment-plan packets.
Lohith Deshpande|AI innovation and production experience are supported, but much of the detailed work is recommendation/member experience rather than document handling.|Ask which current healthcare AI projects depend on incoming documents; avoid attributing outside projects to Elevance.
Ashish Gupta|Enterprise AI execution and production-oriented hiring make him a potential delivery sponsor. The evidence is broader than a named document workflow.|Route a concrete use case to the right AI delivery team and operating counterpart.
Pawan Sachdeva|Carelon technology leadership and agentic transformation are documented. His scope is large, so use an established example to obtain the correct delivery introduction.|Discuss reusable document-agent delivery patterns only after selecting a real business workflow.
Maureen Tarpinian|Provider-operations modernization creates a credible business sponsor route. Conflicting official organization labels reduce personalization confidence.|Confirm current operating scope before proposing behavioral-health or provider-onboarding discovery.
Neelima Annam|Engineering-modernization evidence supports a system-owner discussion, but current title/scope vary and there is no verified document-agent initiative.|Confirm the current specialty-care platform scope and identify the actual document intake owner.
Greg Allard|Provider-search and AI collaboration evidence supports practitioner relevance. Document dependence is indirect and exact title remains uncertain.|Qualify whether document-derived provider data affects the current search experience.
Prasannal Nithyanandam|Responsible AI and AI enablement are directly evidenced. Important evaluation stakeholder, but less likely to reveal or sponsor an initial operating pain point.|Bring in when the chosen pilot needs explainability, review controls and expansion criteria.
Stacia Strouss|AI programs/governance evidence makes her a possible program stakeholder. Exact corporate role is less independently established, and queue ownership is unknown.|Confirm role and involve once a business sponsor and technical evaluator are identified.
Kristen Lawson|Provider role detail links her to AI productivity in Finance, offering an additional Atlas lane. Current document work is unspecified, so this expands scope away from the better-researched payer themes.|Validate an actual Finance document-review queue before developing a tailored pitch.
Mark Xuereb|The role names AI/data science and payment integrity, but no specific document project is verified. Useful clinical/AI evaluator after a problem is defined.|Confirm current responsibility and participation in evidence-review requirements.
Carole Rebbel|SIU business-change scope is relevant, but the strongest named project is historical consumer-fraud education rather than current investigation intake.|Verify her current business-change portfolio and ask who owns investigator document preparation.
Gela Cooley|Payment-integrity financial-operations role is supported; work beyond the title is not. Lower confidence of direct document-agent ownership.|Use a short qualification question about recovery validation rather than assert a manual-document problem.
Madhavan Vasantham|AI leadership and affiliation are corroborated, but the title source is marked unverified and no personal document program is established.|Verify current scope and request a targeted technical introduction.
Christian Lent|Portfolio/provider material suggests Health OS and AI engineering relevance, but simultaneous present-tense roles make current scope uncertain.|Resolve employment and responsibilities before detailed outreach or any buyer assumption.
Raghvendra Tripathi|Healthcare architecture and GenAI metadata research support technical relevance. Exact current title is missing in CRM and publications do not establish deployment.|Verify title/team and determine whether document metadata is in the current portfolio.
Blake Main|Strong executive relevance to enterprise claims strategy and transformation. His broad scope and unverified queue ownership make him a sponsorship/routing route after operating discovery, rather than the first cold target.|Use a concise validated claims-packet finding to request the accountable operating owner. A direct warm introduction would move him earlier.
Ratnakar Lavu|Enterprise AI strategic sponsorship is highly relevant, but far removed from a specific document queue. Several better-evidenced technical entry points already exist.|Escalate with a defined workflow, evaluator and business outcome; seek executive alignment rather than generic discovery.
Will Feest|Carelon operating leadership makes him a potential sponsor for a proven cross-functional workflow. Day-to-day document responsibility is not established.|Approach after an operating team confirms a repeatable document-preparation opportunity.
Amy Fahrenkopf|Specialty-care business leadership is a plausible sponsor route, but a named document queue and delegated owner remain unknown.|Seek a specialty-review operating introduction after the relevant document problem is established.
Ashok Chennuru|High strategic fit through Health OS and clinical information exchange, but Nooks confirms an active sequence with no recorded reply. Additional uncoordinated outreach would overlap existing activity.|Review the existing owner's approach and continue through that owner; move into the appropriate earlier lane if a response or introduction creates a path.
Rajeev Ranjan|Enterprise AI product scope is relevant, but current document ownership is inferred from historical work and Nooks confirms an active sequence without a recorded reply.|Coordinate with the existing owner; change the message only around a newly validated workflow.
Kiran Canchi|His authorization-document-indexing and claims-editing interests are relevant but historical use-case exploration. Nooks confirms an active sequence.|Work through the current owner, qualifying whether that exploration has become a live initiative.
Naga Vellala|Enterprise GenAI/service-engineering work is relevant, but the stored Nooks address has bounced. That is a channel prerequisite, not evidence of poor product fit.|Find a validated professional route or an introduction before email outreach; do not reuse the bounced address.'''
items=[line.split('|') for line in spec.splitlines()]
assert len(items)==50, len(items)
assert set(x[0] for x in items)==set(by_name), (set(by_name)-set(x[0] for x in items))
assert len(set(x[0] for x in items))==50
rows=[]
for rank,(name,reason,action) in enumerate(items,1):
    base=by_name[name]
    wave=('1 — Start focused discovery' if rank<=10 else '2 — Targeted expansion' if rank<=25 else '3 — Qualify role or bring into evaluation' if rank<=42 else '4 — Executive sponsorship after discovery' if rank<=46 else '5 — Coordinate or fix contact route')
    if name=='Ashok Chennuru': wave='5 — Coordinate existing sequence'
    urls=base['source_urls']
    if name=='Justin Vincent': urls+='\nhttps://patents.justia.com/patent/20260331286'
    rows.append({'outreach_rank':rank,'name':name,'title':base['title'],'wave':wave,'reason':reason,'recommended_next_step':action,
                 'workflow_to_discuss':base['workflow_hypothesis'],'opening_question':base['discovery_question'],
                 'evidence_grade':base['evidence_tag'],'limits':base['caveat'],'nooks_status':base['nooks_status'],
                 'nooks_context':base['nooks_notes'],'linkedin_url':base['linkedin_url'],'sources':urls,'original_fit_rank':base['rank']})
summary={'as_of':'2026-11-12','contacts':50,'basis':'Judgment about outreach sequence, based on workflow evidence, operating/technical influence, specificity and contact friction. No estimated reply probability or verified buying intent.',
         'nooks_refresh':'Seven existing selected CRM records refreshed November 12; Ashok Chennuru, Rajeev Ranjan and Kiran Canchi active; Naga Vellala prior bounce. No positive response assumed from opens or calls.',
         'scope':'Same 50 selected contacts. Original fit rankings retained; supplemental research only strengthens Justin Vincent rationale. All unconfirmed ownership caveats remain.',
         'paid_lookups':0,'source_system_writes':False}
(HERE/'outreach-priority.json').write_text(json.dumps({'summary':summary,'contacts':rows},ensure_ascii=False,indent=2)+'\n')
with (HERE/'outreach-priority.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
intro='''# Elevance Health outreach order — November 12, 2026

Start with Matt Glynos and Jing Xu for payment-integrity document preparation, Madeline Nevermann and Justin Vincent for clinical-document/guideline review, and Marla Wilson and Abhimanyu Dhar for provider-data exceptions. These are proposed business/technical pairings; reporting relationships and joint project ownership are not established.

This ranks the next useful conversation rather than seniority, estimated reply rate or buying intent. Direct document-work evidence and a bounded workflow come first. Generic executive reach, uncertain scope, existing sequences and a bounced address change the recommended route. Within a wave, rank differences are judgment calls, not measured precision. A real introduction, a newly discovered active evaluation, or a confirmed queue owner would change the order.

Use the first ten as a focused account plan, not ten simultaneous identical emails. Start payment integrity with Glynos/Xu; use the clinical and provider-data pairs as separate hypotheses. Billy/Brian are overlapping platform routes, so coordinate the approach. Seek an operating sponsor and technical evaluator around the same demonstrated problem; do not assume these pairings are the same team.

The first list ranked Blake Main highly as an executive routing contact. This order moves him later for first-touch outreach because the narrower operators/builders offer more specific discovery. It does not reduce his potential value as a claims sponsor. If preserving the original Anthem Commercial claims-attachment hypothesis is mandatory, use Blake to identify the queue owner earlier; do not treat Carelon PI or Wellpoint Federal as the same business.

Nooks refreshed seven existing selected contacts on November 12. Ashok Chennuru, Rajeev Ranjan and Kiran Canchi are still active in sequences; coordinate with the current owner. Naga Vellala has a stored bounce and needs a validated route. No record in the reviewed 43-account-record export does not establish no relationship elsewhere. Busy calls and email opens do not establish interest.

Atlas angles focus on multi-document preparation, validation, exceptions and reviewer handoff. Platform builders may prefer embedded document tools inside existing orchestration; qualify that before an Atlas demo. A patent or personal project is evidence of expertise, not deployment or procurement. No active budget, actual manual-work burden, reporting line, or buyer commitment is inferred. Core role/work evidence retains its original dates; this was not a new 50-person employment refresh. Existing Atlas-specific healthcare-data readiness questions remain for a live-data evaluation.

## All 50 contacts in outreach order

'''
parts=[intro]
for r in rows:
    parts.append(f"### {r['outreach_rank']}. {r['name']}\n\n**{r['title']}** · {r['wave']}\n\n{r['reason']}\n\n**Next:** {r['recommended_next_step']}\n\n**Discovery question:** {r['opening_question']}\n\n**Limits:** {r['limits']}\n\n**Nooks:** {r['nooks_status']}. {r['nooks_context']}\n\n")
    parts.append('Evidence: '+' · '.join(f'[Source {i}]({url})' for i,url in enumerate(r['sources'].splitlines(),1))+'\n\n')
(HERE/'outreach-priority.md').write_text(''.join(parts))
wb=openpyxl.Workbook();s=wb.active;s.title='Outreach order'
columns=[('outreach_rank','Outreach rank',9),('name','Contact',27),('title','Title',45),('wave','Approach',40),('reason','Why this priority',85),('recommended_next_step','Recommended next step',80),('opening_question','Discovery question',70),('evidence_grade','Evidence grade',18),('limits','Evidence limits',65),('nooks_status','Nooks status',40),('nooks_context','Nooks context',55),('linkedin_url','LinkedIn',40),('sources','Sources',85),('original_fit_rank','Original fit rank',12)]
s.append([label for key,label,width in columns])
for r in rows:s.append([r[key] for key,label,width in columns])
for i,(_,label,width) in enumerate(columns,1):s.column_dimensions[get_column_letter(i)].width=width
for c in s[1]:c.fill=PatternFill('solid',fgColor='153E35');c.font=Font(color='FFFFFF',bold=True);c.alignment=Alignment(wrap_text=True,vertical='top')
s.row_dimensions[1].height=32
for row in s.iter_rows(min_row=2):
    height=80
    for c in row:
        c.alignment=Alignment(wrap_text=True,vertical='top');c.font=Font(size=11)
        if c.row%2==0:c.fill=PatternFill('solid',fgColor='F0F6F3')
        width=columns[c.column-1][2]
        lines=sum(max(1,len(textwrap.wrap(line,width=max(4,int(width*.82))))) for line in str(c.value or '').splitlines())
        height=max(height,lines*15+8)
    s.row_dimensions[row[0].row].height=min(409,height)
    if row[0].value<=10:row[1].font=Font(bold=True,size=11)
    if row[11].value:row[11].hyperlink=row[11].value
    if row[12].value:row[12].hyperlink=row[12].value.splitlines()[0]
s.freeze_panes='E2';s.auto_filter.ref=s.dimensions
m=wb.create_sheet('Method and routing')
for line in intro.splitlines():m.append([line.lstrip('# ')])
m.column_dimensions['A'].width=125
for row in m:
    row[0].alignment=Alignment(wrap_text=True,vertical='top')
    m.row_dimensions[row[0].row].height=max(20,len(textwrap.wrap(str(row[0].value or ''),110))*15)
wb.save(HERE/'outreach-priority.xlsx')
check=openpyxl.load_workbook(HERE/'outreach-priority.xlsx')
assert [check['Outreach order'].cell(i,2).value for i in range(2,52)]==[r['name'] for r in rows]
assert len(list(csv.DictReader((HERE/'outreach-priority.csv').open())))==50
print(json.dumps({'contacts':len(rows),'top10':[r['name'] for r in rows[:10]],'workbook_rows':check['Outreach order'].max_row,'output':str(HERE)},indent=2))
