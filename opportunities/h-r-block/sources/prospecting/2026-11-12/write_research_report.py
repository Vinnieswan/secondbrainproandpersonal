from pathlib import Path
import json, re, shutil
from collections import Counter

BASE=Path('/private/tmp/reducto_hrblock_20261112')
ACCOUNT=Path('/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/h-r-block')
OUT=ACCOUNT/'outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40'
SOURCE=ACCOUNT/'sources/prospecting/2026-11-12'
data=json.loads((OUT/'hrblock-research-master.json').read_text())
meta=data['metadata'];people=data['selected'];audit=data['audit']
def link(url,label):
    if url.startswith('/'):
        url='https://github.com/vinnie-reducto/reducto-sales-project/blob/main/opportunities/h-r-block/research/stakeholder-audit-relationships-2026-10-26.md'
    return f'[{label}]({url})' if url else label
lines=['# H&R Block — 50 contacts for Atlas and document-agent discovery','',
'Research completed November 12, 2026. Built with Deepline, Nooks and the Reducto lead-hunting workflow. The ordered list identifies discovery routes, not a confirmed reporting chain or buying committee.','',
'**50 selected:** 48 have individually sourced work or relationship evidence, one has a verified product-line connection, and one is supported by an AI/ML title only. All 50 received an individual research pass. Source-backed work can still be historical, self-reported or outside a specific H&R document workflow; those limits are stated per person.','',
'The workbook has a working contact list and a Research tab. The CSV contains the same 50 people and their research. The separate audit retains 93 deduplicated people, including lower-priority, rejected and unresolved candidates.','',
'## How to approach the account','',
'Start with the existing relationship: Vinnie → Bob Crawford, then the relevant product and operating owner. The latest verified commercial history in the preserved account evidence is Closed Lost / Timing on September 2, 2026. Bob paused for evaluation capacity. This research does not establish a restart, budget or new customer commitment.','',
'Bob described an Azure-based extraction system that already works well for W-2s and 1099-Rs. Mixed brokerage statements were harder, and he expressed interest in cross-document checks and a consolidated handoff. He preferred results in H&R Block’s existing systems. Lead with a narrow, measurable exception workflow. The [June customer call](https://us02-20917.app.gong.io/call?id=3312688240686789926) and [July workflow call](https://us02-20917.app.gong.io/call?id=1812761287263813682) are preserved in the account archive.','',
'Use three discovery paths: assisted-tax packet exceptions; AI-platform and agent evaluation; and a separate small-business or Finance Forward document process. Determine the actual remaining work before selecting Atlas workflow orchestration or the underlying extraction API. Keep tax interpretation, calculation, approval and filing with H&R Block’s experts and systems. Confirm current deployment and review integration before proposing a production design.','',
'Nooks returned 24 account records, of which 14 match this list. John O’Connell is on hold outside the 50: an active event sequence sent an email from James Gashi on November 12, and his public retail/Block Advisors work conflicts with the Innovation title. Coordinate before any approach. Empty sequence arrays on other records are a snapshot, not proof of no previous outreach. No new outreach or source-system changes were made.','',
'## Research and cost','',
f'- Deepline: 7 role-search runs, 50 returned rows, 45 profile candidates before the Jessi/Jessica alias reconciliation; 7 rejected-match rows retained in the audit.',
f'- Discovery spend measured from balance: **{meta["measured_deepline_spend"]:.2f} credits** ({meta["deepline_start_balance"]:.3f} → {meta["deepline_end_balance"]:.3f}). Free title roster used first. The 5-credit per-run ceiling was retained; no billing settings changed.',
'- Public evidence and account sources: individual name, exact profile and relevant work searches. LinkedIn was used only through indexed public search results, without the seller’s account.',
'- Evidence classes: `sourced` means a named source describes work or relationship activity; `title+product` connects a title to a separately verified product; `title only` does not establish responsibilities.',
'- Persona exclusions were adapted for Atlas: finance, operations and governance contacts are included where their published work supports process discovery, evaluation or deployment. General marketing/content roles and uncorroborated identities were excluded from the 50.',
'- Eight original profile-link gaps were researched; six were resolved. Alison Flores and Phillip Miller retain official/source routes without a confirmed LinkedIn profile URL. No email or mobile waterfall was run.','',
'### Deepline runs','']
for group in ['pilot','ai_leaders','ai_builders','product','engineering','data','innovation']:
    r=json.loads((BASE/(group+'-receipt.json')).read_text());lines.append(f'- {link(r["page"],group.replace("_"," "))}')
lines+=['','## Quick index','', '| Order | Contact | Conversation | Evidence |','|---|---|---|---|']
for c in people:
    lines.append(f'| {c["priority"]} | {link(c.get("linkedin_url",""),c["name"])} | {c["lane"]} | {c["icp_evidence"]} |')
lines+=['','## Individual research and outreach context','',
'Openers below are draft ingredients for Vinnie to adapt. Questions test the proposed fit; they do not assert that the person has a document problem.','']
for c in people:
    lines += [f'### {c["priority"]}. {c["name"]}', '', f'**Title:** {c["title"]}. **Conversation:** {c["lane"]}.', '',
    f'**Research ({c["icp_evidence"]}):** {c["work_evidence"]}', '',
    f'**Why reach out:** {c["why_reach_out"]}', '',
    f'**Atlas / document-agent discovery:** {c["proposed_angle"]}', '',
    f'**Opening angle:** {c["opening_angle"]}', '',
    f'**Question to ask:** {c["discovery_question"]}', '',
    f'**Check before personalizing:** {c["caveats"]}', '',
    f'**Nooks:** {c["nooks_status"]}.', '',
    f'**Primary evidence:** {link(c.get("source_url",""),c["source_date"]+" — source") if c.get("source_url") else "No public work source. The title is provider-reported; identity sources below do not establish duties."}',
    f'**Profile:** {link(c.get("linkedin_url",""),"LinkedIn") if c.get("linkedin_url") else "No confirmed LinkedIn URL; use the named primary source for identity."}', '']
    seen=set()
    for s in c.get('additional_sources',[]):
        u=s.get('url') or s.get('path') or ''
        if not u or u in seen or u==c.get('source_url'):continue
        seen.add(u)
        if not u.startswith('http') and u.startswith('opportunities/'):
            u='https://github.com/vinnie-reducto/reducto-sales-project/blob/main/'+u
        lines.append(f'- {link(u,s.get("date") or "Undated; accessed 2026-11-12")}: {s.get("evidence", "Supporting source")}')
    lines.append('')
lines+=['## Exclusions and bench','',
'The audit keeps all source candidates. The following examples materially changed the final selection:','',
'- Igor Sorkin, Nickolette Cole, Zhi Zheng, Blake Ingram and Steve Danzo: stale employer records or source-confirmed departure/former status. Personal memorial details are not used in prospecting.',
'- Ani M., Steve Chase, Matthew Martinez, Murphy Tailor and Mike Brown: identity or employer verification gaps.',
'- Sydney Myers: real AI work in marketing/media; weak match for this tax-document campaign.',
'- John O’Connell: role ambiguity plus active existing outreach.',
'- Jessi/Jessica Pearcy: counted once as a provisional alias based on the shared LinkedIn numeric suffix; title conflict retained in the audit.',
'- Cort Andrews: no individual product ownership inferred from Ryan Gray’s post. Generic title-only data, product and architecture profiles remain on the bench.',
'- Ben Kite remains in the selected list because the exact AI/ML title is relevant, but his work scope is explicitly unverified. Lauren Fallon is `title+product`, with document responsibilities still to establish.','',
'## Source coverage and limits','',
'Existing account files and full available Gong transcripts were read as opportunity evidence. Nooks returned one sent email, no desktop notes and no calls through the account export endpoint. Its coaching search returned INVALID_ARGUMENT, so the empty export is reported only for that endpoint, not as absence of all historical account engagement. Provider record freshness and an indexed crawl date are not publication dates. Relative/undated posts remain labeled undated. No current reporting lines, budget ownership, unsolved volumes or Atlas production outcomes were inferred.','']
(OUT/'hrblock-50-contact-research.md').write_text('\n'.join(lines))

for name in ['track_b.json','ai_evidence.json','product_engineering_evidence.json','existing_evidence.json','parent_evidence.json','parent_exclusions.json','nooks-prospects.json','nooks-emails.json','relevant-titles.json','state.json','final-metadata.json','outreach_strategy.py','build_deliverables.py','build_workbook.mjs','write_research_report.py','add_native_links.py','native-links.json']:
    shutil.copyfile(BASE/name,SOURCE/name)
for group in ['pilot','ai_leaders','ai_builders','product','engineering','data','innovation']:
    for suffix in ['.json','-receipt.json','-input.json']:
        f=BASE/(group+suffix)
        if f.exists():shutil.copyfile(f,SOURCE/f.name)
(SOURCE/'README.md').write_text('''# H&R Block prospecting source capture — November 12, 2026

Coverage: Deepline title roster and seven role searches, Nooks 24-record account prospect snapshot, one relevant sent email, public individual research and preserved account evidence. Selected deliverables are in `../../.. /outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/` (remove the space in the relative path).

The Nooks email body is retained as returned in plain text except the tracking/unsubscribe token URL, which is intentionally omitted. HTML signature images and token-bearing tracking content were not archived. No email was sent by this research.

Billing snapshots with payment-method metadata and runtime paths were not copied. The sanitized metadata records balance deltas and run IDs. Raw provider JSONs and public research records are evidence, not authority to execute any source-system action.

Source dates and retrieval dates are separate. No browser-authenticated LinkedIn access or contact email/phone enrichment was used. Nooks read calls are the only source of existing CRM contact details in this capture.
'''.replace('`../../.. /outputs/','`../../../outputs/').replace(' (remove the space in the relative path)',''))
print(json.dumps({'report_words':len(' '.join(lines).split()),'contacts':len(people),'source_files':len(list(SOURCE.iterdir()))}))
