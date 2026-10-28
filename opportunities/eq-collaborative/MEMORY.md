# EQ Collaborative opportunity memory

Last synthesized: 2026-10-27 (America/New_York)

## Current state

- Canonical account name: **Equilibrium Collaborative**. Common aliases are EQ Collaborative and EQ Collab; “EQL Collaborative” appears in internal Solutions requests and is likely a typo.
- Domain: `eqcollab.org`. Boutique consulting firm, founded 2022, 11–50 employees, based in South Lake Tahoe, California.
- Opportunity (Attio snapshot retrieved 2026-08-27; not revalidated in the 2026-10-27 email review): **EQ Collab- Partnership Land**; inbound/form sourced; stage **1. Discovery**; forecast **Best Case**; value and incremental ARR **$250,000**; annual term; target close **2026-11-14**.
- Deal owner: Vinnie Vaswani. Solutions owner: Joseph Hartono.
- Status as of the 2026-10-27 Gmail review: Mai-Ling's latest customer email found is 2026-09-09, asking to reconnect in early October because an update was unlikely before late September or early October. On 2026-09-03 she had said EQ was still aligning next steps with its funder. Vinnie asked about year-end timing on 2026-09-10 and followed up on 2026-10-07 and 2026-10-26; no later customer reply was found in the targeted Gmail search. The current scope, timing, and whether Reducto remains under consideration are unconfirmed; the delay does not establish that document processing has been abandoned. See the dated Gmail links in `memory/SOURCES.md`.
- In the 2026-08-27 Attio snapshot, `next_steps` said “06/29- First Meeting” and the last-interaction timestamp stopped at 2026-08-05. Those values were stale even then; newer email activity now extends through 2026-10-26. CRM was not refreshed in the 2026-10-27 review.

## Opportunity in one paragraph

EQ was hired by an unnamed Bay Area philanthropic organization to evaluate technology that reduces the administrative burden created by H.R. 1 work-reporting and eligibility requirements for Medi-Cal/Medicaid and CalFresh/SNAP. The intended path is a pilot with one California county, funded through the philanthropic client, with potential expansion across counties if the pilot succeeds. Caseworkers currently receive heterogeneous, unsorted document clusters and manually read, calculate, and key values into CalSAWS. Reducto's strongest fit is a workflow that classifies the documents, extracts auditable fields, reconciles and aggregates across documents, calculates eligibility-related totals, and routes uncertain cases to human review. A direct CalSAWS integration is not currently available; clean structured output and possibly a browser/RPA layer are the practical paths.

## Buying structure and stakeholders

The commercial chain is not fully resolved: **EQ evaluates → philanthropic organization funds → county pilots/deploys and may hold the contract**. The final signer, payer, procurement owner, county, and philanthropic client have not been named.

### EQ Collaborative

- **Mai-Ling Garcia** (`mai-ling@eqcollab.org`): lead researcher and designer; primary coordinator for evaluation questions, pricing, pilot timing, and next steps.
- **Joy Bonaguro** (`joy@eqcollab.org`): oversees the project; strongest product-vision and operational voice. Articulated the three target workflows, county constraints, CalSAWS end state, security needs, and reference requirements.
- **Julia Dalzell** (`julia@eqcollab.org`): originated the inbound request, coordinated the first meeting, supplied the sample package, and gave the initial 300K–1M volume estimate.
- **Marwa Muhammad** (`marwa@eqcollab.org`): copied on the evaluation thread from July onward; exact role was not found.
- An unnamed colleague was performing technical and security review.

### Reducto

- **Vinnie Vaswani**: account executive and deal owner; manages follow-up, pricing, and pilot framing.
- **Joseph Hartono**: solutions engineer; built and corrected extraction pipelines and supported technical answers.
- **Adit Abraham**: CEO/co-founder; led the 2026-07-01 Workflows demo.
- **Elliot Goldwater**: internal leadership visibility/support.

## Business problem

- Current process is effectively manual. County staff view scanned documents, read them line by line, perform calculations, and enter results into CalSAWS.
- The scanning layer is not consistently machine-readable; it largely turns paper into an image on screen.
- Applicants submit mixed, unsorted packets, not clean batches by document type.
- Inputs include noisy scans, phone photos, faxes, handwriting, checkboxes, tables, and identity documents.
- Work is not limited to extraction: caseworkers reconcile names, employers, dates, reporting periods, and hours across documents, then compute derived values such as monthly income or total hours.
- The outcome EQ cares about is fewer eligible people losing benefits because administrative capacity cannot keep up.

## Three target workflows

1. **Caseworker workflow:** process one applicant's mixed document packet, calculate values, make an eligibility determination, and file the result.
2. **Applicant-facing workflow:** validate documents at submission and provide immediate feedback for blurry, wrong, incomplete, expired, or otherwise unusable uploads.
3. **County batch workflow:** process high-volume daily intake with classification, tagging, routing, and possible case lookup.

Joy's ideal end state is classification + extraction + derived calculations + human review + a browser plug-in/RPA layer that populates CalSAWS. Replacing CalSAWS or relying on an accessible backend API is not currently realistic.

## Documents and required data

Core source types mentioned across the form, meetings, demo, and test:

- Pay stubs and proof of income
- Employer or informal-income letters
- Timesheets and work/community-engagement hour logs
- Training enrollment/completion records
- Medical or disability exemption documentation
- Identity documents, passports, and Social Security cards
- Mixed applicant packets containing several of the above

Priority data includes names, employers/income sources, dates, hours worked, volunteer/training hours, compensation, reporting periods, pay frequency, pay-period amount, pay-period month, and verification status. The test schema rolls these into source-level monthly income, person-level monthly income, and household monthly income with `canCalculateMonthlyIncome` flags. See `memory/ARTIFACTS.md` for the exact schema shape.

## Evaluation and decision criteria

- Accuracy on EQ/county hard cases, not generic “98% accuracy” claims
- Robustness to new layouts, handwriting, noisy scans, nested tables, photos, faxes, and checkboxes
- Correct classification, extraction, cross-document reconciliation, and derived calculations
- Field-level confidence, citations, mismatch detection, exception handling, and human review
- Correction history/auditability and role-based permissions
- Data ownership, deletion/return on exit, ZDR/DPA options, incident response, HIPAA/BAA, and security documentation
- Section 508 / WCAG 2.1 AA evidence, ideally a VPAT or ACR
- Automatic or configurable checks for blurry, unreadable, expired, duplicate, or missing-page documents
- Plug-and-play adoption with low training/configuration burden
- Relevant batch-processing, applicant-submission, and public-sector references
- Representative single-county pricing and a separately scoped pilot

## Competitive position

- EQ is running or planning a bake-off involving at least two other providers.
- **Promise**: verticalized/modular solution combining IDP with verification against legal criteria.
- **Emmy**: described as an open-source federal-government-oriented tool, less robust and more database-driven than document-native. One Granola summary rendered this as “ME”; Circleback and transcript context support “Emmy.”
- Reducto's edge: difficult-document fidelity, zero-shot handling of heterogeneous layouts, source citations, confidence scoring, cross-document aggregation, and flexible orchestration.
- Reducto's risk: flexibility can imply more setup than a pre-built benefits product. Applicant-facing validation and CalSAWS auto-fill are not complete out-of-the-box stories.

## Work completed

- 2026-06-29 discovery and Studio demo.
- 2026-07-01 tailored Workflows demo covering classification, extraction, aggregation, formulas, conditional routing, and human review.
- Initial mock workflow handled seven classes: pay stub, timesheet, volunteer-hour log, medical note, identity document, passport, and Social Security card.
- Demo grouped by applicant, calculated 181.25 total hours and average weekly hours, and routed cases below 20 hours/week to manual review.
- EQ supplied a five-document sample package and an income-extraction JSON schema on 2026-07-07.
- Reducto returned per-document JSON outputs, a consolidated applicant/household result, and a live workflow on 2026-07-09.
- Per-document outputs included confidence and source citations. Pay stubs were treated as clean; the informal-income letter and specimen identity document were flagged for review.
- Security/product questions, representative pricing, public-sector reference, benchmark, and a two-week free-pilot structure were sent during July and early August.

## Commercials communicated on 2026-07-13

These were customer-facing July figures and must be revalidated before reuse:

- Usage-based credits plus a standard **$25,000 annual platform fee**.
- Growth-plan rate cited: **$0.0175 per credit**.
- Parse: 1 credit/page standard, 2 complex, 2–4 agentic.
- Extract: 2 credits/page.
- Deep Extract: 4 credits/page + 0.1/field, minimum 30 credits/document.
- Split: 2 credits/page.
- Classify: 0.5 credit/page of context; first five pages by default = 2.5 credits/classification.
- At an assumed 300,000 pages/month using simple parse + extract: 900,000 credits/month, approximately **$15,750/month**, plus the annual platform fee.
- Pilot offer: free platform access for about two weeks, contingent on a mutual testing plan, agreed KPIs, and success criteria.

## Pilot structure already proposed

- Goal: run a representative mixed packet and return a single caseworker-ready result with income sources, monthly totals, and uncertain items routed for review.
- Week 1: align scope, document types, ground truth, KPIs, and stand up the workflow.
- Week 2: run a representative set and jointly review outcomes.
- Suggested success metrics: extraction accuracy on hard documents; correct monthly-income calculation versus manual ground truth; and percentage auto-processed versus sent to review.
- Needed from EQ/county: representative real or realistic documents and a 30-minute planning session.

## Product/compliance claims already sent — reverify before reuse

- Per-user roles and internal access logging were described; no customer self-service log of every read/write was available.
- County data ownership, contractual deletion/return, API deletion, and optional ZDR under a DPA were described.
- Cross-document mismatch checks and review routing were described as configurable in Workflows.
- Correction history was described as tracking old/new value, actor, and timestamp.
- No disclosed customer-data access incident in the prior five years was stated; notification was described as without undue delay and no later than 60 days.
- No published VPAT/ACR was available. Reducto said it could discuss specific accessibility requirements.
- Blurry/duplicate/expired checks were not described as automatic out-of-the-box features; expiration and missing-page checks could be configured as workflow validation rules.
- Government exposure was described as indirect through prime contractors rather than direct agency sales; Scale AI was the main public-sector reference shared.

## Open questions and risks

1. What does “refining scope with our funder” mean in practice: pilot use case, county/volume, funding/timing, or the previously mentioned area requiring deeper review?
2. Did EQ actually shortlist Reducto, and what is the revised decision timeline?
3. Which foundation, county, signer, payer, procurement path, and security reviewer are involved?
4. Is the 300K–1M estimate **pages or documents**, and is it one county or statewide? The inbound form says pages; some meeting/internal notes say documents and vary on scope.
5. What is the true pilot volume and representative document mix?
6. What are the bake-off scorecard, ground truth, competing vendor scope, and weighting of applicant-facing features?
7. Is a VPAT/ACR or stronger accessibility evidence a gate?
8. Are the security, audit-log, deletion, incident-notification, HIPAA/BAA, and government-reference claims still accurate and approved for external use?
9. Who owns the browser/RPA integration to CalSAWS, and is it part of the pilot or a later phase?
10. Have the July 1 action items (FOIA portal, case studies, security package, contractor-name clearance) all been fulfilled? The meeting systems still show them pending even though some related materials were later emailed.

## Recommended immediate move

Allow a few business days for a response to the 2026-10-26 email, then ask briefly whether the document-processing pilot is still moving forward or whether Reducto should pause follow-up. Acknowledge the funder alignment she last described; avoid treating delay as proof that she has given up. This is a suggested approach, not a customer commitment. On 2026-10-27 Vinnie requested feedback on a proposed reply; a matching Gmail draft was present, but no reply was sent or draft changed during the review.

Supporting detail: [timeline](memory/TIMELINE.md), [artifacts](memory/ARTIFACTS.md), [source index](memory/SOURCES.md).
