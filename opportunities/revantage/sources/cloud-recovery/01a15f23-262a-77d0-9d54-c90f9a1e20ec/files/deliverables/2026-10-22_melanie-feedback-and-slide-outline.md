# melanie-feedback-and-slide-outline

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a16500-4cdc-701c-8ab7-1f148b576678`; message: `msg_01707b25eedd15d8016ada5e61bf808193be8cdaa68afff487`.
Event time: 2026-10-22T19:04:41.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

**Melanie wants this to be a working session where you and Revantage agree on a POC.** The deck should help you confirm their problem, explain your process, and fill in the missing details together. [Her feedback](https://notes.granola.ai/d/b693c68c-bb67-48da-8596-e3b094003cff)

Her main concerns were:

- **Start with what Revantage actually told you.** Keep the broader research as background; validate your assumptions with them.
- **Explain what the POC will prove.** Connect the testing to how they will use the results and why that matters.
- **Let Revantage define success.** The 95%/98% accuracy targets I previously suggested came from us. She wants those numbers removed until Revantage explains its requirements.
- **Spend more time discussing than presenting.** Ryan should lead the technical scoping.
- **Finish with concrete commitments:** who sends what, by when, and when everyone meets again.

I’d translate that into these six slides. This is my recommended numbering based on her feedback.

**Slide 1 — Revantage × Reducto: POC Planning**

A simple title slide.

Say:

> “Today, we’d like to agree on what you want to prove, how we’ll test it, and what both teams need to get started.”

Call it a **proposed 14-day POC**. Revantage hasn’t agreed to that duration yet.

**Slide 2 — What we’ll cover today**

Three agenda items:

1. Confirm our understanding of your goals.
2. Walk through our proposed POC approach.
3. Agree on scope, success criteria, owners, and next steps.

For the 45-minute call, I’d allow roughly 10 minutes for the recap and proposal, 20 minutes for discovery, 10 minutes for next steps, and five minutes of buffer.

**Slide 3 — What we heard from you**

Keep this short and grounded in the previous conversation:

- Utility bills include long documents, varied layouts, and multiple languages.
- The current workflow uses Azure OpenAI with a separate LLM validation pass.
- The team wants to avoid unnecessary engineering work and manage processing costs.
- Databricks is a primary intended destination for the extracted information.

Then ask:

> “Is that still accurate? Which of these is most important for this evaluation?”

**This is where you establish the business impact.** Ask what the data will support, who uses it, and what happens when it is incomplete or incorrect. Melanie specifically pointed out that phrases such as “more usable data” don’t explain the business impact by themselves.

**Slide 4 — How we propose to run the POC**

Explain the process simply:

- **Day 0:** scope the evaluation and agree on success.
- **Day 1:** kickoff and trial access.
- **Days 2–6:** test documents and optimize the schema.
- **Day 7:** check-in on results and gaps.
- **Days 8–13:** refine and validate.
- **Day 14:** joint results review and next decision.

Include hands-on engineering, schema optimization, and support.

Say:

> “We propose this structure. Does it fit how your team wants to evaluate?”

If they need 30 days, explore what additional work or dependencies require that time.

**Slide 5 — Let’s define your evaluation**

This should be a discussion slide, with **Ryan leading**. Use a few question groups:

| Topic | What you need to establish |
|---|---|
| Documents | Which files, languages, layouts, and difficult examples are in scope? |
| Business outcome | What will the extracted data enable, and who will use it? |
| Success | Which two or three measurable results would make the POC successful? How will they judge correctness? |
| Execution | Who runs the tests, supplies ground truth, evaluates results, and handles integration or security requirements? |

Say:

> “Now that we’re aligned on the structure, Ryan will help us work through how this would function in your environment.”

Leave room for answers. The purpose is to discover their requirements.

**Slide 6 — Agreed next steps**

Make this a short action table that you confirm during the call:

| Action | Owner | Due date |
|---|---|---|
| Send approved documents and expected outputs | Revantage owner | Agree live |
| Confirm evaluators and success criteria | Joint owners | Agree live |
| Configure access, support channel, and initial pipeline | Reducto owner | Agree live |
| Schedule kickoff, check-in, and readout | Both teams | Agree live |

Close by reading back the agreement:

> “We’ll test these documents, for this business purpose, using these measures. These are the owners and dates.”

The biggest change to the existing deck is to **replace the hypothesis presentation with a confirmed understanding of their needs, followed by a discussion that defines the POC.** Your research helps you ask better questions; their answers determine the evaluation.

