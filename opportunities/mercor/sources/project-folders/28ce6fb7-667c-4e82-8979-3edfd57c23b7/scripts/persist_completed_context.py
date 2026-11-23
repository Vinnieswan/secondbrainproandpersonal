"""Preserve this completed Mercor research in the configured private sales workspace.

Run only under the project's existing AGENTS.md persistence authorization.
Original project files are never changed; canonical copies are sanitized.
"""
import datetime
import hashlib
import importlib.util
import json
import subprocess
from pathlib import Path

LOCAL = Path(__file__).resolve().parents[1]
REPO = Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project')
ACCOUNT = REPO / 'opportunities/mercor'
spec = importlib.util.spec_from_file_location('workspace_sanitize', REPO / 'scripts/sync_personal_skills.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
now = datetime.datetime.now(datetime.timezone.utc).isoformat()

result = subprocess.run(['python3', str(REPO / 'scripts/archive_project_folders.py')], cwd=REPO, capture_output=True, text=True)
if result.returncode:
    raise RuntimeError('Project archiving failed: ' + result.stdout[:1500])
archive_result = json.loads(result.stdout)
manifest = json.loads((REPO / 'migration/project-file-manifest.json').read_text())['files']

def archived(name):
    p = LOCAL / name
    key = str(p) + '#' + hashlib.sha256(p.read_bytes()).hexdigest()
    return str(Path(manifest[key]['destination']).relative_to('opportunities/mercor'))

def save(path, data):
    clean, _ = module.sanitize(data)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != clean:
        path = path.with_name(path.stem + '.version-' + hashlib.sha256(clean).hexdigest()[:16] + path.suffix)
    if not path.exists():
        path.write_bytes(clean)

for p in sorted((LOCAL / 'sources/raw').glob('granola_full_*.json')):
    response = json.loads(p.read_text())
    payload = json.loads(response['content'][0]['text'])
    if payload.get('truncated'):
        raise RuntimeError('Incomplete transcript: ' + p.name)
    identity = payload['id']
    provenance = {
        'provider': 'Granola', 'source_id': identity,
        'url': 'https://notes.granola.ai/d/' + identity,
        'event_time': payload.get('meeting_at'),
        'retrieved_at_utc': datetime.datetime.fromtimestamp(p.stat().st_mtime, datetime.timezone.utc).isoformat(),
        'preserved_at_utc': now, 'coverage': 'full returned transcript',
        'title': payload.get('title'), 'transcript': payload.get('transcript'),
    }
    dest = ACCOUNT / 'transcripts/meetings/granola' / identity
    save(dest.with_suffix('.json'), json.dumps(provenance, indent=2, ensure_ascii=False).encode())
    text = f"# {provenance['title']}\n\nProvider: Granola\nEvent time: {provenance['event_time']}\nSource: {provenance['url']}\nRetrieved: {provenance['retrieved_at_utc']}\nCoverage: full returned transcript\n\n{provenance['transcript']}\n"
    save(dest.with_suffix('.md'), text.encode())

for name in ['email_partnership_thread', 'email_internal_summaries']:
    p = LOCAL / 'sources/readable' / (name + '.txt')
    save(ACCOUNT / 'sources/email' / ('2026-11-22-' + name + '.txt'), p.read_bytes())

names = ['README.md', 'OPPORTUNITY_CONTEXT.md', 'COMMERCIALS.md', 'TECHNICAL_CONTEXT.md', 'LEGAL_AND_PROCUREMENT.md', 'STAKEHOLDERS.md', 'TIMELINE.md', 'PROGRESS.md', 'SESSION_RECORD.md', 'sources/INDEX.md']
links = {name: archived(name) for name in names}
heading = '## November 22, 2026 — completed opportunity research'
block = '\n\n' + heading + '\n\n'
block += 'Completed the requested cross-source project record: 233 preserved connector responses, 53 Notion pages, 35 Drive files, full available meeting text, customer/internal Slack history, email, current Salesforce records and proposal/legal files. '
block += 'The source project independently refreshed these systems. The current sent proposal is $2M annual consumption plus a separate $250K VPC platform fee, targeting December 4 renewal; neither signature was established. Salesforce records $213,127 net new ARR on the renewal and $250,000 on the separate expansion. Keya\'s November 22 email says the renewal should be unblocked and independent from Mercor selling data to Reducto; Chris/Melissa still need to confirm execution steps.\n\n'
block += 'Priorities: obtain an execution plan from Chris/Melissa, finalize the usage form and revised platform paper, resolve deployment/security/benchmark acceptance, and keep data purchase discovery with Raunak separate. Grace said November 22 she would follow up; completion remains unverified.\n\n'
block += 'Latest local research versions: ' + ' · '.join(f'[{name}]({links[name]})' for name in ['README.md', 'PROGRESS.md', 'OPPORTUNITY_CONTEXT.md', 'sources/INDEX.md']) + '.\n\n'
block += 'Coverage: the old signed-contract Drive link returned Not Found; the handwriting ZIP was unsupported; full current chat export remains unavailable, and a visible session record is preserved. No source-system writes, outbound messages or automations were performed. The private-repository copies are sanitized; source project originals remain intact.\n'
current = ACCOUNT / 'CURRENT.md'
existing = current.read_text()
if heading not in existing:
    current.write_text(existing + block)
index = ACCOUNT / 'INDEX.md'
index_heading = '## Completed November 22 research'
existing = index.read_text()
if index_heading not in existing:
    existing += '\n\n' + index_heading + '\n\n' + '\n'.join(f'- [{name}]({links[name]})' for name in names) + '\n\n- [Granola full transcripts](transcripts/meetings/granola/)\n- [Email evidence](sources/email/)\n'
    index.write_text(existing)
print(json.dumps({'status': 'saved', 'archive': archive_result, 'latest_research_links': links}, indent=2))
