#!/usr/bin/env python3
"""Save and sync this private sales workspace without discarding concurrent work."""
import argparse, datetime, fcntl, json, os, re, subprocess, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REPO='vinnie-reducto/reducto-sales-project'
URL='https://github.com/'+REPO+'.git'
STATE=ROOT/'.sync'
SECRET=re.compile(rb'\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{30,}|gh[pousr]_[A-Za-z0-9_]{30,}|github_pat_[A-Za-z0-9_]{30,}|xox[baprs]-[A-Za-z0-9-]{20,})\b')

def run(args,check=True):
 env=dict(os.environ,GH_CONFIG_DIR=str(STATE/'gh-config'),GIT_TERMINAL_PROMPT='0')
 p=subprocess.run(args,cwd=ROOT,env=env,text=True,capture_output=True)
 if check and p.returncode:raise RuntimeError('Command failed: '+str(args[0])+' '+str(args[1:3])+'\n'+p.stderr.strip())
 return p
def git(*args,**kwargs):return run(['git',*args],**kwargs)
def changed():
 raw=git('status','--porcelain=v1','-z','--untracked-files=all').stdout.split('\0');out=[];i=0
 while i<len(raw):
  line=raw[i];i+=1
  if not line:continue
  status=line[:2];path=line[3:]
  if 'R' in status or 'C' in status:i+=1
  out.append((status,path))
 return out
def validate_changes(changes):
 errors=[]
 for status,name in changes:
  p=ROOT/name
  if name.startswith('.sync/') or p.is_symlink():errors.append(name+': private runtime or symlink cannot be committed');continue
  if p.is_file():
   if p.stat().st_size>=95*1024*1024:errors.append(name+': requires large-file storage');continue
   if p.suffix.lower() in {'.md','.txt','.json','.jsonl','.py','.js','.yaml','.yml','.toml','.csv','.sh'} and SECRET.search(p.read_bytes()):errors.append(name+': possible credential; inspect without printing its value')
 if errors:raise RuntimeError('\n'.join(errors))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--message',default='Save opportunity workspace updates');ap.add_argument('--check',action='store_true');args=ap.parse_args()
 STATE.mkdir(exist_ok=True)
 with (STATE/'sync.lock').open('w') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:raise RuntimeError('Another sync is running')
  if git('remote','get-url','origin').stdout.strip()!=URL:raise RuntimeError('Unexpected origin; nothing uploaded')
  gh=STATE/'bin'/'gh'
  if not gh.exists():raise RuntimeError('GitHub CLI authentication is not configured on this computer')
  private=run([str(gh),'api','repos/'+REPO,'--jq','.private']).stdout.strip()
  if private!='true':raise RuntimeError('Repository is not verified private; nothing uploaded')
  branch=git('branch','--show-current').stdout.strip()
  if branch!='main':raise RuntimeError('Expected main; current branch is '+branch)
  if git('diff','--name-only','--diff-filter=U').stdout.strip():raise RuntimeError('Resolve existing merge conflicts before syncing')
  changes=changed();validate_changes(changes)
  if args.check:
   print(json.dumps({'status':'ready','private':True,'changed_files':len(changes)}));return
  remote=git('ls-remote','origin','refs/heads/main').stdout.strip()
  if remote:git('fetch','origin','main')
  if changes:
   for start in range(0,len(changes),100):git('add','--',*[p for _,p in changes[start:start+100]])
   if git('diff','--cached','--quiet',check=False).returncode:git('commit','-m',args.message)
  if remote:
   merged=git('merge','--no-edit','origin/main',check=False)
   if merged.returncode:
    git('merge','--abort',check=False)
    raise RuntimeError('Concurrent changes conflict. Local commits are preserved; no push attempted. Review account changes before merging.')
  head=git('rev-parse','HEAD').stdout.strip()
  for attempt in range(3):
   pushed=git('push','-u','origin','main',check=False)
   if not pushed.returncode:break
   if attempt==2:raise RuntimeError('Push failed; local commit '+head+' is preserved. '+pushed.stderr.strip())
   git('fetch','origin','main')
   merged=git('merge','--no-edit','origin/main',check=False)
   if merged.returncode:
    git('merge','--abort',check=False)
    raise RuntimeError('Concurrent changes conflict. Local commits are preserved; no further push attempted.')
   head=git('rev-parse','HEAD').stdout.strip()
  actual=git('ls-remote','origin','refs/heads/main').stdout.split()[0]
  if actual!=head:raise RuntimeError('Remote head changed during verification; reread shared state before reporting success')
  result={'status':'synced','commit':head,'changed_files':len(changes),'verified_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
  (STATE/'last-sync.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))

if __name__=='__main__':
 try:main()
 except Exception as e:
  result={'status':'blocked','error':str(e)}
  STATE.mkdir(exist_ok=True);(STATE/'last-sync.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result));sys.exit(1)
