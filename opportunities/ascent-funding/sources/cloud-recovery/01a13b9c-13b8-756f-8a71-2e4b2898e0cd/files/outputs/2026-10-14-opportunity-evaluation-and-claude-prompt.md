# Original opportunity evaluation and Claude design prompt

Recovered October 28, 2026 from this chat's visible October 14, 2026 response. Historical output; statements about “today” refer to October 14. The subsequent initiative-discovery correction qualifies the business-outcome claims. No new deck or customer agreement is implied.

**This is a strong operational fit, with a credible business sponsor and technical sponsor, but the purchase is still underqualified.** The next step should be an agreed evaluation that connects measurable results to a purchasing decision.

The key insight from the [previous calls](https://drive.google.com/file/d/1pRMhvEJaGLiSkTZsWcKhdrLUbvmBoFn4/view): **transcripts unlock the internal business case; income documents drive most of the operational value.** Ascent estimates 40,000–50,000 documents annually, reviews most manually, and faces significant seasonal volume. Chris Boynton owns the operational problem; Garrett Galley sponsors the technical evaluation.

The immediate risk is internal priority. In his [October 6 email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1131c210355541), Chris said another vendor had taken priority and Garrett was still completing InfoSec requirements. That does not establish that the vendor competes with Reducto. Your [next meeting is scheduled for today, October 14, at 4 p.m. ET](https://www.google.com/calendar/event?eid=Njd1NGlhdGNicWIzb2k5aWIxMXIzbDEwN3IgdmlubmllQHJlZHVjdG8uYWk&ctz=America/New_York).

The $27,000 opportunity value is an internal forecast, not an agreed price. Budget, final purchasing authority, measured ROI, and trial acceptance remain unconfirmed.

**What you need to uncover to move the deal forward:**

| Priority | Uncover | Question to ask |
|---|---|---|
| 1 | Remaining InfoSec requirements | “Which requirements remain open, who owns each, and when can we receive approval to test?” Confirm zero retention and permitted data use. |
| 2 | Priority and competing initiatives | “Is the other vendor addressing this workflow, or competing for the same internal resources? What would make this evaluation a priority?” |
| 3 | Approval path after success | “If we meet the agreed criteria, who approves the purchase, and what additional steps remain?” Identify the economic buyer, procurement process, and signatory. |
| 4 | Accuracy threshold | “Is 90% sufficient for this evaluation, or do you still expect 95%+? Which fields need stricter requirements?” The [September 24 proposal](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0d469741959502) used 95%+. |
| 5 | Approved scope and dataset | “Can we test representative transcripts and one high-volume income document type? How many authorized examples can you supply?” Garrett’s roughly 1,000-transcript suggestion was not a committed dataset. |
| 6 | Ground truth and reviewers | “Who will verify school, major, GPA, credit hours, and any income fields? How will we resolve ambiguous or missing values?” |
| 7 | Manual-review baseline | “How many minutes do reviewers currently spend per document, including corrections and exceptions?” Establish the baseline needed to demonstrate a 20% reduction. |
| 8 | Exception handling | “Which missing, uncertain, or inconsistent results require human review? What error and review rates are acceptable?” Separate measured accuracy from confidence scores. |
| 9 | Budget and economics | “What budget is available, and what savings justify the purchase?” Confirm actual page counts, processing mix, and current pricing; billing is per page. |
| 10 | Implementation and timing | “Who owns the API integration and output destination? When can reviewers participate, and what production date are we working toward?” Validate the previously discussed S3/Redshift direction. |

The most valuable commitment to secure is: **“If this trial meets the agreed scorecard, what specific approval step will you take next, and by when?”**

Below is a copy-ready Claude prompt. I’ve preserved your four-slide request by combining business outcomes with success criteria, and timeline with decisions and responsibilities.

```text
Create an editable, customer-facing, four-slide presentation for a proposed
Reducto evaluation with Ascent Funding.

Audience:
Chris Boynton, VP of Operations; Garrett Galley, CTO; and Ascent’s internal
decision-makers.

Purpose:
Align on the operational problem, desired business outcomes, measurable
success criteria, a two-week evaluation, and each company’s responsibilities.

Use the attached DHL slide as a visual reference only. Adapt its layout and
design to Reducto and Ascent Funding. Replace all DHL references.

DELIVERABLE AND DESIGN

Create exactly four slides in 16:9 format, ideally as an editable PowerPoint.
Include speaker notes with measurement details and discussion points.

Use the reference slide’s:
- White background and generous whitespace.
- Large, left-aligned black headlines.
- Small gray monospace section labels and slide numbers.
- Thin gray borders and dividers.
- Restrained deep-plum accents, with a small yellow accent inspired by
  the reference.
- Paired responsibility cards and a “To agree today” checkbox row.

Use a clean sans-serif font such as Inter or Helvetica.
Use approximately 36–44 pt headlines and 20–24 pt main body text.
Keep layouts readable and balanced. Put methodological detail in speaker notes.
Use typography, cards, and simple lines instead of decorative stock imagery.

Footer on slides 2–4:
“Reducto × Ascent Funding”
“Proposed evaluation · for discussion”
Slide number.

Use company names as text if official logos are unavailable.

CONTENT RULES

Present customer pain points as a recap of previous conversations.
Present outcomes, targets, scope, timeline, and responsibilities as proposed.
Use 90% accuracy and 20% less human review time as proposed trial targets.
Do not imply these results have already been achieved or approved by Ascent.
Do not invent customer quotes, savings figures, commitments, dates, or pricing.
All owners below are proposed responsibilities for confirmation.

SLIDE 1 — TITLE

Exact title:
“Reducto X Ascent Funding Evaluation Process”

Subtitle:
“A proposed two-week evaluation of extraction accuracy and human review effort”

Small supporting line:
“Academic transcripts first, with an agreed income-document workflow”

Design:
A spacious title slide with a strong left-aligned title, restrained plum accent,
and the two company names. No product screenshots or extra marketing claims.

SLIDE 2 — WHAT WE HEARD

Headline:
“What we heard”

Use four concise pain-point blocks:

1. Manual review limits capacity
“Underwriters manually review most incoming documents, with an estimated
40,000–50,000 documents processed annually.”

2. Seasonal demand magnifies the workload
“Work is heavily concentrated in August, putting pressure on reviewer capacity
and processing efficiency.”

3. Transcript variability has blocked confidence
“Different school formats, layouts, and missing information have made transcript
automation difficult to justify internally.”

4. Income documents offer the largest operational opportunity
“Pay stubs, W-2s, and bank statements represent the largest document category.
Review often confirms an income threshold without capturing all useful fields.”

Bottom takeaway:
“Prove transcript performance to build confidence; measure review savings in
an agreed high-volume workflow.”

Speaker notes:
- These points recap the August 12 and September 23 conversations.
- The annual volume is a buyer estimate.
- Chris said approximately 70% of work occurs in August.
- Many submissions arrive as phone photos or photos converted to PDFs.
- Transcript fields discussed: school, major, GPA, and credit hours.
- Bank statements may require deposit-type detail, beyond total deposits.
- Proposed scope: transcripts plus one agreed income-document type.
  Confirm permissions and reviewer capacity before committing the scope.

SLIDE 3 — BUSINESS OUTCOMES AND SUCCESS CRITERIA

Headline:
“Business outcomes and success criteria”

Small label:
“Proposed targets · to agree before testing”

Left side: three business outcomes

“Release underwriting capacity”
Reduce routine review effort and give reviewers more time for exceptions.

“Build confidence across document formats”
Demonstrate reliable extraction on representative, previously unseen documents.

“Support a defensible investment decision”
Use measured performance and review effort to inform the business case.

Right side: three prominent success-criteria cards

Card 1:
“≥90%”
“Extraction accuracy”
“Measured against Ascent-approved ground truth on agreed fields.”

Card 2:
“≥20%”
“Less human review time”
“Compared with the current process on a matched document mix.”

Card 3:
“Agreed ground truth”
“Ascent-verified answers”
“Verified labels, clear scoring rules, and a reserved final evaluation set.”

Small supporting line:
“Missing, uncertain, or inconsistent outputs follow an agreed human-review path.”

Speaker notes:
- Accuracy means measured field correctness, not a model confidence score.
- Agree the fields, scoring denominator, normalization rules, and treatment
  of missing or ambiguous source values before testing.
- Report accuracy by field and document type as well as overall.
- Count unresolved extraction misses when an answer is present in the source.
- Report correct identification of absent source values separately.
- Ascent reviewers verify ground-truth labels and adjudicate disagreements.
- Separate configuration examples from the reserved final evaluation set.
- Define review-time reduction as:
  (baseline reviewer minutes − assisted reviewer minutes)
  ÷ baseline reviewer minutes.
- Include recurring exception handling, corrections, quality checks, and
  handoff effort in assisted review time.
- Report transcript and income-document results separately; do not extrapolate
  transcript performance to untested document types.
- Earlier discussions proposed 95%+ accuracy. Confirm whether the proposed
  90% trial target is acceptable and whether critical fields need stricter rules.

SLIDE 4 — TWO-WEEK TIMELINE, DECISIONS AND RESPONSIBILITIES

Headline:
“Two-week evaluation: decisions and responsibilities”

Use three zones: a timeline across the top, two responsibility cards in the
middle, and a compact agreement checklist at the bottom.

TOP: TWO-WEEK TIMELINE

Show ten business days across two weeks, with a clearly emphasized checkpoint
at the end of week one.

Day 1 — Kickoff
“Confirm scope, scorecard, data, owners, and review-time baseline.”

Days 2–4 — Configure and test
“Configure extraction; run initial samples; review errors and workflow effort.”

Day 5 — Midpoint checkpoint
“Review preliminary accuracy, exceptions, and time savings; agree adjustments.”

Days 6–9 — Validate
“Finalize configuration and evaluate the reserved dataset and assisted workflow.”

Day 10 — Joint readout and decision
“Review results, business case, remaining gaps, and the next approval step.”

Small timeline note:
“Trial begins once data permissions, access, and reviewers are ready.”

MIDDLE: PAIRED RESPONSIBILITY CARDS

Follow the attached DHL slide’s two-card layout:
thin border, colored top rule, company name, “Proposed” label,
and three rows separated by light-gray rules.

LEFT CARD — ASCENT FUNDING
Proposed owners: Chris Boynton and Garrett Galley

Row 1:
“Confirm scope, business owner, and data permissions.”

Row 2:
“Supply representative documents, verified ground truth, and reviewers.”

Row 3:
“Validate results and own the internal approval path.”

RIGHT CARD — REDUCTO
Proposed owners: Vinnie Vaswani and Josh Rosenblum

Row 1:
“Confirm trial access, configuration, and support.”

Row 2:
“Configure extraction, scoring, and exception handling with Ascent.”

Row 3:
“Support testing and prepare the joint results readout.”

BOTTOM: TO AGREE TODAY

Use outlined checkboxes:
“Scope”
“Targets”
“Data permissions”
“Owners”
“Start date”
“Results-review date”

Speaker notes:
- Chris is the proposed business evaluation owner.
- Garrett is the proposed technical owner.
- Ascent should name its reviewers and the final purchasing approver.
- Vinnie coordinates the evaluation and commercial next steps.
- Josh supports configuration and technical validation.
- Confirm the remaining InfoSec requirements before starting the trial.
- At the midpoint, review progress against the scorecard and decide whether
  adjustments are feasible within the remaining week.
- At the final readout, agree whether to advance to purchase/implementation,
  address a specific remaining gap, or stop the evaluation.
- Capture the decision owner, next action, and due date.

FINAL QUALITY CHECK

Ensure the deck has exactly four slides and every requested section is included.
Maintain readable font sizes; move detail into speaker notes.
Use the DHL reference’s responsibility-card structure on slide 4.
Keep all performance targets and ownership assignments visibly proposed.
Make the narrative flow:
customer pain → business outcomes → measurable proof → execution and decision.
```
