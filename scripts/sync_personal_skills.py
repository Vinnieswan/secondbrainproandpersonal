#!/usr/bin/env python3
"""Copy personal skills into the shared repo without overwriting divergent work.

Run workspace_sync.py before this importer and again afterwards. Sources are never
modified or deleted. Different same-name source copies are archived separately.
"""
import argparse
import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'node_modules', '__pycache__', '.git', '.DS_Store', '.venv', 'venv'}
SECRET_NAMES = {'credentials.json', 'token.json', 'id_rsa', 'id_ed25519'}
TOKEN = re.compile(r'\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9_]{30,}|github_pat_[A-Za-z0-9_]{30,}|xox[baprs]-[A-Za-z0-9-]{20,})\b')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sanitize(data):
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        if TOKEN.search(data.decode('latin-1')):
            raise ValueError('Possible credential in binary support file')
        return data, 0
    rules = [
        (TOKEN, '[REDACTED_CREDENTIAL]'),
        (re.compile(r'(?i)([?&](?:X-Amz-Signature|X-Amz-Credential|X-Amz-Security-Token|token|access_token|api_key|sig)=)[^&\s<>"\']+'), r'\1[REDACTED]'),
        (re.compile(r'(?i)(["\']?(?:api[_-]?key|authorization|access[_-]?token)["\']?\s*[:=]\s*["\'])(?:Bearer )?[A-Za-z0-9_./+\-=]{24,}'), r'\1[REDACTED_CREDENTIAL]'),
        (re.compile(r'https?://[^\s<>"\']*share(?:\.|%2e)doppler(?:\.|%2e)com[^\s<>"\']*', re.I), '[REDACTED_ACCESS_LINK]'),
        (re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----', re.S), '[REDACTED_PRIVATE_KEY]'),
    ]
    count = 0
    for pattern, replacement in rules:
        text, n = pattern.subn(replacement, text)
        count += n
    return text.encode('utf-8'), count


def sync(root=ROOT, check=False):
    config = json.loads((root / 'migration/custom-skill-sources.json').read_text())
    manifest_path = root / 'migration/custom-skill-manifest.json'
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {'schema_version': 1, 'files': {}, 'skills': [], 'exclusions': []}
    prior = manifest['files']
    seed_path = root / 'migration/file-manifest.json'
    if not prior and seed_path.exists():
        prior = {x['destination']: {'source': x['source'], 'source_sha256': x['source_sha256'], 'saved_sha256': x['saved_sha256']} for x in json.loads(seed_path.read_text()) if x.get('account') == 'shared-skills'}
    files = dict(manifest['files'])
    owners, skills, exclusions, writes, errors = {}, [], [], [], []
    for entry in config['roots']:
        source_root = Path(entry['path']).expanduser()
        if not source_root.exists():
            continue
        for folder in sorted(source_root.iterdir()):
            if folder.name.startswith('.') or not folder.is_dir() or not (folder / 'SKILL.md').is_file():
                continue
            if folder.is_symlink():
                exclusions.append({'source': str(folder), 'reason': 'Symlink source requires explicit mapping; source preserved'})
                continue
            if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', folder.name):
                errors.append(str(folder) + ': skill folder needs a portable lowercase name')
                continue
            duplicate = folder.name in owners
            target = (root / 'migration/skill-variants' / entry['label'] / folder.name) if duplicate else (root / '.agents/skills' / folder.name)
            owners.setdefault(folder.name, str(folder))
            skills.append({'name': folder.name, 'source': str(folder), 'destination': str(target.relative_to(root)), 'role': 'preserved-variant' if duplicate else 'repository-skill'})
            for base, dirs, names in os.walk(folder, followlinks=False):
                dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith('.') and not (Path(base) / d).is_symlink())
                for name in sorted(names):
                    src = Path(base) / name
                    if name in SKIP or src.suffix == '.pyc':
                        continue
                    if src.is_symlink() or name.startswith('.env') or name in SECRET_NAMES or src.suffix.lower() in {'.pem', '.key', '.p12'}:
                        exclusions.append({'source': str(src), 'reason': 'Credential material or symlink; original preserved'})
                        continue
                    if src.stat().st_size >= 95 * 1024 * 1024:
                        errors.append(str(src) + ': exceeds workspace file-size limit')
                        continue
                    raw = src.read_bytes()
                    try:
                        saved, redactions = sanitize(raw)
                    except ValueError as error:
                        errors.append(str(src) + ': ' + str(error))
                        continue
                    dest = target / src.relative_to(folder)
                    relative = str(dest.relative_to(root))
                    current = dest.read_bytes() if dest.is_file() else None
                    old = prior.get(relative)
                    source_hash, saved_hash = digest(raw), digest(saved)
                    if current != saved:
                        if old and old['source_sha256'] == source_hash:
                            # Only the repository changed. Leave the cloud version intact.
                            files[relative] = old
                            continue
                        if current is not None and (not old or digest(current) != old['saved_sha256']):
                            errors.append(relative + ': source and repository diverged; both originals preserved')
                            continue
                        writes.append((dest, saved, bool(src.stat().st_mode & 0o111)))
                    files[relative] = {'source': str(src), 'source_sha256': source_hash, 'saved_sha256': saved_hash, 'credentials_redacted': redactions}
    report = {'status': 'blocked' if errors else ('ready' if check else 'saved'), 'canonical_skills': sum(s['role'] == 'repository-skill' for s in skills), 'preserved_variants': sum(s['role'] == 'preserved-variant' for s in skills), 'changed_files': len(writes), 'credential_redactions': sum(f.get('credentials_redacted', 0) for f in files.values()), 'exclusions': len(exclusions), 'errors': errors}
    if errors or check:
        return report
    for dest, content, executable in writes:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
        dest.chmod(0o755 if executable else 0o644)
    updated = {'schema_version': 1, 'files': dict(sorted(files.items())), 'skills': skills, 'exclusions': exclusions, 'deletions': 'Never propagated automatically; retained copies remain available.'}
    serialized = json.dumps(updated, indent=2, ensure_ascii=False) + '\n'
    if not manifest_path.exists() or manifest_path.read_text() != serialized:
        manifest_path.write_text(serialized)
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = sync(check=args.check)
    print(json.dumps(result))
    raise SystemExit(1 if result['errors'] else 0)
