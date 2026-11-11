import json,csv,re,unicodedata
from pathlib import Path
p=Path('/tmp/fm-hunt-2026-11-11')
def read(f):return json.loads((p/f).read_text())
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
def urlkey(s):return (s or '').lower().replace('https://','').replace('http://','').replace('www.','').replace('in.linkedin.com','linkedin.com').replace('sg.linkedin.com','linkedin.com').replace('fr.linkedin.com','linkedin.com').replace('de.linkedin.com','linkedin.com').rstrip('/')
master={}
for f in ['web-claims.json','web-tech.json','web-existing.json','web-supplement.json']:
 d=read(f);rows=d if isinstance(d,list) else d['rows']
 for x in rows:
  k=norm(x['name']);old=master.get(k,{})
  urls=list(dict.fromkeys(old.get('source_urls',[])+x.get('source_urls',[])))
  master[k]={**old,**x,'source_urls':urls}
providers=read('deepline-persons.json');pn={norm(x['first_name']+' '+x['last_name']):x for x in providers};pu={urlkey(x['linkedin_url']):x for x in providers}
nooks=read('nooks-normalized.json');nn={norm(x['name']):x for x in nooks};nu={urlkey(x.get('linkedin_url')):x for x in nooks if x.get('linkedin_url')}
questions={
'Sunny Verma':'Across Dallas claims, which preparation task still consumes adjuster time after the current automation, and how would you measure the remaining effort?',
'Jeremy Gallant':'Of the preparation and summarization pilots already discussed, which gaps remain material enough to warrant a separate evaluation?',
'Andrea Garske':'In Australian property and business-interruption claims, where do adjusters spend the most time reconciling policy terms with loss evidence?',
'Benjamin Lin':'For large and complex Asia claims, which consultant or business-interruption documents take longest to prepare for expert review?',
'Christopher Pink':'For the London claims team, what must be in a pre-visit brief before an adjuster can act confidently?',
'Alexandra Cadario':'Which recurring handoff between adjusters, underwriters and engineers could benefit from a short brief linked to its original documents?',
'Josh Martinez':'In San Francisco operations, which policy-and-loss-document questions recur often enough to justify a repeatable cited preparation workflow?',
'Colin Lyon':'When mentoring adjusters on a complex loss, what evidence should be surfaced before you can review their assessment efficiently?',
'Jay Baskaran':'Across large Asia-Pacific losses, which discrepancies between specialist reports require the most manual reconciliation?',
'Romain Lestrade':'When consultant and forensic-accounting reports disagree, how do you reconcile the assumptions before writing your claim narrative?',
'Michael Leasure':'When reviewing a complex industrial claim with another adjuster, what do you need to trace from the narrative back to source evidence?',
'Miranda Roth':'Which supporting documents are most time-consuming to assemble when preparing a complex claim for review or a policy discussion?',
'Brenda Mora':'As you move from policy administration and invoice review into claims, which document checks are repeated most often?',
'April Gray':'In the operations claims manager role, which preparation or follow-up task would you choose for a small measured trial?',
'Scott Danielewicz':'Which parts of preparing a commercial claim file still require repeated document searches before you can make an adjustment?',
'Deanna Gajdik':'When helping colleagues learn claims handling, which evidence-preparation steps are hardest to explain or repeat consistently?',
'Amir Chadeganipour':'During catastrophe response, what information must be assembled quickly before you can prioritize site visits and next steps?',
'Paul Oberlander':'For financial claim review, how do you reconcile supporting schedules and the cited assumptions behind a claimed amount?',
'Julie Del Toro':'When an examiner or a new teammate prepares a file, what missing evidence causes the most back-and-forth?',
'Leonist Evans':'In Dallas claims, which supporting-document checks would make a junior colleague’s handoff easier to review?',
'Hans Stooker':'For multinational property losses, where do differences across reports and policy documents create the most preparation work?',
'Heiko Stoffel':'When teaching international claims handling, which repeatable evidence-checking task could be turned into a reviewed checklist?',
'Emilie Calvez':'Which policy passages and supporting loss documents need to be brought together before a claim discussion becomes productive?'
}
selected=['Christian Pope Campbell','Ryan Wilkes','Sunny Verma','Erik Owsik','Volker Brühl','Alexandra Cadario','Jeremy Gallant','Toby Denbow','Miranda Roth','Jay Baskaran','Colleen Wright Voegele','Romain Lestrade','Edward Mackay','Renata Fajgenbaum','Sophie Gravereaux','Michael Scharf','Andrea Garske','April Gray','Benjamin Lin','Colin Lyon','Christopher Pink','Josh Martinez','Benedict McKenna','Dean Beliveau','Jean Broderick','Deanna Gajdik','Brenda Mora','Michael Leasure','Amir Chadeganipour','Heiko Stoffel','Hans Stooker','Emilie Calvez','Leonist Evans','Julie Del Toro','Paul Oberlander','Scott Danielewicz','Jaap de Vries','Marty Semeraro','Suman Acharya','Adi Narayana Madapakula','Rojin Varghese','Lalit Tanwar','Jeevan Pendli','Pentti Tofte','Tara Long','Basem Neseim','Srinivasan Krishnamurthy','Andrew Bryson','Laurel Rudnick','Tyrone Diaz']
tech={x['name'] for x in read('web-tech.json')}
rows=[]
for rank,name in enumerate(selected,1):
 x=master[norm(name)].copy();d=pn.get(norm(name)) or pu.get(urlkey(x.get('linkedin_url')))
 x['linkedin_url']=x.get('linkedin_url') or (d or {}).get('linkedin_url','')
 n=nn.get(norm(name)) or nu.get(urlkey(x.get('linkedin_url')))
 if name=='Toby Denbow':n=nn[norm(name)]
 if name=='Jeevan Pendli':n=nu.get(urlkey(x['linkedin_url']))
 notes=[x.get('caveat','')]
 if d:
  x['source']='Deepline + individual web research'
  x['location']=x.get('location') or d.get('location','')
  current=[e for e in d.get('experiences',[]) if e.get('is_current') and e.get('company_domain') in ['fm.com','fmglobal.com']]
  current.sort(key=lambda e:e.get('start_date') or '',reverse=True)
  if current:
   x['current_role_check']='Deepline current FM role '+(current[0].get('start_date') or '(start date unknown)')+'; individual web check completed 2026-11-11.'
  if d['linkedin_url'] not in x['source_urls']:x['source_urls'].append(d['linkedin_url'])
 else:x['current_role_check']='Current FM affiliation supported by the cited public sources; exact scope qualified in the caveat.'
 if name=='April Gray':
  x['title']='Operations Claims Manager';x['linkedin_url']=d['linkedin_url'];x['evidence']+=' Deepline current experience records an Operations Claims Manager role from February 2026.'
  notes=['Older directory says Senior Claims Adjuster; newer provider experience says Operations Claims Manager from February 2026. Confirm exact office and scope.']
 if name=='Scott Danielewicz':
  x['title']='General Adjuster (newest provider experience)';x['evidence']+=' His newest FM experience entry is General Adjuster from October 2026.'
  notes=['Provider headline retains Senior Adjuster while newer experience says General Adjuster. Current employer supported; no individual document project found.']
 if name=='Benedict McKenna' and d:x['linkedin_url']=d['linkedin_url']
 if name=='Romain Lestrade':
  x['evidence']='His current provider profile describes large property/BI losses, managing external consultants, analyzing detailed specialist and forensic-accounting reports, internal narratives and financial reporting.'
  notes=['Provider location says Madrid while the role summary says Paris Operations. Confirm geographic scope; substantive work is self-described.']
 if name=='Michael Leasure':
  x['evidence']='His provider profile describes supervision and mentoring of adjusters on large commercial and industrial property losses, international experience and workshops.'
  notes=['Two provider profiles (Michael/Mike Leasure) appear to represent the same person; counted once. Current employer is profile-supported; no direct confirmation.']
 if name=='Toby Denbow':notes.append('Public vanity LinkedIn URL comes from the preserved contact record; Nooks also holds an opaque LinkedIn URL. Microsoft verifies identity and current work.')
 if name=='Brenda Mora':notes.append('Direct LinkedIn URL unresolved; contact identified through her manager’s October 2026 appointment post.')
 if name=='Srinivasan Krishnamurthy':x['linkedin_url']='https://www.linkedin.com/in/srinikrishnamurthy1'
 existing='Not found in either Nooks account snapshot';email='';crm=''
 if n:
  existing='Existing Nooks contact'
  if n.get('active_sequence'):existing+='; ACTIVE: '+n.get('active_sequence_names','')
  if n.get('prior_bounce'):existing+='; PRIOR BOUNCE'
  if n.get('prior_unsubscribe'):existing+='; UNSUBSCRIBE'
  email=n.get('existing_email','');crm=n.get('crm_url','')
  if name=='Suman Acharya':notes.append('Nooks email uses fractal.ai. FM corporate evidence supports FM affiliation; do not use the stored email until corrected/verified.')
  if n.get('prior_bounce'):notes.append('Stored email has a prior Nooks bounce; verify the address before use.')
  if n.get('active_sequence'):notes.append('Coordinate with the existing sequence owner before additional outreach.')
 lane='Claims / operations'
 if name in ['Christian Pope Campbell','Ryan Wilkes','Erik Owsik']:lane='Claims support / product'
 elif name in tech:lane='AI / technology'
 elif name in ['Andrew Bryson','Laurel Rudnick']:lane='Engineering / underwriting sponsor'
 question=x.get('discovery_question') or x.get('individual_discovery_question') or questions.get(name)
 assert question,name
 x.update(rank=rank,icp_rank=rank if rank<=10 else '',name=name,lane=lane,priority='Start here' if rank<=10 else ('Second wave' if rank<=36 else 'Technical / sponsor route'),research_note=x['evidence']+(' '+x.get('professional_background','') if x.get('professional_background') else ''),atlas_hypothesis=x['relevance_hypothesis'],discovery_question=question,nooks_status=existing,existing_work_email=email,crm_url=crm,confidence=x.get('current_employer_confidence',''),caveat=' '.join(dict.fromkeys(z for z in notes if z)),source_date=x.get('source_date') or '; '.join(x.get('source_dates',[])),company='FM',domain='fm.com',research_date='2026-11-11',title_match='Yes',currently_at_company='Yes',research_coverage='Individual role/employer and work-evidence research; inferred use case is separated from facts.')
 x['icp_reasoning']=x['evidence_tag']+': '+x['research_note']
 rows.append(x)
assert len(rows)==50 and len({norm(x['name']) for x in rows})==50
# Retain every returned candidate in a separate audit, including unselected candidates and disqualifications.
audit={}
for d in providers:
 name=d['first_name']+' '+d['last_name'];retired=any(e.get('is_current') and re.search(r'\bretired\b',e.get('title',''),re.I) for e in d.get('experiences',[]))
 audit[norm(name)]={'name':name,'title':d['title'],'linkedin_url':d['linkedin_url'],'source':'Deepline','currently_at_company':'No' if retired else 'Yes (provider)','title_match':'No' if retired or not re.search(r'claim|adjust|product owner',d['title'],re.I) else 'Yes','status':'Exclude: retired' if retired else 'Bench: not selected / no full individual research','evidence_tag':'title only','research_note':'Provider search result; not part of the 50-person researched list.','caveat':'Current-title freshness requires checking.','source_urls':[d['linkedin_url']]}
for k,x in master.items():audit[k]={**audit.get(k,{}),**x,'status':'Bench: individually researched, lower priority / uncertainty'}
for x in nooks:
 k=norm(x['name'])
 if x['name']=='Jeevan Reddy P.':k=norm('Jeevan Pendli')
 if k not in audit:audit[k]={**x,'status':'Existing Nooks contact; outside selected 50','evidence_tag':'title only','caveat':x.get('caveats','')}
for x in rows:audit[norm(x['name'])]={**x,'status':'Selected 50'}
for x in read('web-tech-excluded.json'):
 if isinstance(x,dict):audit[norm(x['name'])]={**x,'status':'Exclude: departed or retired'}
if norm('Anne M. Ciresi') in audit:audit[norm('Anne M. Ciresi')]['status']='Exclude: retired since September 2021';audit[norm('Anne M. Ciresi')]['currently_at_company']='No'
# Known alias duplicate from provider data.
if norm('Mike Leasure') in audit:audit[norm('Mike Leasure')]['status']='Duplicate of Michael Leasure; counted once'
# Clean unavailable optional values.
(p/'final-50.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
(p/'audit.json').write_text(json.dumps(list(audit.values()),ensure_ascii=False,indent=2))
counts={'selected':50,'lanes':{},'evidence':{},'existing_nooks':sum('Existing Nooks' in x['nooks_status'] for x in rows),'active_sequence':sum('ACTIVE:' in x['nooks_status'] for x in rows),'prior_bounce':sum('PRIOR BOUNCE' in x['nooks_status'] for x in rows),'missing_linkedin':sum(not x['linkedin_url'] for x in rows),'audit_candidates':len(audit),'deepline_raw':90,'nooks_existing_total':23,'credits_observed':0.05}
for x in rows:
 counts['lanes'][x['lane']]=counts['lanes'].get(x['lane'],0)+1;counts['evidence'][x['evidence_tag']]=counts['evidence'].get(x['evidence_tag'],0)+1
(p/'summary.json').write_text(json.dumps(counts,indent=2));print(json.dumps(counts,indent=2))
