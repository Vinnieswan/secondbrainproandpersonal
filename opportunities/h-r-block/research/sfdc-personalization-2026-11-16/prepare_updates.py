from pathlib import Path
import json,csv,sys
from personalization_content import PERSONALIZATION

BASE=Path(__file__).resolve().parent
ACCOUNT=BASE.parents[1]
research=json.loads((ACCOUNT/'outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/hrblock-research-master.json').read_text())['selected']
crm=json.loads((BASE/'identity-matches-before.json').read_text())['records']
nooks=json.loads((ACCOUNT/'sources/prospecting/2026-11-12/nooks-prospects.json').read_text())['data']
nookmap={c['id']:c for c in nooks}
textmap={name:(pain,solution) for name,pain,solution in PERSONALIZATION}
assert len(textmap)==50
hooks={
 'Liji Thomas':'Your WomenTech session on evaluating agent workflows caught my eye, especially the focus on orchestration, completeness and safety. How do you assess those qualities when the workflow depends on document evidence?',
 'Aditya Thadani':'Your H&R Block article describes embedding AI across the business through engineers, data scientists and designers. Where could document-grounded agents add value beyond the tax-AI capabilities already in place?',
 'Nathan Hyde':'Your own description of leading Guidance and Insights in Assisted Tax made me think about source-grounded preparation for tax professionals. Where do document discrepancies enter that product experience?',
 'Subin Krishna C':'Your profile explicitly names NLP, Document AI and Generative AI as specialties. Which difficult tax-document classes would make a useful test of cited extraction and cross-document checks?',
 'Maggie Griffith':'Aubrey Holden’s Finance Forward announcement names you as the director of Finance Transformation and AI Enablement. Is there one repeated finance-document checking task worth testing with an expert reviewer?',
 'Janae Nicholson':'Your posts describe building a team that develops and deploys ML, including AI in production systems. Are document-derived quality and review outcomes part of the evaluation work your team is prioritizing?',
 'Maria Clarissa Fionalita 房珊珊':'Your tax and accounting background, together with your LLM capstone work, looks relevant to testing evidence-grounded packet summaries. How would you distinguish a plausible summary from one fully supported by its documents?',
 'Aditya Ajith':'Your writing about AutoGen, human feedback and agent workflows prompted a question about document-tool reliability. How would you test source evidence and escalation across a multi-step agent?',
 'Van Cline':'Your announcement described a combined small-business accounting and advisory product portfolio. Could preparing a reviewed receipt-and-statement packet help clients arrive ready for the advisory conversation?',
 'David Longnecker':'Your posts about hiring for AI-powered advisory experiences stood out. Could source-grounded document preparation help an advisor get to a useful client conversation with less evidence assembly?',
 'Melissa Alger':'Your post about testing the tax-professional experience, combined with your practitioner background, is why I would value your view. Which document check do tax pros still repeat before trusting a packet?',
 'Julia Starchevsky':'Your Retail Systems hiring post connected better digital client experiences with support for the workforce. Where do document handoffs still leave clients or tax professionals unsure what has been checked?',
 'Mark Darling':'Your published retail and Global Retail Operations responsibilities make you a useful route to the operating owner. Is residual document checking limiting the time tax professionals can spend consulting?',
 'Piritta van Rijn':'Your published focus on product, AI and co-creation with tax professionals maps to a practical question: which intake-to-review outcome still needs improvement after the automation already in place?',
 'Scott Manuel':'Your official scope connects AI, product engineering, operations and data science. Could a single document workflow be evaluated against reviewer effort and implementation burden before considering a broader program?',
 'Aubrey Holden':'Your announcement of Finance Forward alongside Corporate Tax leadership suggests a timely process conversation. Where could a narrowly scoped document-agent experiment create measurable capacity for Finance?',
 'Cheyanne Swarthout':'The published account of your AI Democratization and Operational Excellence fireside chat stood out. How are associates choosing document-related experiments that have clear review ownership and measurable outcomes?',
 'Kevin Kelley':'Your Reimagining Assistance post described proof-of-concept work and frontline collaboration. Which real packet exception best shows the difference between a successful demonstration and useful field behavior?',
 'Bernard Jansen':'Your comment about working with Kevin through the Reimagining Assistance proof of concept caught my eye. Could the same test-and-learn approach help assess one repeated document-readiness task?',
 'Andy Phillips':'The Tax Institute’s role supporting tax professionals and H&R Block technology is why I’m reaching out. Which document discrepancies should an agent surface as evidence rather than attempt to resolve itself?',
 'Alison Flores':'Your 2026 tax-form guidance and published tax-content work make source fidelity especially relevant. What would an agent need to show so a reviewer can separate a document fact from tax interpretation?',
 'John Towle':'The Fund Her Future announcement connects your work with small-business services. Who owns the receipt-and-statement preparation that makes a client ready for bookkeeping or catch-up work?',
 'Gina Donnici':'Your published recruitment post for the DIY Online Customer Journeys State Regulatory team prompted a question about inputs. How do document-derived state-specific facts and exceptions reach the right part of the DIY journey?',
 'Lauren Fallon':'Your researched role connects to DIY Global Consumer Tax. Does your current product area include document intake or the transition to expert assistance, and is there an upload-to-review case worth examining?',
 'Jeff Herman':'Your professional biography combines H&R Block automated systems with LLM and GenAI expertise. How would you assess whether better document facts improve a workflow, rather than just its extraction score?',
 'Ian Thompson':'Your public NLP and graph-project background prompted a question about relationships across documents. How would you evaluate contradiction detection without treating every difference in a tax packet as an error?',
 'Mark White':'Your published text-classification and LLM tool-use experiments made me think about document-agent evaluation. How would you distinguish a correctly cited classification from a plausible but unsupported conclusion?',
 'Vivek K S':'Your profile describes work at the intersection of data engineering and generative AI. Does that work need document-derived inputs with source lineage and a reliable way to handle corrected facts?',
 'Andrew Bussone':'Your process-automation posts and participation in the Finance Forward announcement prompted a question about evidence handoffs. Which repeated finance-document check would be worth mapping before considering a new agent?',
 'Bruce Daise':'Your hiring post explicitly brings privacy, data security and AI together. What controls would you require before a scoped document agent handled taxpayer evidence and retained review history?',
 'Dara Redler':'Your official scope bridges legal, risk, information security and The Tax Institute. Who should help define the data-handling and professional-review boundaries for a narrowly scoped document workflow?',
 'Phillip Miller':'Your Enterprise Agent Security webinar listing highlights practical governance of agentic applications. What would a security review of a tax-document agent need to cover beyond the extraction API?',
 'Monika Mehrotra':'Your published operations and technology work, including the India capability centers, prompted a process question. Is evidence assembly or document review an unresolved bottleneck anywhere in that portfolio?',
 'Tiffany Mason':'Aubrey Holden credited your support for Finance Forward. Once a document workflow is validated, which Finance partner should help distinguish realizable cost savings from capacity released for higher-value work?',
 'Brian Bustos':'Your portfolio describes assisted-tax workflow design and MyBlock foundations. Could a brokerage discrepancy show its source and correction within the tax-professional experience your teams have shaped?',
 'Mike Halvorsen':'Your People of Product interview emphasized trust and getting clients to a human expert. What evidence should a document agent hand off so clients and tax professionals understand the assistance and accountability?',
 'Bob Crawford':'When we spoke in June, you described an Azure extraction system that handles simpler forms well, with more opportunity around brokerage packets and cross-document checks. Has capacity opened up to revisit one tightly scoped workflow?',
 'Nicole Chang':'You previously coordinated the NDA and evaluation planning with Nathan and Bob. Could we revisit that work with one document-agent use case and a smaller testing plan, if the team now has capacity?',
 'Nathan Rigney':'Your HomeLight interview discussed the paperwork needed for home-sale taxes, and you were involved in our earlier evaluation. Could we revisit one complex packet and its intake-to-review handoff?',
 'Ian Campbell':'H&R Block’s leadership announcement connected your work to products used by tax-office associates and customers. Could we look at one document-exception handoff inside those tools?',
 'Sameer Agarwal':'Your published work on Azure tax-document automation and enterprise platforms is why I’m reaching out. Where do mixed packets and cross-document inconsistencies still require checking after extraction?',
 'Jason Lenhart':'Your published engineering leadership spans scalable consumer and small-business solutions. Where is the work around document checking, review and integration worth evaluating as a focused build-versus-buy decision?',
 'Rob Horrobin':'H&R Block’s announcement described your data-science and machine-learning leadership. I’d value your perspective on measuring a document-agent pilot through critical errors and total reviewer effort.',
 'Vijay Velusamy':'Your platform-first engineering approach prompted a question about the integration contract around document agents: typed outputs, case versions, corrections and authoritative review state.',
 'Rajan John':'Your Fabric and data-platform work made me think about the lineage of document-derived facts. Could cited inputs and correction history fit the governed data flow your teams use?',
 'Helen Robb':'Your published Spruce product work is why I’m reaching out. Is there recurring statement or evidence-review work in onboarding or support that is worth examining before discussing a document agent?',
 'Chris Linderwell':'Your published portfolio includes AI Tax Assist and Tax Pro Review. Which complex-document uploads still create friction between digital self-service and expert review?',
 'Vin Kamat':'Your Microsoft session on deploying GenAI assistants and your agentic-insights work map to a question about document evidence. Could cited facts and cross-document checks help the workflows your teams are evaluating?',
 'Kyle Donaldson':'Your Enterprise AI panel participation and US-tax technology role prompted a question about document workflows. What would an evaluation need to show across assisted and DIY experiences?',
 'Ben Kite':'Does your AI and ML Solutions work include document-grounded agents or the quality of their inputs? H&R Block already has extraction; I’m interested in the evidence and review work that may remain around it.'
}
def profile(url):return (url or '').lower().replace('http://','').replace('https://','').replace('www.','').rstrip('/')
plan=[]
for c in research:
 found=[];basis=''
 n=nookmap.get(c.get('nooks_id'))
 if n and n.get('crmId'):
  found=[r for r in crm if r['Id'][:15]==n['crmId'][:15]]
  basis='Previously researched Nooks-to-Salesforce CRM ID, account and current record match'
 if not found and c.get('linkedin_url'):
  found=[r for r in crm if profile(r.get('LinkedIn_URL__c'))==profile(c['linkedin_url'])]
  basis='Exact normalized LinkedIn URL and H&R Block account'
 if not found:
  found=[r for r in crm if r['Name'].lower()==c['name'].lower()]
  basis='Exact researched name and H&R Block account'
 assert len(found)<=1,(c['name'],'ambiguous')
 if found:assert found[0]['AccountId']=='001fn00000ee0K1AAI'
 pain,solution=textmap[c['name']]
 fields={'Dynamic_Hook__c':hooks.get(c['name'],c['opening_angle']),'Persona_Pain__c':pain,'Persona_Solution__c':solution}
 assert all(isinstance(x,str) and 0<len(x)<=32768 for x in fields.values())
 plan.append({'name':c['name'],'priority':c['priority'],'recordId':found[0]['Id'] if found else None,'objectApiName':'Contact','match_basis':basis if found else 'No matching Salesforce Contact from exact name/profile lookup','status':'ready to update' if found else 'missing Contact; draft prepared','before':{k:found[0].get(k) for k in fields} if found else None,'recordData':fields,'source_url':c.get('source_url',''),'source_date':c.get('source_date',''),'evidence_class':c['icp_evidence'],'research_caveats':c['caveats'],'linkedin_url':c.get('linkedin_url',''),'researched_title':c['title']})
ready=[p for p in plan if p['recordId']]
assert len(ready)==14
assert len({p['recordId'] for p in ready})==14
assert all(all(v is None or v=='' for v in p['before'].values()) for p in ready)
(BASE/'personalization-plan-all-50.json').write_text(json.dumps(plan,indent=2,ensure_ascii=False))
(BASE/'updates-ready-14.json').write_text(json.dumps(ready,indent=2,ensure_ascii=False))
columns=['Name','Salesforce Contact ID','Status','Dynamic Hook','Persona Pain','Persona Solution','Evidence class','Source URL','Source date','Role caveats']
with (BASE/'personalization-all-50.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow(columns)
 for p in plan:writer.writerow([p['name'],p['recordId'] or '',p['status'],p['recordData']['Dynamic_Hook__c'],p['recordData']['Persona_Pain__c'],p['recordData']['Persona_Solution__c'],p['evidence_class'],p['source_url'],p['source_date'],p['research_caveats']])
with (BASE/'personalization-missing-36.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow(columns)
 for p in plan:
  if not p['recordId']:writer.writerow([p['name'],'',p['status'],p['recordData']['Dynamic_Hook__c'],p['recordData']['Persona_Pain__c'],p['recordData']['Persona_Solution__c'],p['evidence_class'],p['source_url'],p['source_date'],p['research_caveats']])
print(json.dumps({'prepared':len(plan),'ready':len(ready),'missing':len(plan)-len(ready),'sample':ready[0]},ensure_ascii=False))
