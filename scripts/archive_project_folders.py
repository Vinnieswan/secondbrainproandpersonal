#!/usr/bin/env python3
"""Preserve explicitly mapped project folders; never replace divergent content.

Inventory comes from the app's list_projects tool, not private app databases.
Run after workspace_sync.py, then sync again. Source folders are read-only.
"""
import hashlib
import json
import os
from pathlib import Path
from sync_personal_skills import sanitize

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'.git', '.claude', '.codex', '.aws', '.ssh', '.DS_Store', 'node_modules', '__pycache__', '.venv', 'venv', '.cache', 'cache', 'Caches'}
SECRET = {'credentials.json', 'token.json', 'tokens.json', 'auth.json', 'id_rsa', 'id_ed25519', '.npmrc', '.netrc'}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    projects = json.loads((ROOT / 'migration/project-registry.json').read_text())['projects']
    manifest_path = ROOT / 'migration/project-file-manifest.json'
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {'files': {}, 'exclusions': []}
    writes, errors, exclusions = [], [], []
    for project in projects:
        if not project.get('path'):
            continue
        source = Path(project['path'])
        target = ROOT / project['repository_path']
        if not source.exists():
            exclusions.append({'project_id': project['projectId'], 'reason': 'Source folder unavailable; existing repository archive retained'})
            continue
        if source.resolve() == target.resolve():
            continue
        # Reuse identical canonical files instead of duplicating old mirrors.
        hashes = {}
        for base, dirs, names in os.walk(target):
            dirs[:] = [d for d in dirs if d not in SKIP and not (Path(base)/d).is_symlink()]
            for name in names:
                p = Path(base)/name
                if p.is_file() and not p.is_symlink() and p.stat().st_size < 95*1024*1024:
                    hashes.setdefault(digest(p.read_bytes()), str(p.relative_to(ROOT)))
        for base, dirs, names in os.walk(source, followlinks=False):
            dirs[:] = [d for d in dirs if d not in SKIP and not (Path(base)/d).is_symlink()]
            for name in sorted(names):
                src = Path(base)/name
                if name in SKIP or name.endswith('.pyc'):
                    continue
                if src.is_symlink() or name.lower() in SECRET or name.startswith('.env') or src.suffix.lower() in {'.pem', '.key', '.p12', '.pfx'}:
                    exclusions.append({'source': str(src), 'reason': 'Credential file or symlink; left local'})
                    continue
                if src.stat().st_size >= 95*1024*1024:
                    errors.append(str(src)+': file-size limit')
                    continue
                raw = src.read_bytes()
                try:
                    saved, redactions = sanitize(raw)
                except ValueError as exc:
                    errors.append(str(src)+': '+str(exc))
                    continue
                sha = digest(saved)
                dest = target/'sources/project-folders'/project['projectId']/src.relative_to(source)
                if sha in hashes:
                    dest = ROOT/hashes[sha]
                elif dest.exists() and dest.read_bytes() != saved:
                    dest = dest.with_name(dest.stem+'.version-'+sha[:16]+dest.suffix)
                if dest.exists() and dest.read_bytes() != saved:
                    errors.append(str(dest)+': divergent archive collision')
                    continue
                if not dest.exists():
                    writes.append((dest,saved))
                    hashes[sha] = str(dest.relative_to(ROOT))
                manifest['files'][str(src)+'#'+digest(raw)] = {'project_id':project['projectId'], 'source':str(src), 'destination':str(dest.relative_to(ROOT)), 'source_sha256':digest(raw), 'saved_sha256':sha, 'credential_redactions':redactions}
    if errors:
        print(json.dumps({'status':'blocked','errors':errors})); return 1
    for dest,saved in writes:
        dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(saved)
    manifest['exclusions'] = exclusions
    manifest_path.write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'status':'saved','new_files':len(writes),'preserved_versions':len(manifest['files']),'exclusions':exclusions}))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
