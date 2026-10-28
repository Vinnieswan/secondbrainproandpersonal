# azure-and-opportunity-context

Provenance: exact assistant final response from this chat; not a new draft.
Thread: `01a15f23-262a-77d0-9d54-c90f9a1e20ec`; turn: `01a15f27-9ef0-70d5-999d-bc0465fd3168`; message: `msg_01707b25eedd15d8016ad8df2474848193871c0d31c0cf1c7f`.
Event time: 2026-10-21T15:49:54.000Z; exported: 2026-10-28T15:16:15.799Z.
Status: historical work; later coaching and user revisions supersede earlier proposals where stated.

Yes—**Revantage uses Azure and Databricks as its primary stack, with some AWS.** Here’s the context from the [September 9 discovery call](https://notes.granola.ai/d/83e8f054-4069-4064-ac7b-3d23edcea7f2):

- **Use case:** extracting utility bills across Blackstone’s real estate portfolio. These can be up to 80 pages and include Danish/Dutch documents.
- **Current workflow:** PDFs → images → Azure OpenAI → a second LLM “judge” pass because they reported roughly 10%+ errors → Databricks and internal dashboards.
- **Other options:** they were also evaluating Databricks ParseDocument and AIExtract precision mode. The 90–95% accuracy mentioned was an alleged capability, not a verified benchmark.
- **Their concerns:** UK/EU data residency, AI tooling costs, and whether buying Reducto would free engineers from maintaining extraction infrastructure. Utility bills are monthly, so latency wasn’t a major concern.

I came up with the questions by connecting those facts to what we still need to establish:

- Existing errors → **what accuracy improvement actually matters, and how will they measure it?**
- Complex, multilingual bills → **what representative samples and expected outputs will we test?**
- Azure and Databricks alternatives → **what would make them buy rather than keep building?**
- Residency concerns → **what deployment and data flows will security approve?**
- Cost scrutiny → **what are their volumes, current total cost, and acceptable spend?**

The commercial questions came from your [October 16 review with Mel](https://notes.granola.ai/d/7a67365c-bd30-4ef4-9938-84a166d98a24): the NDA was recorded as signed and kickoff proposed for October 19–21, but Mel explicitly flagged getting beyond the current contact and establishing the timeline and next steps after the POC.

So those were **recommended discovery questions derived from the notes**, not requirements Revantage has already agreed to.

