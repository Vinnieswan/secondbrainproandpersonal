# Filipe — November 13 live-call questions

Based on the user-provided partial transcript and saved DSC context. This is call coaching, not agreed acceptance criteria.

Filipe explicitly wants DHL to configure and manage the tool independently, understand its stages, compare it with existing tools, trace a source file through every stage and recover failures without repeating completed work. His ABBYY hot-folder example identifies a concrete traceability pain. Ease of use is explicitly important. Keep the two existing POC use cases in focus.

## Questions to ask in order

1. Technical pass/fail: “Could we make that a concrete test—your team configures a pipeline, traces a document through each stage, then recovers a failed step? What would have to happen for you to call that a pass?” Establish required evidence, who runs the test and who signs off.
2. Recovery and traceability: “When something fails today, how do you investigate it, how often does that happen and how long does recovery take? What identifier, stage history and retry behavior must you retain?” Ask Ryan to demonstrate actual behavior; resume support and billing treatment are unverified.
3. Independent ownership: “Which tasks must Alexandre or your team perform without us—new layouts, schema changes, exception rules or version releases—and what setup or maintenance time would be acceptable?” Clarify whether his training question concerns customer configuration, labeled examples or provider use of DHL data.
4. Fair comparison: “Which incumbent and version should we benchmark for each use case, and what would justify adding Reducto?” Agree representative unseen samples, expected answers, separate POD split/barcode and inbound required-field scores, review effort, latency and configuration time. Obtain thresholds from DHL; do not invent them.
5. Verification boundary: “Which checks belong in Reducto and which stay in DHL? Who reviews exceptions and what output do they need?” Prior scope: Reducto provides extraction and DHL performs WMS comparison. Confirm current boundary and whether a review interface is required for this POC or later. Prior required fields: order number, item/article code, description and quantity. Units, batch and expiry optional. Missing-separator/duplicate-barcode business rules and exact row/output contract need confirmation.
6. Decision and value: “If we meet these criteria, what decision follows, who approves it and what else needs to be cleared? Which operation starts, at what volume, and by when?” Identify operating sponsor, budget owner and target review date. Compare full cost per successfully processed delivery, including review, maintenance and retries. Historical 4–8 cents/page is an all-in customer benchmark with currency and components unconfirmed; no savings established.

Suggested close: “Can we agree the scorecard, test owner, remaining sample/answer owner and results-review date before we finish?”

## Evidence and limits

- Full available pasted text is preserved separately. It is an incomplete live-call excerpt, ending with “Them: No.”, with no timestamps and ambiguous speaker labels. It does not establish the outcome of the call.
- Prior sources: updates/2026-11-03-testing-next-steps.md; transcripts/meetings/gong/1113456684597104921.md (Nov 6); CURRENT.md and account guidance.
- No product recovery capability, price ratio, acceptance, budget, new scope or commitment is independently verified here. Seller statements in the excerpt remain attributed claims.
- No email, CRM update, calendar change or outreach performed.
