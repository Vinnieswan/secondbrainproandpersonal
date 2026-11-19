# DHL GSC deck critique and AI initiative alignment

Prepared November 19, 2026. Review of the user-supplied eight-page PDF and two investor screenshots. Recommended changes only; original deck preserved.

## Main recommendation

Keep the visual system and the economic goal. Rebuild the narrative around a specific contribution to DHL's existing AI programs: lower manual work and total cost in shipment booking/enrichment. The current deck becomes generic after two DHL-specific slides and ends in lending/financial reconciliation without a clear GSC decision. Bernardo already described splitting and enrichment, so a useful comparison must find an incremental gap rather than introduce those capabilities as new.

## Slide by slide

### Slide 1 The DHL GSC opportunity

**Recommendation:** Keep and sharpen.

The economic framing and total-cost metric are useful and clearly labeled as hypotheses. The opening does not yet acknowledge DHL's existing booking/enrichment automation or connect to the investor initiatives.

**Change:** Retain the visual layout. Lead with reducing manual work in shipment booking/enrichment, building on existing automation. Keep cost, quality and remaining review visible. Replace the premium-model criticism card with the operational issue of manual work that remains after automation.

**Possible copy:** Reduce manual work in shipment booking and enrichment. Measure the improvement in total cost per accepted shipment, at DHL's required quality standard.

### Slide 2 DHL Supply Chain feedback

**Recommendation:** Keep as scoped proof.

The slide correctly labels DSC demos/POC feedback and dates. These are reactions, not measured GSC savings or production acceptance. The first quote is dense.

**Change:** Move after the DHL example or combine into a short proof slide. Use one or two exact excerpts with ellipses and preserve attribution, date and demo/POC scope. Title it Early feedback from DHL Supply Chain rather than implying group-wide/GSC endorsement.

**Possible copy:** Early feedback from DHL Supply Chain demos and POC review. Relevance for GSC must be tested on its own documents and process.

### Slide 3 The business

**Recommendation:** Shorten or appendix.

The logo/scale slide offers credibility but funding, staffing and broad AI customer categories interrupt the GSC story.

**Change:** Use a brief company introduction, prioritizing operational scale and deployment fit. Keep detailed funding, headcount and broad customer material in backup. Company figures/logos were read from the supplied deck, not independently audited in this review.

**Possible copy:** A document-processing component for production workflows. Relevant proof: operational scale, source-linked outputs and a test on DHL's current process.

### Slide 4 The problem

**Recommendation:** Replace examples.

The page-reading point is valid, but underwriting, claims, tax and securities trade operations make the audience translate the story into freight forwarding. The capital-account example is unrelated.

**Change:** Use a booking email and commercial/transport documents. Show how an incorrect weight, quantity, reference or invoice value produces a correction or review task. Present it as an example, not an established DHL incident.

**Possible copy:** Accurate shipment inputs reduce downstream checking and correction. One incorrect source field can create another manual handoff.

### Slide 5 Five primitives

**Recommendation:** Simplify for business audience.

The API taxonomy and bank/lease examples foreground the product's construction. Office editing is not central to either investor workflow.

**Change:** Show the document work: identify types, read tables, extract required fields, preserve source evidence and hand structured output to the existing workflow. Move endpoint names, JSON and Office editing to technical backup. Keep current orchestration/HappyRobot and system ownership explicit.

**Possible copy:** From shipment documents to structured, traceable data for DHL's existing workflow.

### Slide 6 Intelligence and cost

**Recommendation:** Correct and rebuild.

The benchmark headline is supported by the primary results, but the universal 99% straight-through bar is not established. The benchmark is long, dense documents, not a DHL shipment test. The Parse price is a component rate rather than the complete automation cost.

**Change:** Remove the universal 99% straight-through statement. Describe 99.6% as benchmark row recall, retaining completion/corpus/sponsorship context. Put detailed model comparisons in backup. Build a current-versus-proposed workflow comparison on manual minutes, accepted quality, review/rework and total delivery cost. Separate latency-sensitive and batch cost cases; do not double-charge parsing included in other endpoints.

**Possible copy:** Compare cost per accepted shipment at the same required quality. Benchmark evidence supports capability; DHL documents determine operational value.

### Slide 7 Atlas loan-file example

**Recommendation:** Replace first.

The 2,412-page loan file, deposits/balances and insurance limit are the wrong domain. The illustrative label is good, but the claimed one-exception/2,411-page straight-through ratio is not evidence for DHL.

**Change:** Show one representative shipment booking packet with invoice, packing list and transport document. Extract agreed critical fields, show one discrepancy with source links, retain review, and produce a payload for the existing CW1 integration. Show Atlas only where it adds an agreed document/checking role; preserve existing HappyRobot/workflow orchestration. Do not claim live CW1 connectivity or a measured exception rate without a test.

**Possible copy:** One shipment packet into a reviewable booking record. Classify and extract, check agreed relationships, review exceptions, hand off structured output.

### Slide 8 Across-document reconciliation

**Recommendation:** Replace financial illustration and add close.

Financial statements, tax returns, deposits and the broad industry list dilute the strongest GSC use case. The file ends without an explicit process-owner or evaluation request.

**Change:** Use shipment-matched references, comparable quantities/units and packing/transport facts. Explain each configured rule and show source pages. Do not assume invoice value equals customs value, or different transport measures must match. Finish with a new short comparison/owner slide, or use this slot for the close after incorporating reconciliation into the shipment example.

**Possible copy:** Show the exact discrepancy and the evidence needed to resolve it. Next step: select one GSC queue and compare it with the current process alongside the OPEX/process owner.

## Fit to DHL's investor examples

### RFQ preparation and follow-up

DHL's slide 38 shows 1.6m annual quotes, a reported change from 30 minutes to seconds and at least 10% hit-rate lift. These are DHL example figures, not Reducto outcomes or confirmed GSC targets.

**Proposed contribution:** Extract relevant shipment requirements from RFQ attachments and tables, with source evidence and missing-field checks; produce consistent quote-ready inputs for the existing pricing/agent workflow.

**Measures:** Manual preparation minutes, required-field completeness, first-pass acceptance, quote-input readiness and processing cost. Overall win rate and follow-up performance depend on more than document extraction.

**Boundary:** Pricing decisions, voice follow-up, scheduled communication and win/loss capture belong to the broader DHL/HappyRobot workflow. Clean plain-text email may already be adequately handled; confirm a real document gap.

### Shipment booking and enrichment

DHL's slide 39 shows 2.5m annual AFR/OFR requests, 70+ fields, human validation, CW1 handoff and a reported 40% productivity gain. Corporate/example scope is not Bernardo's queue or Reducto's result.

**Proposed contribution:** Classify/split mixed packets where needed, extract customer-specific shipment fields, normalize comparable units, configure source-backed checks and provide review evidence before handing output to the existing integration.

**Measures:** Human minutes per accepted shipment, critical-field correctness, missed discrepancies, false review flags, rework, end-to-end latency and total cost per accepted record.

**Boundary:** This is the primary candidate because Bernardo described an existing splitting/enrichment process. Find the remaining human task and compare against that process; no incumbent replacement, all-70-field coverage or CW1 connector is assumed.

## Position with HappyRobot

Present Reducto as a document component that can support existing DHL agents and integrations. Where HappyRobot orchestrates the process, identify the document task Reducto would improve and measure that change with the same workflow owner. The saved Adit recap establishes a historical HappyRobot-to-Reducto subset relationship, not that this DHL deployment uses it. The deck should show an architecture to validate, not claim a deployed DHL data route. Atlas can be an optional document/checking implementation; a new orchestration platform is not assumed necessary.

Do not assign DHL's call scheduling, sales follow-up, pricing, win/loss capture or entire reported productivity gain to Reducto. Quote-ready inputs and accepted booking records are the direct contribution to test. RFQ work consisting only of clean email text may already be handled satisfactorily; establish a document/table/attachment gap.

## Correct the proof and cost claims

- **99% is the bar for straight-through processing.** Unsupported as a universal rule. Primary benchmark reports row recall, precision, leaf accuracy and completion on a long-document corpus; it does not establish a DHL release threshold. Delete the threshold and let DHL define critical-field checks, review requirements and workflow acceptance.
- **99.6% recall on LongExtractionBench.** Confirmed in the primary results for Reducto Deep Extract, with 225 completed documents. Corpus and comparison scope are materially different from a shipment booking packet. The supplied slide already discloses commissioning. Keep as scoped backup proof; avoid converting it into a DHL accuracy, automation or savings claim.
- **USD0.80 per 1,000 mini Parse pages.** The public rate is USD1/1,000 mini Parse pages and the pricing calculator shows a 20% eligible batch discount. The figure is not total extraction/split/check/review/integration cost. Official guidance describes a batch completion window up to 12 hours. Separate batch from seconds-sensitive RFQ/booking work, label component pricing, and cost the actual endpoint path. Official pricing says Extract, Split and Classify include parsing, so do not add a second Parse fee automatically.
- **17x cheaper at v3, 8x cheaper again at v4.** Historical multiplier baselines and like-for-like workloads were not independently verified in this review. Use an approved source with dates, denominator and scope if retained; otherwise replace with current workflow unit economics.
- **The other 2,411 pages flow straight through.** The slide explicitly labels its scenario illustrative. It does not demonstrate a safe automation rate on DHL documents, and pages/fields/shipments are different units. Retain clear illustration labels and replace the ratio with actual measured outcomes from a representative DHL comparison when available.

## Recommended main deck order

1. Reduce manual work in shipment booking and enrichment
2. Support DHL's RFQ and booking AI initiatives
3. Fit the document component into the existing DHL workflow
4. Show one shipment packet becoming structured booking data
5. Make discrepancies quick to verify against source evidence
6. Compare total cost and quality with the current process
7. Show relevant evidence from Reducto and the separate DSC evaluation
8. Select one queue with the OPEX or process owner

Detailed API specifications, the loan illustration, broad industry lists and full benchmark comparisons can remain in backup. The main story should be understandable to Bernardo and easy for him to forward to the right OPEX/process owner.

## Proposed operational comparison

Choose one queue and the same representative, previously unseen shipment packets for both paths. Agree required fields, document-to-shipment association, critical checks and human sign-off before testing. Compare total human minutes, rework, missed discrepancies, unnecessary flags, accepted record completeness, end-to-end timing and recurring cost. The existing workflow is the baseline; vendor identity and its field accuracy remain unverified. Do not call Bernardo's rough 96–98% remark a measured baseline.

Recurring cost per accepted shipment includes actual processing costs, remaining human review/correction, rework and ongoing support across all attempts. Count only records satisfying the agreed quality and service constraints in the denominator. Treat integration/start-up spending separately in the period/payback model and do not double-count labor or parsing already included in an endpoint. Released hours become spending reductions only when the operating plan changes. No actual GSC saving, price, budget or target is established.

## Suggested close

“Could we bring in the owner of shipment enrichment and compare one queue against the current process, using manual minutes, required quality and total cost per accepted shipment?”

The immediate outcome is a named owner, queue, sample source, baseline and comparison date. Bernardo is a business sponsor/referral route until he or the customer establishes otherwise; no POC, introduction or meeting is already agreed.

## Evidence

See [review evidence](../sources/2026-11-19-gsc-deck-review-evidence.json) and [unchanged input archive](../sources/decks/2026-11-19-gsc-review/MANIFEST.json). Primary external checks: [micro1 benchmark](https://www.micro1.ai/benchmark/long-extraction), [Reducto pricing](https://reducto.ai/pricing), [official batch guide](https://reducto.ai/guides/async-batch-ocr-long-pdfs). Corporate scale/funding/customer-logo claims and historical v3/v4 multipliers were not independently verified. No original deck or source system was modified.
