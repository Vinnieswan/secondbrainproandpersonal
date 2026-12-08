# MTM — account brief

Built 2026-12-08 from Granola, Gong, Gmail, Salesforce and the workspace's Slack captures. Every line links to its evidence; unsourced items are marked. Ahead of the **Wed Dec 9, 1:30–2:00 PM ET** Enterprise pricing call.

## Who MTM is
Medical Transportation Management (MTM Inc / "MTM Health", Lake Saint Louis, MO; mtm-inc.net). Non-emergency medical transportation and transit broker for health plans, states and transit agencies. HIPAA-regulated; PHI in almost every document. ([MD OCR email signature](sources/email/2026-12-08-mtm-email-digest.md#aug-17--md-ocr--another-use-case-for-reducto-amanda-roth--joseph-adit))

## Commercial history
| When | What | Evidence |
|---|---|---|
| 2025-12-04 | "MTM Inc" Closed Won (New Business), owner Adit Abraham; amount recorded as $0 in Salesforce | Salesforce `006an00000xGu9dAAQ` |
| 2026-06-11 | Platform follow-up call with Henry (Chief of Staff) on MTM Link handwritten forms | [Gong 6333819774021462906](transcripts/meetings/gong/6333819774021462906.md) |
| 2026-08-17 | Joseph's internal read: lifetime invoiced ~$33K; **annual minimum / platform fee $31K**; older plan at 2¢ per credit; usage far below the minimum | [Granola, internal](transcripts/meetings/granola/2026-08-17-vinnie-joseph-sync-on-mtm.md) — AI summary, confirm with Grace |
| 2026-10-11 | "MTM \| Renewal \| Q4 2026" opened: **owner Grace Riley, $40,194, close 2026-12-31, stage 1. Discovery, forecast Omitted**, no Next Step | Salesforce `006an00000wfbaZAAQ` |
| 2026-12-02 | MTM says it has outgrown Growth on controls, not usage (Max [04:30], [22:09]); asks for an Enterprise proposal with 12-month committed usage. Amanda Roth expects November volume to hold "at least" for 12 months ([25:06]). MTM gave no budget figure | [Dec 2 notes](transcripts/meetings/granola/2026-12-02-mtm-reducto-subscription-review.md) · [Gong transcript](transcripts/meetings/gong/4762306512862267989.md) |

**Sourced Dec 8 (Deal Desk, signed paper):** today = $31,500 platform fee + $8,694 annual minimum = $40,194, i.e. the Salesforce renewal amount is a flat renewal. Term Jan 1–Dec 31, 2026, auto-renews; signer Heather Pekar. Enterprise at list = $58,694 ([prep](outputs/2026-12-09-prep-enterprise-pricing-call.md)). Usage at list rates is only ~$2K–$3K a year ([pricing draft §3](outputs/2026-12-09-pricing-proposal-draft.md)), so the price is almost all platform fee. Jeff Took (procurement) will see that gap. Ask Grace which number is today's contract before the call.

## Workloads (four teams)
| Team | Use case | Status | Volume | Owner at MTM |
|---|---|---|---|---|
| Claims & billing | Ambulance claims forms → Extract on r-1 stable | **Live**; moved off old platform Oct 30 | ~1,500 forms; Nov 6,966 pages, Oct 5,064, YTD 16,520; 53% Extract / 44% Parse | Amanda Roth |
| Transit (MobilityDirect) | Paper paratransit eligibility applications → semantic field mapping into MobilityDirect | **Stalled on Reducto**: field spec received Oct 23; pipeline promised "Monday/Tuesday", then Friday Dec 4; no meeting held | "a few hundred documents per week per organization, across multiple orgs" | Amanda McAtee (+ Aaron Ammon, architect) |
| Credentialing (MTM Link) | Driver's licenses first, then background checks via Workflows (rules matrix by state/contract) | Scoped Oct 27; Joseph told Sean to self-serve in Studio Nov 5; pipeline hand-off to Steve Preston **not evidenced** | 2,000–3,000 DLs/month; background checks ~1:1, 20% need review | Sean McNeilly (Product Owner), Steve Preston (dev lead) |
| MTM Link handwritten forms | Handwritten provider forms (Jun 11 call with Henry) | Unknown since June | unknown | unknown |

Sources: [Dec 2](transcripts/meetings/granola/2026-12-02-mtm-reducto-subscription-review.md) · [Aug 18](transcripts/meetings/granola/2026-08-18-mtm-reducto-connect.md) · [Oct 15](transcripts/meetings/granola/2026-10-15-mtm-reducto-pipeline-review.md) · [Oct 27](transcripts/meetings/granola/2026-10-27-reducto-credentialing-touchbase.md) · [transit email thread](sources/email/2026-08-18-mtm-connect-transit-amanda-mcatee.md) · [credentialing emails](sources/email/2026-12-08-mtm-email-digest.md#oct-23--nov-5--credentialing-mtm-link-sean-mcneilly)

Credentialing alone (2,000–3,000 DLs plus as many background checks a month) could be 50K–70K+ documents a year — more than the live claims workload — but no page count is confirmed. [inference]

## People
| Person | Role | Stance / notes |
|---|---|---|
| Amanda Roth | Director, Product Management (claims & billing); primary internal Reducto contact | Champion candidate. Introduced the transit team; got security approval for Teams (via Patrick Higgins) |
| Max Kostovetski | Senior architect; cloud infrastructure and vendor contracts | Technical evaluator; raised that MTM outgrew Growth on controls, not usage |
| Jeff Took | Director, Procurement (email signature) | Max: "he's in charge of our procurement and contracts" and must be included ([04:07]). Initiated the subscription review via Henry (Nov 19); missed Dec 2 (OOO); auto-reply only to the Dec 9 invite |
| K. Germano | unknown (accepted Dec 9 invite) | New name — ask role on the call |
| Amanda McAtee | Transit product lead (MobilityDirect) | Has chased Reducto 4 times since Oct 23 — at risk of souring |
| Aaron Ammon | Software architect (transit; referred credentialing) | Technical influencer across teams |
| Sean McNeilly · Steven Preston · Allison Hill · Laura Barton · Sharen State | Credentialing / MTM Link | Sean = Product Owner, Steve = dev lead |
| Vivens Ndatinya · Rajkumar Farkiya · E. Reber | Transit / other (on Grace's Dec 8 update) | — |
| Jeff Chambers | MTM IT — configures the Teams channel | — |
| Patrick Higgins | Security approver for the Teams channel | — |
| **Reducto:** Grace Riley (CSM, owns the renewal opp) · Shahaf (on Dec 9) · Joseph Hartono (SE) · Henry Plagemann (CoS, original intro) · Adit Abraham (original closer) | | |

## MEDDPICC
- **Metrics:** claims volume growth (Oct→Nov +38%); transit: ~10% of fields auto-filled today; credentialing: 100% manual keying of 2–3K DLs/month. No $ value of manual effort captured. [gap]
- **Economic buyer:** not identified. Budget may sit with claims & billing or IT. [gap — ask Jeff]
- **Decision criteria:** Enterprise controls (SSO/Entra ID, RBAC, cost centers, spend budgets, audit); BAA already signed; per-environment keys.
- **Decision process / paper:** procurement-led (Jeff Took); existing MSA + BAA; process and signers unknown. [gap]
- **Identify pain:** field-name mismatch blocking MobilityDirect go-live; manual credential keying; no central admin as teams multiply (Amanda/Max register users by hand).
- **Champion:** Amanda Roth (likely). Not tested.
- **Competition:** status quo / the "old platform" claims migrated off (name not captured). [gap]

## Risks
1. **Unsourced Enterprise price** the day before the call ([C-0016](../../commitments/open.md)).
2. **Dropped transit thread** — Amanda McAtee is on the Dec 8 product email and may be on Wednesday's call; she has waited since Oct 23 ([C-0066](../../commitments/open.md)).
3. **Ownership ambiguity:** renewal opp is Grace's; Vinnie runs the commercial conversation. Agree who presents the number.
4. **Usage ≪ commitment** — procurement may push the price toward usage.
5. Dec 2 recap never sent, so Jeff Took has had nothing in writing.

## Suggested angle for Dec 9 [recommendation]
Sell **one governed platform for four teams**, not a page bundle: Enterprise controls let Amanda Roth and Max stop hand-provisioning, give IT SSO/RBAC/audit, and give finance per-team cost centers — which is exactly what lets transit and credentialing come on without surprising the claims budget (Joseph's Nov 5 warning about shared credits). Put a pre-priced step-up for transit and credentialing in the proposal ([land-small-then-expand](../../brain/plays/land-small-then-expand.md)). Before the call: fix the transit pipeline status with Amanda McAtee, and get the platform fee from Grace.
