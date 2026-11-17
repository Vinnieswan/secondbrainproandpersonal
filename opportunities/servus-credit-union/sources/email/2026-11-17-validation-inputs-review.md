# Servus validation-input review — November 17, 2026
Retrieved November 17, 2026. Scope: latest three messages of Gmail thread, targeted Gmail since November 13/16 and public Slack since November 15. No newer public Slack Servus result. Secure transfer contents, current output artifacts, private Slack/Teams and live Studio not inspected. No CRM changes, customer messages, or workload runs.

## November 17, 2026 — validation inputs and decision gates reconciled

Boyan's November 13 email identifies eight completed financial-statement KEYs as current test truth and says he sent Mapping v4 with a Standard Item Definitions tab. Ryan's November 16 reply acknowledges the eight keys but says the mapping file received was v3 without that tab, requesting v4 before validation. No newer Servus email or secure-transfer notice was found in exhausted targeted Gmail searches through this review; receipt via other channels remains unverified, so do not call v4 definitively outstanding.

Ryan reports configuration dated November 13, viewer Version 8, 166 standard items plus PROPOSE_NEW/NOT_APPLICABLE, updated period/operator conventions and approved wording examples. These are seller implementation claims, not independently validated outputs. The emailed Studio link is reported open until November 20, superseding the older November 17 link; live link access was not tested.

Ryan proposes a shared dataset/scorer/processing stage, explicit PROPOSE_NEW scoring and repeated runs or recorded variation. No customer agreement to these precise practices or completed comparative result was found. Boyan hopes to source ten more borrowers; their arrival is unverified. After validation, Boyan sees possible further document testing, internal Azure, or Reducto, subject to wider stakeholder views. This is not a selected vendor or committed purchase.

Next: internally confirm v4 receipt and Definitions tab incorporation, then align scoring and validation timing with Boyan/Quamran. Preserve the initial financial-statement scope and avoid representing proposed comparison practices as agreed criteria. [Evidence and original message excerpts](sources/email/2026-11-17-validation-inputs-review.md).

## Primary sources
- Boyan, November 13, 2026 1:23:38 PM Eastern: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1d626da83765f0
- Ryan, November 16, 2026 9:35:05 AM Eastern: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1e4c8adb3be5b9
- Secure transfer notices November 13 at 12:42 and 1:20 PM Eastern, metadata only: messages 1a1d60122872bb94 and 1a1d62382a3920d1. Protected message contents not accessed. No newer transfer notice found.
- Gmail queries exhausted: after:2026/11/16 (servus OR from:servus.ca OR to:servus.ca); after:2026/11/13 ("Servus Secure" OR "Boyan" OR "FS Mapping").
- Public Slack search Servus after:2026-11-15 returned no results.
## Original Boyan message body excerpt
Signature and quoted history omitted. This is an excerpt, not the full thread.

Hey Ryan,

I’ve sent over the eight completed financial statement KEY files for your review. These incorporate several updates to our classification and mapping logic since the previous version, so please use the new KEYs as the current source of truth for the test set.

The main logic changes are:

  1.  Point-in-time periods: We have replaced AsOf with PIT for balance-sheet period identifiers and period types.
  2.  YTD versus FYTD: We now distinguish between calendar year-to-date and fiscal year-to-date periods:
     *   YTD means calendar year-to-date.
     *   FYTD means fiscal year-to-date.
  3.  Standard-item mapping is no longer driven by the operator: We removed the rule that final_total_operator determines an alternative standard_item_id depending on whether the operator is ADD or SUBTRACT. Identical accounting concepts should map to the same standard_item_id. The record-level final_total_operator, together with the signed source amount, will guide downstream arithmetic. The rule didn't translate very well to a solid heuristic.
  4.  Current and non-current classification: Where the statement clearly classifies an item, the KEY preserves that classification. For poorly detailed or unclassified statements, we may apply a documented conservative assumption rather than treating the assumption as an explicit source fact.
We did not create KEY files for the remaining two borrowers. One financial statement file was corrupted, and the other did not include an income statement component, so neither was suitable for the balance-sheet and income-statement benchmark.

I also sent a v4 of the Mapping file. It includes a " Standard Item Definitions" tab meant to address your suggestion below.

We are also in the process of sourcing financial statements for ten additional borrowers and hope to receive them next week. Once available, we will pass along the corresponding files for the final financial statement validation round.

After the financial statement validation assessment is complete, we plan to reconvene internally with the broader stakeholder group and decide on next steps. From my current perspective, there are three potential outcomes:


  1.  Perform additional testing on other document types, such as Credit Facility Letters.
  2.  Proceed with an internally developed Azure-based architecture.
  3.  Proceed with the Reducto solution.
These are only my current views. Other stakeholders may recommend different options or a different sequence after reviewing the validation results.

Please let me know if any of the revised conventions create implementation questions or if you would like to walk through the updated mapping logic together.

Thanks,

Boyan





## Original Ryan message body excerpt
Quoted history omitted. This is an excerpt, not the full thread.

Hi Boyan,

Thanks for the eight keys. We’re using them as the source of truth for the
test set, and none of the revised conventions raised implementation
questions: all four are in the configuration now. Noted on the two
borrowers left out.

*What’s applied (configuration 2026-11-13)*

   - Periods: PIT for every balance-sheet column; FY, FYQuarter, Quarter,
   FYTD, YTD or Month for income statements. Where a column’s period length
   isn’t printed, it’s FYTD if a non-December fiscal year end is stated,
   otherwise YTD.
   - Operator: no longer selects the item. The same concept gets the same
   standard_item_id; the operator and the signed amount drive the arithmetic
   only. Per-share and per-unit figures, counts and percentages get no
   operator.
   - Items and wordings: the 166 items in your Standard Item Inventory,
   plus PROPOSE_NEW and NOT_APPLICABLE. The configuration now also includes
   your approved wordings for each item as examples, so the boundaries between
   similar items come from your own table (this updates what I said on Nov
   10). Wordings your table maps to two items (property taxes, insurance,
   interest income) are left out and judged from the statement. Your keys also
   answered my hotel question, so nothing is needed there.
   - Current vs non-current: each line keeps the statement’s printed
   classification. Your documented assumption for unclassified statements fits
   best in your mapping step, where it applies the same way to both pipelines.

One small note: the mapping file that reached us is labelled FS Mapping v3,
with the Standard Item Inventory tab but no Standard Item Definitions tab.
If the v4 is a separate file, please send it over and we’ll fold it in
before the validation; it’s a single rebuild step.

*Where everything is*
The viewer is on Version 8, and everything is on its Downloads tab:
https://apps.reducto.ai/external/servus-extraction-viewer/?tab=dl

   - For your engineers: RUNBOOK.md (how to call it, poll, keep citations,
   run the mapping step, record the configuration version, and the checks
   before scoring), and the full release package as one zip.
   - For review: draft workbooks for all 17 samples in your answer-key
   layout, plus the review queue.
   - A read-only Studio link with the same run, open until Nov 20:
   https://studio.reducto.ai/share/md7f0njf4tmbgy3cf6s15vaa7x8j45me

*For this week’s validation*
A few practices that keep the comparison clean for both pipelines:

   1. Run the configuration as provided, with deep_extract and citations
   on. Rebuild it from your latest approved table first (regenerate_config, in
   the runbook) and stamp the configuration version on every row.
   2. Score both pipelines the same way: same statements, same scorer, same
   starting point (raw extraction, or both after the mapping step).
   3. Agree up front how to score a line whose right answer is a new item;
   ten new borrowers will bring some. We’d suggest counting it right when it’s
   flagged PROPOSE_NEW with a proposed name for the same concept, since the
   final name is your reviewer’s call. Would that work for your scoring?
   4. Look at more than one run per statement, or at least note the
   run-to-run variation, and use the totals check (tie_out) to catch a misread
   before scoring.

Thanks for laying out the possible next steps; we’ll make sure the
validation gives the wider group what it needs to decide. If any results
look off, for either pipeline, send us the cases and we’re glad to go
through them with you. Often it’s a small configuration or input adjustment
rather than anything fundamental. And yes, I’d welcome a walkthrough of the
updated mapping logic with you or Quamran before the test.

Best,
Ryan

