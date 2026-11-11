import json,csv,pathlib,re,unicodedata,collections
P=pathlib.Path('/tmp/marsh_individual_research_20261111')
A=pathlib.Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/marsh')
old=json.loads((P/'prior_master.json').read_text())
inputs={r['name']:r for r in old['audit']+old['selected']}
original=[]
for part in 'abc': original+=json.loads((P/f'research_{part}.json').read_text())
assert len(original)==50 and len({r['input_name'] for r in original})==50
replacements=json.loads((P/'research_replacements.json').read_text())
raw=original+replacements
fac='https://www.marsh.com/en-gb/services/risk-consulting/expertise/claims-and-financial-advisory-services.html'
cyber='https://www.marsh.com/en/services/cyber-risk/insights/uk-cyber-claims-trends-2025.html'
top=['Fazal Abbas G.','Diego Gaston Silva','Yusuf Supriyanto','Patil Sevagian','Sowmya Yelamanchili','Rodrigo Prado Sepúlveda','Laura Román','Meredith Cheong','Suleyman Salih','Alasdair Paterson']
why_overrides={
 'Fazal Abbas G.':'Describes standardizing cyber claim fields and reporting structures for CYGNVS Claims Central (March 2024–January 2026); document ingestion ownership is unverified.',
 'Diego Gaston Silva':'His year-end post describes claims-efficiency improvements and new technology tools in Argentina; the tools and document workflow are not named.',
 'Yusuf Supriyanto':'His own profile describes leading property, casualty and liability claims and coordinating with underwriters and adjusters.',
 'Patil Sevagian':'Describes complex cyber claims from notification to resolution, policy interpretation, and coordination with insurers, legal advisers and forensic specialists.',
 'Sowmya Yelamanchili':'A named colleague credits her involvement in claims dashboard self-service and AI/NLP discussions; no document-ingestion ownership established.',
 'Rodrigo Prado Sepúlveda':'BINA names him presenting AI-driven claims intelligence using risk data and NatCat models; event roster supports VP Global FACS.',
 'Laura Román':'Her move announcement and team welcome specify European W&I, tax and contingent-risk claims for Marsh PEMA.',
 'Meredith Cheong':'SMU describes financial-record verification, business-interruption loss projections and expert reports at her prior employer, J.S. Held; 2026 Marsh FACS role corroborated.',
 'Suleyman Salih':'Authored a March 2026 cyber-risk paper addressing incident types and insurance response; current Marsh Cyber Claims Advocate role corroborated.',
 'Alasdair Paterson':'Coauthored Marsh analysis of incident notifications, ICO enforcement and cyber-insurance consequences (2023); current specialist role corroborated.',
 'Dimitri Verret':'Former colleagues describe business-claims file handling and evidence-based client updates at Van Dessel; current Marsh affiliation is public, exact senior title provider-reported.'
}
normalized=[]
for r0 in raw:
 r=json.loads(json.dumps(r0)); prior=inputs[r['input_name']]
 r['provider_sources']=prior.get('sources',[]);r['deepline_run_ids']=prior.get('run_ids',[])
 r['fresh_deepline']=bool(r['deepline_run_ids'])
 # Prior discovery was mixed-provider. Do not relabel inherited records as fresh Deepline.
 if not r['fresh_deepline']:
  for k,v in list(r.items()):
   if isinstance(v,str):r[k]=v.replace('Deepline','provider')
 r['segment']=prior.get('segment','Claims specialist')
 ec=r.get('evidence_class')
 if not ec:
  level=r.get('individual_evidence_level','')
  ec='sourced' if level.startswith('individual_') else 'title+product' if r['name'] in ['Harriet Brain','Jessica Boos'] else 'title only'
 if r['name'] in ['Fazal Abbas G.','Dimitri Verret']:ec='sourced'
 if r['recommendation']!='retain':ec='unverified'
 r['evidence_class']=ec
 r['seller_why']=why_overrides.get(r['name']) or r.get('evidence_backed_why') or r.get('seller_why') or r.get('strongest_person_evidence') or r['research_summary']
 if ec=='title only':
  r['seller_why']='Title suggests a relevant claims role; individual document work is unverified. '+r['seller_why']
 r['evidence_url']=r.get('why_source_url') or r.get('seller_why_source_url') or r.get('best_source_url') or r['person_facts'][0]['url']
 r['evidence_date']=r.get('why_source_date') or r.get('seller_why_source_date') or r.get('best_source_date') or ''
 if r['name']=='Fazal Abbas G.':r['evidence_url']=r['person_facts'][0]['url'];r['evidence_date']='Project: March 2024–January 2026; profile undated'
 if r['name']=='Dimitri Verret':r['evidence_date']='Historical recommendations undated'
 if ec=='title+product':
  # Product/practice evidence is separate from the person affiliation source.
  r['evidence_url']=fac if 'FACS' in r['current_title'] or any(x in r['current_title'].lower() for x in ['forensic','facs']) else cyber if 'cyber' in r['current_title'].lower() else r['evidence_url']
  r['evidence_date']='Practice page undated; accessed 2026-11-11'
 if ec=='title only':r['evidence_url']='';r['evidence_date']=''
 r['icp_reasoning']=ec+': '+r['seller_why']
 r['source_label']=next((f['source_title'] for f in r['person_facts'] if f['url']==r['evidence_url']), 'Marsh practice page' if ec=='title+product' else 'Public person evidence')
 r['exact_title_note']=r['seniority_status']
 r['research_status']='Individual pass complete; '+str(len(r['queries']))+' targeted queries'
 r['document_work_evidence_scope']=r.get('document_work_evidence_scope') or ('See source scope; no document ownership inferred')
 r['source_dates_note']='Publication dates missing from indexed pages are unknown. Research date is not publication date.'
 r['nooks_check']='No match in 41 Marsh-account Nooks prospects, prior 22, or supplied six (2026-11-11)'
 normalized.append(r)
selected=[r for r in normalized[:50] if r['recommendation']=='retain']+normalized[50:52]
assert len(selected)==50
order={n:i for i,n in enumerate(top)}
orig_order={r['name']:i for i,r in enumerate(normalized)}
grade={'sourced':0,'title+product':1,'title only':2}
selected.sort(key=lambda r:(0,order[r['name']]) if r['name'] in order else (1,grade[r['evidence_class']],orig_order[r['name']]))
for i,r in enumerate(selected):r['row']=i+1;r['icp_rank']=i+1 if i<10 else None;r['priority']='Start here' if i<10 else 'Verify affiliation first' if r['current_employer_status']!='corroborated' else 'Follow-up pool'
holds=[r for r in normalized[:50] if r['recommendation']!='retain']
reserve=normalized[52:]
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower())
def profile(s):
 s=(s or '').lower().split('?')[0].rstrip('/');return s.split('/in/')[-1] if '/in/' in s else s
def keys(r):return {norm(r.get('name') or ' '.join([r.get('firstName','') or '',r.get('lastName','') or '']))}, {profile(r.get(k,'')) for k in ['linkedin_url','linkedinUrl','linkedInUrl']}-{''}
nooks=json.loads((A/'research/2026-11-11-deepline-nooks/nooks-refresh.json').read_text())['prospects']
previous=json.loads((A/'research/2026-11-11-midlevel/prior_contacts.json').read_text())
if isinstance(previous,dict):previous=previous.get('prior_contacts',previous.get('contacts',previous.get('data',[])))
assert len(previous)==22
existing=[{'name':v} if isinstance(v,str) else v for v in old['existing_six']]
seen_names=set();seen_profiles=set()
for r in nooks+previous+existing:
 a,b=keys(r);seen_names|=a;seen_profiles|=b
seen_names-={''}
for r in selected:
 a,b=keys(r);assert not (a&seen_names or b&seen_profiles),(r['name'],'existing-contact match')
assert len({profile(r['linkedin_url']) for r in selected})==50
assert all(len(r['queries'])>=3 and r['person_facts'] for r in normalized)
summary={'original_contacts_individually_reviewed':50,'selected_contacts':50,'removed_for_conflict':len(holds),'replacements':2,'reserve_researched':2,'selected_query_attempts':sum(len(r['queries']) for r in selected),'all_query_attempts':sum(len(r['queries']) for r in normalized),'evidence_classes':dict(collections.Counter(r['evidence_class'] for r in selected)),'public_affiliation_status':dict(collections.Counter(r['current_employer_status'] for r in selected)),'fresh_deepline_selected':sum(r['fresh_deepline'] for r in selected),'top10_evidence':dict(collections.Counter(r['evidence_class'] for r in selected[:10])),'nooks_checked':len(nooks),'deepline_credits_original_run':0.90,'additional_deepline_credits_this_correction':0,'current_personal_document_workflow_or_buying_authority_confirmed':False}
master={'as_of':'2026-11-11','summary':summary,'selected':selected,'holds':holds,'reserve':reserve,'all_researched':normalized,'existing_six':existing}
(P/'master.json').write_text(json.dumps(master,ensure_ascii=False,indent=2))
cols=['Rank','Name','Title','Location','Evidence','Why this person','Evidence URL','Source date','LinkedIn URL','Marsh affiliation','Title / seniority caveat','Research summary','Atlas / Document Agent hypothesis','Discovery question','Document evidence scope','Business unit','Fresh Deepline','Deepline run IDs','Nooks check','Queries run','Researched at']
def row(r):return [r.get('icp_rank',''),r['name'],r['current_title'],r['location'],r['evidence_class'],r['seller_why'],r['evidence_url'],r['evidence_date'],r['linkedin_url'],r['current_employer_status'],r['seniority_status'],r['research_summary'],r['atlas_fit_hypothesis'],r['outreach_question'],r['document_work_evidence_scope'],r['business_unit'],r['fresh_deepline'],' | '.join(r['deepline_run_ids']),r['nooks_check'],' | '.join(r['queries']),r['researched_at']]
with (P/'marsh_50_researched.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(cols);w.writerows(row(r) for r in selected)
auditcols=['Company','Domain','Name','Title','Location','Source','Source URL','Source Date','LinkedIn URL','Currently at Company','Title Match','ICP Rank','ICP Evidence','ICP Reasoning','Notes','Deepline Run ID','Research Summary','Atlas hypothesis','Discovery question','Queries']
selnames={r['name']:r for r in selected}
with (P/'marsh_research_audit.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(auditcols)
 for r0 in normalized:
  r=selnames.get(r0['name'],r0);w.writerow(['Marsh','marsh.com',r['name'],r['current_title'],r['location'],'both' if r['fresh_deepline'] else 'web + inherited provider',r['evidence_url'],r['evidence_date'],r['linkedin_url'],'Yes — public affiliation' if r['current_employer_status']=='corroborated' else 'Unverified','Yes — title fit; see verification caveat',r.get('icp_rank',''),r['evidence_class'],r['icp_reasoning'],r['recommendation']+': '+r['reason'],' | '.join(r['deepline_run_ids']),r['research_summary'],r['atlas_fit_hypothesis'],r['outreach_question'],' | '.join(r['queries'])])
md=['# Marsh — individual research for 50 prospects','', 'November 11, 2026. This supersedes the earlier shortlist. All 50 original names received individual research; two unresolved employer conflicts were replaced. Every retained contact has facts, source links, a research outcome, a separate Atlas hypothesis and a discovery question.','', '**Research completeness is not qualification:** '+str(summary['evidence_classes'])+'. Public affiliation does not establish the exact current title, operating unit, document responsibility, budget or buying authority. Historical work is dated and attributed to the employer at the time.','', 'Deepline: 13 of the revised 50 have fresh November 11 observations; the rest retain earlier discovery provenance. Nooks: all 50 checked locally against 41 account prospects, prior 22 contacts and the six supplied contacts. No outreach or enrichment.','']
for r in selected:
 md += [f"## {r['row']}. {r['name']} — {r['current_title']}",'',f"**Evidence: {r['evidence_class']}** · {r['location']} · {r['priority']}",'',f"[LinkedIn]({r['linkedin_url']}) · Marsh affiliation: {r['current_employer_status']}. {r['seniority_status']}",'',f"**Why:** {r['seller_why']}",'',r['research_summary'],'','**Individual facts and sources**','']
 for f in r['person_facts']:md += [f"- {f['fact']} [{f['source_title']}]({f['url']}) — {f.get('source_date') or 'publication date unavailable'}; scope: {f['evidence_scope']}."]
 md += ['',f"**Atlas / Document Agent hypothesis:** {r['atlas_fit_hypothesis']}",'',f"**Question:** {r['outreach_question']}",'',f"**Qualification gap:** {r['reason']} {r['document_work_evidence_scope']}",'',f"**Research trail:** {len(r['queries'])} searches; checked {r['researched_at']}. "+'; '.join('`'+q+'`' for q in r['queries']), '']
md+=['## Removed from the prospecting 50','']
for r in holds:
 md += [f"### {r['name']}",'',r['research_summary'],'']+[f"- {f['fact']} [{f['source_title']}]({f['url']})." for f in r['person_facts']]+['']
(P/'marsh_50_individual_research.md').write_text('\n'.join(md))
readme=f'''# Marsh: corrected individual prospect research

The first delivery lacked an individual evidence pass for every contact. This correction responds to the user's requested Name / Title / Evidence / Why / Source standard. It supersedes the November 11 Deepline/Nooks shortlist; prior files remain preserved as the original version.

- [50-contact workbook](marsh_50_researched.xlsx)
- [Portable CSV](marsh_50_researched.csv)
- [Full individual research dossier](marsh_50_individual_research.md)
- [54-person research audit](marsh_research_audit.csv)
- [Structured master](master.json)

## Coverage

```json
{json.dumps(summary,indent=2)}
```

All 50 original contacts received at least three targeted searches (name/company, name/relevant work, and LinkedIn public index). Vicky Andreopoulou and Charlotte Starrin Gydmer are held for unresolved employer conflicts, not asserted to be definitively former employees. Fazal Abbas G. and Dimitri Verret replace them. Kelly Gibson and Lidia Czerwinska are researched reserves. The audit retains all 54 people.

Evidence grades follow the lead-hunting skill: sourced = a read page or indexed text describes the person's relevant work; title+product = researched practice connection, personal duties unverified; title only = no attributable personal work evidence. Sourced does not mean current document-system ownership. All workflow hypotheses are explicitly exploratory. No buying authority or live Atlas initiative was established.

Current affiliation counts are public-page corroboration, not proof of live employment. Exact title, subsidiary, scope and seniority limitations remain per row. Lotte, Devin, Putu and any other provider-only affiliation rows require confirmation before outreach. Some direct document-work examples are historical (including Meredith/J.S. Held, Andrei/Garanta, Mazreen/Crawford, Alison/Marsh guides from 2019–2020, and Dimitri/Van Dessel). Nanki's official AVP/provider VP discrepancy and Rodrigo's variable title wording remain visible.

## Tools and provenance

Fresh Deepline discovery from the preceding pass returned 64 unique people across the pilot and role searches. The revised selection includes {summary['fresh_deepline_selected']} with fresh Deepline observations. Others retain prior discovery provenance; no fresh Clay call occurred in this session. The source provider is not changed merely because a public profile was researched.

Deepline run receipts and billing are retained in [the original run folder](../2026-11-11-deepline-nooks/README.md): 0.90 attributable credits, zero additional paid calls for this correction. Nooks returned 41 Marsh-account prospects, 13 with active sequences; all revised names were matched locally against those, prior22 and supplied6. Nooks status is account-scoped, not a universal CRM duplicate guarantee. No outreach, enrollment, CRM edits, email or mobile enrichment occurred.

LinkedIn research used public search/indexed text only. Source-date absence is explicit; retrieval dates are not publication dates. Reactions and reposted third-party claims were not attributed to the profile owner. Organizer posts reproduced in indexes are labeled indirect. No seller-account browsing.

## Approach for the six AI contacts

Keep them as technical/product partners after a claims practitioner identifies a repeatable packet and explicit checks. The 50 prioritize working claims, FACS and operations contacts. Dipanjan Paul and Clive Foley already have active Nooks outreach; coordinate with those records. Claims prospects Katy Ortega, Zhaklin Kurta and Dennis Tierney are already active and excluded from the new list.

## Next steps

Start with the ten work-evidenced contacts, confirm the exact claims team, then ask for one recurring packet and the human checks it must pass. Atlas/Document Agents fit is a hypothesis until that workflow is established. Treat the remaining 40 as a graded research pool, not 40 equally validated champions.
'''
(P/'README.md').write_text(readme)
print(json.dumps(summary,indent=2))
