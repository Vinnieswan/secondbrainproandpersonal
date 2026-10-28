# deck-review-and-claude-restructure-prompt

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a16508-5a1c-7195-b21b-e760dd8e0984`; message: `msg_01707b25eedd15d8016ada60c889348193bb8a1e8bb0c2f6ba`.
Event time: 2026-10-22T19:13:28.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

I reviewed **all six slides, their layouts, and their speaker notes**. The visual style is consistent and worth keeping. The main change is the meeting structure: **the deck should guide Revantage through defining its POC.**

The current deck still contains the hypothesis and proposed 95% target Melanie challenged. My earlier prompts contributed to that structure; her feedback calls for replacing those sections with an agenda and a discovery discussion. [Melanie’s feedback](https://notes.granola.ai/d/b693c68c-bb67-48da-8596-e3b094003cff)

**What needs to change in the current deck**

| Current slide | My assessment | Recommended change |
|---|---|---|
| **1. Title** | Clear and visually strong. However, it introduces accuracy, cost, and integration as the evaluation priorities before Revantage confirms them. | Keep the composition. Change the subtitle to **“Aligning on scope, success measures, and a proposed 14-day evaluation.”** |
| **2. Our hypothesis** | This is the clearest mismatch with Melanie’s feedback. It presents a broad interpretation of Revantage’s business, followed by three benefits they haven’t confirmed. | Replace it with **“Today’s agenda.”** Reuse the three numbered cards. Keep the strategic research in your preparation notes. |
| **3. Current → ideal state** | This contains the strongest customer context. The current-state column is grounded in discovery. The ideal-state column still contains our proposed outcomes. | Reframe as **“What we heard.”** Summarize the confirmed facts and explicitly invite corrections. Use the discussion to establish the business impact. |
| **4. How Reducto can help** | The pipeline and four capability descriptions are understandable, but together they spend too much time explaining the product for this meeting. The headline also wraps awkwardly. | Replace with **“Our proposed POC approach.”** Move the existing timeline here and retain a short support strip: hands-on engineering, schema optimization, and a shared Slack channel. |
| **5. Success criteria and timeline** | The timeline is useful. The proposed 95% target remains a seller-defined requirement, even with the “confirm together” label. The slide also combines too much information. | Move the timeline to slide 4. Make slide 5 **“Let’s define your evaluation,”** with questions Ryan leads. Remove the percentage target. |
| **6. Mutual deliverables** | The responsibilities are useful, but twelve deliverables don’t establish what happens immediately after this call. There are no named owners or deadlines. | Convert into **“Agreed next steps,”** with actions, owners, and due dates. Preserve the detailed deliverables in speaker notes. |

A few specific corrections also matter:

- **Replace “the agreed Databricks handoff.”** The slide 4 footer says the path is still to be agreed, while the body describes it as agreed. Use **“proposed Databricks handoff”** or **“downstream requirements to confirm.”**
- **Ask what the data will actually enable.** “Portfolio visibility” and “better evidence for decisions” are broad. Establish who uses the records, for which report or workflow, and what happens when the information is wrong or late.
- **Keep the trial duration proposed.** Day 0 is scoping; Day 1 starts the trial. Friday’s meeting should establish readiness and dates.
- **Shorten the headings and timeline descriptions.** Slide 5 is especially dense. Keep the explanations in speaker notes.
- **Fix two visible spacing errors on slide 6:** “Trial accessand” and “outputs,error.”
- **Retain the existing cream, plum, orange, and lavender palette.** The content changes can use the existing cards, table styles, and timeline.

The revised sequence should be:

**1. Title → 2. Agenda → 3. What we heard → 4. Proposed POC approach → 5. Define the evaluation → 6. Agreed next steps.**

Slides 1–4 should take about ten minutes. Slide 5 should drive the main conversation, with Ryan leading. Reserve roughly ten minutes to confirm actions and dates.

Paste this into Claude Design:

```text
Revise the existing Revantage × Reducto presentation to incorporate Melanie’s feedback.

SOURCE DECK
https://docs.google.com/presentation/d/10DO523Fl1lWW5Xz32gfy4PqBxao4DdGJRFOjPlvH1b4/edit

PRESERVE THE DESIGN

Keep the existing visual design system:
- Cream backgrounds.
- Plum panels and text.
- Orange and lavender accents.
- Existing typography, Reducto logo, footer treatment, cards, rules, and timeline styling.
- Existing 16:9 format.

Keep exactly six slides.

Reuse and repurpose existing components. Moving the existing timeline and changing the arrangement of content is allowed where necessary for the new sequence. Preserve the visual identity and color palette.

Shorten copy to fit at readable existing font sizes. Put supporting explanations in speaker notes. Keep text editable.

PURPOSE OF THIS REVISION

This is a POC planning and discovery meeting.

The presentation should:
1. Confirm what Revantage has told us.
2. Explain our proposed evaluation process.
3. Help Revantage define its own scope and success measures.
4. Establish concrete commitments to get started.

Replace the broad hypothesis presentation with a customer-centered discussion.

Remove the proposed 95% accuracy target. Do not introduce any replacement percentage, cost-saving promise, or predetermined success threshold.

FINAL SIX-SLIDE STRUCTURE

SLIDE 1 — REVANTAGE × REDUCTO

Keep the existing cover composition and branding.

Kicker:
UTILITY-BILL EXTRACTION POC

Title:
Revantage × Reducto

Subtitle:
Aligning on scope, success measures, and a proposed 14-day evaluation.

Keep the large “14” visual, but label it clearly:
Proposed day evaluation

Use the existing three supporting text positions for:
Confirm the scope
Define success together
Agree owners and next steps

Speaker notes:
Open with: “Today, we’d like to agree on what you want to prove, how we’ll test it, and what both teams need to get started.”

Today is the planning/scoping discussion. Confirm the actual trial start date together.

SLIDE 2 — TODAY’S AGENDA

Replace the entire hypothesis slide.

Headline:
Agree on a practical evaluation plan

Reuse the three numbered cards:

01 — Confirm your priorities
Recap what we heard and understand the business workflow.

02 — Shape the evaluation
Review the proposed POC structure, then define scope and success.

03 — Agree next steps
Confirm inputs, owners, dates, and the next meeting.

Use the existing prominent panel for this meeting objective:
Leave with a shared understanding of what we will test, how success will be judged, and what is needed to begin.

Speaker notes:
For the 45-minute meeting, allow approximately:
- 10 minutes for recap and proposed approach.
- 20 minutes for discovery and scoping.
- 10 minutes for next steps.
- 5 minutes of buffer.

SLIDE 3 — WHAT WE HEARD

Rework the current-state/ideal-state slide.

Headline:
Your current workflow and priorities

Present four concise facts:
- Utility bills include long documents, varied layouts, and Danish/Dutch examples.
- The current workflow uses Azure OpenAI and a separate LLM validation pass.
- The team wants to manage processing costs and avoid unnecessary extraction engineering.
- Databricks is a primary intended destination for the results.

Use a prominent existing callout area for:
What has changed, and which issue matters most for this evaluation?

Include a concise discussion prompt:
Who uses the extracted data, and what does it help them accomplish?

Speaker notes:
These points come from the September discovery conversation.

Bills can reach 80 pages. The second review pass is automated LLM-as-judge; human review was not established as part of the current workflow.

Edward’s estimate that at least 10% of results were unsatisfactory was unmeasured. Do not present it as a formal accuracy baseline.

Confirm:
- The precise utility-bill workflow in scope.
- Which team uses the output.
- Which report, process, or decision depends on it.
- What happens when the data is wrong, incomplete, or late.

Keep broader shared-services strategy as background. Ask Revantage to validate its relevance.

SLIDE 4 — OUR PROPOSED POC APPROACH

Replace the product-capabilities slide with the timeline currently on slide 5.

Headline:
A supported evaluation on your documents

Purpose statement:
Demonstrate whether Reducto can achieve the outcomes your team defines, using your files and agreed evaluation criteria.

Preserve the existing timeline styling. Use concise milestone copy:

Day 0 — Scope
Agree documents, outcomes, evaluation method, and owners.

Day 1 — Kickoff
Begin the trial with access and agreed inputs ready.

Days 2–6 — Build and optimize
Configure extraction and optimize the schema.

Day 7 — Check-in
Review results, feedback, gaps, and blockers.

Days 8–13 — Validate
Test the refined workflow against agreed evaluation files.

Day 14 — Readout
Review evidence and agree the next decision.

Keep Day 0 visibly outside the 14 trial days.

Include a short support strip using existing components:
Hands-on engineering · Schema optimization · Shared Slack channel

Discussion prompt:
Does this structure fit how your team wants to evaluate?

Speaker notes:
The duration is proposed. Confirm calendar dates and whether days are calendar or business days.

If Revantage needs longer, explore what additional work, dependencies, or availability require that time.

Scope any Databricks handoff and deployment work together. Do not describe the integration path as already agreed.

SLIDE 5 — LET’S DEFINE YOUR EVALUATION

Replace the current success-criteria cards with discovery-question groups.

Headline:
What will make this POC successful for you?

Use four concise groups in the existing card style:

1. Documents and scope
Which files, fields, languages, and difficult cases should we test?

2. Business outcome
Who will use the output, and what workflow or decision should improve?

3. Success and evaluation
Which two or three measurable outcomes matter? Who verifies the results?

4. Execution and constraints
Who runs the trial? What access, integration, and security requirements apply?

Speaker notes:
Ryan leads this discussion.

Use these follow-ups as needed:
- Which fields are business-critical?
- How do you define an acceptable result?
- What verified expected outputs or ground truth are available?
- Who resolves disputed results?
- What baseline can we compare against?
- Is the main priority quality, engineering effort, processing economics, or another outcome?
- Is live Databricks ingestion needed during the POC, or is an output review sufficient?
- What residency and retention requirements apply?
- What would happen next if the POC succeeds?

Capture answers. Do not fill in unconfirmed thresholds, owners, or requirements.

SLIDE 6 — AGREED NEXT STEPS

Replace the long two-column deliverables list with a concise action plan.

Headline:
Confirm owners, inputs, and dates

Use existing table or card styling to show:
Action | Owner | Due date

Suggested actions:
- Provide approved sample files and verified expected outputs.
- Confirm business evaluator, technical owner, and success measures.
- Confirm processing permissions and technical requirements.
- Configure trial access, support channel, and initial extraction pipeline.
- Schedule kickoff, Day 7 check-in, and Day 14 readout.

Use role placeholders such as “Revantage — name to confirm,” “Reducto — name to confirm,” and “Joint.”

Use “Agree during call” for dates. Do not invent commitments.

Retain a concise readiness callout:
Ready for Day 1: approved documents, agreed evaluation inputs, and an available Revantage evaluator.

Speaker notes:
Preserve the useful mutual deliverables from the existing slide:
- Revantage: representative documents, verified ground truth, field definitions, reference data, baseline information, evaluators, and timely feedback.
- Reducto: trial access, hands-on engineering, schema optimization, shared Slack channel, traceable outputs, evaluation evidence, and an agreed integration handoff.
- Final handoff: versioned optimized schema and documented remaining steps to production.

Close by confirming aloud:
“We’ll test these documents, for this business purpose, using these measures. These are the owners, dates, and next meeting.”

FINAL QUALITY CHECK

- Exactly six slides in the specified order.
- Existing design system and color palette preserved.
- No hypothesis slide.
- No imposed 95% or other numerical accuracy threshold.
- No unconfirmed integration described as agreed.
- Day 0 outside the trial; Day 1 is kickoff.
- Day 7 check-in and Day 14 readout retained.
- Schema optimization, hands-on engineering, and Slack support retained.
- Dedicated discovery slide for Ryan.
- Final slide includes actions, owners, and dates.
- Fix “Trial accessand” and “outputs,error” wherever retained.
- Keep slide text concise and move detail into speaker notes.

Apply these revisions to the existing deck.
```

