# Internal Sync on Hexaware — Oct 21, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_0h94wihklh1e8s) · ID `not_0h94wihklh1e8s` · retrieved 2026-12-07 · coverage: notes
- **Attendees:** Vinnie Vaswani (AE), Ryan Clymer (SE), Abhi Arya (engineering, Atlas API)

## Summary
- Hexaware's accuracy and extraction are good, but consistency is not: some documents fail business-rule checks they should pass.
- Two likely causes: one agent node carrying about 91 rules (too much context), and file context Vinnie added to the agent node was dropped when the Atlas workflow was shared into Hexaware's org.
- Dropping files on share is intentional (files treated as org-proprietary to prevent leakage); flagged as worth revisiting for static context files.
- Rules span categories (appraisal, closing disclosures, credit report, mortgage history, deposit verification, underwriting). Deterministic checks can be simple steps; judgment checks need an agent node. Proposal: one agent node per category instead of one node for all 91. Ryan's Notion doc has the grouping; Abhi aligned on categories 1, 2 and 4.
- Plan: rebuild Hexaware's workflow on the new Atlas API (workflows as code) for traces and repeatable runs. The API is a ground-up rewrite that follows patterns models handle well; earlier Atlas workflows were largely built ad hoc through MCP.
- Positioning: document agents learn the business process; deterministic steps become cheap repeatable workflow steps and the rest stay agentic. Deep process understanding drives stickiness (Palantir-style operating model).

## Asks and commitments
- Vinnie → Abhi: send the Hexaware business rules · due 2026-10-21 (forwarded during the call)
- Ryan → Abhi: download Hexaware's documents from Atlas (Hexaware can't email documents out) · due none stated
- Abhi → (own work): rebuild the Hexaware workflow on the Atlas API and run repeated tests to check consistency · due none stated
- Vinnie → Hexaware: schedule the next call in a later slot (Abhi available 7–8 PM ET or later) · due none stated
