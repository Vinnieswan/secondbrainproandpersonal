#!/usr/bin/env python3
"""Link verified cloud recovery files into each account's landing pages."""
from pathlib import Path
import datetime, hashlib, json, re, subprocess

ROOT=Path(__file__).resolve().parents[1]
rows=json.loads((ROOT/'migration/cloud-recovery-status.json').read_text())
accounts=json.loads((ROOT/'migration/accounts.json').read_text())
total=0
for row in rows:
 folder=ROOT/row['recovery_path'];report=folder/'RECOVERY.md'
 if not report.is_file():continue
 tree=subprocess.run(['git','ls-tree','-r','origin/main','--',str(folder.relative_to(ROOT))],cwd=ROOT,capture_output=True,text=True,check=True).stdout
 paths=[line.split('\t',1)[1] for line in tree.splitlines() if '\t' in line]
 if str(report.relative_to(ROOT)) not in paths:continue
 fingerprint=hashlib.sha256(tree.encode()).hexdigest()
 if row.get('verified_tree_fingerprint')!=fingerprint:
  row.update(status='recovered',remote_files_verified=True,verified_file_count=len(paths),verified_tree_fingerprint=fingerprint,verified_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
 row['last_error']=None;total+=1
for account,a in accounts.items():
 folder=ROOT/a['path'];recovered=[r for r in rows if r['account']==account and r.get('remote_files_verified') and (ROOT/r['recovery_path']/'RECOVERY.md').is_file()]
 if not recovered:continue
 lines=['# Recovered cloud work','', 'These files were recovered on October 28, 2026. Their facts and conclusions retain their original dates; read each recovery report for provenance and gaps. Existing maintained account briefs still take precedence when newer evidence supports them.','']
 for r in sorted(recovered,key=lambda x:x['thread_id'],reverse=True):
  report=ROOT/r['recovery_path']/'RECOVERY.md';title=report.read_text().splitlines()[0].lstrip('# ').replace('[','(').replace(']',')')
  rel=report.relative_to(folder).as_posix();lines+=['## '+title,'','[Recovery report and complete inventory]('+rel+')','']
  candidates=[p for p in report.parent.rglob('*.md') if p.name!='RECOVERY.md' and re.search(r'(brief|pov|context|stakeholder|research|next|plan|deliverable)',p.as_posix(),re.I)]
  for p in sorted(candidates)[:8]:lines.append('- ['+p.name.replace('[','(').replace(']',')')+']('+p.relative_to(folder).as_posix().replace(' ','%20')+')')
  lines.append('')
 (folder/'RECOVERED-WORK.md').write_text('\n'.join(lines)+'\n')
 for name in ['INDEX.md','CURRENT.md']:
  p=folder/name;s=p.read_text();link='[Recovered cloud work and original deliverables](RECOVERED-WORK.md)'
  if link not in s:
   first,rest=s.split('\n',1);s=first+'\n\n'+link+'\n'+rest;p.write_text(s)
  old='The local project folder had no current brief. Review the imported conversation history and recover any isolated cloud files before stating current deal facts.'
  if old in s:
   s=s.replace(old,'The original local folder had no current brief. Recovered cloud deliverables are now linked above; use their dated evidence and handoffs before updating deal facts.');p.write_text(s)
 p=folder/'sources/cloud-recovery/README.md';p.write_text('# Cloud recovery\n\n'+'\n'.join('- ['+r['thread_id']+']('+r['thread_id']+'/RECOVERY.md) — '+str(r['verified_file_count'])+' files' for r in recovered)+'\n')
(ROOT/'migration/cloud-recovery-status.json').write_text(json.dumps(rows,indent=2)+'\n')
summary=['# Cloud recovery progress','',str(total)+' of '+str(len(rows))+' chat recoveries have files verified in the fetched GitHub main branch. The desktop sync check continues following remaining requests. A recovered folder may still contain explicit gaps; read its inventory before assuming a source is complete.','','| Opportunity | Recovery | Files | Status |','| --- | --- | --- | --- |']
for row in rows:
 name=accounts[row['account']]['name'];done=row.get('remote_files_verified',False)
 link='[Inventory](../'+row['recovery_path']+'/RECOVERY.md)' if done else '`'+row['thread_id']+'`'
 summary.append('| '+name+' | '+link+' | '+str(row.get('verified_file_count',0))+' | '+('Recovered; see coverage' if done else 'Pending cloud recovery')+' |')
(ROOT/'migration/CLOUD-RECOVERY.md').write_text('\n'.join(summary)+'\n')
print(json.dumps({'verified_recoveries':total,'recovered_files':sum(r.get('verified_file_count',0) for r in rows if r.get('remote_files_verified')),'pending':len(rows)-total}))
