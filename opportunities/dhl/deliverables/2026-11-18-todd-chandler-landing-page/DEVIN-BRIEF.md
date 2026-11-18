# Devin brief — Todd Chandler / DHL New Zealand customs preparation

## Clarified desired state — 30 seconds total review

The user confirms the intended scenario is Todd's stated desired state: **five minutes down to 30 seconds per clearance**. Todd explicitly said: “It'll be 30 seconds rather than five minutes.” The prior 4.5-minute interpretation was an assistant error and has been removed from active guidance; its audit history is retained separately.

At 75,000 clearances/year, review falls from 6,250 to 625 hours/year. This releases **5,625 broker hours/year** (468.75/month), a **90% reduction**, valued at **NZ$337,500/year** at Todd's NZ$60/hour estimate. Remaining review is 625 hours/year, valued at NZ$37,500. This is approximately 2.8 full-time role-equivalents at an illustrative 2,000 productive hours/year; it is capacity, not a headcount plan.

Using Todd's own rough euro conversion, released review capacity is approximately **€180,000/year**. If the separate **€80,000/year Manila processing cost** can be fully removed, combined gross annual opportunity is approximately **€260,000 before replacement costs**. Cash savings require avoidable spend; the capacity value becomes cash only where spending changes. The 30-second desired state remains unmeasured and must retain broker sign-off and required controls.

Prepared November 18, 2026. Create a private, personalized landing-page draft for Todd Chandler and the team evaluating customs document automation at DHL Global Forwarding New Zealand. This document is ready to paste into Devin. It requests a reviewable page draft; publishing and outreach remain separate actions.

## Page objective and central message

Help Todd make the business case for replacing manual customs data entry and reducing broker checking time while retaining accountable broker review.

Suggested headline: **Reduce customs preparation cost. Give broker time back.**

Suggested subheading: **A proposed document-to-review workflow for DHL New Zealand, built around your current volumes, CargoWise process and broker sign-off.**

Present two distinct value cards prominently:

- **€80,000/year processing cost to target:** Todd's approximate current Manila charge; subject to avoidability and replacement costs.
- **5,625 broker hours/year potentially released:** modeled if review falls from five minutes to Todd's 30-second aspiration across 75,000 annual clearances.

Below them, show **NZ$337,500/year modeled broker capacity value**. An optional combined card can show **approximately €260,000/year gross economic opportunity**, using Todd's rounded euro comparison. Its label and adjacent explanation must distinguish processing cost from labor capacity and state that delivery costs are excluded.

Use [SAVINGS.md](SAVINGS.md) for the detailed explanation and [SAVINGS-MODEL.json](SAVINGS-MODEL.json) for inputs, scenarios and formulas. This brief is self-contained for the business story; those files carry the auditable calculation detail.

## Call overview

Vinnie spoke with Todd on November 17, 2026 about customs document automation for DHL Global Forwarding in New Zealand. The meeting title mentions NZ and Fiji; the quantified workflow discussed was NZ customs preparation. Keep the model scoped to that workflow until Todd confirms geographic coverage.

Todd said the process is currently manual: the shared-service team in Manila reads shipment documents and keys data into **CargoWise**, then local customs brokers check and sign each entry. He said checking is necessary because the broker remains accountable. His concern is that offshore data entry still leaves substantial local checking work.

**Cost reduction is his first priority.** Greater consistency and accuracy matter because they could make checking faster and build trust. He did not give a measured error rate, correction rate or a quantified penalty/delay cost.

His desired sequence is explicit: first replace the shared-service entry work; then, as quality is demonstrated, shorten checking. He suggested review might eventually take 30 seconds rather than five minutes. The page should show this as an aspiration to validate.

Vinnie demonstrated document extraction and a tailored customs-preparation example that classifies documents, extracts fields, reconciles values, provides source/page references and creates a review report with preparation-ready, hold-for-evidence or reject outcomes. Treat this as a demonstration of a proposed workflow. A working production integration into DHL's CargoWise environment was not established.

Todd is comparing **iCAP**, DHL's group solution, with an unnamed NZ/Australia-specific alternative being trialed in Australia. His most important unanswered question was whether Reducto has a relevant implementation track record in customs document preparation. General document-processing customer logos do not answer that question.

Todd said he would check the project status with the colleagues evaluating the alternatives and have them speak with Vinnie. Vinnie offered information, relevant freight examples and a potential comparison/POC. Evaluator names, meeting date, approved POC, commercial terms and a buying commitment remain unconfirmed.

## Exact math to display

Inputs supplied by Todd:

| Input | Value |
|---|---:|
| Clearances/year | 75,000 |
| Manila cost/year | Approximately €80,000 |
| Current review | Approximately 5 minutes/clearance |
| Broker hourly value | Approximately NZ$60/hour |
| Future review aspiration | 30 seconds/clearance |

Current review: **75,000 × 5 ÷ 60 = 6,250 hours/year**; **6,250 × NZ$60 = NZ$375,000/year**.

At 30 seconds: **75,000 × 0.5 ÷ 60 = 625 hours/year**. Time released: **5,625 hours/year**, or **468.75 hours/month**, a **90% reduction in review time**. Released labor value: **NZ$337,500/year**. Approximately 2.8 FTE-equivalents assumes 2,000 productive hours/year; keep this optional and state the assumption.

Todd roughly equated the current NZ$375,000 review workload to €200,000. Using that comparison, the 90% review-time reduction releases approximately **€180,000 of labor capacity**. With full €80,000 processing cost removal, combined gross opportunity is approximately **€260,000/year**. Approximately €20,000 of annual review labor value remains at the 30-second target.

Keep NZD amounts explicit as “NZ$”; keep euro amounts explicit as “€”. The euro comparison is based on Todd's approximation, implying NZ$1.875/€1, and is not a live FX rate.

Include the full range:

| Modeled future average review | Hours released/year | Review-time reduction | Broker labor value released | Approx. combined gross annual value including full €80k processing removal |
|---|---:|---:|---:|---:|
| 3 minutes | 2,500 | 40% | NZ$150,000 | €160,000 |
| 2 minutes | 3,750 | 60% | NZ$225,000 | €200,000 |
| 1 minute | 5,000 | 80% | NZ$300,000 | €240,000 |
| 30 seconds, Todd's aspiration | 5,625 | 90% | NZ$337,500 | €260,000 |

## Page sequence and proposed copy

1. **Economics first.** Use the headline, clear value cards and an editable savings model.
2. **Your current process.** Diagram: shipment packet → Manila manual entry → CargoWise → broker checks every entry → broker sign-off. Add the five-minute baseline and €80,000 annual charge beside their respective steps.
3. **A proposed future process.** Diagram: receive packet → classify/extract → reconcile and flag missing or conflicting evidence → source-linked review report → broker correction/sign-off → validated CargoWise handoff. Mark the CargoWise connection as a proposed integration to confirm.
4. **Two-stage value path.** Stage 1 targets avoidable processing cost; stage 2 earns faster review through demonstrated quality. Say “validate the 30-second goal” rather than implying every packet will achieve it.
5. **Document example.** Show the invoice/packing/transport fields, discrepancies and page-level evidence leading to a preparation recommendation. Preserve the broker decision. Separate model waiting time from active human review time.
6. **How to compare fairly.** Propose testing the same representative packets across Reducto, iCAP and the local alternative. Compare usable-field accuracy, material missed errors, correction time, average review time including exceptions, cost per broker-ready entry, integration effort and total cost.
7. **Relevant experience.** Add only a verified, externally shareable customs/logistics reference with its exact workflow and supported outcomes. If no approved reference exists, leave this module out of the customer draft and keep an internal content placeholder. The internal November 18 research identifies leads, not approved public case studies.
8. **Next step.** CTA copy: **“Compare on your customs packets.”** Supporting copy: “Bring the team evaluating iCAP and the NZ/Australia alternative. Agree the sample, review controls and cost baseline, then compare results.” Use an undated, reviewable CTA with a configurable destination; there is no agreed next meeting.

## Calculator requirements

Show approximate customer inputs distinctly from editable scenario assumptions. Default volume to 75,000, current review to 5 minutes, hourly value to NZ$60 and Manila cost to €80,000. Provide selectable 3-, 2-, 1- and 0.5-minute scenarios, labeling 0.5 as Todd's aspiration.

Future review must represent the average of ordinary cases, exceptions, corrections and required QA. Include adjustable automation coverage and the removable share of Manila spend; do not assume partial coverage removes the full Manila charge.

Provide separate outputs for annual hours released, review-time reduction, labor capacity value, avoidable processing cost, net recurring cash savings and first-year cash savings. Default the share of review labor value converted into actual reduced spend to **0%** until finance validates a spending change. Retained capacity decreases by the same amount as cash realization increases.

Annual recurring delivery cost and one-time implementation/transition cost start **blank**, not zero. Keep final net-savings and payback outputs unavailable until the required cost inputs are completed. Show any hypothetical cost example as illustrative. No actual Reducto quote was discussed.

Formulas, with all cash calculations in EUR:

- Hours released = annual volume × automation coverage × (current review minutes − future average review minutes) ÷ 60.
- Review value released = hours released × hourly NZD value ÷ NZD-per-EUR assumption.
- Processing cost removed = €80,000 × independently validated removable fraction.
- Recurring cash savings = processing cost removed + (review value released × cash-realization fraction) − all-in recurring delivery cost.
- First-year cash savings at full-year run rate = recurring cash savings − one-time implementation/transition cost. A rollout-year forecast needs a separate explicit ramp.
- Retained capacity value = review value released × (1 − cash-realization fraction).
- Combined net recurring economic benefit = recurring cash savings + retained capacity value.

Use the source model's scenarios to check calculations. Maintain full internal precision and round only for display. Invalid inputs should not generate positive savings: volume and costs must be nonnegative, percentages must be 0–100%, future review exceeding the baseline must show a loss of time rather than silently clamping to a saving, and unknown delivery costs must remain visibly unknown.

## Content and evidence boundaries

The page is private account-specific material. Preserve the project's private access controls and keep drafts out of public indexing. No outreach or publication is requested by this brief.

Describe all modeled savings as estimates using Todd's approximate inputs, with actual results dependent on validated quality, removable spend and all-in costs. A shared-service allocation removed locally is not automatically group cash savings.

Broker sign-off stays in the workflow. Preparation approval does not mean government clearance, customs filing, payment or release. Avoid promises of zero errors, guaranteed compliance, no human intervention, fixed 3–4-minute processing, production CargoWise integration or automatic filing.

The DHL Supply Chain POC is a separate workstream. It can supply explicitly labeled contextual examples, but its budget, volume, evaluation or results do not validate Todd's workflow. No NZ baseline is extended to Fiji, Australia, GSC or all DHL.

Use approved example assets with accurate provenance. The existing authored NZ approval packet is fictional demonstration material; preserve that disclosure beside the example and in metadata. Preserve original document pages and existing metadata. Do not represent fictional/public example documents as DHL customer records. Internal source files contain account evidence and must not be bundled into a customer page.

No quantified savings from fines, demurrage, duties/GST, revenue growth, working capital or Manila labor hours are supported.

## Reviewable deliverable

Return a private page preview plus editable copy, calculator assumptions and working calculations. Keep source records, internal reference research, call recordings/transcripts, and internal qualification notes outside the customer bundle.

Before a customer share, verify that the primary cards distinguish potential processing cost removal from broker capacity, the 30-second scenario is labeled correctly, all net values deduct actual delivery costs, evidence links and any references are shareable, and the CTA has a real destination with no obsolete meeting time.

## Source handoff

Primary call: [Gong, November 17](https://us02-20917.app.gong.io/call?id=4724601423656866180). Economics at 18:49–20:01, phases/target at 20:22–20:49, reference question and evaluation context at 22:43–24:27.

Full available source text is preserved in the DHL account at `transcripts/meetings/gong/4724601423656866180.md` and `transcripts/meetings/circleback/2026-11-17-todd-chandler.md`. Circleback's offsets differ and correctly render CargoWise at 18:20.

All recommendations, calculator scenarios and proposed validation steps in this brief are seller proposals. They are not new customer commitments.
