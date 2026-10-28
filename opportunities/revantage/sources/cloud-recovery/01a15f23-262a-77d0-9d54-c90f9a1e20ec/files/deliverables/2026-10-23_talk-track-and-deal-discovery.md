# talk-track-and-deal-discovery

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a169c3-04e7-74b7-aa66-91816b9ff066`; message: `msg_01707b25eedd15d8016adb967fbc388193891c3fcdec8407eb`.
Event time: 2026-10-23T17:15:51.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

I’ve read the uploaded version. **Use slide 3 to establish why they should change, slide 5 to define what would justify choosing Reducto, and slide 6 to agree how that decision happens.**

The biggest remaining unknown is **what a successful POC would lead to**: a production deployment, another evaluation, or an internal recommendation.

Here’s how I’d run the conversation.

**Slide 1 — Opening · 1 minute**

Say:

> “Edward, thanks for bringing everyone together. Today, I’d like us to agree on what you want this evaluation to prove, how we’ll measure it, and what both teams need to get started.”

Keep the opening brief. Describe the 14 days as a proposal.

**Slide 2 — Agenda · 1 minute**

Say:

> “I’ll briefly recap our previous conversation and explain the proposed approach. Then Ryan will help us work through your documents and evaluation requirements. We’ll leave time to agree on owners, dates, and what happens after the evaluation.”

This sets the expectation that most of the meeting will be a discussion.

**Slide 3 — Current state and ideal state · 8 minutes**

Say:

> “From our previous conversation, you’re processing utility bills through Azure OpenAI and using a separate LLM pass to check the results. Long documents, different layouts, and multiple languages add complexity. You’re also weighing the engineering effort and processing costs.
>
> “The right-hand column is our understanding of what better could look like. Which improvement would make the biggest difference to your team?”

**Pause here.** Their answer tells you which part of the slide matters.

Then connect that technical priority to a business consequence:

> “Can you walk me through who uses the extracted information and what they need it for?”

Follow their answer:

- If they mention **quality**, ask: “When a result is wrong or incomplete, what happens next?”
- If they mention **engineering effort**, ask: “What work is this taking your engineers away from?”
- If they mention **cost**, ask: “Which part of the current workflow is driving the cost concern?”

Then establish urgency:

> “What is making this worth evaluating now? Is there a particular portfolio company, reporting requirement, or project driving it?”

**What you need to uncover:** a specific workflow, its business owner, the consequence of the current problem, and any real deadline.

“Better data” is a starting point. Keep going until you understand what someone can accomplish with it.

**Slide 4 — Proposed POC approach · 5 minutes**

Say:

> “We propose a supported 14-day evaluation. We agree on scope and success measures before the trial begins. During the trial, we help configure the extraction and optimize the schema, check in at the midpoint, and review the evidence together at the end.”

You can summarize the timeline without reading every milestone.

Ask:

> “Does that structure fit how your team would want to evaluate this?”

If they need longer:

> “What additional work or dependencies would you need that time for?”

Then connect the evaluation to a decision:

> **“Assuming the evaluation succeeds, what would you want to happen next?”**

Let them describe the next step. It might be an initial production workflow, a paid pilot, broader testing, or stakeholder approval.

**What you need to uncover:** whether the trial supports an active buying decision, and what decision they expect to make on Day 14.

**Slide 5 — Define the evaluation · 20 minutes**

Hand over clearly:

> “Ryan, could you help us work through the documents, scoring, and technical requirements so we can make this practical for their team?”

Ryan can lead the technical discussion. You should listen for gaps in business value and buying intent.

| Part of the slide | Main question | What you need to establish |
|---|---|---|
| **Documents and scope** | “Which documents and fields would represent the first workflow you’d actually deploy?” | A bounded initial use case, representative files, difficult examples, and required languages. |
| **Business outcome** | “Who will use these results, and what should improve for them?” | A business owner and an observable benefit. |
| **Success and evaluation** | “What results would make you confident moving forward, and who will judge them?” | Two or three measurable outcomes, verified expected answers, and a named evaluator. |
| **Execution and constraints** | “How do you envision running the evaluation on your side?” | Available people, access, security requirements, output format, and integration scope. |

Your most important commercial question belongs here:

> **“What would make you choose Reducto over continuing with your Azure workflow or the Databricks options you were exploring?”**

This establishes the bar for changing their approach. They may say better accuracy alone is insufficient; deployment, cost, or reduced maintenance may also determine the decision.

If economics matters, ask:

> “Can we compare against your actual current costs, including the second pass and maintenance effort? Are there existing Azure commitments or discounts we need to account for?”

Before leaving this slide, summarize their answers:

> “So the evaluation needs to demonstrate **[outcome one]** and **[outcome two]**, on **[document set]**, with **[person/team]** accepting the results. Have I captured that correctly?”

**What you need to uncover:** the evidence that would change their decision, not just whether Reducto can extract fields.

**Slide 6 — Mutual deliverables · 10 minutes**

Use the two boxes to turn responsibilities into commitments.

Say:

> “On your side, the critical inputs are approved documents, verified expected results, and someone with time to evaluate. We’ll provide the engineering support, schema optimization, and support channel. Let’s put names and dates against those.”

Ask:

- “Who can provide the documents and expected outputs, and when?”
- “Who will own testing and give us feedback?”
- “What approvals are needed before we process the files?”
- “Who should attend the final review?”

Then clarify the buying path:

> **“Who would approve the spend for the first production workflow, and would that use an existing budget or require a new approval?”**

Follow with:

> “Assuming this works, when would you ideally want that workflow running? What security, procurement, and contracting steps would sit between the readout and going live?”

These questions help you build a timeline around their needs.

Close by confirming:

> “We’ve agreed to test **[scope]**, measure **[outcomes]**, and have **[evaluator]** review the results. **[Owner]** will send the inputs by **[date]**, and we’ll schedule kickoff, the midpoint check-in, and the final readout.”

Then ask:

> **“If we achieve the results we’ve agreed on, what else would you need before moving forward with the initial production deployment?”**

That answer reveals any remaining gap between technical success and a purchase.

By the end, aim to have five concrete things:

- A first production use case and business owner.
- Two or three success measures and a named evaluator.
- Documents, ground truth, and delivery dates.
- The budget approver and remaining purchasing steps.
- A final readout with the people needed to decide the next step.

