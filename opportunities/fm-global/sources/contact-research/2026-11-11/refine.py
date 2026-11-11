import json
from pathlib import Path
p=Path('/tmp/fm-hunt-2026-11-11')
rows=json.loads((p/'final-50.json').read_text())
updates={
'Benjamin Lin':dict(linkedin_url='https://sg.linkedin.com/in/benjamin-lin-62503311',extra=' His public profile independently identifies FM Global in Asia.',urls=['https://sg.linkedin.com/in/benjamin-lin-62503311']),
'Deanna Gajdik':dict(evidence_tag='sourced',research_note='Her public profile identifies an experienced FM claims adjuster. FM claims intern Jordan Sorah specifically names her as a mentor after a summer involving coverage analysis, loss visits and work alongside the forensic-accounting team.',urls=['https://www.linkedin.com/posts/jordan-sorah_as-my-second-summer-with-fm-comes-to-a-close-activity-7493293970656079872-UNDC'],caveat='The internship source establishes mentoring, not ownership of forensic accounting or an AI project. Exact current grade and workflow ownership remain unconfirmed.'),
'Emilie Calvez':dict(evidence_tag='sourced',research_note='Current public profile identifies FM. Alexandra Hoarau-Henni names Emilie and Sophie Gravereaux as the claims team central to a Marseille policy workshop, corroborating hands-on policy discussion with brokers.',caveat='Workshop attribution is a colleague’s post visible on her public activity page. The general-adjuster title is directory-reported; no document-automation ownership established.'),
'Leonist Evans':dict(evidence_tag='sourced',research_note='His public summary identifies commercial claims experience. Deepline records a current Senior Claims Adjuster role at FM from October 2025; FM intern Shreshth Saride independently names him among the Dallas team and mentors.',caveat='Provider current title and mentoring activity are supported; no personally owned AI or document project found.'),
'Julie Del Toro':dict(evidence_tag='sourced',research_note='Deepline current experience identifies a Senior Claims Examiner at FM. FM intern Shreshth Saride independently names her as a team member and mentor during a claims/engineering internship.',caveat='Provider has overlapping historical role dates; exact tenure should not be asserted. Mentoring evidence does not establish document-workflow ownership.'),
'Alexandra Cadario':dict(research_note='USC Marshall’s current Peter Arkley Institute council page lists her as Operations Vice President, Assistant Operations Claims Manager at FM. Her public profile describes relationship-building across brokers, clients, underwriters and engineers and risk-management mentoring.',urls=['https://www.marshall.usc.edu/institutes-and-centers/peter-arkley-institute-for-risk-management'],caveat='Title is independently corroborated by USC and the provider. Confirm Dallas versus Los Angeles operational scope before outreach.'),
'Paul Oberlander':dict(extra=' His public summary also identifies Boston CPCU Society treasurer responsibilities and reinsurance professional involvement.',caveat='Financial Claims Examiner title is directory-reported. Current FM affiliation and professional insurance involvement are supported, but personal document responsibilities are unverified.'),
'Scott Danielewicz':dict(extra=' His own public summary describes 21 years in commercial insurance; recent provider experience indicates a promotion to General Adjuster.'),
'Lalit Tanwar':dict(extra=' SignalHire’s September 23, 2026 update reports a principal GenAI forward-deployed role from July 2024; an FM colleague also names him on the AI team.',urls=['https://in.linkedin.com/in/suman-acharya-a4b129198']),
'Jeevan Pendli':dict(extra=' Suman Acharya’s own FM India post names him as an AI-team collaborator; this is stronger affiliation evidence than the third-party title alone.'),
}
for x in rows:
 u=updates.get(x['name'],{}).copy();extra=u.pop('extra','');urls=u.pop('urls',[]);x.update(u)
 x['research_note']+=extra
 x['evidence']=x['research_note'];x['source_urls']=list(dict.fromkeys(x['source_urls']+urls))
 x['icp_reasoning']=x['evidence_tag']+': '+x['research_note']
 if x['name'] in updates:x['source_date']+='; final individual cross-check 2026-11-11'
 # Expired/static signed parameters are not needed to identify a public evidence source.
 x['source_urls']=[__import__('re').sub(r'&csrfPreventionSalt=[^&]*','',u) for u in x['source_urls']]
(p/'final-50.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
audit=json.loads((p/'audit.json').read_text());by={x['name']:x for x in rows}
for i,a in enumerate(audit):
 if a['name'] in by:audit[i]={**by[a['name']],'status':'Selected 50'}
(p/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
s=json.loads((p/'summary.json').read_text());s['evidence']={};s['missing_linkedin']=sum(not x['linkedin_url'] for x in rows)
for x in rows:s['evidence'][x['evidence_tag']]=s['evidence'].get(x['evidence_tag'],0)+1
(p/'summary.json').write_text(json.dumps(s,indent=2));print(json.dumps(s,indent=2))
