from pathlib import Path
import json, csv, re, unicodedata
from urllib.parse import unquote
from collections import Counter

ROOT = Path(__file__).resolve().parent
def read(name): return json.loads((ROOT/name).read_text())
def norm_url(url):
    if not url: return None
    return unquote(url).lower().replace('https://','').replace('http://','').replace('www.','').split('?')[0].rstrip('/')
def norm_name(s): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
raw = read('core_raw_batch1.json')
pages = [('broad_page0',raw['pages'][1]['value']['structuredContent']),
         ('claims_core_page0',raw['claimsPage0']),
         ('claims_core_page1',raw['pages'][0]['value']['structuredContent'])]
for fn in ['core_page2','claims_nam_uk','claims_nam_uk_page1','claims_nam_uk_page2','core_additional_page0','core_additional_page1','specialty_raw_page1','specialty_raw_page2']:
    v=read(fn+'.json')
    if 'structuredContent' in v: v=v['structuredContent']
    if 'contacts' not in v and 'content' in v: v=json.loads(v['content'][0]['text'])
    pages.append((fn,v))
people={}
observations=0
for label,p in pages:
    for c in p.get('contacts',[]):
        observations+=1
        ident='clay:'+str(c['profile_id'])
        row={'contact_id':ident,'provider_ids':{'clay':str(c['profile_id'])},'name':c['name'],
             'title':c['latest_experience_title'],'provider_reported_title':c['latest_experience_title'],
             'company':c['latest_experience_company'],'domain':c['domain'],'location':c['location_name'],
             'linkedin_url':c['url'],'discovery_sources':['Clay current-employer search'],
             'search_mode':'title_search_with_local_evidence','source_pages':[label],
             'search_task_ids':[p.get('taskId')],'currently_at_company':None,
             'current_employer_status':'provider_reported_current','title_match':True,
             'keyword_status':'observed_title','evidence_urls':[c['url']],'verification':'Provider-reported current employer and title; independent verification pending.',
             'email':None,'email_source':None,'email_status':'not_run','email_validation_source':None,
             'mobile':None,'mobile_source':None,'phone_type':None,'phone_confidence':None,'alternate_phones':[],
             'enrichment_state':'not_run','notes':[]}
        if ident in people:
            row['source_pages']=list(dict.fromkeys(people[ident]['source_pages']+[label]))
            row['search_task_ids']=list(dict.fromkeys(people[ident]['search_task_ids']+[p.get('taskId')]))
        people[ident]=row
specialty=read('specialty_candidates.json')
for c in specialty['contacts']:
    row=people[c['contact_id']]
    for k in ['name','title','provider_reported_title','evidence_urls','verification','business_unit']:
        row[k]=c.get(k,row.get(k))
    row['notes'].append(c.get('notes',''))
    row['specialty_selection']=c['selection_status']
    row['specialty_exclusion']=c.get('exclusion_reason')
    row['specialty_rank']=c.get('icp_rank')

# The provider returned one same-name/current-title/location identity under two profile aliases.
provider_id_count=len(people)
profile_url_count=len({norm_url(r['linkedin_url']) for r in people.values()})
alias=people.pop('clay:919284770')
canonical=people['clay:22294373']
canonical['provider_ids']['clay']=['22294373','919284770']
canonical['evidence_urls'].append(alias['linkedin_url'])
canonical['notes'].append('Merged duplicate Stavroula Vardakastani profile alias: identical name, current Marsh Marine Claims Leader role and Dubai location. Both source IDs/URLs retained.')

# Reviewed selection. Practical AVPs/VPs retained; SVPs, regional/country heads and ambiguous entities are outside the 50.
core_ids=['550566172','790079842','443156142','432565152','322239888','492201578','222905180','750415828','425893932','544979134','444393341','743289035','406847573','295189321','429336405','247657220','238114807','620324445','669241058','560679991','407736801','71676102','673812214','47575522','684956792','181390651','281380291','312115370','288245805','790675847','320059319','461432206','127732831','321601609','249874099','91483813','337319756']
specialty_ids=[c['contact_id'].split(':')[1] for c in specialty['contacts'] if c['selection_status']=='candidate']
selected_ids=['clay:'+s for s in core_ids+specialty_ids]
assert len(selected_ids)==50 and len(set(selected_ids))==50

# Public verification observations remain inspectable, separate from provider facts.
all_checks=[]
for file in sorted(ROOT.glob('verification_*.json')):
    v=json.loads(file.read_text())
    for k in ['checks','records','contacts','additional_replacement_checks']:
        for item in v.get(k,[]):
            all_checks.append((file.name,item))
def checks_for(row):
    key=norm_name(row['name'])
    firstlast=key
    return [(f,c) for f,c in all_checks if norm_name(c.get('name',''))==key or
            (len(norm_name(c.get('name','')))>7 and key.startswith(norm_name(c.get('name',''))))]

role_supported={'550566172','790079842','443156142','492201578','47575522','684956792','432565152','247657220','750415828','425893932','249874099','170084139','740090759','620324445','288245805'}
overrides={
 '425893932':('Global Data Product Manager for Claims','Public self-announcement supports this title; Clay reports Global Data and Innovation Manager - Claims.'),
 '790079842':('Cyber Claims Advocate','Official Marsh page supports Cyber Claims Advocate. Innovation Council Lead remains provider-reported.'),
}
priority=['550566172','750415828','425893932','790079842','443156142','726959610','170084139','432565152','222905180','492201578','322239888','740090759','158018121','284935082','249874099','247657220']
def score(cid):
    short=cid.split(':')[1]
    if short in priority: return priority.index(short)
    return 100+selected_ids.index(cid)

prior=read('prior_contacts.json')
nooks_path=ROOT/'nooks_existing.json'
if not nooks_path.exists():
    nooks_path.write_text(Path('/workspace/marsh_nooks_existing.json').read_text())
nooks=json.loads(nooks_path.read_text())
known_rows=prior['prior_contacts']+prior.get('screenshot_contacts',[])
# The screenshot list may use a different container name. Ensure actual user names are excluded by identity/name.
known_urls={norm_url(r.get('linkedin_url') or r.get('linkedInUrl')) for r in known_rows+nooks['prospects']} - {None}
known_names={norm_name(r.get('name','')) for r in known_rows+nooks['prospects']}
known_names.update(norm_name(s) for s in ['Bandi Sriraj','Matt Gosden','Dipanjan Paul','Luis Ticas','Clive Foley'])
selected=[]
for rank,cid in enumerate(sorted(selected_ids,key=score),1):
    r=people[cid]
    short=cid.split(':')[1]
    assert norm_url(r['linkedin_url']) not in known_urls, r['name']
    assert norm_name(r['name']) not in known_names, r['name']
    r['icp_rank']=rank
    r['excluded']=False
    r['selection_status']='shortlist'
    r['nooks_status']='No match among 39 account prospects retrieved 2026-11-11'
    r['known_contact_status']='No match in prior 22 or supplied six; not a claim of workspace-wide CRM absence'
    r['first_name']=r['name'].split()[1] if r['name'].startswith('Dr. ') else r['name'].split()[0]
    r['last_name']=None # Full display names preserved; do not guess multi-part surnames or credential parsing.
    r['business_unit']=r.get('business_unit') or 'Marsh insurance claims; precise operating/legal entity unconfirmed'
    if short in overrides:
        r['title'],note=overrides[short];r['notes'].append(note)
    checks=checks_for(r)
    r['verification_records']=[{'file':f,'record':c} for f,c in checks]
    for f,c in checks:
        r['notes'].append('Public check: '+str(c.get('notes') or c.get('caveat') or c.get('recommendation') or c.get('status') or c.get('role_status') or 'See '+f))
        for evidence in c.get('sources',[])+c.get('evidence',[]):
            if isinstance(evidence,dict) and evidence.get('url'): r['evidence_urls'].append(evidence['url'])
        r['evidence_urls'].extend(u for u in c.get('source_urls',[]) if isinstance(u,str))
        for flag in c.get('risk_flags',[]): r['notes'].append('Public check flag: '+flag)
    r['evidence_urls']=list(dict.fromkeys(r['evidence_urls']))
    r['verification_level']='Role corroborated (source/date limits apply)' if short in role_supported else 'Provider-reported title; verify before outreach'
    r['current_employer_status']='public_role_corroboration_available; source dates apply' if short in role_supported else 'provider_reported_current; independent current-role confirmation pending'
    r['currently_at_company']=True if short in role_supported else None
    title=r['title'].lower()
    is_facs=short in specialty_ids
    if is_facs:
        r['segment']='FACS / forensic claims'
        r['icp_reasoning']='FACS practitioner or manager: relevant hypothesis is claim-evidence preparation, loss calculations and reconciliation across supporting documents.'
        r['outreach_angle']='Where does your team reconcile financial evidence, schedules and supporting documents before a claim package is reviewed?'
    elif any(w in title for w in ['operation','transformation','data product','data and innovation']):
        r['segment']='Claims operations / transformation'
        r['icp_reasoning']='Claims-specific operations or transformation remit: plausible business champion for repeatable packet review, explicit checks and exception routing.'
        r['outreach_angle']='Which recurring claims packet/checking process creates the most manual review and rework for your team?'
    else:
        r['segment']='Claims advocacy / specialist'
        specialty_word=next((w for w in ['cyber','marine','construction','energy','liability','finpro','pema','injury'] if w in title),'claims')
        r['icp_reasoning']='Current title indicates '+specialty_word+' claims work. Atlas fit is inferred for evidence assembly, completeness checks and cited review; ownership unconfirmed.'
        r['outreach_angle']='How does your team assemble and check claim evidence across PDFs, reports, schedules and correspondence before advocacy/review?'
    r['midlevel_status']='Manager / senior practitioner / working AVP-VP inferred from role; reporting line and decision authority unconfirmed'
    r['keyword_matches']=[w for w in ['claims','forensic','FACS','operations','transformation','cyber','marine','liability'] if w.lower() in r['title'].lower()]
    r['notes'].append('Fit and outreach angle are hypotheses. No verified Atlas owner, buyer, budget or active initiative. Current source dates and legal entity should be checked before outreach.')
    if short=='937078597': r['notes'].append('Full surname unresolved. Use the unique LinkedIn profile; do not expand S.')
    selected.append(r)

selected_set=set(selected_ids)
# Known concrete corrections take precedence over provider search matches.
audit_reasons={
 '473342052':'Marsh Agency evidence; excluded from core Marsh Risk shortlist.',
 '734875788':'Newer Delta Consulting Group employment evidence conflicts with Clay Marsh role.',
 '164499133':'Current employer conflict: indexed Aviva/Direct Line evidence; Marsh role unresolved.',
 '920788299':'Public 2026 sources identify SVP; senior bench.',
 '138013221':'Public 2026 source identifies Senior VP; senior bench.',
 '64661229':'Official Marsh source identifies Senior Vice President; senior bench.',
 '355852159':'Early-career evidence; weaker midlevel fit.',
 '562220989':'Marsh Agency evidence; possible transfer unconfirmed.',
 '668039133':'Horton / Marsh Agency official team evidence.',
}
audit=[]
for cid,r in people.items():
    if cid in selected_set: continue
    short=cid.split(':')[1]; t=r['title'].lower()
    reason=audit_reasons.get(short)
    if not reason and (norm_url(r['linkedin_url']) in known_urls or norm_name(r['name']) in known_names): reason='Previously identified contact; excluded from new 50.'
    if not reason: reason=r.get('specialty_exclusion')
    if not reason and any(w in t for w in ['chief','managing director','head of','svp','senior vice president','country','national','regional','asia pacific','europe leader','leader asia']): reason='Senior or broad geographic leadership; outside midlevel selection.'
    if not reason and 'retired' in t: reason='Retired in latest provider title.'
    if not reason and ('marsh re' in t or 'reinsurance' in t): reason='Reinsurance / Marsh Re; outside core Risk scope.'
    if not reason and any(w in t for w in ['analyst','representative','jr','junior']): reason='Junior/general analyst or support role; weaker midlevel process ownership.'
    if not reason: reason='Bench: lower priority or insufficient current-role/seniority/entity evidence; not counted in 50.'
    r['excluded']=True;r['selection_status']='audit_or_bench';r['exclusion_reason']=reason
    audit.append(r)

def csv_write(path,rows,columns):
    with path.open('w',newline='',encoding='utf-8-sig') as h:
        w=csv.DictWriter(h,fieldnames=columns);w.writeheader();w.writerows(rows)
def flat(r):
    return {'Rank':r.get('icp_rank'),'Company':r['company'],'Domain':r['domain'],'Name':r['name'],'First Name':r.get('first_name'),'Last Name':r.get('last_name'),'Title':r['title'],'Provider Reported Title':r.get('provider_reported_title'),
       'Location':r['location'],'LinkedIn URL':r['linkedin_url'],'Segment':r.get('segment'),'Business Unit':r.get('business_unit'),'Currently at Company':r.get('currently_at_company'),
       'Current Employer Status':r.get('current_employer_status'),'Verification Level':r.get('verification_level'),'Midlevel Status':r.get('midlevel_status'),
       'Title Match':r.get('title_match'),'Excluded':r['excluded'],'Keyword Status':r.get('keyword_status'),'Keyword Matches':'; '.join(r.get('keyword_matches',[])),
       'Evidence URLs':'; '.join(r['evidence_urls']),'ICP Reasoning':r.get('icp_reasoning'),'Outreach Angle':r.get('outreach_angle'),
       'Discovery Sources':'; '.join(r['discovery_sources']),'Search Mode':r['search_mode'],'Enrichment State':r['enrichment_state'],
       'Email':r.get('email'),'Email Source':r.get('email_source'),'Email Status':r.get('email_status'),'Email Validation Source':r.get('email_validation_source'),
       'Mobile':r.get('mobile'),'Mobile Source':r.get('mobile_source'),'Phone Type':r.get('phone_type'),'Phone Confidence':r.get('phone_confidence'),'Alternate Phones':'; '.join(r.get('alternate_phones',[])),
       'Nooks Status':r.get('nooks_status'),'Notes':' | '.join(r.get('notes',[])),'Exclusion Reason':r.get('exclusion_reason'),'Contact ID':r['contact_id'],'Provider IDs':json.dumps(r['provider_ids'])}
flat_selected=[flat(r) for r in selected]
csv_write(ROOT/'marsh_50_midlevel_atlas.csv',flat_selected,list(flat_selected[0]))
csv_write(ROOT/'marsh_bench_and_audit.csv',[flat(r) for r in audit],list(flat_selected[0]))
state={'run_id':'marsh-midlevel-2026-11-11','as_of':'2026-11-11','scope':'50 net-new global Marsh insurance claims/operations/FACS candidates, excluding prior contacts and the 39 retrieved Nooks prospects.',
       'routes':{'requested':['Deepline','Nooks','reducto-lead-hunting'],'actual':['Clay discovery','Nooks account/prospect/activity reads','Public web verification','Prior private Marsh research'],'unavailable':['Deepline tools not exposed; plugin search returned none','Apollo prospect agent and feedback tool returned -32001 Unknown tool']},
       'selection_rules':'User Atlas/claims scope overrides API-centric skill exclusions for claims practitioners, consultants, forensic accounting and claims-specific operations/transformation roles. SVPs and broad senior leaders kept in audit. AVPs/VPs accepted only where practical specialist remit plausible.',
       'search_mode':'title_search_with_local_evidence','raw_contact_observations':observations,'unique_provider_ids':provider_id_count,'deduplicated_people':len(people),
       'unique_profile_urls':profile_url_count,'selected_count':len(selected),'audit_count':len(audit),
       'selected_segments':dict(Counter(r['segment'] for r in selected)),'role_corroborated_count':sum(r['verification_level'].startswith('Role') for r in selected),
       'nooks_account_id':nooks['account']['id'],'nooks_prospect_count':39,'prior_contact_count':22,'supplied_screenshot_count':6,
       'paid_enrichment':'not_run; emails/mobile scope not requested; no paid reveal initiated','provider_spend':'No credit/cost data reported for discovery calls.',
       'email_coverage':0,'mobile_coverage':0,'both_coverage':0,
       'search_pages':[{'label':label,'task_id':p.get('taskId'),'search_id':p.get('searchId'),'page':p.get('page'),'returned':len(p.get('contacts',[])),'has_more':p.get('hasMore')} for label,p in pages],
       'resumable_cursor':{'task_id':pages[-3][1].get('taskId') if False else read('core_additional_page1.json')['taskId'],'has_more':True,'reason':'Additional search stopped at 40/50 results after sufficient candidates; not exhaustive.'},
       'contacts':selected,'audit':audit}
(ROOT/'state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
with (ROOT/'marsh_50_midlevel_atlas.csv').open(encoding='utf-8-sig',newline='') as h: check=list(csv.DictReader(h))
assert len(check)==50
assert len({norm_url(r['LinkedIn URL']) for r in check})==50
assert len({r['Contact ID'] for r in check})==50
assert not any(r['Email'] or r['Mobile'] for r in check)
print(json.dumps({k:state[k] for k in ['raw_contact_observations','unique_provider_ids','deduplicated_people','unique_profile_urls','selected_count','audit_count','selected_segments','role_corroborated_count']},indent=2))
for r in selected: print(r['icp_rank'],r['name'],'|',r['title'])
