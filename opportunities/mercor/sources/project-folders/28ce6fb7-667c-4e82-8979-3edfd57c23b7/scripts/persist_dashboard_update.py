"""Preserve the user-supplied Mercor dashboard and its dated reconciliation."""
import hashlib
import json
import subprocess
from pathlib import Path

LOCAL = Path(__file__).resolve().parents[1]
REPO = Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project')
ACCOUNT = REPO / 'opportunities/mercor'
run = subprocess.run(['python3', str(REPO / 'scripts/archive_project_folders.py')], cwd=REPO, capture_output=True, text=True)
if run.returncode:
    raise RuntimeError(run.stdout[:2000])
manifest = json.loads((REPO / 'migration/project-file-manifest.json').read_text())['files']
names = ['README.md', 'DASHBOARD_RECONCILIATION.md', 'COMMERCIALS.md', 'LATEST_COMMERCIAL_UPDATE.md', 'PROGRESS.md', 'sources/INDEX.md']
links = {}
for name in names:
    p = LOCAL / name
    key = str(p) + '#' + hashlib.sha256(p.read_bytes()).hexdigest()
    links[name] = str(Path(manifest[key]['destination']).relative_to('opportunities/mercor'))
marker = '## November 22, 2026 — internal sales dashboard supplied by user'
block = '\n\n' + marker + '\n\n'
block += 'User supplied an internal sales dashboard screenshot at 9:03 p.m. ET. It reports 75.6M pages over 90 days, $1,786,654 headline revenue ARR, $413,215 invoiced last 90 days, 53.2M 90-day credits, and 48% hosted margin over 28 days. Underlying queries were not accessed. The source image and extracted-value provenance are preserved.\n\n'
block += '75.6M / 90 × 365 = 306.6M annual pages; at $4.25/1K the usage value is $1,303,050, so Core still costs its $1.4M minimum, or $1.65M if the separate $250K VPC fee applies. Hex\'s 79.12M-page 90-day total also remains under Core minimum. The dashboard/Hex discrepancy affects utilization but not this fee result.\n\n'
block += 'Keep headline revenue ARR distinct from pages, accrued revenue and invoiced revenue. Displayed 0.96 credits/page and $7.84/1K appear consistent with TTM values, not 90-day ratios. November 30 is explicitly an estimated billing-anniversary renewal; December 4 remains the working contract date. Owner/record-count and historical-chart differences also remain unreconciled.\n\n'
block += 'Chris\'s $1.5M counter, unknown rate/overage/rollover/platform treatment and unsigned status remain unchanged. No source-system writes or outbound messages were made.\n\n'
block += 'Latest project versions: ' + ' · '.join(f'[{n}]({links[n]})' for n in names) + '.\n'
current = ACCOUNT / 'CURRENT.md'
text = current.read_text()
if marker not in text:
    current.write_text(text + block)
index = ACCOUNT / 'INDEX.md'
text = index.read_text()
heading = '## Internal dashboard reconciliation update'
if heading not in text:
    index.write_text(text + '\n\n' + heading + '\n\n' + '\n'.join(f'- [{n}]({links[n]})' for n in names) + '\n')
print(json.dumps({'status': 'saved', 'archive': json.loads(run.stdout), 'links': links}, indent=2))
