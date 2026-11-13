# November 13 — fourth live excerpt: warehouse timing and review ownership

Source: complete supplied fourth excerpt, preserved separately with provenance. Same ongoing meeting, no timestamps, not a complete recording. Earlier versions retained unchanged.

## New customer evidence

Filipe asks about a verification station where thresholds route documents to a person for correction before processing continues. After Ryan describes Atlas and its US-only hosting as of this call, Filipe says the existing modular/synchronous/asynchronous/webhook options already allow a differently shaped review solution and that the most important part is already done. This suggests flexibility about the review implementation; it is not a formal waiver, acceptance, confirmed design or approval of US hosting.

Filipe then asks expected processing time for the warehouse/inbound use case. He wants to examine how activities happen today, obtain output quickly enough to call the WMS API, identify deviations and avoid workers waiting. The Airbus story is his historical example from about two years earlier: four printers/four workers handling packages, scanning, splitting documents and storing a customer reference in SAP, with a demand that the whole process take no more than 30 seconds. That is not an agreed threshold or confirmed baseline for the current pilot, and is not a newly identified Airbus opportunity.

## Seller statements requiring verification

Ryan explains synchronous calls, asynchronous job IDs, polling and completion/failure webhooks. He says failures are not charged and gives tentative batch timing of 12–24 hours and a roughly 20% discount. He describes Atlas as early and US-hosted, contrasting the core EU endpoint. He estimates around a second per page with schema/document variance and says the shown run completed within 30 seconds. These are attributed call statements, not independently verified API schemas, billing terms, SLA, residency compliance or representative benchmark results.

The expanded excerpt gives a partial answer on job tracking. It still does not prove correlation from the original source file through all stages, recovery from the failed stage, retry cost or reprocessing behavior.

## Recommended next intervention

“Filipe, for this warehouse pilot, how long can the operator wait from scanning the document to seeing the WMS match or exception? Is the 30-second example relevant here, or does this operation need a different target?”

Then ask who from warehouse operations can map the current process and validate the target. Define start/end events and separate Reducto processing time from upload, orchestration, WMS response and any human review. Obtain page/line mix, peak simultaneous arrivals and required extraction fields. Agree a representative test with expected outputs and ordinary/slow-case timing; a single demo run is not end-to-end proof.

Distinguish needs per use case: ask whether POD can tolerate delayed/batch processing and inbound requires an immediate response, rather than assuming either. Keep current extraction POC boundary (DHL performs WMS comparison) unless explicitly changed. Measuring the operating outcome does not itself authorize a bespoke integration build.

Ask who supplies expected answers and additional representative/unseen documents, who accepts each result, who builds review/routing and what technical/business decision follows success. Do not repeat the already answered global/regional ownership question.

No evaluation execution, product changes, source-system write or outreach performed.
