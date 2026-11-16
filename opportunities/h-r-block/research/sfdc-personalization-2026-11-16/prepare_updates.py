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
