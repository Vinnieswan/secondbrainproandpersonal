# Five-project energy permit obligations demo

Updated November 10, 2026 (America/New_York). User clarified that the demo needs different real projects and more final project rows, not merely more documents about Wheatridge III.

[Open the expanded Atlas workflow](https://workflows.reducto.ai/workflows/nextera-wheatridge-iii-permit-obligations-review-demo?tab=spreadsheet&table=af72e060-de39-461f-8116-9b4827622e26)

## Current result: automatic project determinations

Both review nodes were removed at the user’s request. All five rows now finish with a populated **Project determination**. [Read the actual final determinations](final-project-determinations.md). The final flow is Source → Classify → Extract → Group → Determine project requirements → Build source-linked requirements register → Final project determination. No approval is needed to see results. AI-generated status does not imply legal approval or compliance. All original extraction values, overrides, sources and confidence data were preserved; only reasoning and downstream formulas ran.

The full register contains 777 candidates across source versions; the compact final result summarizes representative requirements and retains unresolved questions. Older review-gate execution notes below are historical.

## Packet design

| Project group | Ownership context | Inputs in Atlas | Why include it |
|---|---|---:|---|
| Wheatridge Renewable Energy Facility III | NextEra subsidiary | 5 existing files / 98 pages | Original/amended conditions, agency recommendation and proposed-order controls |
| Wagon Trail Solar II | NextEra subsidiary | 1 file / 42 pages | Issued certificate for a separate project split from WREFIII |
| Wagon Trail Solar Project | NextEra subsidiary; source holder-name discrepancy retained | 3 files / 52 pages | Solar and BESS approval, battery-technology determination and pending split notice |
| Sunstone Solar Project | Oregon Solar 1, LLC / Amazon after transfer; not NextEra | 2 files / 54 pages | Solar/storage duties and ownership-transfer amendment |
| Boardman to Hemingway Transmission Line | Idaho Power; not NextEra | 2 files / 94 pages | Transmission construction restrictions and a road/disturbance determination |

**13 documents, 340 supplied pages, five observed project/permit groups.** Eight documents and four project groups added. These are genuine official approvals and correspondence, not synthetic filler. The November 2026 Wagon Trail proposed split is not counted as three approved projects. Wagon Trail Solar Project and Wagon Trail Solar II are different certificates despite similar names and shared holder context.

## Execution and preservation

Original five-source extraction was saved with values, human overrides, citations/source job metadata and confidence fields before running the expanded packet: `original-extraction-before-multi-project-UNREVIEWED.json`. This is a historical snapshot, not an approved register.

The MCP only exposes full node/downstream reruns and retries tied to existing failed/stopped runs; creating the eight new rows did not start them. New-row retry attempts returned “No failed or stopped run contains every selected row” without starting work. Browser automation was unavailable through CUA; the alternate browser UI inspection did not start a run. Stopped queued configuration-change reruns and the previous review-waiting run, then submitted one full expanded run from Source, idempotency key `nextera-five-project-expanded-packet-20261110-01`, run `01a1c82e-2327-73cc-8292-aa122d4b3184`. This reruns the original files as well; it is not an extraction-preserving in-place rerun. Prior extraction remains archived. No review approved, internal owner assigned, due date calculated, or tracker export released.

At submission: 13 source rows scheduled; B2H extraction confirmed running with job `4a2384e2-410e-4686-8018-8ff26fab0e6a`. After all 13 extractions completed, the Sunstone delimiter variation and ODFW letter key were corrected; aggregation was rerun separately with case/punctuation normalization. The regroup run (`01a1c836-7d99-72bf-be40-6044398dc823`) starts at Aggregate and preserves all completed document extractions. Five groups now contain 5, 3, 1, 2 and 2 documents respectively. Reasoning completion is recorded below.

## Changes to the existing workflow

- Renamed to **NextEra | Energy Project Permit Obligations | Multi-project Demo**; existing URL retained.
- Generalized project identity and grouping descriptions with exact, distinct project/certificate keys.
- Allowed mandatory terms in formal agency determinations while excluding requests, background and permission statements.
- Replaced packet-wide assumptions in reasoning with per-file coverage maps. Referenced attachments must be checked inside documents, not assumed absent because they lack a separate upload.
- Preserved both human-review gates, no deadline arithmetic and source-linked candidate arrays.
- Validation returned zero graph issues before execution. Auto-run setting restored to false.

## New source catalog

All downloads came from the Oregon Department of Energy public website. Issued status does not establish a completed obligation. Dates distinguish cover/issuance from signatures. Each source has byte count, SHA-256, retrieval timestamp and local text in the source register.

### Site Certificate for Wagon Trail Solar Project

- Project: Wagon Trail Solar Project.
- Issuer: Oregon Energy Facility Siting Council (EFSC).
- Date: Issued September 20, 2024; both signatures September 26, 2024, visually verified on PDF p38.
- Status: **Final issued and signed site certificate**.
- Ownership/holder: Wagon Trail Energy Center, LLC (opening/project page); execution page says Wagon Trail Solar, LLC — retain discrepancy; NextEra Energy Resources subsidiary.
- [Official source PDF](https://www.oregon.gov/energy/facilities/Facilities%20library/2024-09-26-WTSAPP-SIGNED-Site-Certificate.pdf)
- Demo role: Primary solar and BESS requirements: notifications, preconstruction plans, wildfire updates, shared facilities.
- Coverage: Complete 41-page certificate.

### ODOE Determination on Wagon Trail Solar Amendment Determination Request: Battery Technology Change

- Project: Wagon Trail Solar Project.
- Issuer: Oregon Department of Energy (ODOE), Sarah Esterson.
- Date: November 22, 2024.
- Status: **Issued agency determination; appended applicant request and manufacturer materials have different status**.
- Ownership/holder: Wagon Trail Energy Center, LLC; letter addressed to NextEra representative; NextEra Energy Resources subsidiary.
- [Official source PDF](https://www.oregon.gov/energy/facilities/Facilities%20library/2024-11-22-WTS-ODOE-Determination-on-Wagon-Trail-Solar-ADR.pdf)
- Demo role: Change from some lithium-ion storage to zinc electrolyte technology; no amendment required, existing operational waste-plan obligations remain applicable.
- Coverage: Original pp1–7 only (letter and agency evaluation); original 52 pages archived.

### Amended Site Certificate for Sunstone Solar Project

- Project: Sunstone Solar Project.
- Issuer: Oregon EFSC.
- Date: Issued June 26, 2026; Council signature July 6 and holder July 7, visually verified p39.
- Status: **Final issued and signed amended site certificate**.
- Ownership/holder: Oregon Solar 1, LLC; execution prose also uses Oregon Solar I, LLC; Amazon subsidiary following transfer from Sunstone Solar, LLC/Pine Gate Renewables; not NextEra.
- [Official source PDF](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-060-26-SSPAMD1-Amended-Site-Certificate.pdf)
- Demo role: Separate large solar-plus-storage project; agricultural coordination, wildfire and waste plans, ownership-specific duties.
- Coverage: Complete 41-page certificate.

### Final Order on Request for Amendment to Transfer Sunstone Solar Project Site Certificate to New Owner

- Project: Sunstone Solar Project.
- Issuer: Oregon EFSC.
- Date: Issued June 26, 2026 (order p12).
- Status: **Final issued transfer approval**.
- Ownership/holder: Transfer from Sunstone Solar, LLC to Oregon Solar 1, LLC; Amazon subsidiary transferee; Pine Gate predecessor; not NextEra.
- [Official source PDF](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-06-26-SSPAMD1-Final-Order-on-AMD1.pdf)
- Demo role: Ownership amendment review without treating the transfer as a change to all facility requirements.
- Coverage: Original pp1–13 only; duplicate certificate attachment omitted because separately supplied; original 54 pages archived.

### Boardman to Hemingway Transmission Line Second Amended Site Certificate

- Project: Boardman to Hemingway Transmission Line.
- Issuer: Oregon EFSC.
- Date: Issued August 23, 2024; both signatures September 12, 2024, visually verified p74.
- Status: **Final issued and signed second amended certificate**.
- Ownership/holder: Idaho Power Company; Idaho Power certificate holder; not NextEra.
- [Official source PDF](https://www.oregon.gov/energy/facilities/Facilities%20library/2024-08-23-B2HAMD2-Attachment-1-Second-Amended-Site-Certificate.pdf)
- Demo role: Transmission example: geographic restrictions, fish passage work windows, construction rights and reporting.
- Coverage: Original pp1–81, including all certificate text/signatures and map reference guide; detailed mapsets pp82–454 omitted from execution.

### ODOE Determination on ADR 003 for Boardman to Hemingway Transmission Line

- Project: Boardman to Hemingway Transmission Line.
- Issuer: ODOE.
- Date: July 23, 2026.
- Status: **Issued agency determination with explicit applicable conditions**.
- Ownership/holder: Idaho Power Company; Idaho Power certificate holder; not NextEra.
- [Official source PDF](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-07-23-ODOE-Determination-on-ADR-003.pdf)
- Demo role: Maps changed roads and disturbance acreage into mitigation, restoration-estimate and road-guide requirements (p13).
- Coverage: Complete 13-page determination.

### Wagon Trail Solar Project: Receipt of Preliminary Request for Site Certificate Amendment 1

- Project: Wagon Trail Solar Project.
- Issuer: ODOE.
- Date: November 3, 2026.
- Status: **Informational public notice of pending request; not an issued amendment approval**.
- Ownership/holder: Wagon Trail Energy Center, LLC; NextEra Energy Resources subsidiary.
- [Official source PDF](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-11-03-WTSAMD1-Notice-of-Receipt-of-pRFA.pdf)
- Demo role: Negative control: requested three-way project split must not become approved obligations or three artificial result rows.
- Coverage: Complete 4-page public notice.

### Wagon Trail Solar II Site Certificate

- Project: Wagon Trail Solar II.
- Issuer: Oregon Energy Facility Siting Council; executed with Wagon Trail Energy Center, LLC.
- Date: Cover May 20, 2026; holder signature June 23; Council signature June 26 (verified visually on PDF p40). Web listing June 25 differs.
- Status: **Final issued, signed certificate**.
- Ownership/holder: Wagon Trail Energy Center, LLC; NextEra Energy Resources subsidiary.
- [Official source PDF](https://www.oregon.gov/energy/facilities/Facilities%20library/2026-06-26-Attachment-A-WTSII-Site-Certificate.pdf)
- Demo role: Primary new obligations source; separate project/permit group linked to the 2026 WREFIII split.
- Coverage: Complete 42-page signed certificate.

## Short presenter walkthrough

1. Open the final project/permit table. Show five separate project packages and their underlying documents.
2. Open Wagon Trail Solar: certificate p18 GEN-OE-01 includes 72-hour incident notification; p32 CON-WF-01 includes Department-required wildfire-plan updates within 14 days unless otherwise agreed based on good-faith effort. Keep triggers and exceptions.
3. Show its November 2026 public notice: requested future split is background for review, not an issued three-way amendment. Its actual construction date is source evidence; this workflow still does no deadline calculation.
4. Open Sunstone: certificate p27 PRE-WF-01 requires finalizing/submitting the construction wildfire plan for approval before construction or the applicable phase. Transfer order p12 identifies the new holder; an ownership change must not silently rewrite obligations.
5. Open B2H: certificate pp52–53 preserves waterbody-specific work windows, take/salvage permit prerequisites and advance biologist notification. ADR003 p13 explicitly links changed disturbance/roads to GEN-FW-04, OPR-FW-03, PRE-RT-01 and PRE-PS-02. Do not turn the “no amendment required” determination into “no obligations apply.”
6. Show the completed Project determination: result, summary, priority requirements, next action and source references. The full register and unresolved questions are available in the same project row. No review gate blocks the result.

## Scope and quality notes

- Complete originals were retained locally. The 99,865,423-byte B2H source exceeds the private repository's 95 MiB per-file limit and is excluded from Git; its official URL, hash, full text and 81-page demo excerpt are persisted. Other downloaded originals and bounded excerpts are included in the repo. Do not claim every original PDF is synced.
- Excerpts were made with pypdf. First/last rendered pages were byte-identical to the originals at the comparison resolution; covers and signed certificate pages were visually inspected. They preserve page appearance, but the original PDFs are needed for digital-signature verification.
- Source names/dates can conflict: Wagon Trail opening and execution page use different holder names; Sunstone uses both 1 and I in holder wording; keep these for review. Signature appearances were verified without certifying cryptographic validity.
- Sunstone documents retain the publisher's existing footer markings; their source is the publicly linked official government files.
- The B2H detailed mapsets are available in the full original, but not in this bounded execution. This is distinct from claiming maps do not exist.
- Candidate counts measure extracted items across documents, not unique current legal obligations or measured accuracy. No performance or time-saving benchmark has been run.
- Separate project packets are directly relevant to a permitting team's portfolio view. These non-NextEra examples illustrate transferable document patterns; they do not assert NextEra ownership or a customer commitment.

## Session record

Visible user clarification: “no but i want more relevants documents for different projects to make the demo more complete. right now it looks baron”. The response expands the existing Atlas workflow with four additional real projects. This task record covers this follow-up and execution decisions, not a complete conversation export. No source-system message or CRM change was made.

## Source-QA corrections during execution

Saved original AI values and exact cell edits in `multi-project-source-QA-corrections.json`. Applied demo-builder overrides, explicitly not specialist approval: (1) moved two certificate deadlines quoted by the informational Wagon Trail notice into exclusions; (2) grouped the dual-subject ODFW letter under its primary WREFIII amendment proceeding while retaining WTSII scope; (3) moved 15 quoted transfer/application-review rule entries in the Sunstone order into exclusions, retaining two PRE-RF-01 restatements for duplicate review. (4) normalized the Sunstone certificate grouping key so it joins its transfer order. Review gates remain mandatory. These examples show why unreviewed extraction is not a verified legal register.

## Earlier five-project checkpoint (superseded by automatic determinations)

All 13 source extractions and all five cross-document reasoning steps completed. The final table contains exactly five project rows and all 13 inputs: WREFIII 5, Wagon Trail Solar 3, Wagon Trail Solar II 1, Sunstone 2, and B2H 2. Every row is **reviewing / Unassigned** at the specialist gate, with no execution errors; workflow validation reports zero issues. Auto-run is off. The aggregate-only regroup was verified to preserve all source values, overrides, citations/job metadata and confidence fields.

Thirty unresolved questions remain for review. The 777 candidate items across documents are not 777 unique current duties: historical versions and restatements remain intentionally separate. No owner was assigned, due date calculated, obligation marked satisfied, review approved or approved register exported.

A final source check corrected two generated reasoning errors with auditable overrides: the Wagon Trail ADR is an issued agency determination, not wholly nonbinding; and B2H PDF p74 (printed p68) shows both signatures dated September 12, 2024. The source extraction's B2H date-evidence field omitted the holder date; the final review notes explicitly identify this extraction omission. Original generated wording and exact edits are preserved in `multi-project-reasoning-QA-corrections.json`. These are demo-builder QA corrections, not specialist legal approval. Freshly regenerated outputs still require review.

Saved artifacts: `multi-project-extraction-UNREVIEWED.json`, `multi-project-results-UNREVIEWED.json`, `multi-project-workflow-config.json`, both QA correction logs, and the `multi_project` section of `run-status.json`. The existing Studio/API pattern remains sufficient for extracting into an established tracker; Atlas adds the multi-document grouping, cross-document questions and explicit review gates demonstrated here.
