# Intriq billing response and technical acceptance recheck
Retrieved November 19, 2026 at 04:35 UTC (November 18 Eastern). Existing matched account: Intriq AI.

## Material correction to prior status
Vinnie **did send** the substantive invoice explanation November 17 at 10:09:59 a.m. Eastern to Jeremias, CC Josh and Jess. Gmail message `1a1ea0ec8f189855` has SENT label in thread `1a1d6718565637e7`. This supersedes the earlier November 17 check's statement that the promised response was still outstanding. No newer customer reply was found. Response sent does not mean dispute resolved.

The sent email explains the $592.94 invoice, rates and API-status findings, but contains **no credit offer, approval or explicit credit denial**. It also omits the internal draft's request for missing job IDs. Do not infer a final credit decision from deletion of an optional placeholder.

## Separate commercial and technical questions
- Jess's November 3 reply, message `1a1a1b7aa1ea1e94`, requests proceeding until working-group production-readiness sign-off before charging. No Reducto acceptance of free use or billing hold was found. No working-group sign-off, production acceptance or completed technical recovery was verified.
- October 21 Vinnie sent message `1a160a3ba33645ec` at 6:44:53 p.m. Eastern offering “one final adjustment covering the disputed $339.51 charge.” That is a separate historical commitment, not an approval of a credit against the later $592.94 invoice or unlimited future testing. This check did not obtain a ledger/execution receipt proving that adjustment was applied.
- November 13 internal analysis estimated ~$130 for the disputed statements or ~$95 for extra runs. These are optional credit estimates, not approved amounts. November 17 internal draft still explicitly marked credit optional; actual sent version omitted it.
- API completion does not establish accurate/usable extraction or customer acceptance. Customer business checks and retry complaints remain relevant even if HTTP/API jobs completed.
- Internal analysis still leaves ~$12 unmatched and reports file_id/job_id columns blank across 385 rows. The sent “every request” wording must not be treated as proof of row-by-row customer-statement reconciliation. No later reconciliation was found.
- Billing/contract/job claims in the sent explanation and Devin analysis remain attributed, not independently audited against live ledgers. Batch 20% advice was sent, but the original internal analysis expressly said it was not tested on this account.

## Next steps, not performed
Account/billing owner should make and communicate an explicit current credit decision; technical owner should obtain usable job IDs and reconcile statement-level failures plus remaining invoice difference. Agree bounded testing costs and a measurable working-group acceptance gate before further evaluation. Do not duplicate the November 17 response. No outreach, draft, billing, CRM or technical configuration change made here.

## Original November 17 sent response
Coverage: complete newly authored plain-text body, excluding repeated quoted history.

Hi Jeremias,

Thanks for putting the spreadsheet together. We went through every request
in the billing period, and here's how the invoice adds up.

*What the $592.94 covers*
Your plan is billed in credits at $0.0175 per credit. Between Oct 11 and
Nov 11 you used 33,882 credits:

   - *Extract*: 5,491 requests, about 23,000 pages, about $450
   - *Standalone Parse*: 1,122 requests, about 4,100 pages, about $140



*Your pricing*

   - Extract costs about 1.14 credits per page, which is *at most $0.02 per
   page*. Some requests came in a bit lower.
   - Parse is *not* charged on top of Extract. When Extract parses a
   document as part of its own work, that parse is free. Those 5,491 built-in
   parses were billed at $0.
   - Schema size doesn't change the price. Your ~700-field schema costs the
   same per page as a small one.
   - The separate Parse requests are billed on their own: 1 credit per
   simple page and 2 per complex page (pages with tables, which most bank
   statements have). That's the only place page complexity affects the price.



*Failed and retried requests*

   - Every Extract request in this period completed successfully on our
   side, most within a few seconds and all within about 2 minutes.
   - The only requests that errored were 176 Parse requests on files
   flagged as corrupt or unreadable. *None of those were charged.*
   - The codes in your sheet, such as balance_gate_red, extraction_timeout,
   processing_stalled and sfn_execution_failed, come from your own pipeline's
   checks rather than from our API. We'd love to look at the statements that
   fail your balance check together and tune the setup so they pass on the
   first try.




*On the numbers in your sheet*Your estimate uses 3.83 credits per page at
$0.0088 per credit. The real numbers are about 1.14 credits per page at
$0.0175 per credit. At the real price, the ~6,500 pages for those 385
statements come to about *$130*.
We also saw more requests than your records show: 5,491 Extract and 1,298
Parse requests against the 1,477 statements you counted. It might be worth
checking whether some test or retry traffic isn't showing up in your logs.

*Ways to lower your bill*

   - *Batch mode*: send bulk runs with queue_priority set to "batch" for
   20% off.
   - *Skip standalone Parse* if you only use the Extract output. Extract
   already includes parsing at no extra cost, and those calls were about $140
   of this invoice.
   - *Keep Dev runs small*: Dev and Prod requests are billed the same.

Happy to jump on a call to go through any of this.

Best,
Vinnie

## Primary source links and coverage
- [November 17 sent response](https://mail.google.com/mail/u/0/#all/1a1ea0ec8f189855).
- [November 3 customer condition](https://mail.google.com/mail/u/0/#all/1a1a1b7aa1ea1e94).
- [October 21 separate adjustment offer](https://mail.google.com/mail/u/0/#all/1a160a3ba33645ec).
- [November 13 internal analysis](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1794599996069669).
- [November 17 optional-credit draft](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1794928041977579).
- [Earlier preserved customer and internal evidence](../2026-11-17-billing-dispute-review.md).

Read both Gmail threads in full returned coverage (max 100 messages). Gmail search after November 3 for Intriq/domain returned four messages and no next page; latest was November 17 sent response. Public Slack searches Intriq after November 1 and exact $592.94 exhausted; full usage/dispute thread contains six replies through November 17. Exact $339.51 public Slack search returned no results. Private Slack, Teams, support system, live ledger and job outputs were not accessed. Customer spreadsheet was not independently inspected in this check; blank-ID issue is explicitly attributed to the internal analysis. No global absence-of-resolution claim.
