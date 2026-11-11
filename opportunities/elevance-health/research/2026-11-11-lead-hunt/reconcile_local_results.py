"""Reconcile independently checked research with the completed local hunt."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import csv
import json
import hashlib
import re
import textwrap
import openpyxl

ROOT = Path(__file__).resolve().parents[4]
ACCOUNT = ROOT / 'opportunities/elevance-health'
RUN = Path(__file__).resolve().parent
OUT = ACCOUNT / 'deliverables/2026-11-11-atlas-prospecting'
SOURCE = ACCOUNT / 'sources/lead-hunt/2026-11-11'

def read(p):
    return json.loads(p.read_text())

def write(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

selected_path = OUT / 'elevance-health-50-contacts.json'
data = read(selected_path)
contacts = data['contacts']
technology = read(RUN / 'research_technology.json')
j = next(x for x in technology if x['name'] == 'Jing Xu')
new = {
    'name': j['name'], 'title': j['title'], 'company': j['company'],
    'research': j['research'], 'why_reach_out': j['why_reach_out'],
    'workflow_hypothesis': 'Prepare cited medical-record and appeal evidence for FWA investigators: extract relevant fields and passages, preserve document structure, and route uncertain evidence for human review.',
    'discovery_question': j['discovery_question'], 'evidence_tag': 'sourced',
    'current_role_status': 'Own current Elevance hiring post and public profile; Director title corroborated by professional directory',
    'caveat': j['evidence_caveat'] + ' Specific parser choice, vendor evaluation and purchasing authority remain unknown.',
    'linkedin_url': j['linkedin_url'],
    'sources': [{'url': url, 'date': 'Undated; retrieved 2026-11-11'} for url in j['evidence_urls']],
    'source_files': ['../../../research/2026-11-11-lead-hunt/research_technology.json'],
    'source_origin': 'Supplemental public-source research; no new paid lookup',
    'rank': 4, 'lane': 'Payment integrity and investigations',
    'nooks_status': 'No match in reviewed Elevance/Anthem accounts',
    'nooks_notes': 'Reviewed the saved 43-contact account export; absence does not establish no relationship elsewhere.',
    'nooks_prospect_id': '', 'source_urls': '\n'.join(j['evidence_urls']),
    'source_dates': '\n'.join('Undated; retrieved 2026-11-11' for _ in j['evidence_urls']),
    'research_date': '2026-11-11', 'icp_reasoning': j['icp_reasoning'],
}
contacts = [x for x in contacts if x['name'] not in ('Shane Hochradel', 'Jing Xu')]
contacts.insert(3, new)
for rank, row in enumerate(contacts, 1):
    row['rank'] = rank

audit = read(SOURCE / 'master-audit.json')
departure_urls = [
    'https://ir.alignmenthealth.com/news-releases/news-release-details/alignment-healthcare-strengthens-leadership-team-support-long',
    'https://www.sec.gov/Archives/edgar/data/2137394/000162828026039999/wk-form3_1780440732.xml',
    'https://www.sec.gov/Archives/edgar/data/1832466/000162828026051060/exh101hochradelemploymenta.htm',
    'https://www.linkedin.com/in/shochradel',
]
for row in audit:
    if row['name'] == 'Shane Hochradel':
        row.update(selected=False, rank=None, current_role_status='Former Elevance employee; current Alignment Chief Operations Officer',
                   decision='Excluded: Alignment appointment announced May 12, 2026; Form 3 officer event June 1, 2026. Stale Elevance directory must not establish current employment.',
                   caveat='The original sources described past Elevance responsibilities. Preserve them as historical evidence; do not prospect him as a current Elevance employee.')
        row['sources'].extend([{'url': url, 'date': '2026-05-12 announcement / 2026-06-01 officer event / retrieved 2026-11-11'} for url in departure_urls])
        row['sources'] = list({s['url']:s for s in row['sources']}.values())
        row['source_urls'] = '\n'.join(x['url'] for x in row['sources'])
        row['source_dates'] = '\n'.join(x['date'] for x in row['sources'])
    elif row['name'] in {x['name'] for x in contacts}:
        row['rank'] = next(x['rank'] for x in contacts if x['name'] == row['name'])
if not any(x['name'] == 'Jing Xu' for x in audit):
    audit.append(dict(new, selected=True, decision='Selected: direct evidence of GenAI FWA team working with medical records and appeals; replaces departed Shane Hochradel.'))

summary = data['summary']
summary.update(all_candidates_audited=len(audit), web_researched_unique=69,
               evidence_counts=dict(Counter(x['evidence_tag'] for x in contacts)),
               lane_counts=dict(Counter(x['lane'] for x in contacts)),
               linkedin_urls=sum(bool(x['linkedin_url']) for x in contacts),
               reconciliation='2026-11-11: removed departed Shane Hochradel, added Jing Xu at priority 4; completed local Deepline run reused without rerunning paid searches.')
data['contacts'] = contacts
write(selected_path, data)
write(SOURCE / 'master-audit.json', audit)

csv_map = {
    'Priority':'rank','Name':'name','Title':'title','Company':'company','Workstream':'lane',
    'Evidence grade':'evidence_tag','Individual research':'research','Why reach out':'why_reach_out',
    'Document-agent hypothesis':'workflow_hypothesis','Opening question':'discovery_question',
    'LinkedIn URL':'linkedin_url','Current-role evidence':'current_role_status','Caveats':'caveat',
    'Nooks status':'nooks_status','Nooks context':'nooks_notes','Evidence URLs':'source_urls',
    'Source dates':'source_dates','Source origin':'source_origin','Research date':'research_date',
}
with (OUT / 'elevance-health-50-contacts.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(csv_map), lineterminator='\n'); w.writeheader()
    w.writerows({col:r.get(key,'') for col,key in csv_map.items()} for r in contacts)
audit_map = {'Name':'name','Title':'title','Company':'company','Selected':'selected','Priority':'rank',
             'Evidence grade':'evidence_tag','Decision':'decision','Current role':'current_role_status',
             'Research':'research','Caveat':'caveat','LinkedIn URL':'linkedin_url','Sources':'source_urls','Origin':'source_origin'}
with (OUT / 'elevance-health-contact-audit.csv').open('w', newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(audit_map),lineterminator='\n');w.writeheader()
    w.writerows({col:r.get(key,'') for col,key in audit_map.items()} for r in audit)

dossier_path = OUT / 'elevance-health-50-contact-dossiers.md'
old = dossier_path.read_text()
prefix = old.split('## Contact dossiers')[0]
suffix = '## Research coverage and exclusions' + old.split('## Research coverage and exclusions',1)[1]
suffix = suffix.replace('Audited 135 unique candidates', f'Audited {len(audit)} unique candidates')
correction = 'Current-employer correction: Shane Hochradel moved to Alignment Healthcare; Jing Xu replaces him in the selected 50. See the [dated correction evidence](../../research/2026-11-11-lead-hunt/shane-correction.json).\n\n'
suffix = suffix.replace(correction, '')
suffix = suffix.replace('Recent declines:', correction + 'Recent declines:')
parts = [prefix, '## Contact dossiers\n\n']
for r in contacts:
    parts.append(f"### {r['rank']}. {r['name']}\n\n**{r['title']} — {r['company']}**\n\n**Route:** {r['lane']}. **Evidence:** {r['evidence_tag']}.\n\n")
    for label,key in [('Individual research','research'),('Why reach out','why_reach_out'),('Document-agent hypothesis','workflow_hypothesis'),('Opening question','discovery_question')]:
        parts.append(f"**{label}:** {r[key]}\n\n")
    parts.append(f"**Current-role check:** {r['current_role_status']}. {r['caveat']}\n\n**Nooks:** {r['nooks_status']}. {r['nooks_notes']}\n\n")
    if r['linkedin_url']:
        parts.append(f"[LinkedIn profile]({r['linkedin_url']})\n\n")
    parts.append('Evidence:\n\n')
    parts.extend(f"- [{s.get('date') or 'Undated; retrieved 2026-11-11'}]({s['url']})\n" for s in r['sources'])
    parts.append('\n')
parts.append(suffix)
dossier_path.write_text(''.join(parts))

xlsx_path = OUT / 'elevance-health-50-contacts.xlsx'
wb = openpyxl.load_workbook(xlsx_path)
expected_cells = {}
for i,r in enumerate(contacts,6):
    values = [r['rank'],r['name'],r['title'],r['company'],r['lane'],r['why_reach_out'],r['discovery_question'],r['nooks_status']+'\n'+r['nooks_notes'],r['linkedin_url'],r['evidence_tag']]
    for col,v in enumerate(values,1): wb['Contacts'].cell(i,col,v)
    expected_cells['Contacts',i] = values
    profile = wb['Contacts'].cell(i,9)
    profile.hyperlink = r['linkedin_url'] or None
    research_values = [r['rank'],r['name'],r['research'],r['workflow_hypothesis'],r['current_role_status'],r['caveat'],r['source_urls'],r['source_dates'],r['source_origin']]
    for col,v in enumerate(research_values,1): wb['Research'].cell(i,col,v)
    expected_cells['Research',i] = research_values
    wb['Research'].cell(i,7).hyperlink = r['sources'][0]['url'] if r['sources'] else None
for sheet in wb:
    for row_index in range(6,56):
        lines = 1
        for cell in sheet[row_index]:
            width = max(4,int(sheet.column_dimensions[cell.column_letter].width * 0.83))
            content_lines = sum(max(1,len(textwrap.wrap(part,width=width,break_long_words=True,break_on_hyphens=False))) for part in str(cell.value or '').split('\n'))
            lines = max(lines, content_lines)
        sheet.row_dimensions[row_index].height = min(409,max(64,lines*14.5+10))
wb.save(xlsx_path)

assert len(contacts)==50 and len({x['name'].casefold() for x in contacts})==50
assert not any(x['name']=='Shane Hochradel' for x in contacts)
assert next(x for x in contacts if x['name']=='Jing Xu')['rank']==4
assert sum(x.get('selected',False) for x in audit)==50
assert all(x['sources'] and x['research'] and x['why_reach_out'] and x['discovery_question'] for x in contacts)
check = openpyxl.load_workbook(xlsx_path)
assert [check['Contacts'].cell(i,2).value for i in range(6,56)]==[x['name'] for x in contacts]
assert [check['Research'].cell(i,2).value for i in range(6,56)]==[x['name'] for x in contacts]
for (sheet_name,row_number),values in expected_cells.items():
    assert [check[sheet_name].cell(row_number,c).value or '' for c in range(1,len(values)+1)]==[v or '' for v in values]
assert len(list(csv.DictReader((OUT / 'elevance-health-50-contacts.csv').open())))==50
verification = {'verified_at':datetime.now(timezone.utc).isoformat(),'xlsx_path':str(xlsx_path),'source_rows':50,'exported_data_rows':[50,50],
                'verified_cells':950,'tables_with_filters':[s.auto_filter.ref or next(iter(s.tables.values())).ref for s in check],
                'frozen_panes':[s.freeze_panes for s in check], 'native_profile_hyperlinks':sum(bool(check['Contacts'].cell(i,9).hyperlink) for i in range(6,56)),
                'formula_count':sum(c.data_type=='f' for s in check for row in s for c in row),
                'correction':'Shane Hochradel excluded after first-party Alignment appointment evidence. Jing Xu added at priority 4; all selected views reconciled.',
                'sha256':hashlib.sha256(xlsx_path.read_bytes()).hexdigest()}
write(SOURCE / 'workbook-verification.json',verification)
state=read(SOURCE/'state.json');state['stage']='selected_50_reconciled';state['summary']=summary;write(SOURCE/'state.json',state)
manifest=read(SOURCE/'manifest.json');manifest['coverage']=summary;manifest['reconciled_at']=verification['verified_at']
for entry in manifest['inventory']:
    f=SOURCE/entry['file']
    if f.exists(): entry.update(bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
write(SOURCE/'manifest.json',manifest)
print(json.dumps({'selected':len(contacts),'audited':len(audit),'linkedin':summary['linkedin_urls'],'spend':summary['attributed_deepline_credits'],'replacement':'Jing Xu, priority 4','verification':verification},indent=2))
