"""Save the current Nooks-only result and reconcile account navigation offline."""
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ACCOUNT = ROOT.parents[1]
REPO = ACCOUNT.parents[1]
COUNTS = json.loads((ROOT / "coverage-summary.json").read_text())
PEOPLE = json.loads((ROOT / "contacts-master.json").read_text())


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def replace_section(path, heading, content):
    text = path.read_text()
    pattern = re.escape(heading) + r"\n.*?(?=\n## |\Z)"
    replacement = heading + "\n\n" + content.strip() + "\n"
    if re.search(pattern, text, flags=re.S):
        text = re.sub(pattern, lambda _: replacement, text, count=1, flags=re.S)
    else:
        at = text.find("\n")
        text = text[:at+1] + "\n" + replacement + text[at+1:]
    path.write_text(text)


def prepend(path, heading, content):
    replace_section(path, heading, content)


ranked = sorted([p for p in PEOPLE if p["icp_rank"]], key=lambda p: p["icp_rank"])
ranking = "| Rank | Person | Supported connection |\n| --- | --- | --- |\n"
for person in ranked:
    url = next((url for url in person["evidence_urls"] if "/transcripts/" in url), person["evidence_urls"][0])
    claim = person["public_person_context"]["responsibilities_scope"]
    ranking += f"| {person['icp_rank']} | [{person['name']}]({url}) | {claim} |\n"

readme = f"""# DHL Global Forwarding — Nooks enrichment and leadership research

**All 123 saved roster contacts received successful Nooks email and phone enrichment requests on November 3, 2026**, including all eight GPAM leaders/candidates and ten Global Service Center contacts. The current phase updated 123 existing records, created zero, and reported zero failed or refused requests. Every person has a source-linked note. The user's full roster and no-repeat-confirmation instructions override the uploaded skill's default shortlist and discovery-only restrictions.

- [All 123 contacts, emails, statuses and notes](leadership-contacts.csv) · [Excel workbook: all contacts, GPAM, GSC and ranked tabs](prospecting-sheet.xlsx) · [Prospecting CSV](prospecting-sheet.csv)
- [123 detailed person notes](person-notes.md) · [Machine-readable notes](person-notes.json)
- [All eight GPAM entries](gpam-leaders.csv) · [GPAM person notes](gpam-person-notes.md) · [Ten GSC contacts](gsc-leaders.csv)
- [Every-country coverage: 250 jurisdictions](country-coverage.csv) · [Five regions](region-coverage.csv) · [GSC center gaps](gsc-centre-coverage.csv)
- [Execution ledger](nooks-only/execution-ledger.json) · [Verified results for all 123](nooks-only/verified-results.json) · [Raw Nooks previews, execution receipts and readbacks](nooks-only/raw/) · [Validation](nooks-only/validation.json)
- [Active uploaded skill](../../../../.agents/skills/reducto-lead-hunting-nooks-user/SKILL.md) · [Active workflow policy](nooks-only/workflow-policy.json) · [Run state](run-state.json)

## What Nooks returned

| Field/result | Count or status |
| --- | --- |
| Email and phone enrichment requests | 123 of 123 each |
| Successful record updates in this phase | 123 |
| Primary email values visible in Nooks | 90 |
| DHL-group-domain email values | 85, including dpdhl.com |
| Outside-domain email values | 5, retained in a review column |
| No primary email value exposed | 33 |
| Mailbox-validated addresses | 0; validation was not run |
| Phone results | Requested successfully; values and asynchronous field outcomes are not exposed by the Nooks prospect connector |
| Price, credit balance, actual spend | Not reported by Nooks |

A successful request or record update does not prove a new field was found. Existing values may be reused. Missing values are recorded as not returned, not as definitive no-match results. Existing emails for Christopher Lim and Christian Allekotte were written before the Nooks-only phase and retain their prior-origin warning; they are not described as new Nooks discoveries. Public office numbers, where already sourced, are kept separate from mobile enrichment.

The five outside-domain values belong to Aditi Rasquinha, Gitte Lejbach Mortensen, Samuel Weiss, Mikhail Dolin and Alexandre Bertolino. Bertolino's move to Hellmann is independently supported; the other values require identity/employer review. A matching DHL domain alone does not establish current employment or deliverability.

## Notes, current roles and ranking

Each note distinguishes documented scope, what the source says, a suggested discovery question and verification gaps. **Nooks exposes no person-biography or detailed research-notes endpoint through this connection.** The detailed notes therefore use original meeting transcripts, saved public evidence and signed-out public search excerpts. They are not labeled as supplier biographies. Nooks does not disclose its underlying supplier, so no claim is made that a direct Deepline run occurred; the Deepline Run ID field is blank.

Current-employer evidence supports {COUNTS['current_employer_yes']} people; {COUNTS['current_employer_unverified']} remain unverified and four have newer departure/employer evidence. All 123 were processed and remain visible. Current titles copied into CRM by this research are not independent employment verification. Exact job titles and country/cluster scopes are preserved. No IT head is promoted to CIO, no Director to VP, and no budget or signature authority is inferred.

{ranking}

Only three ranks are filled. Seven top-ten slots remain blank because the remaining evidence does not support sufficient personal document/AI work context. The ranking is a personalization aid, not a population cap. Formal grade and buying authority remain unverified for the existing Emon/Sandeep route.

## Country, regional, GPAM and GSC coverage

The requested leadership scope is every region and country in DGF, plus relevant GSC VPs and GPAM leaders. **This leadership census remains incomplete.** The checklist contains 249 ISO jurisdictions plus Kosovo; it does not claim DGF has a separate operating organization or executives in all 250. The original survey found dated head/equivalent evidence covering 61 countries. After the uploaded skill's current-employer filter, {COUNTS['countries_with_source_supported_head_or_equivalent']} country rows retain a currently supported head/cluster equivalent; the rest stay open or in review. Exact country CIO coverage remains unresolved. All relevant VP coverage remains open.

The March 31, 2026 DHL leadership chart supports five regional CEOs. Four regional CIO routes are supported; the post-split North America CIO remains unresolved. Country membership is never inferred from residence, a global title or a regional assignment. The 92 legal-entity observations in 81 countries are dated December 31, 2025 and are not current operating-footprint proof.

GPAM's eight entries distinguish customer-attributed Sandeep/Emon relationships, Ardian Halili's inferred membership, Katrina Alexis Yu's unresolved identity, Prasad Attygalle's Manager grade, adjacent Faruk Akın, and historical/unverified Matt Davies and Samuel Weiss. Matt's dated Digital Customer Interaction role is retained; no uncorroborated current GPAM title is substituted. The overall GPAM group head and complete senior roster remain unresolved.

GSC's ten entries preserve the MD, Global Head, CIO, Director, center-head, CFO and VP distinctions. The six-center checklist still has Chengdu and Mumbai leadership gaps and an exact Budapest association question. Reporting lines between Frank Schüler and Mohit Rai are unverified. These DGF/GSC findings do not change the separately documented DSC test.

## Execution history and reproducibility

The initial approved Nooks phase created 121 people and matched two existing records. The later Nooks-only phase requested email and phone enrichment against every one of those 123 existing records; no duplicates were created. No outreach, calls or sequence enrollment was initiated.

The earlier mixed-provider artifacts are preserved only under [historical audit](archive/previous-provider/). They do not feed the current notes or exports. Do not resume their jobs or polling. The current offline [builder](nooks-only/build-exports.py) reads the frozen roster, public-person notes and saved Nooks receipts only. Run `python3 build-deliverables.py` from this folder, then `python3 nooks-only/finish-project.py` to refresh exports and navigation. No network or enrichment calls occur during a rebuild.
"""
(ROOT / "README.md").write_text(readme)

folder = "research/2026-11-03-leadership-hunt/"
result = f"""[All 123 contacts]({folder}leadership-contacts.csv) · [Excel workbook]({folder}prospecting-sheet.xlsx) · [Notes for every person]({folder}person-notes.md) · [GPAM notes]({folder}gpam-person-notes.md) · [Execution receipts and limits]({folder}README.md).

The user authorized every contact, explicitly replaced the prior skill and required Nooks only without another approval request. Email and phone enrichment requests succeeded for all 123, including all eight GPAM entries and ten GSC contacts. This Nooks-only phase updated 123 existing records, created zero and reported no failures/refusals. Nooks readback exposes 90 primary emails: 85 DHL-group-domain values and five outside-domain review values; 33 are blank. Mailbox validation was not run. Phone values and asynchronous field outcomes are not exposed by this Nooks connector despite successful requests.

All 123 have evidence-linked person notes; detailed context comes from public and original meeting evidence because Nooks exposes no biography endpoint here. Its backend supplier is not reported and no direct Deepline run is claimed. Earlier-provider artifacts are historical only; known prior email writes retain provenance. No outreach was initiated.

Current-role filtering supports {COUNTS['current_employer_yes']} employer matches, leaves {COUNTS['current_employer_unverified']} unverified and identifies four departures. The 250-jurisdiction leadership checklist remains incomplete; five regional CEOs and four CIO routes are supported, with NORAM CIO, all-country CIO/VP coverage, overall GPAM group leadership and some GSC center roles unresolved. This work does not change the separately documented DSC testing facts.
"""
replace_section(ACCOUNT / "CURRENT.md", "## November 3, 2026 — Global Forwarding leadership research including GPAM", result)
replace_section(ACCOUNT / "OPPORTUNITY.md", "## Leadership map addendum — November 3, 2026", result)
replace_section(ACCOUNT / "INDEX.md", "## November 3, 2026 — Global Forwarding leadership, GPAM and GSC", result)
replace_section(ACCOUNT / "NEXT-STEPS.md", "## November 3, 2026 — leadership hunt follow-through", f"""Nooks email and phone enrichment requests have executed successfully for all 123 saved contacts. The [full roster]({folder}leadership-contacts.csv), [workbook]({folder}prospecting-sheet.xlsx) and [person notes]({folder}person-notes.md) are the current reviewable result. No repeat approval is needed for the same authorized Nooks scope.

1. Use Nooks only for future enrichment. Reuse successful receipts; the current prospect API's missing phone fields do not justify resubmitting all 123 requests.
2. Resolve 33 missing primary emails and five outside-domain identity flags through a supported Nooks result/status route when available. Validate mailboxes before treating addresses as deliverable.
3. Confirm the still-unverified current employers/titles and distinguish the four departed identities from current DHL targets. Retain every processed row and its provenance.
4. Continue current-role discovery for the remaining country CEO/CIO/VP and regional VP gaps, especially NORAM CIO, the overall GPAM group head and GSC center leadership.
5. Use source-supported notes to prepare discovery around the existing Emon/Sandeep route and Tim Robertson's announced service-center/customs digitalization work. No contact, introduction, sequence or outreach was initiated or newly authorized by this file.

These are internal follow-through items; the DSC customer-test actions below remain separately documented.""")
prepend(ACCOUNT / "SOURCES.md", "## November 3, 2026 — Nooks-only enrichment of all 123", f"""**S-DHL-20261103-NOOKS-123:** [Raw Nooks receipts]({folder}nooks-only/raw/), [123-contact execution ledger]({folder}nooks-only/execution-ledger.json), [verified field results]({folder}nooks-only/verified-results.json), [public/meeting person notes]({folder}nooks-only/public-person-notes.json), and [latest workflow policy]({folder}nooks-only/workflow-policy.json). All 123 email and phone requests executed successfully. Nooks returns primary email but omits phone outcomes and detailed biographies. Exact supplier, per-field validation and spend are not reported. Prior-origin CRM fields remain labeled; archived artifacts are excluded from active notes. See the [research README]({folder}README.md) for coverage and public-source reconciliation.""")
prepend(ACCOUNT / "TIMELINE.md", "## November 3, 2026 — all 123 Nooks requests executed", f"""At the user's explicit direction, replaced the earlier lead-hunting workflow with the uploaded skill and stopped other enrichment-provider calls/polling. Requested Nooks email and phone enrichment for every one of the 123 existing roster contacts, including all eight GPAM entries. All requests succeeded with 123 record updates, zero duplicate creations and no reported failures. Readback exposes 90 primary emails (85 DHL-group domains; five outside-domain flags); 33 remain blank. Phone results are not exposed by this connector. Saved source-linked notes on all 123, full CSV/XLSX exports and provider receipts in the [leadership research folder]({folder}README.md). Global leadership discovery remains incomplete; no outreach occurred.""")
(ACCOUNT / "updates/2026-11-03-dgf-leadership-hunt.md").write_text("# November 3, 2026 — DGF, GPAM and GSC leadership\n\n" + result.replace("research/", "../research/") + "\nThe latest Nooks-only execution supersedes the earlier pending 80-person proposal. The original proposal and earlier provider results are preserved as historical audit material; the active exports include every one of the 123 contacts.\n")

save(ROOT / "nooks-enrichment-proposal.json", {"status": "executed_expanded_to_all_123", "latest_provider": "Nooks", "email_requested": 123, "phone_requested": 123, "execution_ledger": "nooks-only/execution-ledger.json", "results": "nooks-only/verified-results.json", "original_proposal": "archive/previous-provider/nooks-enrichment-proposal.json", "repeat_confirmation_required": False})
old_plan = ROOT / "approved-execution-plan.json"
if old_plan.exists() and not (ROOT / "archive/previous-provider/approved-execution-plan.json").exists():
    (ROOT / "archive/previous-provider/approved-execution-plan.json").write_bytes(old_plan.read_bytes())
save(old_plan, {"status": "executed", "scope": 123, "provider": "Nooks", "policy": "nooks-only/workflow-policy.json", "execution_plan": "nooks-only/execution-plan.json", "email": True, "phone": True, "no_repeat_confirmation": True})

save(HERE / "github-destination.json", {"repository": "vinnie-reducto/reducto-sales-project", "visibility_verified": "private", "branch": "main", "folder": str(ROOT.relative_to(REPO)), "checked_date": "2026-11-03"})
print("Updated research README, project navigation, dated update and active execution references.")
