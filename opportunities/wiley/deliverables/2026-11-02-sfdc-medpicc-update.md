# Wiley — Salesforce next steps and MEDPICC update

November 2, 2026 (America/New_York). [Salesforce opportunity](https://reducto.lightning.force.com/lightning/r/Opportunity/006an00000xGpyvAAC/view).

Updated and verified Immediate Next Step, Next Step Date and all eight MEDPICC narrative sections. [Before/after values and source registry](2026-11-02-sfdc-medpicc-update.json).

## Immediate Next Step

11/2: Send owed R1/ParseBench comparison and side-by-side outputs; reconnect with Sathindu around Nov 10 on pricing and eval readiness after planning season. Confirm success criteria, volume/TCO and leadership sponsor; no firm meeting date agreed.

## Next Step Date

Cleared: no firm date agreed.

## Metrics

As of Nov 2, 2026: Wiley requested a 2M-documents/month pricing baseline, not a committed recurring workload. At 10 pages/document this is 20M pages/month and 240M pages/year; customer cited typical 10-15-page documents with 500-600-page outliers. Initial historical batches and steady-state intake must be sized separately; prior estimates vary and are not committed volumes. Oct 19 quote: 1M docs/month at $0.00583/page ($0.00466 batch); 2M at $0.00500/page ($0.00400 batch), using 10 pages/document and 20% batch discount. Pricing acceptance is unconfirmed. Prior customer-stated internal cost below $0.01/document requires validation of all-in cost and comparison with per-page vendor pricing. Quantified content-coverage improvement, accuracy/hallucination/recall thresholds, ROI, cost of delay and budget remain unagreed. $500K CRM value is a seller forecast, not approved buyer budget. Sources: Oct 8/16 calls; Oct 19 pricing email; Oct 27 buyer reply.

## Economic Buyer Notes

As of Nov 2, 2026: Economic buyer and budget holder are not identified. Sathindu Ganhala Arachchige (sganhalaar@wiley.com) is the technical evaluator; on Oct 16 he needed pricing and a quality/cost-benefit assessment before involving a larger leadership audience. No approved budget ceiling, financial authority or executive sponsorship is evidenced. Next qualification: identify the leadership sponsor, budget owner, approval criteria and whether a successful eval can secure funding. Do not treat the $500K forecast as buyer-supported. Sources: Oct 16 call; Oct 19 pricing email; Oct 27 buyer reply.

## Decision Criteria

As of Nov 2, 2026: Parse-only starting scope for scientific papers, journals and books. Must preserve accurate LaTeX for inline, block and dense equations; complex/multi-page tables, document structure and content; figure boundaries, saved images and basic descriptions. Deep chart-data extraction is not an established initial requirement. Validate fidelity, hallucination behavior and recall against Wiley's proprietary ground-truth benchmarks; numeric acceptance thresholds remain unagreed. Assess API usability, batching, throughput, latency, long documents, normalized per-page vs per-document total cost, deployment and written retention/security terms. Ryan sent docs, sample outputs, security and latency details Oct 19; small-sample performance estimates are not buyer-validated production results. R1/ParseBench comparison and side-by-side evidence remain owed/unverified. Sources: Oct 8/16 calls; Oct 19 Vinnie/Ryan emails.

## Decision Process

As of Nov 2, 2026: Evaluation has not started. Sathindu's Oct 27, 11:05 p.m. EDT reply says planning-season all-day meetings prevented starting evals and he will return with an update 'likely within the next two weeks' (around Nov 10; approximate, not a fixed deadline or completion commitment). Pricing and developer/security/latency materials were sent Oct 19; pricing acceptance and benchmark results remain unconfirmed. Planned path: Sathindu reviews outputs in Studio/API against internal benchmarks and compares economics, then involves leadership if quality/cost justify proceeding. No structured POC kickoff, agreed scorecard, next meeting or purchase date is established. Next actions: Vinnie supplies owed R1/ParseBench comparison/side-by-side outputs and reconnects around the customer's update window; agree success thresholds, representative authorized dataset, volume/TCO assumptions, decision owners and evaluation milestones. Sources: Oct 16 call; Oct 19 emails; Oct 27 buyer reply.

## Paper Process

As of Nov 2, 2026: Wiley's proprietary/paywalled documents and internal benchmark dataset require legal review of sharing permissions; an NDA may be needed. The three shared samples do not establish permission to share the wider dataset. Ryan supplied developer docs, parse examples, security/retention/deletion policies, deployment options and latency estimates Oct 19. Customer acceptance, security sign-off, NDA execution, procurement owner, contracting steps and production approval path remain unverified. Confirm retention and deletion behavior in writing for the chosen configuration, including API cleanup timing, and determine legal/security/procurement owners before expanding dataset access or negotiating production terms. Sources: Oct 16 call; Oct 19 Ryan email; Oct 27 buyer reply.

## Identify Pain

As of Nov 2, 2026: In-house parsing struggles with equation-heavy scientific content, complex tables and other difficult layouts. Wiley holds back content its pipelines cannot process faithfully, limiting usable content coverage for downstream agents, retrieval, domain products and AI licensing. Poor structure/accuracy can undermine downstream outputs and customer confidence. On Oct 16 Sathindu clarified this is a content-coverage improvement problem, without a confirmed Jan 1 business-loss event; direct subscription loss, quantified revenue impact and cost of delay are not established. Planning-season meetings are currently delaying evaluation. Next qualification: quantify excluded content, downstream quality impact, manual work and the business value of improved coverage. Sources: Oct 8/16 calls; Oct 27 buyer reply.

## Champion Notes

As of Nov 2, 2026: Sathindu is an engaged technical evaluator/coach who supplied three sample PDFs, gave initially positive side-by-side impressions and requested pricing, API/security details and benchmarks. He is not yet a qualified champion: ownership of a leadership business case, influence over budget and committed internal advocacy are unverified. Oct 27 he said evals have not started due to planning-season meetings and expects an update likely within two weeks. Build sponsorship beyond the evaluator: ask him to validate measurable success, explain the internal approval route and introduce the leadership/budget sponsor if quality and economics fit. Sources: Oct 16 call; Oct 19 emails; Oct 27 buyer reply.

## Competition Notes

As of Nov 2, 2026: Primary alternative is Wiley's in-house parsing infrastructure, vision-model/GPU pipelines and prior Docling/vision-model experiments; continuing the current approach is a credible outcome. Wiley is weighing incremental accuracy/content coverage against existing cost. Prior customer-stated internal cost below $0.01/document is not an all-in validated comparator to Reducto's per-page quote. Planning-season delay and an unquantified business case increase the chance of no decision. Public ParseBench is an evaluation reference, not a confirmed competing vendor. No other active commercial competitor is established. Win criteria: demonstrate measurable fidelity/coverage improvement on Wiley's authorized benchmark and a justified total cost. Sources: Oct 8/16 calls; Oct 19 pricing email; Oct 27 buyer reply.

## Verification and limits

Narrow SOQL readback matched all 10 changes; Salesforce LastModifiedDate 2026-11-02T15:47:07.000+0000. Economic Buyer and Champion lookup fields remain blank because neither role is confirmed. Existing stage, amount, forecast, close date and POC status were not changed. The customer’s likely two-week update window is approximate. No outreach was sent.

