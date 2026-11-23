"""Append the user-supplied November 22 Mercor counterproposal to its private archive."""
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
run = subprocess.run(['python3', str(REPO / 'scripts/archive_project_folders.py')], cwd=REPO, capture_output=True, text=True)
if run.returncode:
    raise RuntimeError(run.stdout[:2000])
manifest = json.loads((REPO / 'migration/project-file-manifest.json').read_text())['files']
names = ['README.md', 'LATEST_COMMERCIAL_UPDATE.md', 'COMMERCIALS.md', 'PROGRESS.md', 'OPPORTUNITY_CONTEXT.md', 'LEGAL_AND_PROCUREMENT.md', 'STAKEHOLDERS.md', 'TIMELINE.md', 'SESSION_RECORD.md', 'sources/INDEX.md']
links = {}
for name in names:
    p = LOCAL / name
    key = str(p) + '#' + hashlib.sha256(p.read_bytes()).hexdigest()
    links[name] = str(Path(manifest[key]['destination']).relative_to('opportunities/mercor'))

for name in ['slack_analytics_refresh_20261122', 'slack_customer_counter_20261122', 'slack_renewal_dm_20261122']:
    p = LOCAL / 'sources/raw' / (name + '.json')
    data, _ = module.sanitize(p.read_bytes())
    dest = ACCOUNT / 'sources/slack' / (name + '.json')
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.read_bytes() != data:
        dest = dest.with_name(dest.stem + '.version-' + hashlib.sha256(data).hexdigest()[:16] + dest.suffix)
    if not dest.exists():
        dest.write_bytes(data)

marker = '## November 22, 2026 — customer counterproposal and November pace'
block = '\n\n' + marker + '\n\n'
block += "Chris's 6:13 p.m. ET customer DM reports agreement with Kuai on a requested $1.5M commitment based on their combined estimated usage, and asks Reducto to draft an order form to finish contracting quickly. This is the latest customer counter to the $2M offer, not an executed deal or approval of its rate. [Customer message](https://reductoai.slack.com/archives/C0CHFH2399S/p1795389221102709).\n\n"
block += 'The user-supplied October proposal image confirms Core $1.4M at $4.25/1K with $4 overage and Growth $2M at $3.50/1K with $3.25 overage and conditional rollover. Do not carry Growth pricing/rollover automatically into $1.5M. Confirm platform-fee treatment, rate, overage, rollover, effective term and signing path with commercial leadership and Chris/Melissa. No source-system write or customer reply was made.\n\n'
block += 'Hex added 16,537,748 November 1–22 pages: approximately 751,716/day, 22.55M at a 30-day pace and 274.38M annualized; November 22 may be incomplete. This is 14.49% below trailing-90-day daily pace. Cause is unverified; future anonymization ramp must be separately qualified. [Usage thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1795393358308439).\n\n'
block += 'Against the previously read $1,786,873 baseline, $1.5M implies –$286,873 renewal net new ARR. If $250K platform remains additional, $1.75M combined implies –$36,873. Both fee treatment and final rates remain open; CRM has not been updated.\n\n'
block += 'Latest project versions: ' + ' · '.join(f'[{n}]({links[n]})' for n in ['README.md', 'LATEST_COMMERCIAL_UPDATE.md', 'PROGRESS.md', 'COMMERCIALS.md', 'sources/INDEX.md']) + '. The source archive now contains 236 connector responses plus the preserved user image and provenance.\n'
current = ACCOUNT / 'CURRENT.md'
text = current.read_text()
if marker not in text:
    current.write_text(text + block)
index = ACCOUNT / 'INDEX.md'
text = index.read_text()
heading = '## Latest customer counterproposal update'
if heading not in text:
    text += '\n\n' + heading + '\n\n' + '\n'.join(f'- [{n}]({links[n]})' for n in names) + '\n'
    index.write_text(text)
print(json.dumps({'status': 'saved', 'archive': json.loads(run.stdout), 'links': links}, indent=2))
