from pathlib import Path
import json,re
BASE=Path(__file__).resolve().parent
ACCOUNT=BASE.parents[1]
people={c['name']:c for c in json.loads((ACCOUNT/'outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/hrblock-research-master.json').read_text())['selected']}
plan=json.loads((BASE/'personalization-plan-all-50.json').read_text())
existing=json.loads((BASE/'precreate-duplicate-check.json').read_text())
assert existing['done'] and existing['totalSize']==14
create=[]
for c in plan:
 if c['recordId']:continue
 p=people[c['name']]
 first=p.get('first_name') or c['name'].split(' ',1)[0]
 last=p.get('last_name') or c['name'].split(' ',1)[1]
 data={'FirstName':first,'LastName':last,'AccountId':'001fn00000ee0K1AAI',**c['recordData']}
 if c['linkedin_url']:data['LinkedIn_URL__c']=c['linkedin_url']
 # Do not invent formal titles from descriptive scope labels.
 if c['name'] not in ['Andrew Bussone','Brian Bustos','Bruce Daise']:
  title=c['researched_title'].split(';')[0]
  title=re.sub(r'\s*\([^)]*\)','',title).strip()
  if c['name']=='Liji Thomas':title='Director, Technology'
  if c['name']=='Bernard Jansen':title='Manager, Innovations - Reimagining Assistance'
  data['Title']=title
 assert 0<len(first)<=40 and 0<len(last)<=80
 assert len(data.get('Title',''))<=128
 create.append({'name':c['name'],'objectApiName':'Contact','recordData':data,'source_url':c['source_url'],'research_caveats':c['research_caveats']})
assert len(create)==36
assert len({(c['recordData']['FirstName'],c['recordData']['LastName']) for c in create})==36
(BASE/'creates-ready-36.json').write_text(json.dumps(create,indent=2,ensure_ascii=False))
print(json.dumps({'ready_to_create':len(create),'first':create[0]},ensure_ascii=False))
