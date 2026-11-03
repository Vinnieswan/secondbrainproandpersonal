# DHL — November 3, 2026 customer review

Meeting: 10:30 AM EST, Reducto<>DHL Sync on Testing and Next Steps. [Granola](https://notes.granola.ai/d/d0e2c529-314e-45ba-8c6c-531795982934). [Full available transcript](../transcripts/meetings/granola/2026-11-03-testing-next-steps.md). Retrieved 2026-11-03T16:23:59.402Z.

## Confirmed discussion and next steps

- **POD exceptions (9:25–13:05):** Ryan raised duplicate barcodes across packs and distinct delivery notes without an intervening separator. Filipe suspects duplicate scanning and a missing separator, respectively, but must confirm the correct handling with the responsible business partner. Current human-review practice is also unknown to him. These remain open rules, not accepted behavior.
- **Architecture (13:36–18:27):** regional document-management systems differ; enterprise architecture is working on DMS ownership. DHL Link is the integration engine; My Supply Chain is the end-user interface. Do not conflate that interface with the WMS. Filipe wants reusable extraction across varying entry and exit systems, not a confirmed standardized DMS rollout.
- **POC boundary (23:22–25:12):** item-code/WMS matching can be difficult. Filipe explicitly scopes the POC to Reducto providing extracted output and DHL doing the comparison. The eventual end-to-end automation vision does not expand the agreed POC to a bespoke integration.
- **Priority schema (25:50–26:33):** order number, item/article code, description and quantity are priorities. Units, batch and expiry date are non-mandatory/good-to-have. This supersedes the earlier statement that required fields were entirely unknown; the written schema and exact output contract still need confirmation.
- **Accuracy concern (27:14–28:35):** Filipe reports field-location conflicts when expanding extraction in a previous LLM approach. Ryan offers narrow-versus-broad-schema comparisons; Reducto's assurances are seller claims to test, not demonstrated production accuracy.
- **Follow-through (30:36–32:11):** Filipe says he will send the identified fields immediately after the meeting and chase more first-scenario cases. Ryan is to send the open questions for Filipe to take to the business; Filipe may involve the business in the next meeting. Delivery of these follow-ups has not been verified.
- **Next review:** Vinnie proposes Friday, November 6, to structure the test and document count; Filipe agrees in principle. No booked time is established in this source. Ryan can engage while Vinnie is out from Wednesday. Formal acceptance thresholds, representative test volume, budget owner, commercial terms and legal/security completion remain unverified.

## Summary-only test metrics

The preserved Granola-generated summary reports 13 POD packs, correct splits in three runs, barcode reads of 13/13 once and 12/13 twice, and four held-back inbound notes with 100% item-code/quantity accuracy. Those exact metrics are not spoken in the returned transcript and the 14 screen attachments were not inspected in this import. Treat them as summary-only reported demo results, not independently validated accuracy or customer acceptance.

## Coverage

The full available timestamped transcript is 36,533 characters, one exhausted page, ending at 32:24. Native audio-source and supplied speaker labels are preserved, including unidentified speech; recorder identity does not establish every microphone speaker. Generated notes are stored separately. Fourteen attachments are reported but their images were not downloaded or verified. This meeting was found in Granola; it was absent from the custom Gong query at the previous check. No email, CRM, calendar or source-system mutation was performed.
