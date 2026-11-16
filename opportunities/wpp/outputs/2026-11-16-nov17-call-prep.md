# WPP call prep — November 17, 2026, 12:30–1:00 PM Eastern
Prepared November 16, 2026. Internal preparation, not customer-agreed criteria.

## The outcome to get
Leave with a mutually agreed evaluation charter: representative invoices paired with customer-corrected expected values, field applicability rules, scoring owner and thresholds, a first review date, and a defined path to the larger run and paid decision. Do not make this a defense of why only 262 invoices were processed.

## What is verified now
- Calendar has a confirmed 30-minute Microsoft Teams event organized by Tom Kelshaw for Nov 17 at 12:30 PM ET. Tom is Enterprise AI CoE Lead in his email signature. Search response did not expose attendee RSVPs.
- Hemant supplied **1,900+ invoices** on Nov 11, spanning formats/languages, and said he was seeking more markets. This differs from the earlier approximately 2,500 request and the 2,000+ email subject; do not blur the counts.
- Vinnie confirmed file access Nov 11. Hemant confirmed Ryan was granted access. Do not continue chasing initial access as an unresolved blocker.
- Hemant confirmed Nov 12 that the schema is the same and not every field applies to every invoice. Missing/inapplicable values must not automatically be scored as errors.
- Nov 16 internal discussion: Vinnie and Ryan discussed a 262-invoice evaluation/viewer. Ryan wants specific human-corrected ground truth for 20–50 invoices before a broad result claim. Vinnie agreed to clarify evaluation design first. This is **internal alignment, not customer agreement**. Actual output quality and complete-run status were not independently measured in this pass.
- Vinnie's Nov 16 recap says Tom prioritizes first-pass accuracy against Azure Content Understanding in Foundry, with latency secondary, and wants less correction/retraining as WPP expands markets. Treat this as seller recap of prior conversation.
- Nov 13 preserved forecast discussion records Vinnie confirming MSA review complete. Signature/execution, technical acceptance and funding remain unverified. Do not call legal review still pending or claim the MSA is signed.

## Suggested opening
“Tom, we have the invoice set and confirmed schema. Before treating a large output file as proof, I want to align on what a correct result means for your team. We can review the initial work, agree how to score it against your corrected data, and set the path to the broader test.”

Have Ryan confirm actual current run counts and demonstrable outputs before using a number aloud.

## 30-minute agenda
1. **0–5 minutes:** confirm the business decision, priority markets, and what would justify advancing.
2. **5–17:** agree evaluation design, applicable fields, customer ground truth and scoring.
3. **17–24:** inspect a small set of actual outputs and errors. Show source evidence, not a headline accuracy claim.
4. **24–30:** name owners, dates, pass criteria and commercial next step.

## Five questions that matter
1. “Which fields or errors prevent an invoice from moving through your workflow, and which are acceptable to send for review?”
2. “Can your team pair a representative first batch with the corrected expected values, including which fields are not applicable, and who will adjudicate disagreements?”
3. “For first-pass accuracy, are we measuring individual fields, complete invoices, or invoices that can move forward without correction? What threshold would make this a technical win?”
4. “How will Azure be compared: the same invoices, required fields, normalization rules and first-run versus tuned conditions?”
5. “If we demonstrate the agreed result, who signs off technically and financially, and what is the initial paid deployment scope and decision date?”

## Proposed evaluation structure, to agree rather than announce
- Start with Ryan's proposed **20–50 paired examples** to validate the scoring method. Select across priority markets, languages, layouts, line-item complexity and document boundaries; don't cherry-pick easy invoices.
- This first batch is for calibration and error taxonomy, **not proof of population-wide accuracy**. Agree a larger representative validation set after learning where risk sits.
- Define critical fields, normalization tolerance, invoice boundaries and applicable-field denominator. Distinguish absent, inapplicable, unreadable and incorrectly extracted values.
- Freeze first-run settings and score configuration/tuned runs separately.
- Score against customer-owned expected values, record disagreements and identify who resolves them.
- Agree when and why to run the full available corpus, and whether WPP wants a spreadsheet/JSON result alongside selected viewer examples. Viewer capacity is not the evaluation's business purpose.
- Show the actual correction/configuration workflow and residual customer effort. Do not imply guaranteed learning, no maintenance or 100% accuracy.
- Compare cost per accepted invoice and review effort after quality is established. No invented ROI, price, latency SLA or production integration claim.

## Objections and response
**“Why not all 1,900 already?”**
“We want the results to be credible and comparable rather than grading our own answers. Let's agree the reference values and scoring rules first, then confirm the scope and timing of the wider run.”
Do not dismiss volume as irrelevant or imply WPP agreed to a smaller evaluation.

**“Can you get to 100%?”**
Separate observed baseline, the error classes, configuration changes and review/exception handling. Do not promise an unmeasured result.

## Recommended next-step ask
“Can we leave with the person providing the paired ground truth, the fields and scoring rules, the review owner and date, and what decision follows if the result meets the bar?”

## Risks / watch-outs
- Customer investment in ground truth and sign-off is not yet established.
- Do not use the old September audit or self-graded viewer as a current certified accuracy result.
- Internal $150K / Most Likely / December 17 assumptions are not customer commitments; refresh CRM separately before forecasting.
- Tom's email signature lists OOO Nov 25–27, Dec 2–3 and Dec 18–31; confirm current availability before constructing a decision plan.
- Keep this scoped to the actual extraction/evaluation role; do not claim Reducto has implemented WPP's entire downstream Central Brain, matching or payment architecture.

## Sources and coverage
- [Nov 11–12 customer invoice/schema thread](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1c8595b5f4fe12), read in full Nov 16.
- [Nov 16 internal evaluation discussion](https://reductoai.slack.com/archives/D0C826PRVT8/p1794848259765989), plus surrounding DM messages 11:16–12:00 ET, read Nov 16.
- [Current account context](../CURRENT.md), [evaluation context](../EVALUATION_CONTEXT.md), and [Nov 13 forecast update](../sources/2026-11-13-forecast-chat-update.md).
- Google Calendar search for WPP Nov 16–19 verified event timing/organizer. No attendee RSVP assertion.
- No fresh direct Gong retrieval, live Studio inspection, workload execution, CRM update or customer outreach in this pass.
