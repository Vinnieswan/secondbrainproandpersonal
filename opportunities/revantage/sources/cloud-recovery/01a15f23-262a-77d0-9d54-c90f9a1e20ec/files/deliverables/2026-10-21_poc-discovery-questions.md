# poc-discovery-questions

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a15f23-9250-76e7-86a1-f65f25583346`; message: `msg_01707b25eedd15d8016ad8de4071648193a31c9183e14135a2`.
Event time: 2026-10-21T15:45:29.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

Yes—the biggest gap is **what a successful POC would need to prove for Revantage to buy**, alongside the technical evaluation.

The September discovery call established utility-bill extraction as the primary use case: bills up to 80 pages, Danish/Dutch documents, output into Databricks, and roughly 10%+ errors in their existing Azure OpenAI pipeline. The October 16 review says the NDA is signed, but still flags stakeholder coverage and the post-POC timeline as open. [Discovery notes](https://notes.granola.ai/d/83e8f054-4069-4064-ac7b-3d23edcea7f2) · [October review](https://notes.granola.ai/d/7a67365c-bd30-4ef4-9938-84a166d98a24)

I’d use the next call to answer these questions, in priority order:

| What we need to find out | Questions to ask |
|---|---|
| **1. What counts as a win?** | “Which extraction errors are causing the most pain? Which fields must be correct, and what error rate would make this production-ready?” Define how they measure accuracy—per field, bill, or line item—and who validates results. |
| **2. What exactly are we testing?** | “Can we agree on a representative sample set, required output schema, and expected answers?” Include long bills, difficult layouts, Danish/Dutch examples, and known failures. Confirm who supplies the documents and by when. |
| **3. What are we competing against?** | “Are you comparing us with your current Azure pipeline, Databricks ParseDocument/AIExtract, or both? What would make you choose a vendor over improving those internally?” September notes mention both alternatives; October’s internal review says “no competition.” That needs reconciling. |
| **4. What deployment can they approve?** | “For the POC and production, what regions, data flows, retention rules, and deployment model are required? Can approved samples be shared now?” Azure hybrid deployment was discussed, but we still need their security team’s acceptance of the actual architecture. |
| **5. Does the economic case work?** | “What are monthly document/page volumes, current processing costs—including the second pass—and engineering or manual-review effort? What spend could you justify if we hit the target?” Establish whether the value is lower cost, fewer errors, saved engineering time, or a combination. |
| **6. Who evaluates, approves, and pays?** | “Who owns the sustainability workflow, signs off on accuracy, approves security, and controls budget? Can they join the results review?” Edward and Kimani are technical contacts; we need the business owner and buying stakeholders involved. |
| **7. What happens after a successful POC?** | “Assuming this works, when would you ideally want it implemented? What approvals and procurement steps sit between a successful evaluation and production?” Agree on a POC end date and decision meeting. Treat the internal December 12 close date as an assumption until they validate the path. |

The technical context and alternatives above come from the [September call](https://notes.granola.ai/d/83e8f054-4069-4064-ac7b-3d23edcea7f2); the stakeholder and commercial gaps were explicitly raised in the [October 16 review](https://notes.granola.ai/d/7a67365c-bd30-4ef4-9938-84a166d98a24).

**I’d leave the call with five concrete agreements:** sample delivery date, written success criteria, an evaluator on their side, a results-review meeting, and the decision process if we pass.

A useful opening: “Before we start testing, I’d like us to agree on what you need to see to feel confident putting this into production—and who needs to be involved in that decision.”

