# Archived deliverable — deal-closing questions

Original: chat final answer, 2026-10-16; no original filesystem path. Recovered verbatim from visible app history on 2026-10-28. Recommendations, not customer commitments.

**Use this meeting to agree what would make Wiley buy, who needs to approve it, and the next decision date.** The parsed examples give you a concrete way to ask those questions.

From the [discovery notes](https://circleback.ai/meetings/jPTjv7CArnwu28coGUARf), Wiley’s priorities are multi-page tables, equations, and chemical compounds. Accuracy comes first; batch processing is acceptable. The remaining gaps are measurable acceptance criteria, actual processing scope, budget, buying authority, and timing.

I’d ask these in order:

1. **Validate the output against his actual workflow.**  
   “Looking at these examples, would you ingest this output into your agents today? What would still need correcting?”  
   Follow with: “For equations and chemical compounds, what representation does your downstream system require?”

2. **Find out whether these examples prove enough.**  
   “How representative are these of the documents you’re currently holding back? Which other failure cases would we need to demonstrate before you could recommend moving forward?”

3. **Define a finite evaluation.**  
   “Can we agree on a representative test set, expected outputs, and pass/fail criteria? Who at Wiley would validate the results?”  
   Separate requirements for tables, equations, and chemistry so an overall accuracy score doesn’t hide a critical failure.

4. **Connect technical success to a purchase.**  
   **“If we meet those criteria at an acceptable price, what else would prevent Wiley from moving forward?”**  
   This is the most important question. Let him answer before suggesting possible blockers.

5. **Identify the sponsor and decision maker.**  
   “Who owns the business outcome for this initiative, and who approves the spend? Could we bring them into the evaluation readout so we’re testing against their requirements too?”

6. **Confirm the scope you should price.**  
   “Would Reducto process the entire corpus or just the difficult documents your current pipeline can’t handle? What are the initial backlog and ongoing monthly volumes, in pages?”  
   The earlier estimate was roughly **10 million pages/month**, but the addressable subset and initial-ingestion units remain unclear.

7. **Establish the commercial threshold.**  
   “What cost-benefit case would make outsourcing this preferable to improving the in-house pipeline? Is there an allocated budget, or would the evaluation support a funding request?”  
   Wiley previously requested a tailored estimate; use the volume discussion to make that deliverable concrete.

8. **Get the deadline and approval path.**  
   “What launch or leadership milestone is driving this? Working backward, when do you need a vendor decision—and what security, legal, procurement, or integration steps must happen first?”  
   Also clarify: “Is the urgent PoC you mentioned related to this evaluation?”

**Close with a specific agreement:**

> “Based on today, the remaining gaps are [X and Y]. Can we agree on the test set and acceptance criteria, name the Wiley reviewer, and book a decision readout with the budget owner? We’ll bring pricing for the confirmed volume.”

For the 30-minute meeting, reserve the final **10 minutes** for these deal questions. Aim to leave with an agreed evaluation, a named approver, and a dated next step.
