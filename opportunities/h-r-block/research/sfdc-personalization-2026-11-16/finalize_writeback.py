from pathlib import Path
import json,csv,hashlib,shutil
BASE=Path(__file__).resolve().parent
ACCOUNT=BASE.parents[1]
plan=json.loads((BASE/'personalization-plan-all-50.json').read_text())
receipts=json.loads((BASE/'create-receipts.json').read_text())
after=json.loads((BASE/'contacts-after.json').read_text())
verify=json.loads((BASE/'verification.json').read_text())
assert verify['issues']==[] and verify['updated']==14 and verify['created']==36
created={c['name']:c['id'] for c in receipts}
fields=['Dynamic_Hook__c','Persona_Pain__c','Persona_Solution__c']
rows=[]
for c in plan:
 action='Updated' if c['recordId'] else 'Created'
 rid=c['recordId'] or created[c['name']]
 observed=next(r for r in after['records'] if r['Id']==rid)
 assert observed['AccountId']=='001fn00000ee0K1AAI'
 assert all(observed[f]==c['recordData'][f] for f in fields)
 c.update(recordId=rid,status=action.lower()+'; all three fields verified',salesforce_url='https://reducto.my.salesforce.com/lightning/r/Contact/'+rid+'/view')
 rows.append({'Name':c['name'],'Salesforce Contact ID':rid,'Action':action,'Dynamic Hook':observed[fields[0]],'Persona Pain':observed[fields[1]],'Persona Solution':observed[fields[2]],'Salesforce URL':c['salesforce_url'],'Evidence class':c['evidence_class'],'Source URL':c['source_url'],'Source date':c['source_date'],'Role caveats':c['research_caveats']})
assert len(rows)==50 and len({r['Salesforce Contact ID'] for r in rows})==50
for f in ['Dynamic Hook','Persona Pain','Persona Solution']:assert len({r[f] for r in rows})==50
out=ACCOUNT/'outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40'
csvpath=out/'hrblock-salesforce-personalization-2026-11-16.csv'
with csvpath.open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(BASE/'personalization-completed-50.json').write_text(json.dumps(plan,indent=2,ensure_ascii=False))
planning=BASE/'planning';planning.mkdir(exist_ok=True)
for n in ['personalization-missing-36.csv','personalization-all-50.csv']:
 p=BASE/n
 if p.exists():shutil.move(p,planning/('initial-'+n))
lines=['# H&R Block Salesforce personalization — November 16, 2026','',
'Completed the user-authorized Salesforce Contact field writeback for the researched 50-person list. Updated 14 existing Contacts and created 36 under H&R Block (`001fn00000ee0K1AAI`). All 150 requested field values were read back and compared exactly.','',
'Fields: Dynamic Hook (`Dynamic_Hook__c`), Persona Pain (`Persona_Pain__c`) and Persona Solution (`Persona_Solution__c`). Each of the 50 values in each field is individually authored and distinct. Hooks refer to the person’s work, prior relationship or explicitly provisional role connection. Pain and solution text frame discovery or a bounded evaluation rather than asserting a confirmed unsolved workflow or purchase intent.','',
'The first user request authorized filling these fields. A subsequent user request explicitly authorized creating the remaining 36 under H&R Block and required contact-specific tailoring.','',
'## Source and matching coverage','',
'Provider: Salesforce Agentforce Sales MCP. Metadata was read for Contact and Account. The three custom fields are createable/updateable text areas with 32,768-character limits. LastName was the only required createable field.','',
'Resolved the account by exact name. An account-scoped read returned 24 existing Contacts. Exact-name and LinkedIn SOQL searches across Contacts confirmed 14 matches from the 50. Nooks CRM IDs, normalized LinkedIn URLs and the verified account association supported record matching, including Vin/Vinayak, Ben/Benjamin, Chris/Christopher and Rajan John/John Rajan.','',
'A getRecords IN-filter attempt did not apply the intended filter and returned an unrelated bounded set. Those results were discarded and were not used for matching or writes. Correctly scoped SOQL was then used and returned a complete 14-record match set.','',
'The Salesforce skill’s referenced provider-api-rules.md was unavailable in the installed package and repository search. Live object metadata and the exposed v2 tool contracts were used for this operation. No missing reference was treated as authorization to change other fields.','',
'## Writes and verification','',
'Existing records: only the three requested custom fields were changed. All were blank before the writes. New records: known first/last names, H&R Block AccountId, the three fields, confirmed profile links where available and evidence-supported title values were used. No guessed email or phone was added. Descriptive/unconfirmed formal titles were omitted for Andrew Bussone, Brian Bustos and Bruce Daise; role caveats remain in the evidence archive.','',
'The final account read returned 60 Contacts, reflecting the initial 24 plus 36 created. All 50 target IDs are unique and assigned to H&R Block. All 150 personalization values match the prepared text. Creation identity/profile/title fields were also checked. The other ten existing Contacts retained their prior values in the three personalization fields. No validation failures remained.','',
'No email, sequence enrollment or Agentforce Lead Nurturing assignment was performed.','',
'## Contact records','', '| Contact | Action | Salesforce |','|---|---|---|']
for r in rows:lines.append(f'| {r["Name"]} | {r["Action"]} | [Open contact]({r["Salesforce URL"]}) |')
lines+=['','## Saved evidence','',
'- contacts-before.json: initial 24-record account snapshot with existing values.',
'- identity-matches-before.json and precreate-duplicate-check.json: correctly filtered, complete target lookups.',
'- update-receipts.json and create-receipts.json: provider success responses and returned values.',
'- contacts-after.json and verification.json: complete final readback and exact comparison result.',
'- personalization-completed-50.json: final target IDs, tailored values, source dates and role caveats.',
'- planning/: original drafts and the 36 initially missing records, retained as historical planning evidence.',
'',f'Final readback retrieved: {verify["verifiedAt"]}. Public-role evidence remains dated to the November 12 research and its original sources. This writeback does not independently refresh all titles or establish customer buying intent.','']
(BASE/'README.md').write_text('\n'.join(lines))
current=ACCOUNT/'CURRENT.md';t=current.read_text();section='''
## November 16, 2026 — Salesforce personalization completed

The user explicitly requested filling Dynamic Hook, Persona Pain and Persona Solution for the researched contacts, then explicitly authorized creating the 36 missing Contacts under H&R Block. Updated 14 existing records and created 36. All 50 now have individually tailored values in all three fields; 150 values were read back and matched exactly. The other ten existing H&R Block Contacts’ personalization fields were unchanged.

New records use researched names, available profile links and supported titles; no email/phone guesses or sequence enrollments were made. Role uncertainty and historical-source dates remain explicit in the audit. Commercial status and customer commitments are unchanged by these CRM writes.

[Writeback report and Salesforce record links](research/sfdc-personalization-2026-11-16/README.md) · [Final field-value CSV](outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/hrblock-salesforce-personalization-2026-11-16.csv)
'''
if '## November 16, 2026 — Salesforce personalization completed' not in t:current.write_text(t+section)
index=ACCOUNT/'INDEX.md';t=index.read_text();section='''
## November 16, 2026 — Salesforce contact fields

- [Completed writeback report, record links and verification](research/sfdc-personalization-2026-11-16/README.md)
- [All 50 contacts and final field values](outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/hrblock-salesforce-personalization-2026-11-16.csv)
'''
if '## November 16, 2026 — Salesforce contact fields' not in t:index.write_text(t+section)
print(json.dumps({'updated':14,'created':36,'verified_fields':150,'unrelated_contacts_unchanged':10,'csv':str(csvpath),'sha256':hashlib.sha256(csvpath.read_bytes()).hexdigest()}))
