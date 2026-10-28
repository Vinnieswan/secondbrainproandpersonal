# claude-current-ideal-state-and-deliverables-prompt

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a16520-9a14-7287-8868-8e186894401d`; message: `msg_01707b25eedd15d8016ada669bc2ec8193ba47d3a7c7fd68e8`.
Event time: 2026-10-22T19:39:58.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

Paste this into Claude Design:

```text
Make targeted changes to slides 3 and 6 only.

Preserve the existing design system, colors, typography, branding, and overall visual style. Leave all other slides unchanged. Keep six slides total.

SLIDE 3 — RECAP: CURRENT STATE AND IDEAL STATE

Replace the current “What we heard” treatment with a brief recap of our discovery conversation, followed by a current-state versus ideal-state comparison.

Use the two-column comparison format from the original deck.

Title:
What we heard: current state and ideal state

Brief introduction:
We discussed utility-bill extraction across portfolio companies, the current Azure OpenAI workflow, and the effort required to deliver reliable downstream data.

Column headings:
CURRENT STATE — FROM OUR DISCUSSION
IDEAL STATE — TO CONFIRM TOGETHER

Use four aligned rows:

Row 1 — Extraction workflow
Current:
PDFs are converted to images, processed through Azure OpenAI, and checked by a separate LLM judge.
Ideal:
Reliable, schema-based extraction with less dependence on a separate validation pass.

Row 2 — Document complexity
Current:
Long utility bills, varied layouts, and Danish/Dutch documents create extraction challenges.
Ideal:
Consistent extraction of required fields across the agreed layouts and languages.

Row 3 — Engineering and cost
Current:
The team maintains extraction and evaluation logic while managing processing costs.
Ideal:
Less extraction maintenance, more capacity for integrations, and a predictable cost of delivering usable results.

Row 4 — Downstream use
Current:
Databricks is a primary intended destination for the extracted information.
Ideal:
Structured, traceable records that meet the requirements of the downstream workflow.

Bottom discussion prompt:
Is this still accurate, and which improvement matters most for this evaluation?

Keep this slide concise. The ideal-state column represents outcomes to validate with Revantage, not agreed commitments or proven results. Do not add accuracy percentages or savings claims.

Put supporting detail in speaker notes, including the need to confirm who uses the data and which business workflow it supports.

SLIDE 6 — RESTORE THE TWO MUTUAL-DELIVERABLE BOXES

Keep the useful content and intent of the current closing slide, but restore the original two-box format.

Title:
What each team brings to the evaluation

Use two balanced boxes with these exact headings:

Revantage Provides
Reducto Provides

REVANTAGE PROVIDES

- Approved documents: representative utility bills, including difficult and multilingual examples.
- Verified ground truth: expected outputs and field definitions.
- Evaluation owners: a technical owner and business/domain evaluator with time to review results.
- Workflow inputs: relevant property/meter identifiers and downstream requirements.
- Baseline information: current outputs, volumes, processing costs, and batch expectations.
- Approvals and feedback: required security permissions and timely participation in reviews.

REDUCTO PROVIDES

- Trial access and an agreed usage allowance.
- Hands-on engineering for pipeline configuration and troubleshooting.
- Schema optimization and a versioned final extraction schema.
- A shared Slack channel, named support contacts, and agreed support expectations.
- Traceable outputs, error analysis, and an evaluation scorecard.
- Support for the agreed downstream handoff and documented remaining steps to production.

Use short lead-ins and concise descriptions, matching the original deck’s visual treatment.

Retain a compact bottom callout:
Ready for Day 1: approved documents, verified ground truth, and an available Revantage evaluator.

Add a discreet qualification:
Proposed responsibilities — confirm owners and dates together.

Preserve any useful next-step actions, owner assignments, or dates already captured in the current version in speaker notes. Do not invent names, dates, or commitments.

FINAL CHECK

- Only slides 3 and 6 change.
- Slide 3 recaps the call through current-state and ideal-state columns.
- Slide 6 uses the original “Revantage Provides” and “Reducto Provides” boxes.
- Existing colors and visual identity remain unchanged.
- Keep text editable and readable; shorten copy instead of shrinking fonts.
```

