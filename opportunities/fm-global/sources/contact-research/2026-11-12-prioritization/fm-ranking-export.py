from pathlib import Path
import json,csv,shutil,collections
root=Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/fm-global')
source=root/'sources/contact-research/2026-11-12-prioritization';source.mkdir(parents=True,exist_ok=True)
out=root/'deliverables/2026-11-12-outreach-priority';out.mkdir(parents=True,exist_ok=True)
data=json.loads(Path('/tmp/fm-ranked-2026-11-12/ranked-50.json').read_text())
shutil.copy2('/tmp/fm-ranked-2026-11-12/ranked-50.json',source/'ranked-50.json')
shutil.copy2('/tmp/fm-ranking-review-2026-11-12.md',source/'independent-review.md')
for f in ['fm-ranking-build.py','fm-ranking-finalize.py','fm-ranking-export.py']:shutil.copy2(Path('/tmp')/f,source/f)
shutil.copytree('/tmp/fm-ranking-nooks-2026-11-12',source/'nooks-refresh',dirs_exist_ok=True)
checks=[{'url':'https://www.fm.com/insights/Podcast-AI-Automation-Claims','checked':'2026-11-12','publication_date':'2026-04-19','result':'Fetched official transcript; confirms Jeremy Gallant role, existing claims automation and administrative/document-preparation initiatives.'},{'url':'https://www.microsoft.com/en/customers/story/26503-fm-azure','checked':'2026-11-12','publication_date':'2026-05-28','result':'Fetched Microsoft customer story; names Toby Denbow and Andrew Bryson in deployed engineering-knowledge assistant context.'},{'url':'https://www.theclm.org/Magazine/articles/containing-the-power/3498','checked':'2026-11-12','result':'Fetched Sunny Verma bylined claims article and author role as VP, Operations Claims Manager at FM.'},{'url':'https://www.linkedin.com/in/christian-pope-campbell/','checked':'2026-11-12','result':'Direct open failed (cache miss); original November 11 Deepline/provider and public evidence retained. Not a new role verification.'},{'url':'https://www.linkedin.com/in/ryan-wilkes-b0698a3/','checked':'2026-11-12','result':'Direct open failed (cache miss); original November 11 Deepline/provider and public evidence retained. Not a new role verification.'}]
(source/'public-source-refresh.json').write_text(json.dumps(checks,indent=2)+'\n')
columns=[('Outreach rank','outreach_rank'),('Name','name'),('Level','level'),('Title','title'),('Wave','wave'),('Role in pursuit','pursuit_role'),('Why prioritize here','priority_reason'),('First discussion','discussion_angle'),('Outreach action','outreach_action'),('Nooks status Nov 12','current_nooks_status'),('Coordination contact','coordination_contact'),('Evidence confidence','confidence'),('Individual research','research_note'),('Atlas hypothesis','atlas_hypothesis'),('Discovery question','discovery_question'),('Role check','current_role_check'),('Caveat','caveat'),('LinkedIn','linkedin_url'),('Sources','source_urls'),('Research date','research_date'),('Source dates','source_date'),('Ranking date','ranking_date'),('Original research order','research_order'),('Level rationale','level_reason'),('CRM URL','crm_url')]
with (out/'fm-global-50-outreach-ranked.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow([a for a,b in columns])
 for c in data:w.writerow([' | '.join(c.get(b,[])) if isinstance(c.get(b),list) else c.get(b,'') for a,b in columns])
intro='''# FM Global: outreach priority for Atlas and document agents

Prepared November 12, 2026. All 50 contacts from the researched list are ranked once. Low/Mid/High remains a separate organizational-level classification.

## Recommendation

Start with **Christian Pope Campbell, Sunny Verma, Volker Brühl, Ryan Wilkes and Erik Owsik**. They offer the clearest paths to an operating team or claims product workflow. Build a specific preparation/review use case with a working owner, involve a practitioner to test a real file, and pair that effort with a technical counterpart such as Toby Denbow. Jeremy Gallant is the strongest executive sponsor/routing contact because he publicly describes the exact classes of work in question.

The proposed first discussion is where preparation, reconciliation or review still consumes time after FM’s existing automation. FM already describes claims automation and an engineering-knowledge assistant; those capabilities need to inform the test. No source establishes a currently approved Reducto evaluation, buyer, budget or purchase date.

## How the order was chosen

This is a qualitative judgment about the next useful outreach conversation, not a numerical probability of purchase. In order of importance: relevance to the specific claims-document workflow; demonstrated team/process/product responsibility or practitioner access; strength and specificity of professional evidence; plausible path to a bounded pilot; and current coordination/contact-channel constraints. Seniority alone does not determine priority. Close positions within a wave can change when an owner responds or provides a referral.

- **1–10: First conversations.** Start with the operating/product contacts; work Jeremy as a sponsor route and Toby through the existing sequence.
- **11–25: Expand discovery.** Regional managers, practitioner design partners and business/technical bridges.
- **26–40: Targeted follow-up or practitioner bench.** Use specific geography, specialty, referral or existing touchpoint; confirm weaker scope evidence.
- **41–50: Conditional technical/executive routes.** Use after the operating problem is defined, or verify unresolved role/channel questions first.

## Current Nooks coordination

The November 12 refresh exhausted two FM account records: 23 prospects, 23 call records since October 13, and 29 email records updated since October 13. Fourteen of the selected 50 are in those accounts. Eight selected contacts have active enrollments: Toby Denbow, Marty Semeraro, Rojin Varghese, Andrew Bryson, Laurel Rudnick, Dean Beliveau, Jean Broderick and Tyrone Diaz. Coordinate the existing touchpoint before adding outreach. This is a coordination requirement, not negative evidence about role fit.

Suman Acharya has a November 4 call labeled Follow up with James Gashi, but no substantive note or retrievable transcript was available. Review that context with James; do not assume interest. His stored address uses fractal.ai and requires verification. Jeevan Pendli’s stored email has a prior bounce and should not be reused without verification. Andrew’s returned inbound email is an automatic reply. No substantive positive reply was established in this refresh; zero recorded reply counters do not prove absence of engagement in every channel.

The prospecting order is not a recommendation to contact all 50 simultaneously. For the first round, work the five leading business/product routes, one or two relevant practitioners, and the technical/sponsor path with existing-owner coordination.

## Evidence and limits

Individual role/work evidence comes from the November 11 Deepline and public-source research, preserved unchanged. Primary account evidence was re-opened November 12: [FM claims podcast](https://www.fm.com/insights/Podcast-AI-Automation-Claims), [Microsoft FM customer story](https://www.microsoft.com/en/customers/story/26503-fm-azure), and [Sunny Verma’s claims article](https://www.theclm.org/Magazine/articles/containing-the-power/3498). Christian and Ryan’s direct LinkedIn opens did not render in this refresh; their earlier sourced evidence remains the basis. Individual responsibilities are not uniformly independently verified. Hypotheses, title conflicts and geographic uncertainties remain explicit below.

Nooks transcript tools were unavailable. Available call notes outside the selected 50 were AI summaries, not full transcripts; they did not establish a new warm referral. No new Deepline enrichment was run, and no email, call, enrollment or CRM update was made.

## Ranked list

| Rank | Contact | Level | Role | Why this priority |
|---:|---|---|---|---|
'''
lines=[intro]
for c in data:
 name=f"[{c['name']}]({c['linkedin_url']})" if c.get('linkedin_url') else c['name']
 lines.append(f"| {c['outreach_rank']} | {name} | {c['level']} | {c['pursuit_role']} | {c['priority_reason']} |\n")
lines.append('\n## Individual outreach notes and evidence\n')
for c in data:
 lines.extend([f"\n### {c['outreach_rank']}. {c['name']}\n\n",f"**{c['title']} · {c['level']} level · {c['wave']}**\n\n",f"**Why here:** {c['priority_reason']}\n\n",f"**First discussion:** {c['discussion_angle']}\n\n",f"**Action / coordination:** {c['outreach_action']}\n\n",f"**Nooks, November 12:** {c['current_nooks_status']}\n\n",f"**Evidence:** {c['research_note']}\n\n",f"**Evidence confidence:** {c['confidence']}\n\n",f"**Discovery question:** {c['discovery_question']}\n\n",f"**Atlas hypothesis:** {c['atlas_hypothesis']}\n\n",f"**Limits:** {c['caveat'] or 'Workflow gap and purchase authority remain unverified.'}\n\n",f"**Source dates:** {c.get('source_date','See original research')} · **Research retrieved:** {c.get('research_date','2026-11-11')}\n\n",'**Sources:** '+ ' · '.join(f'[Source {i+1}]({u})' for i,u in enumerate(c['source_urls']))+'\n'])
(out/'fm-global-outreach-priority.md').write_text(''.join(lines))
readme='''# FM outreach priorities — November 12, 2026

[Full 50-contact ranking and individual explanations](fm-global-outreach-priority.md) · [CSV](fm-global-50-outreach-ranked.csv) · [Workbook](fm-global-50-outreach-ranked.xlsx)

Use the workbook’s **Outreach priority** tab for the new order. Its original five tabs retain the November 11 research order, research, audit and Low/Mid/High views. Outreach priority is separate from organizational seniority.

All 50 have a rank, specific rationale, suggested discussion, action/coordination note, evidence confidence and source links. Top five: Christian Pope Campbell, Sunny Verma, Volker Brühl, Ryan Wilkes and Erik Owsik.

The existing person-level research was reused; Nooks activity and selected primary account sources were refreshed November 12. The ranking is a prospecting judgment, not evidence of buyer interest or purchasing authority. See the full report for coverage and limitations.

[Source records and validation](../../sources/contact-research/2026-11-12-prioritization/). No outreach or source-system changes were made.
'''
(out/'README.md').write_text(readme)
state={'date':'2026-11-12','contacts':50,'unique_ranks':len({c['outreach_rank'] for c in data}),'levels':dict(collections.Counter(c['level'] for c in data)),'waves':dict(collections.Counter(c['wave'] for c in data)),'existing_nooks_contacts':14,'selected_active_enrollments':8,'selected_prior_bounce':1,'source_system_mutations':0,'new_deepline_calls':0,'ranking_is_inference':True,'report':'deliverables/2026-11-12-outreach-priority/fm-global-outreach-priority.md'}
(source/'state.json').write_text(json.dumps(state,indent=2)+'\n')
for rel,marker,addition in [
('CURRENT.md','## 2026-11-12 — Outreach stack rank','''\n## 2026-11-12 — Outreach stack rank

Ranked all 50 contacts for Atlas/document-agent outreach, with individual explanations and next-conversation angles. First five: Christian Pope Campbell, Sunny Verma, Volker Brühl, Ryan Wilkes and Erik Owsik. The recommendation prioritizes working claims/process/product owners, then practitioner validation and an AI counterpart. Jeremy Gallant is the strongest claims sponsor/router; Toby Denbow is the technical counterpart, with existing-sequence coordination. This is a prospecting judgment, not new customer qualification or buying interest.

[Full ranking, CSV and workbook](deliverables/2026-11-12-outreach-priority/README.md). Organizational levels and original research remain preserved. Nooks refreshed November 12: 14 selected contacts present, eight active enrollments, Jeevan’s prior bounce retained. Suman’s November 4 call is labeled Follow up but its substance is unavailable; coordinate with James Gashi and verify the non-FM stored address. Andrew’s returned inbound email is an automatic reply. No substantive positive reply or warm referral was established. No outreach, CRM changes or new paid enrichment occurred.
'''),
('INDEX.md','2026-11-12-outreach-priority','\n- [50-contact outreach stack rank with individual reasons (2026-11-12)](deliverables/2026-11-12-outreach-priority/README.md)\n'),
('deliverables/2026-11-11-contact-hunt/README.md','## Updated outreach order','\n## Updated outreach order\n\nUse the [November 12 outreach ranking](../2026-11-12-outreach-priority/README.md) for the latest priority order, individual reasons and refreshed Nooks coordination. This November 11 workbook and dossier preserve the original research order and level grouping.\n')]:
 p=root/rel;s=p.read_text()
 if marker not in s:p.write_text(s.rstrip()+'\n'+addition)
print(json.dumps(state,indent=2))
