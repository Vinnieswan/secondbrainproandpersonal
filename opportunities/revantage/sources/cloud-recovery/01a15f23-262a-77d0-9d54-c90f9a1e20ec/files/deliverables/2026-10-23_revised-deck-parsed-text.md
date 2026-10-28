# Revised six-slide deck — parsed text

Provider: user-uploaded Reducto parse output
Source job ID: `e1b74fd8-47ed-4a2b-9bdf-90d7710a7c56`
Original upload: `sediment://file_0000000082ac81f596d588d394faf296`
Coverage: extracted document text, not a meeting transcript or native editable presentation. Parse artifacts retained.

reducto

## UTILITY-BILL EXTRACTION POC

# Revantage × Reducto

Aligning on scope, success measures, and a proposed 14-day
evaluation.

Prepared for Edward and the Revantage team · October 2026

Proprietary & Confidential | 1

14

Proposed day evaluation

Confirm the scope

Define success together

Agree owners and next steps

TODAY’S AGENDA

# Agree on a practical evaluation plan

- 01 Confirm your priorities.Recap what we heard and understand the business workflow.

- 02 Shape the evaluation.Review the proposed POC structure, then define scope and success.

- 03 Agree next steps.Confirm inputs, owners, dates, and the next meeting.

## MEETING OBJECTIVE

Leave with a shared understanding of what we will test , how success will be judged, and what is
needed to begin.

45-minute planning and discovery session

Proprietary & Confidential | 2

WHAT WE HEARD

# What we heard: current state and ideal state

We discussed utility-bill extraction across portfolio companies, the current Azure OpenAI workflow, and the effort required to
deliver reliable downstream data.

<table><tr><th>CURRENT STATE — FROM OUR DISCUSSION</th><th>IDEAL STATE — TO CONFIRM TOGETHER</th></tr><tr><td>EXTRACTION WORKFLOW
PDFs are converted to images, processed through Azure
OpenAI, and checked by a separate LLM judge.</td><td>→ Reliable, schema-based extraction with less dependence on a
separate validation pass.</td></tr><tr><td>DOCUMENT COMPLEXITY
Long utility bills, varied layouts, and Danish/Dutch documents
create extraction challenges.</td><td>→ Consistent extraction of required fields across the agreed layouts
and languages.</td></tr><tr><td>ENGINEERING AND COST
The team maintains extraction and evaluation logic while
managing processing costs.</td><td>→ Less extraction maintenance, more capacity for integrations, and a
predictable cost of delivering usable results.</td></tr><tr><td>DOWNSTREAM USE
Databricks is a primary intended destination for the extracted
information.</td><td>→ Structured, traceable records that meet the requirements of the
downstream workflow.</td></tr></table>

## DISCUSS Is this still accurate, and which improvement matters most for this evaluation?

Source: discovery call, Sept 2026 · ideal state is to validate, not an agreed commitment

Proprietary & Confidential | 3

OUR PROPOSED POC APPROACH

# A supported evaluation on your documents

Proposed — confirm together on Day 0

Demonstrate whether Reducto can achieve the outcomes your team defines, using your files and agreed
evaluation criteria.

## OUTSIDE TRIAL

Day 0
Scope
Agree documents,
outcomes, evaluation
method, and owners.

## 14 TRIAL DAYS · PROPOSED

Day 1
Kickoff
Begin the trial with
access and agreed
inputs ready.

Days 2–6
Build and optimize
Configure extraction and
optimize the schema.

Day 7
Check-in
Review results,
feedback, gaps, and
blockers.

Days 8–13
Validate
Test the refined
workflow against agreed
evaluation files.

Day 14
Readout
Review evidence and
agree the next decision.

## REDUCTO SUPPORT

Hands-on engineering ·
Schema optimization ·
Shared Slack channel

## DISCUSS

Does this structure fit how your team wants to evaluate?

Relative days · calendar dates and day counting confirmed during scoping

Proprietary & Confidential | 4

LET’S DEFINE YOUR EVALUATION

# What will make this POC successful for
you?

Discovery — your answers set the scorecard

## 01 · DOCUMENTS AND SCOPE

Which files, fields, languages, and difficult cases
should we test?

## 02 · BUSINESS OUTCOME

Who will use the output, and what workflow or
decision should improve?

## 03 · SUCCESS AND EVALUATION

Which two or three measurable outcomes matter?
Who verifies the results?

## 04 · EXECUTION AND CONSTRAINTS

Who runs the trial? What access, integration, and
security requirements apply?

No thresholds, owners, or requirements are pre-set — we capture yours during this discussion

Proprietary & Confidential | 5

MUTUAL DELIVERABLES

# What each team brings to the
evaluation

## REVANTAGE PROVIDES

Approved documents: representative utility bills, including difficult
and multilingual examples.

Verified ground truth:expected outputs and field definitions.

Evaluation owners: a technical owner and business/domain
evaluator with time to review results.

Workflow inputs: relevant property/meter identifiers and
downstream requirements.

Baseline information: current outputs, volumes, processing costs,
and batch expectations.

Approvals and feedback: required security permissions and timely
participation in reviews.

## Proposed responsibilities — confirm owners and dates together

## REDUCTO PROVIDES

Trial accessand an agreed usage allowance.

Hands-on engineering for pipeline configuration and
troubleshooting.

Schema optimizationand a versioned final extraction schema.

A shared Slack channel, named support contacts, and agreed
support expectations.

Traceable outputs,error analysis, and an evaluation scorecard.

Support for the agreed downstream handoff and documented
remaining steps to production.

## Ready for Day

Approved documents, verified ground truth, and an available Revantage evaluator.

Proposed responsibilities · owners and dates to be agreed on the call

Proprietary & Confidential | 6
