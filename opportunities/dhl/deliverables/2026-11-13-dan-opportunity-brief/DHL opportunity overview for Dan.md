# DHL opportunity overview

## What we know and what we do not know

**Customer validation. **DHL Supply Chain is evaluating two defined workflows, and Filipe has returned regional business feedback on POD results. Operations confirmed our handling of a missing separator and saw value in detecting mixed customers. That supports a credible POD opportunity; neither use case has formal acceptance. We have not established a business deadline or the consequence of staying with current tools. [3]

**Buying team. **Filipe coordinates the evaluation, Alexandre runs the technical work, and Kristin sponsors the evaluation. We do not know who owns the operating budget, who can authorize a purchase, or which country/site will deploy first. Filipe is engaged; his ability to secure funding and drive a purchase is unproven.

**Decision and purchase path. **Filipe plans to consolidate criteria November 16–20. We still need separate pass/fail criteria and acceptance owners for POD and inbound extraction, a results-review date, and agreement on what a pass triggers: selection, further testing or procurement. POC agreement execution and security approval remain unverified. A successful technical test alone does not establish a purchase path. [4]

**Deal size and timing. **The saved forecast is $100K / Best Case / December 15, but no customer-validated budget, production volume or buying date supports it yet. Filipe’s 4–8 cents/page benchmark includes IT services; we have not demonstrated comparable savings per completed transaction. We need to establish whether one named operation will fund deployment if the two tests and economics pass. [1]

Dan — DHL is the land I want us to work together on. We have an active two-use-case evaluation in Supply Chain, positive regional POD feedback, and separate expansion conversations with James. My read: credible technical progress, but we have not yet connected a successful evaluation to a funded deployment. I want your help tightening that path and testing our assumptions.

Forecast context: the last saved CRM verification (October 30) was $100K, Stage 2 / Scope, Best Case, December 15. That is seller planning metadata; the customer has not committed to that amount or date. Multimillion-dollar potential remains an account hypothesis.

## The active land in DHL Supply Chain

Proof of delivery. Split scanned bundles into delivery packets and extract the first-page barcode ID for DHL to match to transport-system metadata. Cost is a major driver: existing tools can handle basic extraction, but processing every page to obtain one ID can make adoption uneconomic. [1]

Inbound warehouse documents. Extract complete delivery-note/invoice line items across layouts, including repeated rows and annotations. Required fields are order number, item code, description and quantity. Silent row omissions are the critical risk. DHL handles downstream WMS comparison in the agreed extraction POC. [2]

Progress: samples and POD rules are received; pipelines and results are available. On November 6, Filipe relayed impressed regional feedback, confirmed a split despite a missing separator, asked to keep duplicate barcodes separate, and highlighted mixed-customer detection as a gap in the current process. Ryan reported updates; final customer acceptance remains open. [3]

Today’s call: Filipe wants DHL to configure and maintain pipelines independently, with both centrally managed services and regional self-service. He emphasized traceability, recovery without rerunning completed work, generalization to unseen documents, confidence trends and warehouse response time. Those needs remain to be translated into agreed tests. Atlas was discussed; broader orchestration/review is not an agreed expansion of the API POC. [4]

---

## Who we are working with

| Contact | Role in the opportunity |
|---|---|
| Filipe Macias Franco | Continuous Improvement and Innovation Lead; coordinates evaluation, business input and criteria. |
| Alexandre Toshio | Hands-on evaluator and intended builder; Ryan Clymer is our supporting SE. |
| Kristin Szekat | Global intelligent process automation leader; evaluation sponsor. Economic/signature authority unverified. |
| Christophe Theys | AI, Data and Analytics executive connection from Adit’s Munich engagement; purchase role unqualified. |
| Antonella Di Costa and Justin Chia | EMEA POD requirements and APAC regional routes, respectively; operating acceptance/budget owner still needed. |



## Expansion James and I are pursuing

Supply Chain regions. Filipe’s global/regional model creates a path to repeatable deployments; APAC routes include Taiwan, Malaysia and Australia, with Spanish/EMEA exploration discussed today. No regional rollout is approved. RFQ / Solutions Design is deferred beyond the initial extraction work.

Global Forwarding and Customs. Existing technical relationship with Emtiaz Ahamed Emon and his manager Sandeep Biradar around GPAM / iCAP. James and I are preparing a Todd Chandler conversation on bills of lading and customs preparation; his precise remit and meeting status need confirmation. A separate NZ customs Atlas demo is built for preparation and human review. It is demonstration evidence, not customer acceptance.

Global Services and GSC. James booked an Ivan Blanco discussion, per my project notes, which identify him as CIO / VP of BPO at DHL Global Services; remit and timing still need checking. Emon separately recommended a GSC route via Frank Schüler, whose current authority is unverified. Keep these routes distinct from DSC and DGF approvals.

We have a 123-person research map across leadership, GPAM and supporting contacts. It is a prospecting asset, not 123 active relationships. The last role audit supported 49 affiliations, left 70 unverified and found four departures. Expansion hypotheses center on customs readiness, processing capacity, billing completeness and lower effort to deploy in another country. [5]

## Next steps and where I want your help

Customer commitment: Filipe will consolidate criteria and seek more business scenarios, returning with information/alignment November 16–20. His Bangalore offsite November 23–27 may slow progress. Ryan committed to share configured pipelines with Alexandre; delivery and access need checking. No next review is booked. [4]

Proposed plan: Ryan and I turn those criteria into separate POD and inbound tests on unseen samples, with business reviewers, quality/completeness, exception handling, latency and total cost. In parallel, I qualify first deployment, funding, approvals and the decision after a pass.

Dan, join the next criteria/decision conversation with me. The most useful questions are who owns the business outcome and budget, what passing each test authorizes, and what else prevents a purchase if quality and economics work. Help me build a credible close plan from those answers.

Sources: [[1] Oct 27 economics](https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1) | [[2] Nov 3 scope](https://notes.granola.ai/d/d0e2c529-314e-45ba-8c6c-531795982934) | [[3] Nov 6 feedback](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1b0337920df5f5) | [[4] Nov 13 call](https://notes.granola.ai/d/0a8c46aa-ca9a-49a8-aff6-b21ff7c61418) | [[5] Project evidence](https://github.com/vinnie-reducto/reducto-sales-project/blob/main/opportunities/dhl/deliverables/2026-11-13-dan-opportunity-brief/EVIDENCE.md)