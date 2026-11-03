#!/bin/bash
set -euo pipefail
if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "Run this installer on your Mac. No files were copied."
  exit 1
fi
BCBS_PACKAGE_ROOT="$(cd "$(dirname "$0")" && pwd)"
export BCBS_PACKAGE_ROOT
python3 - <<'PY'
from pathlib import Path
import os, shutil, datetime, hashlib, json
source=Path(os.environ['BCBS_PACKAGE_ROOT']).resolve()
target=Path.home()/'Documents/ChatGPT/Blue Cross Blue Shield North Carolina'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
backup=target/'.dossier-backups'/stamp
target.mkdir(parents=True,exist_ok=True)
copied=[]
for item in source.rglob('*'):
    if not item.is_file() or item.is_symlink(): continue
    rel=item.relative_to(source)
    if any(part in {'.git','.dossier-backups','__pycache__'} for part in rel.parts): continue
    dest=target/rel
    if dest.resolve()==item.resolve(): continue
    if dest.exists() and dest.is_file() and dest.read_bytes()==item.read_bytes(): continue
    if dest.exists():
        save=backup/rel; save.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(dest,save)
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(item,dest); copied.append(str(rel))
skill=Path.home()/'Documents/Codex/reducto-sales-project/.agents/skills/project-kickoff-research/SKILL.md'
agents=target/'AGENTS.md'
guidance='# Blue Cross Blue Shield North Carolina project\n\nRead INDEX.md and CURRENT.md before account work. For any natural-language request to create, rebuild or refresh a dossier, automatically use the custom skill at '+str(skill)+'. The user need not name it. Read the shared repository AGENTS.md and sync before account work. Preserve private evidence and do not infer outreach, CRM-write or publication authority from research requests.\n'
if agents.exists() and agents.read_text()!=guidance:
    saved=backup/'AGENTS.before-local-guidance.md'
    saved.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(agents,saved)
agents.write_text(guidance)
receipt={'status':'completed','copied_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'destination':str(target),'copied_files':copied,'source':str(source),'git_metadata_preserved':True}
expected=(source/'outputs/dossier/dossier.md').read_bytes()
assert (target/'outputs/dossier/dossier.md').read_bytes()==expected
(target/'MAC-COPY-RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Saved dossier and evidence to '+str(target))
print('Open '+str(target/'outputs/dossier/dossier.html'))
PY
