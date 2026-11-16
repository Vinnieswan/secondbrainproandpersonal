# DHL latest call and deal risks — November 16, 2026

## Source coverage

Account CURRENT/INDEX and November 13 technical-discussion update plus Dan brief read via authenticated private GitHub. Local shell was unavailable because the configured writable root is symlinked; node runtime exited unexpectedly. Used GitHub connector fallback; no local sync claimed. Gong list_calls(account=DHL, limit=8) returned six calls newest November 13. Full returned text transcript and metadata archived separately; recording/screens not fetched. Gmail query after:2026/11/13 before:2026/11/18 (from:dhl.com OR to:dhl.com) exhausted one returned page of six messages; complete three-message Recording access thread read. Relevant body text retained separately with selected headers; recording-share token redacted, attachments/transport headers omitted. No newer DSC criteria reply in this bounded search. No outreach or CRM changes performed.

## Visible user-facing session record

Coverage: current visible request and response only; full prior app history was unavailable in this task and was not exported. Hidden reasoning, instructions and raw tool traffic excluded.

User: whats the latest with DHL, give me a few bullet points based on our last call and what are key risks to this deal

Assistant progress: I’ll check the latest call and account notes, then pull out the key updates and deal risks.

Assistant progress: The latest call was November 13. Filipe responded positively and wants to explore regional use, but success criteria and the buying path are still open. I’m checking the agreed follow-ups and technical gaps so the risks reflect what he actually said.

Assistant progress: The follow-up emails confirm Ryan sent both pipelines, and Filipe asked for the recording to share with two colleagues helping define success criteria. That strengthens the engagement signal. The biggest risks remain an unfunded evaluation, unproven economics versus existing tools, and technical requirements that still need agreed pass/fail tests.

Assistant response:

DHL is making credible technical progress, but we haven’t connected the evaluation to a funded purchase. Based on our [November 13 call](https://us02-20917.app.gong.io/call?id=8094787638443108287) and subsequent emails:

- **Scope remains two Supply Chain use cases:** proof-of-delivery splitting/indexing and inbound delivery-note extraction.
- **Engagement is positive:** Filipe found the walkthrough helpful, wants global and regional teams to configure pipelines themselves, and requested the recording for two colleagues helping judge the tool. Ryan sent both pipelines afterward. [Follow-up emails](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1d56b861f3b46d)
- **Next checkpoint is this week, November 16–20:** Filipe said he would consolidate success criteria and business scenarios. His November 23–27 Bangalore offsite could slow progress; a results-review date remains unagreed.

The key deal risks, in my view:

- **No qualified path from POC to purchase.** Budget owner, economic buyer, first deployment and what passing the POC authorizes remain unknown. The saved $100K / December 15 forecast is not customer validated. [Qualification brief](https://github.com/vinnie-reducto/reducto-sales-project/blob/main/opportunities/dhl/deliverables/2026-11-13-dan-opportunity-brief/DHL%20opportunity%20overview%20for%20Dan.md)
- **Economics versus existing tools.** Filipe’s incumbent benchmark is 4–8¢/page including IT services. We still need comparable total cost and business savings for a named operation. [Economics context](https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1)
- **Technical acceptance remains open.** We need agreed tests for unseen documents, complete line-item extraction, file traceability/recovery and warehouse latency. Confidence monitoring is unresolved; Atlas’s US-only hosting, as discussed, could constrain EU human review if required. [Call](https://us02-20917.app.gong.io/call?id=8094787638443108287)

**Priority:** use this week’s criteria discussion to identify one deploying operation, its budget owner, and the decision DHL will make if the tests pass.
