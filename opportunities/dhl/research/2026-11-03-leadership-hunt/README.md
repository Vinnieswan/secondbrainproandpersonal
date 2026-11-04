# DHL Global Forwarding — Nooks enrichment and leadership research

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

Current-employer evidence supports 49 people; 70 remain unverified and four have newer departure/employer evidence. All 123 were processed and remain visible. Current titles copied into CRM by this research are not independent employment verification. Exact job titles and country/cluster scopes are preserved. No IT head is promoted to CIO, no Director to VP, and no budget or signature authority is inferred.

| Rank | Person | Supported connection |
| --- | --- | --- |
| 1 | [Emtiaz Ahamed Emon](https://github.com/vinnie-reducto/reducto-sales-project/blob/main/opportunities/dhl/transcripts/meetings/gong/7358347227238969902.md) | Emon directly describes GPAM/iCAP intelligent capture, shipment/invoice fields and CargoWise ingestion, and says he co-leads the small team with his manager; later comments describe local adoption and review requirements. |
| 2 | [Sandeep Biradar](https://github.com/vinnie-reducto/reducto-sales-project/blob/main/opportunities/dhl/transcripts/meetings/gong/7358347227238969902.md) | Emon’s November 2 description connects his manager Sandeep to DGF GPAM, document management/storage and document automation; the formal Global Senior AI Product Manager title remains separately directory-reported. |
| 3 | [Tim Robertson](https://group.dhl.com/en/media-relations/press-releases/2025/dhl-global-forwarding-freight-accelerates-digitalization-and-boosts-customer-centricity-with-organizational-changes.html) | Announced responsibilities include back-office service-center transformation, global AI-powered customs clearance and a digital SMB concept; the position remains on the DGF/Freight global board. |


Only three ranks are filled. Seven top-ten slots remain blank because the remaining evidence does not support sufficient personal document/AI work context. The ranking is a personalization aid, not a population cap. Formal grade and buying authority remain unverified for the existing Emon/Sandeep route.

## Country, regional, GPAM and GSC coverage

The requested leadership scope is every region and country in DGF, plus relevant GSC VPs and GPAM leaders. **This leadership census remains incomplete.** The checklist contains 249 ISO jurisdictions plus Kosovo; it does not claim DGF has a separate operating organization or executives in all 250. The original survey found dated head/equivalent evidence covering 61 countries. After the uploaded skill's current-employer filter, 24 country rows retain a currently supported head/cluster equivalent; the rest stay open or in review. Exact country CIO coverage remains unresolved. All relevant VP coverage remains open.

The March 31, 2026 DHL leadership chart supports five regional CEOs. Four regional CIO routes are supported; the post-split North America CIO remains unresolved. Country membership is never inferred from residence, a global title or a regional assignment. The 92 legal-entity observations in 81 countries are dated December 31, 2025 and are not current operating-footprint proof.

GPAM's eight entries distinguish customer-attributed Sandeep/Emon relationships, Ardian Halili's inferred membership, Katrina Alexis Yu's unresolved identity, Prasad Attygalle's Manager grade, adjacent Faruk Akın, and historical/unverified Matt Davies and Samuel Weiss. Matt's dated Digital Customer Interaction role is retained; no uncorroborated current GPAM title is substituted. The overall GPAM group head and complete senior roster remain unresolved.

GSC's ten entries preserve the MD, Global Head, CIO, Director, center-head, CFO and VP distinctions. The six-center checklist still has Chengdu and Mumbai leadership gaps and an exact Budapest association question. Reporting lines between Frank Schüler and Mohit Rai are unverified. These DGF/GSC findings do not change the separately documented DSC test.

## Execution history and reproducibility

The initial approved Nooks phase created 121 people and matched two existing records. The later Nooks-only phase requested email and phone enrichment against every one of those 123 existing records; no duplicates were created. No outreach, calls or sequence enrollment was initiated.

The earlier mixed-provider artifacts are preserved only under [historical audit](archive/previous-provider/). They do not feed the current notes or exports. Do not resume their jobs or polling. The current offline [builder](nooks-only/build-exports.py) reads the frozen roster, public-person notes and saved Nooks receipts only. Run `python3 build-deliverables.py` from this folder, then `python3 nooks-only/finish-project.py` to refresh exports and navigation. No network or enrichment calls occur during a rebuild.
