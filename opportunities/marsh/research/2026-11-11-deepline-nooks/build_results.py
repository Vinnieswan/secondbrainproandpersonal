import csv,json,pathlib,re,unicodedata,collections
P=pathlib.Path('/tmp/reducto_marsh_deepline_20261111')
OLD=pathlib.Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/marsh/research/2026-11-11-midlevel')
FACS='https://www.marsh.com/en-gb/services/risk-consulting/expertise/claims-and-financial-advisory-services.html'
CYBER='https://www.marsh.com/en/services/cyber-risk/insights/uk-cyber-claims-trends-2025.html'
def load(n):return json.loads((P/n).read_text())
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower())
def profile(s):
 m=re.search(r'linkedin\.com/in/([^/?#]+)',s or '',re.I)
 return m.group(1).lower().rstrip('/') if m else ''
def dump(n,x):(P/n).write_text(json.dumps(x,ensure_ascii=False,indent=2))
master={}
def add(r):
 key=profile(r.get('linkedin_url')) or norm(r['name'])
 if key in master:
  cur=master[key]
  cur['sources']=list(dict.fromkeys(cur.get('sources',[])+r.get('sources',[])))
  cur['run_ids']=list(dict.fromkeys(cur.get('run_ids',[])+r.get('run_ids',[])))
  cur['observations'].append(r)
  if 'deepline' in r.get('sources',[]):
   cur['fresh_provider_title']=r['title']
   if not cur.get('prior_record'):cur.update({k:v for k,v in r.items() if k not in ['sources','run_ids','observations']})
 else:
  r['observations']=[{k:v for k,v in r.items() if k!='observations'}];master[key]=r
 return master[key]
old=list(csv.DictReader((OLD/'marsh_50_midlevel_atlas.csv').open(encoding='utf-8-sig')))
for r in old:
 add({'name':r['Name'],'title':r['Title'],'company':'Marsh','domain':'marsh.com','location':r['Location'],'linkedin_url':r['LinkedIn URL'],'sources':['prior research (Clay)'],'run_ids':[],'currently_at_company':'Yes — provider reported','notes':r['Notes'].replace('remit','scope'),'prior_record':r,'source_url':'','source_date':'','source_says':'','evidence':'title only','public_role_corroborated':'Role corroborated' in r['Verification Level']})
pilot=load('pilot.json');pid=load('pilot-receipt2.json')['id']
for r in pilot['contacts']+pilot.get('rejected_candidates',[]):
 add({'name':r.get('full_name') or ' '.join([r.get('first_name',''),r.get('last_name','')]),'title':r.get('title',''),'company':r.get('company_name',''),'domain':'marsh.com','location':r.get('location',''),'linkedin_url':r.get('linkedin_url',''),'sources':['deepline'],'run_ids':[pid],'currently_at_company':'Yes — provider reported' if r.get('company_match_status') in ['name_matched','domain_matched'] else 'Unverified','notes':'Deepline current-employer record; precise operating entity and workflow ownership need confirmation.','source_url':'','source_date':'','source_says':'','evidence':'title only','public_role_corroborated':False})
bid=load('batch-receipt.json')['id'];batch_count=0
for group in load('batch.json')['results']:
 for r in group['response']['output'].get('persons',[]):
  batch_count+=1
  add({'name':' '.join([r.get('first_name',''),r.get('last_name','')]),'title':r.get('title',''),'company':r.get('company_name',''),'domain':r.get('company_domain',''),'location':r.get('location') or r.get('country',''),'linkedin_url':r.get('linkedin_url',''),'sources':['deepline'],'run_ids':[bid],'currently_at_company':'Yes — provider reported' if r.get('company_domain')=='marsh.com' else 'Unverified','notes':'Deepline resolves domain to Marsh McLennan; exact operating unit not independently established.','source_url':'','source_date':'','source_says':'','evidence':'title only','public_role_corroborated':False})
web=load('track_b.json')
if (P/'track_b_new.json').exists():web+=load('track_b_new.json')
for r in web:
 c=add({'name':r['name'],'title':r['title'],'company':r.get('company','Marsh'),'domain':'marsh.com','location':r.get('location',''),'linkedin_url':r.get('linkedin_url',''),'sources':['web'],'run_ids':[],'currently_at_company':'Yes — public affiliation' if r.get('currently_at_company') is True else 'Unverified','notes':r.get('notes',''),'source_url':r.get('source_url',''),'source_date':r.get('source_date',''),'source_says':r.get('source_says',''),'evidence':r.get('evidence_class','title_only').replace('title_only','title only'),'public_role_corroborated':False})
 c['source_url']=r.get('source_url','');c['source_date']=r.get('source_date','');c['source_says']=r.get('source_says','');c['evidence']=r.get('evidence_class','title_only').replace('title_only','title only');c['notes']+=' '+r.get('notes','');c['web_evidence']=r
 if r.get('currently_at_company') is True:c['currently_at_company']='Yes — public affiliation'
 if r.get('currently_at_company') is False:c['currently_at_company']='No / conflict'
 if r.get('hold_reason'):c['hold_reason']=r['hold_reason']
 if r.get('recommendation','').startswith(('exclude','hold')):
  c['hold_reason']=r.get('current_employer_status','Public screening hold')
  if r.get('currently_at_company') not in [True,False]:c['currently_at_company']='Unverified — public screening conflict or gap'
 # Affiliation corroboration does not validate a hidden provider title.
 if r.get('evidence_class')=='sourced' or r['name'] in ['Harriet Brain','Jessica Boos','Nanki Arora','Mariateresa Perrucci','Dan Feldman']:c['public_role_corroborated']=True
def find(name):
 hits=[r for r in master.values() if norm(r['name']).startswith(norm(name))]
 if len(hits)!=1:raise ValueError((name,[h['name'] for h in hits]))
 return hits[0]
# Exact-profile public checks from this session.
d=find('Diego Gaston Silva');d.update(evidence='sourced',source_url='https://es.linkedin.com/posts/diego-gaston-silva-24516714b_equiposiniestrosargentina-logros2025-planificaci%C3%B3n2026-activity-7411825076997709825-f7vk',source_says='His year-end 2025 post describes improving claims efficiency and introducing technology tools in the Argentina claims team.',source_date='',public_role_corroborated=True,currently_at_company='Yes — provider and public affiliation')
d['sources'].append('web');d['notes']+=' Historical role announcement describes motor, P&C and employee-benefits claims for Argentina and Uruguay. No specific document project or budget established.'
di=find('Dianne Willoughby');di['notes']+=' Public profile lists Marsh Commercial, not independently confirmed central Marsh Risk claims; exact Senior Claims Specialist title remains provider-reported.';di['source_url']='https://uk.linkedin.com/in/diannewilloughby';di['sources'].append('web')
for name,reason in [('Dan Nyberg','Marsh McLennan Agency evidence; transfer into Marsh Risk unproven.'),('Fernando Pulido Bañuelos','Exact-profile identity and employer conflict in public evidence.'),('Ismail Deshmukh','Public profile treats Marsh as past experience; current employment unconfirmed.'),('Juned S.','Full surname unresolved.'),('Usman S','Full surname unresolved.'),('Sabrina S','Full surname unresolved.'),('Calvin Yu','National practice leadership exceeds requested midlevel scope.'),('Jeff Hall','Public FACS identity supported; LinkedIn profile identity unconfirmed.')]:
 try:find(name)['hold_reason']=reason
 except ValueError:pass
nooks=load('nooks-refresh.json')['prospects'];nk={profile(r.get('linkedInUrl')) for r in nooks if r.get('linkedInUrl')};nn={norm(r['name']) for r in nooks if r.get('name')}
prior=json.loads((OLD/'prior_contacts.json').read_text())
prior_rows=prior.get('prior_contacts',[])
prior_profiles={profile(r.get('linkedin_url')) for r in prior_rows if r.get('linkedin_url')}
prior_names={norm(r['name']) for r in prior_rows}
# Existing screenshot names remain explicitly excluded, independently of CRM coverage.
six=['Bandi Sriraj','Srinivasa Sunil','Matt Gosden','Dipanjan Paul','Luis Ticas','Clive Foley']
for r in master.values():
 t=r['title'].lower();r['title_match']=bool(re.search(r'claim|forensic|\bfacs\b|cyber incident',t))
 r['nooks_status']='Existing Nooks contact' if profile(r.get('linkedin_url')) in nk or norm(r['name']) in nn else 'No match among 41 Marsh-account prospects'
 if r['nooks_status']=='Existing Nooks contact':r['hold_reason']='Already present in Nooks Marsh account.'
 if profile(r.get('linkedin_url')) in prior_profiles or norm(r['name']) in prior_names:r['hold_reason']='Already in historical 22-person Marsh contact list.'
 if any(norm(r['name']).startswith(norm(n)) for n in six):r['hold_reason']='Already in supplied LinkedIn list.'
 if re.search(r'\bjunior\b|\bintern\b|\btrainee\b|senior vice president|\bsvp\b|managing director|national practice leader|head of|business development|\beh b\b|employees benefit',t):r.setdefault('hold_reason','Outside requested seniority or Marsh Risk claims scope.')
 if not r['title_match']:r.setdefault('hold_reason','Current title does not establish claims/FACS relevance.')
 if r['evidence']=='title only' and re.search(r'facs|forensic',t):
  r['evidence']='title+product';r['source_url']=FACS;r['source_says']='Title names Marsh forensic/FACS services, which publish claim preparation and loss-quantification work; individual duties are unverified.'
 r['segment']='FACS / forensic claims' if re.search(r'facs|forensic',t) else ('Claims operations / technology' if re.search(r'operations|transformation|product|analytics|team manager|process manager|delivery leader',t) else 'Specialist claims advocacy')
 r['reasoning']=(r['evidence']+': '+r['source_says']) if r['source_says'] and r['evidence']!='title only' else 'title only: '+r['title']+' suggests a relevant claims role; specific document work and buying authority are unverified.'
 r['question']='Which loss schedule takes the most manual work to reconcile to its supporting financial records before claim submission?' if r['segment']=='FACS / forensic claims' else ('Which recurring claims packet takes the most team time to check for missing or conflicting information before review?' if r['segment']=='Claims operations / technology' else ('Where does reconciling incident-response invoices with the cyber claim evidence create the most rework?' if 'cyber' in t else 'Which part of assembling the claim evidence packet requires the most manual checking before insurer review?'))
 r['icp_rank']=None
# User-requested 50-person working list; only the first ten are the evidence-ranked tier.
names=['Diego Gaston Silva','Andrei Bodianschi','Sowmya Yelamanchili','Meredith Cheong','Harriet Brain','Suleyman Salih','Yusuf Supriyanto','Jessica Boos','Alasdair Paterson','Mariateresa Perrucci',
 'Putu Tresna Dewi','Omar Gustavo Espinoza Colin','Matthew Kermeen','Dianne Willoughby','Alison Todd','Chereen Heyward','Greig Marshall','Arun Yadav','Mazreen Montalib','Ebru Islam','Vicky Andreopoulou','Sofia JADRA',
 'Devin Kennedy','Rodrigo Prado','Neelesh Lalla','Jaeyoung Lee','Richard Beaulieu','Michelle Ernst','Javier Ledesma','María Fernanda Ramírez','Adrián A. Hernández',
 'Ashley Howard','Dan Feldman','Jessica Yang','Nanki Arora','Virgile Adrian','Davide A. Cortelazzo','Lotte Bartels','Charlotte Starrin','Amina Bosnić','Jan Radke','Sarah Chambers','Michael Northrop','Juan Stone','Patil Sevagian','Laura Román','Rocio Plasencia','Namrata Pande','Samuel Attwood','Amy Craig']
selected=[find(n) for n in names]
assert len(selected)==50
for i,r in enumerate(selected,1):
 assert not r.get('hold_reason'),(r['name'],r.get('hold_reason'))
 assert r.get('linkedin_url'),r['name']
 r['list_order']=i;r['icp_rank']=i if i<=10 else None
 if i<=5:assert r['evidence']!='title only'
 # Keep the current role's source wording; aliases and conflicting titles remain in notes.
 if r['name']=='Meredith C.':r['name']='Meredith Cheong'
 if r['name']=='Sofia JADRA':r['name']='Sofia Jadra'
 for prefix,clean in [('Ashley Howard','Ashley Howard'),('Jan Radke','Jan Radke'),('Sarah Chambers','Sarah Chambers'),('Amy Craig','Amy Craig'),('Richard Beaulieu','Richard Beaulieu'),('Michelle Ernst','Michelle Ernst'),('Jaeyoung Lee','Jaeyoung Lee'),('Dianne Willoughby','Dianne Willoughby')]:
  if r['name'].startswith(prefix):r['name']=clean
 if r['name']=='Nanki Arora':r['title']='Claims Consultancy, FINPRO / PEMA (VP reported; official article AVP)'
 if r['name']=='Rodrigo Prado Sepúlveda':r['notes']+=' Confirm current VP innovation title versus public Senior Claims Specialist wording before personalized outreach.'
selected_keys={profile(r['linkedin_url']) for r in selected};assert len(selected_keys)==50
audit=list(master.values());bench=[r for r in audit if profile(r.get('linkedin_url')) not in selected_keys]
summary={'selected':50,'segments':dict(collections.Counter(r['segment'] for r in selected)),'selected_evidence':dict(collections.Counter(r['evidence'] for r in selected)),'top10_evidence':dict(collections.Counter(r['evidence'] for r in selected[:10])),'selected_fresh_deepline':sum('deepline' in r['sources'] for r in selected),'selected_from_prior':sum('prior research (Clay)' in r['sources'] for r in selected),'public_role_corroborated':sum(r['public_role_corroborated'] for r in selected),'deepline_observations':len(pilot['contacts'])+len(pilot.get('rejected_candidates',[]))+batch_count,'deepline_matched_observations':len(pilot['contacts'])+batch_count,'unique_deepline':sum('deepline' in r['sources'] for r in audit),'web_assessed':len(web)+2,'web_deepline_overlap':sum('deepline' in r['sources'] and 'web' in r['sources'] for r in audit),'unique_candidates':len(audit),'pass_current_employer':sum(r['currently_at_company'].startswith('Yes') for r in audit),'pass_title':sum(r['title_match'] for r in audit),'eligible':sum(not r.get('hold_reason') and r['title_match'] and r['currently_at_company'].startswith('Yes') for r in audit),'bench':len(bench),'held_or_excluded':sum(bool(r.get('hold_reason')) for r in audit),'nooks_contacts':len(nooks),'nooks_active_contacts':sum(any(s.get('state')=='active' for s in r.get('sequenceStates',[])) for r in nooks),'credits':load('pilot-billing.json')['run']['spent_credits']+load('batch-billing.json')['run']['spent_credits'],'pilot_url':load('pilot-receipt2.json')['page'],'batch_url':load('batch-receipt.json')['page']}
dump('master.json',{'as_of':'2026-11-11','summary':summary,'selected':selected,'audit':audit,'existing_six':six})
cols=['List Order','Name','Title','Company','Location','Segment','LinkedIn URL','Evidence Class','Why Relevant','Discovery Question','Current Employer Status','Title Verification','Nooks Status','Source URL','Source Date','Discovery Sources','Notes','ICP Rank','Deepline Run ID']
def seller(r):return {'List Order':r.get('list_order',''),'Name':r['name'],'Title':r['title'],'Company':'Marsh (operating entity as noted)','Location':r['location'],'Segment':r['segment'],'LinkedIn URL':r['linkedin_url'],'Evidence Class':r['evidence'],'Why Relevant':r['reasoning'],'Discovery Question':r['question'],'Current Employer Status':r['currently_at_company'],'Title Verification':'Public role corroboration; source/date limits apply' if r['public_role_corroborated'] else 'Provider-reported title; verify before outreach','Nooks Status':r['nooks_status'],'Source URL':r.get('source_url',''),'Source Date':r.get('source_date',''),'Discovery Sources':'; '.join(r['sources']),'Notes':r['notes'],'ICP Rank':r.get('icp_rank') or '','Deepline Run ID':'; '.join(r['run_ids'])}
def writecsv(n,rows,fields):
 with (P/n).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
 with (P/n).open(encoding='utf-8-sig',newline='') as f:
  out=list(csv.DictReader(f,strict=True));assert len(out)==len(rows);assert all(len(x)==len(fields) for x in out)
writecsv('marsh_50_prospecting.csv',[seller(r) for r in selected],cols)
acols=['Company','Domain','Name','Title','Location','Source','Source URL','Source Date','LinkedIn URL','Currently at Company','Title Match','ICP Rank','ICP Evidence','ICP Reasoning','Notes','Deepline Run ID','Selected','Hold Reason']
arows=[{'Company':r['company'],'Domain':r['domain'],'Name':r['name'],'Title':r['title'],'Location':r['location'],'Source':'; '.join(r['sources']),'Source URL':r.get('source_url',''),'Source Date':r.get('source_date',''),'LinkedIn URL':r['linkedin_url'],'Currently at Company':r['currently_at_company'],'Title Match':'Yes' if r['title_match'] else 'No','ICP Rank':r['icp_rank'] or '','ICP Evidence':r['evidence'],'ICP Reasoning':r['reasoning'],'Notes':r['notes'],'Deepline Run ID':'; '.join(r['run_ids']),'Selected':'Yes' if profile(r.get('linkedin_url')) in selected_keys else 'No','Hold Reason':r.get('hold_reason','')} for r in audit]
writecsv('marsh_contact_audit.csv',arows,acols)
top=[seller(r) for r in selected[:5]]
for r in top:
 r['Reducto Proof Point']='Claim audits up to 16x faster — Elysian; published Reducto customer result, not an Atlas or Marsh guarantee.'
 r['Proof Source']='https://reducto.ai/blog/reducto-elysian-case-study'
writecsv('marsh_start_with_five.csv',top,cols+['Reducto Proof Point','Proof Source'])
dump('workbook-data.json',{'summary':summary,'headers':cols,'rows':[[seller(r)[c] for c in cols] for r in selected],'existing':nooks,'top5':top})
print(json.dumps(summary,indent=2))
for r in selected[:10]:print(r['list_order'],r['name'],r['evidence'])
