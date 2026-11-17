# Intriq AI billing dispute: November 17 evidence review

## Outcome
No completed credit decision, billing adjustment, substantive customer resolution or completed support walkthrough found in the checked sources. Vinnie's November 13 promise to investigate and reply remains open. No communications, billing changes, CRM edits or draft changes made.

## Primary customer evidence
[November 3 Jess reply](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1a1b7aa1ea1e94) says the team is happy to proceed with the proposed evaluation approach until working-group sign-off before being charged, while objecting that charges continue for a solution that does not work on their end. This is a customer-requested condition, not a verified Reducto agreement to free use or a billing hold. It supersedes the older project statement that no later reply was found.

[November 13 Jeremias request](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1d6718565637e7), 2:45 PM Eastern: disputes value received from the $592.94 October11–November11 invoice. Customer reports 1,477 PDFs, including 385 failed/retried/partial statements and estimates $190–$220 attributable charges. Asks for review/credit or adjustment, otherwise may dispute it, plus rate-card, parse-on-extract and dense-document pricing clarification.

Original customer body (provider character encoding preserved; not independent billing proof):
Hi Josh, Vinnie,
Thanks for your help so far. I'm writing about the $592.94 invoice for Oct 11 â€“ Nov 11. It is much higher than we expected, and I'd like to go through it with you.
We compared our own processing records with the dashboard. Across our Dev and Prod environments, 1,477 bank statement PDFs were processed in that period. 780 were clean on the first attempt and 312 finished without retries, and we have no concerns about those. The other 385 either failed or needed retries before they gave a usable result:

  *   Failed: 97 statements ended red or failed. We were billed pages for them and got nothing usable. We estimate about 1,260 pages.
  *   Retried, still partial: 28 statements went through retries and ended with only a partial result. We estimate about 300 pages.
  *   Green only after retries: 260 statements reached a good result only after being re-run. Their files total about 1,700 pages, but we estimate about 4,900 were billed. About 3,200 of those pages came from the re-runs.

Together, those 385 files account for roughly 6,500 billed pages. That is about $190â€“$220 at the rate implied by your invoice. All of them are PDFs, and none are duplicates or rejected files.
To get reliable results on our statements we have had to run the same files multiple times. We are tightening our own retry logic, but the usage doesn't reflect the value we received. We'd like to review whether failed and unusable extractions, and repeated runs on the same file, can be treated differently on billing.
What we're asking for:

  1.  A review of the failed and retried requests, and a credit or billing adjustment for the amount charged, if not we will need to dispute it on our end.
  2.  Confirmation of our pricing basis. We see about 3.4 to 3.8 credits per page on the dashboard. Please confirm which rate card applies to us, whether parse is billed on top of extract, and whether a dense-document surcharge is being applied.

I've attached a spreadsheet listing each of the 385 statements with its outcome, retry count, estimated pages billed, and Reducto file and job IDs, so you can look up the requests on your side.
Thanks, Jeremias
Attachment: Intriq_Invoice_Usage_Review_Oct11-Nov11.xlsx


[November 13 Vinnie acknowledgment](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1d675378df11bf), 2:49 PM Eastern:
> Hi Jeremias,
> We will look into this and get back to you.
> -Vinnie

## Internal review: attributed claims, not independently audited
Read entire [November13 usage/review thread](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1794599415459759), no further messages. Devin reports:
- Contract: Growth monthly usage-based billing at $0.0175/credit. 33,882 credits × $0.0175 = $592.935, rounding to $592.94 (arithmetic independently consistent, contract/invoice not independently retrieved).
- Approximately $447 Extract plus $134 standalone Parse, with about $12 unmatched. Boundary-job explanation is expressly a guess, not a reconciliation.
- All 5,491 Extract jobs completed technically; 176 corrupt-file Parse failures were allegedly uncharged. Technical completion does not establish usable or accurate extraction.
- Embedded parsing allegedly free; standalone Parse charged separately. Claims approximately $130 for all 385 statements or $95 for extra runs are estimates, not an approved credit.
- Spreadsheet file_id/job_id columns reportedly blank, blocking row-by-row matching. Attachment rows were not independently inspected here.
- Claimed 20% batch discount was read from code, explicitly not tested on this account. Do not present it as account-verified.
- Prior August $3,000 goodwill credit reported; not a new credit or permission for another.
The report explicitly leaves whether to offer credit to Vinnie. Its optional draft credit placeholder is not approval or a completed billing change.

Original internal thread text, secondary evidence:
THREAD: <@U084JJSNTK5|Devin> Can you tell me more about Intriq’s usage in the past 30 days? [Vinnie Vaswani <vinnie@reducto.ai>]

> Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com>: Intriq AI is still active, but usage is well down. Over the last 30 days (Oct 14 – Nov 12) they used about half as much as the 30 days before.

_Last 30 days vs the 30 days before_
• Pages: _27.6K_ (was 65.7K), down ~58%
• Jobs: _12.4K_ (was 23.3K)
• Extract: 23.4K pages, 85% of the total (was 46.6K)
• Parse: 4.2K pages (was 17.7K)
• Split: none (was 1.4K)
_How they use it_
• Usage comes in bursts. They were active on 13 of the 30 days, and big batch days drive most of it: Oct 28 (8.2K pages), Nov 3 (5.2K), Oct 15–16 (~4K each). Last activity was yesterday, Nov 12 (1.1K pages).
• It's mostly Extract with very large schemas, about 680 fields per call on average. Parse runs on the Legacy model in standard mode, not R-1.
• Everything comes from one org on 2 API keys. They have 5 users, all @intriq.ai.
_Bigger picture (pages by month)_
Aug 70K → _Sep 122K (peak)_ → Oct 32K → Nov 6.5K so far

_Money_
• All their prepaid credits are used up. That's the $1.5K and $3K grants from August plus the free starter credits. They are now paying for usage on a monthly invoice.
• Recent Stripe invoices, all paid: Oct 12 $340, Nov 12 _$593_. Their bill went up even though usage dropped, because the credits no longer cover it.
• In Salesforce, Intriq AI is your account, with a "Customer" type and the "Intriq AI Land" opp Closed Won Aug 11 at $0.
The main thing to watch: usage has fallen ~75% since the September peak, and it dropped just as they started paying out of pocket. That could be a good reason to check in.

Sources: Snowflake (pages_daily, Metronome events, Stripe invoices), the Metronome balances API and the Salesforce mirror. <https://app.devin.ai/sessions/707841d997f84cf8addd923345e2b2c4?ts=1794599558628&event=AaHWeB3keuKDQV5Y|[↗︎]>
> Vinnie Vaswani <vinnie@reducto.ai>: I received this email from someone from Jeremias. Can you help answer these questions and resolve any confusion. Please see attached excel spreadsheet

Thanks for your help so far. I’m writing about the $592.94 invoice for Oct 11 – Nov 11. It is much higher than we expected, and I’d like to go through it with you.
We compared our own processing records with the dashboard. Across our Dev and Prod environments, 1,477 bank statement PDFs were processed in that period. 780 were clean on the first attempt and 312 finished without retries, and we have no concerns about those. The other 385 either failed or needed retries before they gave a usable result:
• Failed: 97 statements ended red or failed. We were billed pages for them and got nothing usable. We estimate about 1,260 pages.
• Retried, still partial: 28 statements went through retries and ended with only a partial result. We estimate about 300 pages.
• Green only after retries: 260 statements reached a good result only after being re-run. Their files total about 1,700 pages, but we estimate about 4,900 were billed. About 3,200 of those pages came from the re-runs.
Together, those 385 files account for roughly 6,500 billed pages. That is about $190–$220 at the rate implied by your invoice. All of them are PDFs, and none are duplicates or rejected files.
To get reliable results on our statements we have had to run the same files multiple times. We are tightening our own retry logic, but the usage doesn’t reflect the value we received. We’d like to review whether failed and unusable extractions, and repeated runs on the same file, can be treated differently on billing.
What we’re asking for:
1. A review of the failed and retried requests, and a credit or billing adjustment for the amount charged, if not we will need to dispute it on our end.
2. Confirmation of our pricing basis. We see about 3.4 to 3.8 credits per page on the dashboard. Please confirm which rate card applies to us, whether parse is billed on top of extract, and whether a dense-document surcharge is being applied.
I’ve attached a spreadsheet listing each of the 385 statements with its outcome, retry count, estimated pages billed, and Reducto file and job IDs, so you can look up the requests on your side.
> Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com>: On it. I'll check their 385 job IDs against our records, see what actually got billed for failures and re-runs, and confirm their rate card and how extract and parse are priced. Then I'll draft a reply for you. About 20–30 min. <https://app.devin.ai/sessions/707841d997f84cf8addd923345e2b2c4?ts=1794599708525&event=AaHWemdteCKd8DRX|[↗︎]>
> Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com>: _Short version:_ the $592.94 is billed correctly at their contract price. On our side, none of their "failed" statements were failed Reducto jobs. Every extract job completed, and the only jobs that did fail (176 parses of corrupt files) were not charged. Their dollar estimate also uses the wrong price per credit, which roughly doubles it. If you want to give them something, the real cost of the 385 statements is about _$130_, not $190–220.

_What the invoice is made of (Oct 11 – Nov 11)_
• It's 33,882 credits × $0.0175 per credit = $592.94. They're on the Growth "Monthly Usage-Based Billing" plan, with $0.0175/credit set on their contract.
• Extract: 5,491 jobs, 23.0K pages, ≈ _$447_
• Separate Parse calls: 1,122 jobs, 4.1K pages, ≈ _$134_
• About $12 more is in the invoice but I couldn't match it to specific jobs. I'd guess it's jobs right at the start or end of the billing period, but I haven't confirmed that.
• By API key: one key ≈ $402 and the other ≈ $179. Going by dates, the $179 key is probably their Dev environment. That's my guess from their spreadsheet, not confirmed.
_Their claims vs our records_
• _"Failed, got nothing usable"_: all 5,491 extract jobs finished successfully, and none ran longer than about 2 minutes (half finished in about 1 second). The error codes in their sheet, like `balance_gate_red`, `extraction_timeout`, `processing_stalled` and `sfn_execution_failed`, come from their own pipeline. "Balance gate" is probably their check that a statement's numbers add up, so it's fair to say part of this is about extraction quality on some statements. It's not a case of being charged for failed jobs, though.
• _Failed jobs billed?_ No. 176 parse jobs failed with "corrupt file" errors and were charged $0.
• _Their math_: they used 3.83 credits/page × $0.0088/credit. The real numbers are about 1.14 credits/page × $0.0175, so their price per credit is half the real one and their credits per page are about triple. For Extract, a page costs at most _$0.02_. At that price their own counts give:
– All 385 statements (6,482 pages) ≈ _$130_
– Only the extra runs (re-runs on all 385 plus the first run of the failed ones) ≈ _$95_
• _Volume doesn't match their records_: they count 1,477 statements, but we saw 5,491 extract jobs and 1,298 parse jobs. We also processed about 23K extract pages, roughly 2x what their sheet suggests. Their "3.4–3.8 credits per page" is probably the invoice divided by their own, lower page count.
• _Spreadsheet gap_: the Reducto `file_id` and `job_id` columns are empty in all 385 rows, so I can't check them one by one. If they send job IDs (every API response includes one), I can.
_Answers to their pricing questions_
• _Which price applies_: Growth Monthly Usage-Based Billing at $0.0175/credit. Extract is about 1.14 credits/page ($0.02), and some jobs came out at 1.0.
• _Is parse billed on top of extract?_ No, not when extract does its own parsing. Those 5,491 built-in parses were all $0. Separately, though, they also call Parse on its own, and those 1,122 calls cost about $134. If they only need the extract result, they can drop those calls and save that money.
• _Dense-document surcharge?_ Not on Extract. Their ~700-field schema doesn't cost extra. Their separate Parse calls do charge 2 credits per page for complex pages (tables, which bank statements nearly always have) versus 1 for simple pages. That's the closest thing to a surcharge.
• _Ways to save_: run bulk jobs with `queue_priority: "batch"`. In our billing code that gives 20% off; I read it in the code but haven't tested it on their account. Also drop the separate Parse calls if they don't need them, and keep Dev testing small, since Dev bills at the same price.
_Draft reply (edit as you like)_
> Thanks for putting this together, it made the review easy. Here's what we found:
> • Your Oct 11 – Nov 11 invoice is 33,882 credits at your contract rate of $0.0175/credit. About $447 is Extract (5,491 jobs, ~23K pages) and $134 is standalone Parse calls (1,122 jobs).
> • Every Extract request in the period completed successfully on our side. The jobs that did error (176 Parse requests on files flagged as corrupt) were not charged. The codes in your sheet, like balance_gate_red and extraction_timeout, come from your own pipeline's checks, and we'd love to work with you on the statements that fail the balance check.
> • Pricing: Extract is ~1.14 credits per page (at most $0.02/page). Parse is not charged on top when Extract does its own parsing. Your schema size doesn't add any cost. Standalone Parse calls are 1–2 credits per page depending on complexity, so if you only need the Extract output you can skip them.
> • Ways to lower your bill: send bulk runs with queue_priority "batch" (20% off), and drop the standalone Parse calls if you don't use them.
> • The file_id and job_id columns in the sheet came through empty. If you send the job IDs, we can match each statement to its request.
[Optional, if you choose to offer it: Since retries were part of getting your pipeline tuned, we're applying a $___ credit to your account.]
_Your call:_ whether to give a credit. At their real price, all 385 statements come to about $130, and just the extra runs come to about $95. For context, they already got a $3,000 "Goodwill Testing Credit" in August.

Sources: the Metronome invoice and contract, Snowflake (Metronome usage events, job status records, account pricing table) and our billing code. <https://app.devin.ai/sessions/707841d997f84cf8addd923345e2b2c4?ts=1794599974957&event=AaHWfngtfHGz0dr3|[↗︎]>


## Follow-through
1. Account owner needs a reviewed response to the November13 promise, addressing the customer impact without equating successful API status with successful business outputs.
2. Billing/technical owner should verify contract/invoice and reconcile the unmatched ~$12; obtain usable job IDs for the disputed 385 statements and check quality/retry failures.
3. Separate discretionary credit decision (amount, authority, execution receipt) from investigation. No approved amount found.
4. Confirm whether testing costs/hold or limits and working-group acceptance were actually agreed before further evaluation; Jess's request alone does not change commercial terms.
5. Confirm an evaluation walkthrough/support owner and outcome. No completed support resolution established here.

## Coverage
Retrieved November17, 2026. Gmail `intriq after:2026/11/01` returned four messages, exhausted. Domain-or-amount search since Nov13 returned only dispute and acknowledgment, exhausted. Read both dispute messages and latest two messages of older receipt/evaluation thread. Slack Nov13 onward search exhausted with only unrelated Microsoft-account mention; full Nov13 dispute thread read separately. Broader Slack Nov1 search was not exhausted because older planning posts were nonessential to latest resolution. Support ticket system, billing ledger, spreadsheet attachment, Teams, and current job outputs were not accessed; no global absence-of-resolution claim.
