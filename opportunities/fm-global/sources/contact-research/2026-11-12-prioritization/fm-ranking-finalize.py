from pathlib import Path
import json
out=Path('/tmp/fm-ranked-2026-11-12');p=out/'ranked-50.json'
d=json.loads(p.read_text());by={x['name']:x for x in d}
first=['Christian Pope Campbell','Sunny Verma','Volker Brühl','Ryan Wilkes','Erik Owsik','Colleen Wright Voegele','Jeremy Gallant','Michael Scharf','Romain Lestrade','Toby Denbow','Benjamin Lin','Andrea Garske','Sophie Gravereaux','Edward Mackay','Alexandra Cadario','Jaap de Vries','Marty Semeraro']
ordered=first+[x['name'] for x in d if x['name'] not in first]
n=json.loads(Path('/tmp/fm-ranking-nooks-2026-11-12/nooks-selected-by-name.json').read_text())
result=[]
for rank,name in enumerate(ordered,1):
 c=by[name];c['outreach_rank']=rank
 c['wave']='1 — First conversations' if rank<=10 else '2 — Expand discovery' if rank<=25 else '3 — Targeted follow-up / practitioner bench' if rank<=40 else '4 — Conditional technical / executive routes'
 c['nooks_checked_at']='2026-11-12'
 if name in n:
  row=n[name];f=row['flags'];status=['Existing Nooks contact']
  if f['active']:status+=['ACTIVE: '+', '.join(row['active_sequence_names'])]
  elif row['sequence_states']:status+=['No active enrollment; prior enrollment finished']
  else:status+=['No enrollment returned']
  if f['prior_bounce']:status+=['PRIOR BOUNCE']
  if f.get('automatic_reply_only'):status+=['Automatic email reply only']
  if name=='Suman Acharya':status+=['Nov 4 call tagged Follow up; no substantive note/transcript available','Stored email uses fractal.ai']
  c['current_nooks_status']='; '.join(status)
  c['coordination_contact']=row.get('coordination_contact') or ''
  if f['active'] and c['coordination_contact']:c['outreach_action']+=' Coordination context: '+c['coordination_contact']+'.'
  c['nooks_priority_implication']=row['priority_implication']
  c['nooks_prospect_id']=row['nooks_prospect_id']
 else:
  c['current_nooks_status']='Not found in either Nooks account snapshot (Nov 12, 2026); this does not rule out activity elsewhere.'
  c['coordination_contact']='';c['nooks_priority_implication']='No matching Nooks record in the two verified FM accounts.';c['nooks_prospect_id']=''
 result.append(c)
assert len(result)==50 and len({x['name'] for x in result})==50
p.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print([(x['outreach_rank'],x['name']) for x in result[:17]])
