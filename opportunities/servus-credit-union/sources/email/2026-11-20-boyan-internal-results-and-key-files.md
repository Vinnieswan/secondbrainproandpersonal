# Gmail source — Servus internal comparison and next steps

- Provider: Gmail
- Message ID: `1a1fb3328222c4a5`
- Thread ID: `1a18520d16844a39`
- Retrieved: 2026-11-21T14:04:06Z
- Event date: Fri, 20 Nov 2026 23:03:04 +0000
- Gmail URL: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1fb3328222c4a5

## Headers

- From: Boyan Marinov <Boyan.Marinov@servus.ca>
- To: Vinnie Vaswani <vinnie@reducto.ai>
- Subject: RE: Reducto + Servus: mapping architecture, ground truth and next steps
- Date: Fri, 20 Nov 2026 23:03:04 +0000
- Message-ID: <YQBPR01MB10696ED8190AFAB95294FBD2CF7782@YQBPR01MB10696.CANPRD01.PROD.OUTLOOK.COM>

## Original available plain-text message

Hey Vinnie,

Thanks for sending this information including the time to JSON and expected costs. Quamran produced our internal model results as well. I will produce 8 KEY files so we can score the two outputs.

We are preparing to present our findings thus far internally for next Friday. We may not receive a conclusive decision, but we should at least get guidance on next steps.

With regards to the annual platform fee, we have 1 question:
Is the Hybrid VPC deployment model specific to AWS or can it be implemented in Azure ?
It'd be great if we can include this cost component in our presentation. If you have availability, let's set up a touchpoint for early next week to connect on this. Most times on Monday work well or Tuesday after 230PM.

Please let me know if you have any questions. Thanks,

Boyan


Boyan Marinov
Director Capital and Balance Sheet Management|Treasury
T: 780.638.7148
servus.ca|
Instagram
|
Facebook|
LinkedIn
Servus Corporate Centre
151 Karl Clark Road NW
Edmonton, Alberta, T6N 1H5

We think every electronic message we send, including email, helps you become more financially fit.
If you don't agree, you can unsubscribe here to stop receiving them. 
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe).
From: Vinnie Vaswani <vinnie@reducto.ai>
Sent: Friday, November 20, 2026 3:42 PM
To: Boyan Marinov <Boyan.Marinov@servus.ca>
Cc: Ryan Clymer <ryan.clymer@reducto.ai>; Cuong Lieu <Cuong.Lieu@servus.ca>; Yichuan Cao <Yichuan.Cao@servus.ca>; Gary Leung <Gary.Leung@servus.ca>; Quamran Hasan <Quamran.Hasan@servus.ca>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.


Hi Boyan,

Here are the results for the eight Phase 2 statements.

1–2. Pages and time to JSON per statement

These results are from one run using the same configuration Servus has on Downloads, with statements processed in parallel.
Statement
Pages
Time to JSON
2693809 Alberta (combined)
5
3.1 min
B.L. MacLeod PC
8
3.3 min
Canmore Community Housing
36
2.9 min
Dolliver Elite Investments
7
2.3 min
Ironwood III LP
31
2.5 min
Jasper Inn Investments
9
3.0 min
Turnkey Properties
89
2.7 min
Ultimate Autobody
7
3.4 min

Average processing time: 2.9 minutes.
Cost per file: page count × the applicable per-page rate.

Turnkey’s financial statements are only on pages 7–14; the rest is working papers and the tax return. Sending only those eight pages reduces its cost by about 90%.

3. Outputs

Everything is available on the viewer’s Downloads tab<https://apps.reducto.ai/external/servus-extraction-viewer/?tab=dl> under “Phase 2 statements · Nov 18”:

  *   One CSV containing results for all eight statements
  *   Individual JSON files with citations
  *   Draft workbooks in your answer-key layout

Each statement is also available on the Financial statements tab, with every extracted value boxed on its source page.

4. Things worth flagging

Every printed total ties across all eight statements, and every period is filled.

  *   Turnkey: The statements sit inside a year-end package. Extraction successfully picked them out.
  *   Ultimate Autobody: This is an image-only scan. It extracted fully, but it’s a good candidate for your reviewers to spot-check.
  *   Jasper Inn: The embedded text layer has reading errors. We read the figures from the page image, and the totals tie.
  *   2693809 Alberta: These are combined statements for the Cream Compression Group, so matching them to the borrower requires a lookup.
  *   Ironwood: IFRS adoption on January 1, 2024, adds a third balance-sheet column as of that date. It was extracted as its own period.
  *   Canmore: This is a non-profit statement, so it introduces the most new items for your reviewers.
  *   Reference mapping fix: “Due to shareholders” was being moved to equity. We corrected the mapping code. The updated release package, dated November 20, 2026, is on Downloads. The configuration is unchanged.

In response to pricing regarding your expected volume for the Treasury Use Case, the expected pricing for the first year is below. Note that we include an annual platform fee which is fixed and price dependent on the type of deployment Servus would like to proceed with. The options include SaaS, Hybrid VPC, and On-Prem. We can discuss these options on our next call.

Expected Costs for the first year $20 per 1,000 pages ($0.02/page):

  *   Upfront: 300,000 pages → $6,000
  *   Annually: 90,000 pages → $1,800
  *   First year including both: $7,800

During our last discussion, you mentioned aiming to wrap up testing with Quamran this week. Is that still the target, or has the wait for the additional files shifted the timeline?

Best,
Vinnie

On Wed, Nov 18, 2026 at 10:23 AM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote:
Hey Vinnie,

I sent you a batch of 8 Financial Statements for phase 2. Please let me know if you have any questions about them. Please record the following for each of the 8 statements:
1. Cost to process and generate the json output
2. Time to process and generate the json output
3. Same outputs as the previous files processed
4. Any red flags identified in the extraction process

We will work on our end to produce the same.

Regarding your questions, let's assume we'd process 10,000 Financial Statements documents and 10,000 Credit Applications documents upfront, then 3k/3k annually. All PDFs/word files, no spreadsheets. Assume FSs are 10 pages and Credit Apps are 20 pages on average. These are very rough assumptions, but they give us something to work with. These are just for our Treasury use case, I would hope other areas create additional database integrated document extraction pipelines. Thanks,

Boyan


Boyan Marinov
Director Capital and Balance Sheet Management
|
Treasury
T:
780.638.7148<tel:(780)%20638-7148>
servus.ca<https://www.servus.ca/>
|
Instagram<https://www.instagram.com/servusalberta/>
|
Facebook<https://www.facebook.com/servuscu>
|
LinkedIn<https://www.linkedin.com/company/servus-credit-union>
Servus Corporate Centre
151<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Karl<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Clark<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Road<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> NW<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
Edmonton<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
Alberta<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
T6N<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> 1H5<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
[servus.ca]<https://www.servus.ca/>

We think every electronic message we send,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> including email,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> helps you become more financially fit.
If you don't agree, you can unsubscribe here<https://servus.ca/unsubscribe> to stop receiving them.
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe<https://servus.ca/subscribe>).
From: Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>>
Sent: Tuesday, November 17, 2026 3:31 PM
To: Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>
Cc: Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>>; Cuong Lieu <Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Gary Leung <Gary.Leung@servus.ca<mailto:Gary.Leung@servus.ca>>; Quamran Hasan <Quamran.Hasan@servus.ca<mailto:Quamran.Hasan@servus.ca>>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.


Hi Boyan,

Thanks for the update on the additional files. Comparing cost alongside accuracy makes sense.

Reducto provides usage information for individual jobs, which we can use to calculate the dollar cost per statement under the proposed pricing. We can start with two or three of the existing eight financial statements, then provide the same breakdown for the ten new evaluation files. That will give you a comparison using the same documents and the configuration being evaluated.

The credits currently allocated to your account are for testing.

From our conversations with Rajat and the team, I understood there would be an initial backfill of approximately 50,000 documents. Could you confirm whether that means documents or pages? If documents, roughly how many pages does each contain, and are they primarily PDFs or a mix of PDFs and spreadsheets?

After that initial backfill, what monthly processing volume would you anticipate for Treasury? A rough range is fine.

With that information, I can provide preliminary pricing that separates the initial backfill from ongoing usage and makes clear what is included and any additional fees that might apply.

Best,
Vinnie
[Image removed by sender.]

On Tue, Nov 17, 2026 at 11:47 AM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote:
Hey Vinnie and Ryan,

Thank you both for the work on this. I'm still waiting on the 10 additional files we requested. I'll let you know as soon as we get them.

Ryan – I sent the v4 mapping file to Vinnie around 15-20 minutes after sending the package with the 8 KEY files. It only includes an extra tab with information on similar-looking standard_item_ids.

With regards to the evaluation, I think a major source of differentiation could be the cost. So I do plan on getting the cost per extraction for all 10 evaluation files we'll run. The Azure architecture displays this as tokens used which can be translated to dollar cost. Is this something Reducto can provide as well? Are there any other costs beyond the per-page costs? Can we get an exact dollar cost for each of the 10 evaluation Financial Statements? I ask because there is the Credits system on the main Reducto Billing page:
[cid:ii_1a1fac47c7e4cff312]
Or are those just for development/testing purposes? Is it easy to check the cost on 2-3 of the existing 8 Financial Statements?

Thanks,

Boyan

Boyan Marinov
Director Capital and Balance Sheet Management
|
Treasury
T:
780.638.7148<tel:(780)%20638-7148>
servus.ca<https://www.servus.ca/>
|
Instagram<https://www.instagram.com/servusalberta/>
|
Facebook<https://www.facebook.com/servuscu>
|
LinkedIn<https://www.linkedin.com/company/servus-credit-union>
Servus Corporate Centre
151<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Karl<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Clark<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Road<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> NW<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
Edmonton<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
Alberta<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
T6N<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> 1H5<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
[servus.ca]<https://www.servus.ca/>

We think every electronic message we send, including email,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> helps you become more financially fit.
If you don't agree,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> you can unsubscribe here<https://servus.ca/unsubscribe> to stop receiving them.
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe<https://servus.ca/subscribe>).
From: Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>>
Sent: Tuesday, November 17, 2026 9:55 AM
To: Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>>
Cc: Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>; Cuong Lieu <Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Gary Leung <Gary.Leung@servus.ca<mailto:Gary.Leung@servus.ca>>; Quamran Hasan <Quamran.Hasan@servus.ca<mailto:Quamran.Hasan@servus.ca>>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.

Hi Boyan,

Thanks again for putting together the eight answer keys and refining the definitions with us. I’m excited to see how the results turn out as you compare the approaches on the new borrower statements.

When we spoke, you were hoping to run the next round this week. Have you been able to get the additional statements, and do you have a sense of when testing might start and wrap up?

Alongside accuracy, I’d suggest we compare the cost of each approach on the same documents. With Sonnet 5.5, model usage is priced on input and output tokens, whereas Reducto uses per-page pricing. We can help you work through the full cost of each workflow at your expected volume, including any other processing costs, so you have a clear picture alongside the quality results.

Looking forward to seeing what you find.

Best,
Vinnie

On Mon, Nov 16, 2026 at 9:35 AM Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>> wrote:

Hi Boyan,

Thanks for the eight keys. We’re using them as the source of truth for the test set, and none of the revised conventions raised implementation questions: all four are in the configuration now. Noted on the two borrowers left out.

What’s applied (configuration 2026-11-13)

  *   Periods: PIT for every balance-sheet column; FY, FYQuarter, Quarter, FYTD, YTD or Month for income statements. Where a column’s period length isn’t printed, it’s FYTD if a non-December fiscal year end is stated, otherwise YTD.
  *   Operator: no longer selects the item. The same concept gets the same standard_item_id; the operator and the signed amount drive the arithmetic only. Per-share and per-unit figures, counts and percentages get no operator.
  *   Items and wordings: the 166 items in your Standard Item Inventory, plus PROPOSE_NEW and NOT_APPLICABLE. The configuration now also includes your approved wordings for each item as examples, so the boundaries between similar items come from your own table (this updates what I said on Nov 10). Wordings your table maps to two items (property taxes, insurance, interest income) are left out and judged from the statement. Your keys also answered my hotel question, so nothing is needed there.
  *   Current vs non-current: each line keeps the statement’s printed classification. Your documented assumption for unclassified statements fits best in your mapping step, where it applies the same way to both pipelines.

One small note: the mapping file that reached us is labelled FS Mapping v3, with the Standard Item Inventory tab but no Standard Item Definitions tab. If the v4 is a separate file, please send it over and we’ll fold it in before the validation; it’s a single rebuild step.

Where everything is
The viewer is on Version 8, and everything is on its Downloads tab: https://apps.reducto.ai/external/servus-extraction-viewer/?tab=dl

  *   For your engineers: RUNBOOK.md (how to call it, poll, keep citations, run the mapping step, record the configuration version, and the checks before scoring), and the full release package as one zip.
  *   For review: draft workbooks for all 17 samples in your answer-key layout, plus the review queue.
  *   A read-only Studio link with the same run, open until Nov 20: https://studio.reducto.ai/share/md7f0njf4tmbgy3cf6s15vaa7x8j45me

For this week’s validation
A few practices that keep the comparison clean for both pipelines:

  1.  Run the configuration as provided, with deep_extract and citations on. Rebuild it from your latest approved table first (regenerate_config, in the runbook) and stamp the configuration version on every row.
  2.  Score both pipelines the same way: same statements, same scorer, same starting point (raw extraction, or both after the mapping step).
  3.  Agree up front how to score a line whose right answer is a new item; ten new borrowers will bring some. We’d suggest counting it right when it’s flagged PROPOSE_NEW with a proposed name for the same concept, since the final name is your reviewer’s call. Would that work for your scoring?
  4.  Look at more than one run per statement, or at least note the run-to-run variation, and use the totals check (tie_out) to catch a misread before scoring.

Thanks for laying out the possible next steps; we’ll make sure the validation gives the wider group what it needs to decide. If any results look off, for either pipeline, send us the cases and we’re glad to go through them with you. Often it’s a small configuration or input adjustment rather than anything fundamental. And yes, I’d welcome a walkthrough of the updated mapping logic with you or Quamran before the test.

Best,
Ryan

On Fri, Nov 13, 2026 at 1:23 PM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote:
Hey Ryan,

I’ve sent over the eight completed financial statement KEY files for your review. These incorporate several updates to our classification and mapping logic since the previous version, so please use the new KEYs as the current source of truth for the test set.

The main logic changes are:

  1.  Point-in-time periods: We have replaced AsOf with PIT for balance-sheet period identifiers and period types.
  2.  YTD versus FYTD: We now distinguish between calendar year-to-date and fiscal year-to-date periods:

     *   YTD means calendar year-to-date.
     *   FYTD means fiscal year-to-date.

  1.  Standard-item mapping is no longer driven by the operator: We removed the rule that final_total_operator determines an alternative standard_item_id depending on whether the operator is ADD or SUBTRACT. Identical accounting concepts should map to the same standard_item_id. The record-level final_total_operator, together with the signed source amount, will guide downstream arithmetic. The rule didn't translate very well to a solid heuristic.
  2.  Current and non-current classification: Where the statement clearly classifies an item, the KEY preserves that classification. For poorly detailed or unclassified statements, we may apply a documented conservative assumption rather than treating the assumption as an explicit source fact.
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


Boyan Marinov
Director Capital and Balance Sheet Management
|
Treasury
T:
780.638.7148<tel:(780)%20638-7148>
servus.ca<https://www.servus.ca/>
|
Instagram<https://www.instagram.com/servusalberta/>
|
Facebook<https://www.facebook.com/servuscu>
|
LinkedIn<https://www.linkedin.com/company/servus-credit-union>
Servus Corporate Centre
151<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Karl<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Clark<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Road<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> NW<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
Edmonton<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
Alberta<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
T6N<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> 1H5<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
[servus.ca]<https://www.servus.ca/>

We think every electronic message we send,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> including email,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> helps you become more financially fit.
If you don't agree, you can unsubscribe here<https://servus.ca/unsubscribe> to stop receiving them.
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe<https://servus.ca/subscribe>).
From: Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>>
Sent: Tuesday, November 10, 2026 5:33 PM
To: Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>
Cc: Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>>; Cuong Lieu <Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Gary Leung <Gary.Leung@servus.ca<mailto:Gary.Leung@servus.ca>>; Quamran Hasan <Quamran.Hasan@servus.ca<mailto:Quamran.Hasan@servus.ca>>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.


Hi Boyan,

Thanks for the rule and the property-tax example. Understood on scope: no hierarchy and no new prefixes for the POC. Short answers below; the site has the detail.

What the model sees. The model works from the configuration only: your 68 approved standard_item_id values, plus PROPOSE_NEW and NOT_APPLICABLE, with field descriptions and instructions. The FS Mapping table isn’t given to the model. That’s deliberate, because the table makes the decision.

  *   After extraction, a line whose label, statement type, section and operator match an approved row gets that row’s item. It’s a deterministic lookup, the same every run. Lines the table doesn’t cover yet keep Reducto’s suggestion and go to your reviewer. Each approval becomes a row and maps exactly from then on.
  *   For similar items without a table row, such as OPEX_SGA and other_expense, the suggestion comes from the id names and general accounting usage. Adding your boundaries is the suggestion below. (OPEX_other isn’t in the current table.)
  *   So there are no separate table instructions to share. The configuration is plain JSON your team can edit with no retraining. The build notes and reference code show how the table is applied. All three are in Downloads.

Version 7 (Nov 10) is on the site.

  *   Your new-vs-broad rule is now in the description of suggested_standard_item_id. New items use the existing prefixes only.
  *   Property taxes and similar costs: on your samples, Reducto’s COGS_/OPEX_ suggestions for the real-estate borrowers already follow your earlier answer (COGS_ for property businesses, OPEX_ otherwise), wherever the line is printed. One question: should a hotel operator such as 1779994 Alberta (Perfect Hospitality) count as a property business? Once you confirm, we can write it into the configuration.
  *   As before, every value links to where it was read in the document, and a statement that doesn’t tie to its printed totals is held for review. A new read-only Studio link shows the same run, open until Nov 17, and replaces the earlier one: https://studio.reducto.ai/share/md71w53m9773ratmzpqb5b9wc58hz056?processor=kh7crmdz40jaa5w9n6pkj6mqxs8hzvfq&fileId=js7c4d7zjp2ya8ej4vnq37j8ks8hyg9w

A suggestion: one-line definitions for the few items that overlap, such as OPEX_SGA vs other_expense and the COGS_ vs OPEX_ pairs. We’d draft them from your table for you to edit, add them as plain text in the configuration, and test them before sending them over. Would that be useful?

Answer keys. Could you share additional answer-key statements as they’re ready, even a few at a time? We’ll test the current configuration against them, and they’ll show whether the definitions help.

Best,
Ryan

On Tue, Nov 10, 2026 at 9:07 AM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote:
Thanks for making these changes!

Answers to your 2 questions:
1. My current heuristic is not yet fully developed because this decision will ultimately be supported by a Financial Statement Hierarchy table. I'd like to keep the hierarchy out of the current POC so we don't expand the scope unnecessarily. We can add it in a later phase.
For now, please propose a new standard item when either of the following applies:

  *   The source line represents a distinct accounting concept that is not adequately captured by an existing item.
  *   Separately identifying the item could materially affect downstream gold-layer calculations or credit-adjudication metrics, such as EBITDA, DSCR, gross profit, net operating income, liquidity, or leverage.
Please also consider the economic function of the item. For example, determine whether an expense is a direct cost of generating revenue that contributes to gross profit or net operating income, or an operating expense that is deducted later in arriving at operating or net income.
Use a broad existing item when the source does not provide enough detail to support a more specific classification, or when the additional granularity would not meaningfully affect downstream analysis.
2. Similar to my answer above, a Financial Statement Hierarchy table would make this a lot easier to manage. As we're building this out, I'm starting to see the correct architecture, but I don't want to overengineer the POC. An example to consider is a real estate company that must pay property taxes on its income producing real estate and on its head offices. So, we could end up with two property tax income statement items – COGS_property_taxes and OPEX_property_taxes. They would have different parent nodes in the hierarchy. The way the Financial Statement is presented, the industry of the borrower, and other factors will drive this.
But for now, let's try to keep scope manageable and not expand the current set of prefixes. We can establish a more complete and consistent prefix and hierarchy framework for production.


1 Question from me:
I don't see anything in the config explaining to the model how to interpret and use the FS Mapping table. Can you confirm whether the model sees:

  1.  only the enum of approved standard_item_id values; or
  2.  the full FS Mapping table, including source labels, inferred context, headings, sections, statement types, and operators?

If the model only sees the item-ID enum, how does it know the intended semantic boundaries between similar items such as OPEX_SGA, OPEX_other, and other_expense?

If the model does ingest and interpret the mapping table, can you please share the instructions for that? We'd like to use the same instructions for the internal Azure architecture.

Thanks,

Boyan

Boyan Marinov
Director Capital and Balance Sheet Management
|
Treasury
T:
780.638.7148<tel:(780)%20638-7148>
servus.ca<https://www.servus.ca/>
|
Instagram<https://www.instagram.com/servusalberta/>
|
Facebook<https://www.facebook.com/servuscu>
|
LinkedIn<https://www.linkedin.com/company/servus-credit-union>
Servus Corporate Centre
151<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Karl<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Clark<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Road<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> NW<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
Edmonton<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
Alberta<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
T6N<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> 1H5<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
[servus.ca]<https://www.servus.ca/>

We think every electronic message we send,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> including email,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> helps you become more financially fit.
If you don't agree, you can unsubscribe here<https://servus.ca/unsubscribe> to stop receiving them.
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe<https://servus.ca/subscribe>).
From: Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>>
Sent: Monday, November 9, 2026 4:29 PM
To: Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>
Cc: Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>>; Cuong Lieu <Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Gary Leung <Gary.Leung@servus.ca<mailto:Gary.Leung@servus.ca>>; Quamran Hasan <Quamran.Hasan@servus.ca<mailto:Quamran.Hasan@servus.ca>>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.


Hi Boyan and team,

Thanks for today. Here’s the recording: https://us02-20917.app.gong.io/e/c-share/?tkn=1azhfjhnavrzkl72ujyu7577t

Below is what changed, and what Quamran needs to get started.

Version 6 is on the site (Results → Version 6 · Nov 9). It’s one run of the updated configuration in Downloads, and it opens on Artis Crowfoot Village · Financial Statements 2.

The OCI change (Boyan). As you suggested, the configuration doesn’t spell out where OCI sits on the statement. It asks Reducto to classify a new item the way the statement’s own accounting framework would:

“Classify the line as the accounting framework the statement follows would (see fs_accounting_framework), and use the prefix those ids use for that class of item (for example OCI_ for other comprehensive income).”

  *   On Artis Financial Statements 2, “Net change in derivatives designed as cash flow hedges of equity accounted investments” is now proposed as OCI_cash_flow_hedges, and the OCI subtotal as total_other_comprehensive_income.
  *   We also checked the instruction on three public IFRS statements it had never seen: a foreign currency translation line, a fair-value-through-OCI investment and a pension remeasurement each landed in OCI. The translation line matched your existing OCI_foreign_currency; the other two got new OCI names. On a not-for-profit statement, which has no OCI section, nothing was classed as OCI.
  *   New key detail fs_accounting_framework: the framework each statement says it follows (IFRS, ASPE, ASNPO, US GAAP, a basis the document describes itself, or not stated), from printed text only.
  *   The mapping step applies your conventions to new names: prefixes in capitals, the section’s prefix where a line has none, and _add for an expense printed as a negative and added. Before mapping, it also checks each income statement’s operators against its printed totals.

Two questions for you, Boyan:

  1.  When should a line go to a broad item rather than a new one? On lines your table doesn’t cover yet, the main difference between runs is whether Reducto picks a broad item (other_expense, OPEX_SGA) or proposes a new one. A rule from you would make those suggestions steadier. Once your reviewer approves a wording, it maps the same way every time.
  2.  Which prefixes should a new item always carry? Your list mixes prefixed and unprefixed ids for the same section (CL_long_term_debt / long_term_debt, OPEX_SGA / other_expense). Once you confirm, the prefix becomes a fixed rule in the mapping step.

Getting started (Quamran):

  *   Studio: your sample statements read with this configuration, with each value linked to where it was read, plus the configuration itself and code examples. The link is read-only, open until Nov 16, and opens on Artis Financial Statements 2: https://studio.reducto.ai/share/md77tq5y7j0y55ggw7f2nr7s118hw1n8?processor=kh7ankjafz0b38pdfbqjsydxxx8hxd1t&fileId=js7081txp3yj2wab5hm1ym5tzn8hxzyy
Studio shows Reducto Extract’s own output, before the mapping step, so a name like oci_cash_flow_hedges there becomes OCI_cash_flow_hedges on the site.
  *   Downloads on the site: the Nov 9 configuration (so both pipelines can work from the same instructions), the mapping build notes and reference code, the review queue and draft answer keys for all 17 statements.
  *   Changing it: the configuration is plain JSON: field descriptions, instructions and settings. A change such as today’s OCI wording is an edit to that file (or to the fields in Studio), with no retraining.
  *   Docs:

     *   Quickstart: https://docs.reducto.ai/quickstart
     *   Extract: https://docs.reducto.ai/extract/overview
     *   Citations: https://docs.reducto.ai/configs/extract/citations
     *   MCP server (for an agent such as Claude Code or Codex): https://docs.reducto.ai/mcp-server

For the evaluation: as I understand the plan, you’ll grow the answer keys to 5–10 statements this week and run a final test on new statements next week. A few suggestions on scoring, so the comparison stays like for like:

  *   Score both pipelines with the same deterministic check against your answer keys: match each line by statement, period and printed label, then compare standard_item_id field by field. That’s the precision and recall you described, Quamran.
  *   Score after the mapping step, since that’s what lands in Databricks, and keep the raw extraction scores alongside so it’s clear where any difference comes from.
  *   Run each statement more than once on each side. Suggestions on unfamiliar lines can vary between runs for any model, so a single run favours whichever side happens to land well.
  *   Decide upfront how a proposed new item is scored against a broad existing item, for example by your reviewer or an LLM judge against the accounting standards, so neither side is penalised for a reasonable choice.
  *   Include a scan, a spreadsheet and a long statement among the new statements, so the set reflects what your teams receive.
  *   If review time matters, time a reviewer checking a sample of lines on each side. Every Reducto value links to where it was read in the document.

We’re happy to share the scoring approach we’ve used against your two answer keys, and to look over yours once it’s built. When the new statements and answer keys are ready, please send them over and I’ll take a quick pass before your end users start. When you’re ready to look at credit applications and collateral, we can pick those up the same way.

Gary, if anything else comes up in your review, send it over and we’ll answer in writing.
Best,
Ryan

On Fri, Nov 6, 2026 at 3:20 PM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote:
Here is Gary's question. Gary – please feel free to add any other questions you might have.

I had a chance to review the security documentation available through Reducto’s Trust Center. In its Data Retention Policy, it states:
“Our system operates as a stateless API, and therefore does not persist user data, except for data collection purposes in our standard tier to improve our services.”
One of the key risks for using AI services is understanding how data is processed and whether it may be used for training or other service-improvement purposes. The statement above appears to indicate that there are circumstances where data may be collected to improve Reducto’s services.
Do you have an understanding of what this exception covers and whether any Servus data would fall within that exception? Specifically, I would like to confirm whether Servus data could be retained or used for future model training, learning, or other service-improvement purposes at Reducto.
Also, Reducto’s subprocessor list includes Amazon, Google, OpenAI, and Anthropic. Does Reducto have contractual controls in place with these subprocessors that restrict how they can use the data processed through Reducto? In particular, do any of these subprocessors retain data sent through Reducto or use it for model training or service improvement?

Thanks,

Boyan

Boyan Marinov
Director Capital and Balance Sheet Management
|
Treasury
T:
780.638.7148<tel:(780)%20638-7148>
servus.ca<https://www.servus.ca/>
|
Instagram<https://www.instagram.com/servusalberta/>
|
Facebook<https://www.facebook.com/servuscu>
|
LinkedIn<https://www.linkedin.com/company/servus-credit-union>
Servus Corporate Centre
151<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Karl<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Clark<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Road<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> NW<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
Edmonton<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
Alberta<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
T6N<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> 1H5<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
[servus.ca]<https://www.servus.ca/>

We think every electronic message we send,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> including email,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> helps you become more financially fit.
If you don't agree, you can unsubscribe here<https://servus.ca/unsubscribe> to stop receiving them.
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe<https://servus.ca/subscribe>).
From: Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>>
Sent: Friday, November 6, 2026 1:46 PM
To: Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>
Cc: Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>>; Cuong Lieu <Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Gary Leung <Gary.Leung@servus.ca<mailto:Gary.Leung@servus.ca>>; Quamran Hasan <Quamran.Hasan@servus.ca<mailto:Quamran.Hasan@servus.ca>>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.


Hi Boyan,

As promised, the viewer is updated with your answers applied. Here’s what changed, and a few answers to questions in your notes, so everyone has the same picture before Monday.

What’s new on the site: https://apps.reducto.ai/external/servus-extraction-viewer/

  *   Version 5 is now the default. It’s a run of the extraction configuration in Downloads, dated Nov 6, with your answers applied. Each question on the Questions tab shows your answer and what we did with it, and “About Version 5” lists what changed.
  *   Artis non-current totals (c13): the reading was right, but new items were being named from the printed label, and those totals have none. They’re now named from what they total (total_non_current_assets), and every new total follows your total_ / net_ convention. Happy to show it on Monday.
  *   review_queue.json is in Downloads, with a workbook version for your reviewer. We’ll walk through it on Monday.

Your questions

  *   k4 (is it implementable?): yes, to both. fs_inferred_context uses the standard forms when one fits and free wording when none does. Gross margin as a percentage is captured as a non-money line; with a gross-margin item in your table, one rule in the join maps it.
  *   c3 (hierarchy rows): feasible, and most of it needs no model. An _add item takes the same parent as its base item, and the block prefix places a new item under its section. For a genuinely new concept, Reducto can suggest a parent from your hierarchy list, for your reviewer to approve with the item. We’d build it once your hierarchy table exists. Let’s decide on Monday whether it belongs in this validation.
  *   c8 (our recommendation): keep the join exact, and make Reducto’s suggestion the fuzzy step, approved once by your reviewer. proposed_new then simply means the approved item is new to your list.

For Quamran, we’d suggest:

  *   statements Reducto hasn’t seen, with your answer keys;
  *   the same scorer for both systems (we can share the scoring script we use);
  *   three runs of the Nov 6 configuration.

Monday: we’ll start with security. Gary, if you can send your questions ahead, we’ll come with answers. Then the open points on the site, and how Quamran would like to run the evaluation.

Best,
Ryan

On Fri, Nov 6, 2026 at 12:12 PM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote:
Thank you!

Boyan

Boyan Marinov
Director Capital and Balance Sheet Management
|
Treasury
T:
780.638.7148<tel:(780)%20638-7148>
servus.ca<https://www.servus.ca/>
|
Instagram<https://www.instagram.com/servusalberta/>
|
Facebook<https://www.facebook.com/servuscu>
|
LinkedIn<https://www.linkedin.com/company/servus-credit-union>
Servus Corporate Centre
151<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Karl<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Clark<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Road<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> NW<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
Edmonton<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
Alberta<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
T6N<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> 1H5<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
[servus.ca]<https://www.servus.ca/>

We think every electronic message we send,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> including email,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> helps you become more financially fit.
If you don't agree, you can unsubscribe here<https://servus.ca/unsubscribe> to stop receiving them.
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe<https://servus.ca/subscribe>).
From: Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>>
Sent: Friday, November 6, 2026 11:11 AM
To: Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>
Cc: Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>>; Cuong Lieu <Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Gary Leung <Gary.Leung@servus.ca<mailto:Gary.Leung@servus.ca>>; Quamran Hasan <Quamran.Hasan@servus.ca<mailto:Quamran.Hasan@servus.ca>>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.


Hi Boyan,

Thanks, and welcome, Quamran. I’ve extended Monday’s session to 60 minutes (10:00–11:00 am Alberta Time) so we have room for Gary’s security questions and for Quamran’s questions on the evaluation.

I’ll update the viewer today with your answers applied and send additional details by end of day, so everyone has the same picture before Monday.

Best,
Ryan

On Fri, Nov 6, 2026 at 12:05 PM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote:
Hey Ryan,

Thanks for setting up the meeting.

We have a better idea for how we'll approach the evaluation on our side. Quamran from our IT AI Enablement team will conduct the evaluation/benchmarking relative to existing internal solutions. He has experience with existing solutions for other projects so it's a great fit. I've added him to the meeting and I'm bringing him up to speed on everything.

Gary has some security questions as well. Is it possible to extend the meeting to 45 or 60 minutes to ensure we address Gary's, Quamran's, and any other questions? If not, we'll do our best with 30 minutes. Thanks,

Boyan

Boyan Marinov
Director Capital and Balance Sheet Management
|
Treasury
T:
780.638.7148<tel:(780)%20638-7148>
servus.ca<https://www.servus.ca/>
|
Instagram<https://www.instagram.com/servusalberta/>
|
Facebook<https://www.facebook.com/servuscu>
|
LinkedIn<https://www.linkedin.com/company/servus-credit-union>
Servus Corporate Centre
151<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Karl<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Clark<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Road<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> NW<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
Edmonton<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
Alberta<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
T6N<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> 1H5<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
[servus.ca]<https://www.servus.ca/>

We think every electronic message we send,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> including email,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> helps you become more financially fit.
If you don't agree, you can unsubscribe here<https://servus.ca/unsubscribe> to stop receiving them.
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe<https://servus.ca/subscribe>).
From: Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>>
Sent: Thursday, November 5, 2026 11:39 AM
To: Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>
Cc: Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>>; Cuong Lieu <Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Gary Leung <Gary.Leung@servus.ca<mailto:Gary.Leung@servus.ca>>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.


Hi Boyan,

Thanks for the two answer keys and the FS Mapping table. They were exactly what we needed.

Short version

  *   Version 4 runs on your Nov 4 data model and matches every line in your two keys. The few differences, such as five signs, are points for you to decide.
  *   Mapping works the way you described: your FS Mapping table decides wherever it has a row, and Reducto suggests an item by meaning for everything else, for your reviewer to confirm once.
  *   We’ve drafted answer keys for all 17 sample statements, for your team to correct rather than key from scratch.
  *   What we need from you: answers to two questions (c3 and c8), a quick confirmation of four about your keys, and a 30-minute working session.

Everything is in the viewer, starting with a short “Where things stand” summary: https://apps.reducto.ai/external/servus-extraction-viewer/

Version 4 (Financial statements tab)

  *   Your schema changes are in: fs_assurance_level and fs_audit_opinion on each statement; fs_source_headings, fs_source_section, fs_source_type (as printed), fs_inferred_context and final_total_operator on each line; and period_id in your form (FY2024-12-31).
  *   fs_assurance_level and fs_audit_opinion come only from what each file prints. Where a file has no accountant’s report the value is a first pass, and Tara’s file lists an auditor’s report that isn’t included.
  *   Against your two keys, every line matches, and every amount except five Fable Gardens 2018 signs, which we believe your key should show as printed (in brackets); see question k1. Your mapping table was built from these two statements, so this is a format check. An accuracy measure needs keys for statements we haven’t seen; we’d like to agree which ones in the working session.
  *   Every statement goes through a tie-out check: each line, added or subtracted by its final_total_operator, must reproduce the printed totals. On Version 4 (one run, the 16 statements with lines), every checked balance-sheet total and final income figure ties. Reading varies between runs: across three runs of the configuration in Downloads, 93% of checked totals tied, and the check held back 1 to 5 statements per run. Most of the totals that didn’t tie came from amounts printed in brackets, which your answer to c3 settles. That’s what the check is for: a statement that doesn’t tie never loads silently. Intermediate subtotals such as gross profit aren’t checked yet.
  *   Click any value to see where it came from on the page.

Mapping: where Reducto’s inference comes in
We agree that exact matching won’t be enough. Here’s a walkthrough with four of your lines: https://apps.reducto.ai/external/servus-extraction-viewer/?tab=map&ex=infer&step=1

  1.  One Reducto Extract call per statement records every line with its context and, in the same call, suggests one of your standard items by meaning, or a new item when none fits (Amortization → OPEX_depreciation, Deficit → SE_retained_earnings). The suggestion arrives in a new column, suggested_standard_item_id.
  2.  A join in your Databricks matches each line to your FS Mapping table. Where your table has a row, that row wins (existing, exact), the same every time.
  3.  Your reviewer confirms Reducto’s suggestion for the rest (inferred) once. It becomes a row in your table and maps exactly from then on.

Across three runs of the configuration in Downloads, where your table already covers a line, Reducto’s suggestion agreed with it on 93% of line values (1,222 of 1,316); most differences were on totals, where your table decides anyway. In the drafts, your table maps 255 of the 819 printed lines; the other 564 come down to 353 wordings to decide once each. Reducto suggests one of your existing items for 214 and a new item for 103; 36 wordings have no suggestion yet. The 50 most common wordings cover 224 of those lines. Some suggestions will be wrong, which is why a person approves each new wording once. With a few more answer keys, we can measure suggestions on unseen statements and decide whether existing-item suggestions can be accepted automatically and sampled.

For your team (Downloads tab) https://apps.reducto.ai/external/servus-extraction-viewer/?tab=dl

  *   Draft answer keys: one workbook per statement, in your three-sheet layout. Rows that match your table are exact. Highlighted rows carry Reducto’s suggestion: treat them as proposals.
  *   Extraction configuration 2026-11-05, to key against and build on: the schema, every field’s rule, the instructions and the settings. The fields and their meanings are stable; only field rules and allowed values will change with your answers. When your reviewer approves a new item, your pipeline rebuilds the item list automatically (regenerate_config in the reference code), so the next statement already sees it. Approving a new wording for an existing item needs no configuration change at all.
  *   Build notes and reference Python for Cuong: how to call Reducto Extract with the configuration, the tables, match-key rules, the join, the review queue, keeping citations for the audit trail, and the tie-out check.

Questions https://apps.reducto.ai/external/servus-extraction-viewer/?tab=q
Two decide how the join works:

  *   c3: expenses and other amounts printed in brackets and added, where your two operator rules disagree. We propose SUBTRACT, which keeps the operator matching the item’s direction. This one matters most: it’s behind most of the totals that didn’t tie.
  *   c8: what exact and inferred mean.

Four are about your answer keys, so please confirm those. For the other six, we’ll apply our proposal (listed first) unless you tell us otherwise. Answers save as you choose.

Notes to the financial statements
Each line already links to its notes (fs_note_ids). For the content, we’d suggest one Reducto Extract call on the notes pages, keyed by your fs_note_id, in three layers:

  *   a small schema for the notes that drive credit decisions: debt, leases, related parties, commitments and subsequent events;
  *   every other note table as rows (note, caption, row, column, value);
  *   the narrative as text, cited to the page.

We tried the debt schema on Fable Gardens and Tara Energy (one run each): loans, terms, covenants with thresholds, actuals and compliance as stated, and repayment schedules, cited to the page and tying to the balance-sheet debt. You can see it in the Notes preview: https://apps.reducto.ai/external/servus-extraction-viewer/?tab=notes. Happy to take this further when you’re ready; we know the scope is financial statements first.

Good to hear Cuong has data flowing through the API.

Next steps

  1.  You: c3 and c8, plus any proposal you disagree with.
  2.  Us, shortly after your answers: an updated configuration and your two keys, with a short list of changes.
  3.  A 30-minute working session. Would Monday, Nov 9 at 2:00 pm MT or Tuesday, Nov 10 at 9:00 am MT work? Agenda: your answers and the review queue; questions from Cuong’s build; which statements to key next.
Best,
Ryan

On Wed, Nov 4, 2026 at 7:39 AM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote:
Hey Vinnie,

Thanks for following up and sending the recordings. I have been studying the configurations Ryan provided and used them as a starting point for the source of truth Financial Statement files I've been working on. I've gone through multiple revisions and upgrades to the files so I only have 2 completed thus far. I'm trying to be mindful of scope creep so let's focus on Financial Statements for this deeper validation. I have a sample Financial Statement mapping file as well as the two source of truth files. I will send them via Secure File Transfer. Here are the changes to the Financial Statement schema.


  *   Financial_statement_key_details table

     *   New field fs_assurance_level. Allowed values are MANAGEMENT_PREPARED, COMPILATION, REVIEW, AUDIT, UNKNOWN
     *   New field fs_audit_opinion. Allowed values are UNMODIFIED, QUALIFIED, ADVERSE, DISCLAIMER, NOT_APPLICABLE, UNKNOWN

  *   Financial_statement_record table

     *   New field matching_status. Allowed values are "existing" and "proposed_new". We can add more allowed values later but these two should suffice for now.
     *   Slight change to the match_type field – only allow values of "exact" and "inferred"
     *   4 new fields to capture additional context for the record. I added these because of the long term debt example I shared recently. 3 of the fields are to be exactly matching the source material (fs_source_headings, fs_source_section, fs_source_type) and one field that is meant to capture additional inferred context "fs_inferred_context". You can see how I have populated them in the two source of truth files. We cannot enforce exact matching from the mapping to the financial_statement_record standard_item_id using these 4 fields, some inference-based matching is necessary which I think is one of Reducto's toolkit's strengths. fs_source_headings is the same array that you had labeled printed_headings but minor adjustment in what is treated as a heading. Some of what you had labeled as a heading I classified as a fs_source_section. Fs_source_type is the top of page statement definition – usually a variation of "Balance Sheet" or "Income Statement".
     *   1 new field (final_total_operator) to capture whether the numeric value listed in the financial statement should be added or subtracted to get to the final total of the statement. Mostly relevant for income statements. For example, expenses and income taxes can be printed as a positive number but should be subtracted from other totals when calculating Net Income or Comprehensive income. This field should not capture the contribution towards intermediate subtotals, it should capture whether to ADD or SUBTRACT the printed numeric value to arrive at the final total of the relevant statement. The final total for an income statement is generally Net Income or Comprehensive Income. This field is one of the key variables used in the mapping to standard_item_id and should always match exactly with the row being mapped to. It can only have the values "ADD" or "SUBTRACT".

Here's how AI captured my intended architecture design - the operator is the driver for mapping directional concepts such as expenses, tax expenses, recoveries, gains and losses. ADD maps to a positive-contribution concept, such as income, gain or recovery. SUBTRACT maps to a negative-contribution concept, such as expense, loss or tax expense. The printed sign of amount is preserved as source data but has no input on the directional standard_item_id.

I'd like to implement a prefix syntax for the standard_item_id. For example, we have long_term_debt and CL_long_term_debt where CL stands for Current Liabilities and implies that CL_long_term_debt is the current portion of long term debt. Current Liability components should always have CL_ prefix, Current Asset components should always have CA_ prefix, Shareholder Equity components should always have SE_ prefix. I tried to always assign is_aggregation = true records prefixes of either "total_" or "net_" but this is likely not reasonable long term, I'm sure we will run into examples that will subvert this.

Some other updates – Cuong performed some tests on the Reducto APIs using the credits we have and was able to successfully extract data into a local database. Security tests are still WIP.

I have a question regarding the financial statement notes - how would capturing notes work in the final version? They have both tables and long form text – what is a good way to capture that in a structured data format through Reducto's toolkit?

For next steps, can Ryan run a v4 of the Reducto process using these Financial Statement schema changes and source of truth files? If we can anchor at a more stable schema, producing additional source of truth files will be easier. I'd use the Reducto output as a starting point. Please let me know if you have any questions or if you would like to go over the files/changes in a meeting. Thanks,

Boyan

Boyan Marinov
Director Capital and Balance Sheet Management
|
Treasury
T:
780.638.7148<tel:(780)%20638-7148>
servus.ca<https://www.servus.ca/>
|
Instagram<https://www.instagram.com/servusalberta/>
|
Facebook<https://www.facebook.com/servuscu>
|
LinkedIn<https://www.linkedin.com/company/servus-credit-union>
Servus Corporate Centre
151<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Karl<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Clark<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> Road<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> NW<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
Edmonton<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
Alberta<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
,
T6N<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> 1H5<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g>
[servus.ca]<https://www.servus.ca/>

We think every electronic message we send,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> including email,<https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> helps you become more financially fit.
If you don't agree, you can unsubscribe here<https://servus.ca/unsubscribe> to stop receiving them.
You can start getting electronic messages from us again at any time by contacting us (servus.ca/subscribe<https://servus.ca/subscribe>).
From: Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>>
Sent: Tuesday, November 3, 2026 7:38 PM
To: Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>
Cc: Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>>; Cuong Lieu <Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Gary Leung <Gary.Leung@servus.ca<mailto:Gary.Leung@servus.ca>>
Subject: Re: Reducto + Servus: mapping architecture, ground truth and next steps

CAUTION: This email originated outside of Servus Credit Union. Please exercise caution when clicking on links or opening attachments.


Hi Boyan,

Thanks again for the thoughtful feedback on the results. I hope Ryan’s explanation and the configurations he shared were helpful. I’ve also sent over the call recordings so you can share them with Gary and the wider team.

I’m excited about where this project is heading. Getting your financial statements and credit applications into consistent, traceable data in Databricks feels like a strong foundation for what your team wants to build.

You mentioned having an update on the ground truth in the first half of this week. When you’re ready, even one or two completed examples would help us work through the remaining schema details and agree on how we’ll measure success.

From there, let’s align on the POC timing and what you need from us to get testing underway.

Looking forward to working through this together.

Best,
Vinnie

On Fri, 30 Oct 2026 17:20:20 -0700, Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>> wrote:
Hi Boyan, Thanks for the detailed read. *Your questions* 1. *The two “Long term debt (Note 4)” lines (Fable Gardens):* no document-specific configuration. The instructions tell the model to map each line by its label, the heading it sits under, and whether it’s current or long-term, and the item list has both debt items. The first line sits under current liabilities, so it went to the current item, consistently across versions. 2. *The mapping fields* (Version 2 in the viewer): there’s no separate classification step. Mapping happens in the same extraction call as the values, so the model sees the whole statement. - standard_item_id can only be an item from the list. - match_type is *exact*, *known_variation* or *new_label*. The model prefers *new_label* when unsure, so this is what a review queue would sort on. - mapping_note explains anything that isn’t exact. Once your team approves mappings in Databricks, that table decides, and the model only matters for new labels. 3. *The financial statements configuration:* attached as two files, one design for each version in the viewer <https://apps.reducto.ai/external/servus-extraction-viewer/>. - *Version 2:* mapping happens inside extraction, as above. Its instructions are long because they carry rules added while reviewing these 30 files, plus a placeholder item list drafted from your Financials spread. - *Version 3 (new):* extraction records each line as printed, plus the section it sits in. A separate rules-based step, with no model, then assigns the standard item. In production it would run in your Databricks against your approved mapping table. The instructions are shorter, and test results on these files were more consistent from run to run. Your Fable example comes out the same way. The viewer explains the mapping step above the statement lines table. Both are working drafts that we’ll optimize against your ground truth. When the POC kicks off, we’ll set up the chosen configuration in Reducto Studio as a pipeline your team can call directly. *Building a hierarchy:* Parse and Extract don’t produce a hierarchy themselves, but they give an agent strong input to build one: every printed label with its statement, period, amount and citation, and, from the mapping step, a flag on labels that don’t match anything known. From that, an agent can propose items and where they sit, for your team to approve. We’d be happy to build that with you. *Your answers:* all makes sense. We’ll keep mapping scoring loose, leave approvals and annual sales with you, and focus the next credit-application version on the five collateral items you listed. Your ground truth will settle the remaining conventions, such as signs and collateral categories. Looking forward to your update early next week. Best, Ryan On Fri, Oct 30, 2026 at 9:12 AM Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>> wrote: > Hey Ryan, > > > > Thank you for the note. we've been analyzing the results you shared. To > answer your questions: > > 1. We'll have to be a bit more fuzzy with the label mapping when > scoring the results (unless we feed you an explicit mapping table as a > starting point). > 2. The approval process will have to be done on Servus side within > databricks. At this point, let's just discuss technical feasibility and > potential architecture design rather than building the full process. For > building a hierarchy – can the algorithm propose a starting point given the > current set of files? > 3. For collateral, highest value items will be the collateral value, > collateral type (this will have to be another classification algorithm), > collateral-facility relationship (sometimes these can be many-to-many but > in most cases will be one-to-one or many-to-one), total facility lending > amount (collateralized by this particular collateral item), LTV %. > 4. This will need business rules so it is best if we handle it on > Servus side. If the relevant financial statement information is captured, > we should be able to produce it. > > > > > > A few questions from my end. There is one interesting example that had the > following snip in the financial statement: > > As you can see, there are two identical strings "Long term debt (Note 4)". > The model correctly inferred the top one to be > current_portion_long_term_debt: > > 1. How much configuration did you have to define for the model to be > able to make that distinction? > > > > 2. And more generally, how did you implement and configure the > standard_item_id/match_type/mapping_note variables? I assume there is a > context specific AI classification step? > > 3. Is it possible for me to see the current configuration that you > have set up? > > > I'm working on the source of truth as well. I'll give you an update on > this first half of next week. Thanks, > > > > Boyan > > > Boyan Marinov > Director Capital and Balance Sheet Management > | > Treasury > T: > 780.638.7148<tel:(780)%20638-7148> <(780)%20638-7148> > servus.ca<http://servus.ca> <https://www.servus.ca/> > | > Instagram <https://www.instagram.com/servusalberta/> > | > Facebook <https://www.facebook.com/servuscu> > | > LinkedIn <https://www.linkedin.com/company/servus-credit-union> > Servus Corporate Centre > 151 > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > Karl > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > Clark > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > Road > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > NW > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > Edmonton > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > , > Alberta > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > , > T6N > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > 1H5 > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > [image: servus.ca<http://servus.ca>] <https://www.servus.ca/> > > We think every electronic message we send, including email, helps you become more financially fit. > If you don't agree, you can unsubscribe here > <https://servus.ca/unsubscribe> to stop receiving them. > > You can start getting electronic messages from us again at any time by contacting us ( > servus.ca/subscribe<http://servus.ca/subscribe>). > ************************************************************************** > CONFIDENTIALITY WARNING > This information is intended only for the person/entity to which > it is addressed and may be confidential. Any review or use > of any kind other than by the intended recipient is prohibited. > ************************************************************************** > > > ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012ServusCreditUnionv20221012 > > *From:* Ryan Clymer <ryan.clymer@reducto.ai<mailto:ryan.clymer@reducto.ai>> > *Sent:* Wednesday, October 28, > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > 2026 6:48 PM > *To:* Boyan Marinov <Boyan.Marinov@servus.ca<mailto:Boyan.Marinov@servus.ca>>; Cuong Lieu < > Cuong.Lieu@servus.ca<mailto:Cuong.Lieu@servus.ca>>; Yichuan Cao <Yichuan.Cao@servus.ca<mailto:Yichuan.Cao@servus.ca>>; Vinnie > Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>> > *Subject:* Reducto + Servus: mapping architecture, > <https://www.google.com/maps/search/151+Karl+Clark+Road+NW+Edmonton+,+Alberta+,+T6N+1H5?entry=gmail&source=g> > ground truth and next steps > > > > *CAUTION: *This email originated outside of Servus Credit Union. Please > exercise caution when clicking on links or opening attachments. > > > > Hi Boyan, Cuong and Yichuan, > > Thanks for the time today. Attached is the mapping architecture we > discussed. It follows one statement from Azure into your Databricks tables: > Reducto’s cited output lands in bronze, labels resolve against your mapping > table in silver, and once a reviewer approves a mapping, that label always > maps the same way. > > *Questions before the next run*: > > 1. *The 95% target:* does it cover the extracted values only, or the > label mapping too? And should it be measured against the statement as > printed, or against your analysts’ spreads? > 2. *Standard item list:* can you send your hierarchy’s item names, or > should we use your Financials spread as the base list? Who approves new > items? > 3. *Collateral categories:* which categories do you report for > regulatory capital? > 4. *Annual sales:* should consolidated annual sales come from the > printed total revenue line, using 12-month periods only? > > *Ground truth* > As we mentioned on the call, ground truth is the most important piece for > the next step. It’s your team’s own answer for each file: the values > exactly as they should land in your Databricks tables. It’s what we measure > against, so it’s what turns “the output looks right” into an accuracy > number you can trust against the 95% target. > > What we’re asking for: > > - *One row per statement or application,* with your fields as columns. > - *A few extra files we haven’t seen,* held back. The 30 files so far > are what we’ve tuned on, so a fair accuracy number has to come from new > documents. > > Your answer to question 1 decides what goes in it. For example, if mapping > counts toward the 95%, each line also needs the standard item it should map > to. > > We’ll score every field against it, show you each difference with its > source, and tune from there. > > Thanks, > Ryan >
[Image removed by sender.]


--

R
Vinnie Vaswani
GTM-Enterprise Account Executive
vinnie@reducto.ai<mailto:vinnie@reducto.ai> | 201.290.9680<tel:(201)%20290-9680>
reducto.ai<http://reducto.ai/>



--

R
Vinnie Vaswani
GTM-Enterprise Account Executive
vinnie@reducto.ai<mailto:vinnie@reducto.ai> | 201.290.9680<tel:(201)%20290-9680>
reducto.ai<http://reducto.ai/>

[Image removed by sender.]


--

R
Vinnie Vaswani
GTM-Enterprise Account Executive
vinnie@reducto.ai<mailto:vinnie@reducto.ai> | 201.290.9680<tel:(201)%20290-9680>
reducto.ai<http://reducto.ai/>


