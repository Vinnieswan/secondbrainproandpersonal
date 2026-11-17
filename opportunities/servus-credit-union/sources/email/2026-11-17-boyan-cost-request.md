# November 17, 2026 — Boyan requests comparable per-statement costs

Retrieved 2026-11-17 via Gmail and read-only Studio MCP. This update supersedes the earlier same-day statement that no customer reply had arrived.

## Original new message text (quoted historical chain omitted)
Source: [Gmail message](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1ea681020d75a1)
Message ID: 1a1ea681020d75a1; thread: 1a18520d16844a39.
From Boyan Marinov to Vinnie and Ryan; CC Cuong, Yichuan, Gary, Quamran.
Sent November 17 at 11:47:13 AM America/New_York.

Hey Vinnie and Ryan,

Thank you both for the work on this. I'm still waiting on the 10 additional files we requested. I'll let you know as soon as we get them.

Ryan – I sent the v4 mapping file to Vinnie around 15-20 minutes after sending the package with the 8 KEY files. It only includes an extra tab with information on similar-looking standard_item_ids.

With regards to the evaluation, I think a major source of differentiation could be the cost. So I do plan on getting the cost per extraction for all 10 evaluation files we'll run. The Azure architecture displays this as tokens used which can be translated to dollar cost. Is this something Reducto can provide as well? Are there any other costs beyond the per-page costs? Can we get an exact dollar cost for each of the 10 evaluation Financial Statements? I ask because there is the Credits system on the main Reducto Billing page:
[cid:image002.png@01DD7680.FFB275C0]
Or are those just for development/testing purposes? Is it easy to check the cost on 2-3 of the existing 8 Financial Statements?

Thanks,

Boyan


Coverage: Full new-message text above. Quoted thread omitted as duplicated history. Billing screenshot image002.png (24,971 bytes) was returned as attachment metadata but not inspected, so no screenshot values are claimed.

## Findings
- The ten additional statements are still pending. Boyan promises notification when received, not a testing start/end date.
- He explicitly considers cost a potential major differentiator and wants exact dollar costs for each of ten final-evaluation statements, clarification of any charges beyond per-page costs, an explanation of credits, and an initial check on two or three existing eight statements.
- Boyan says he sent v4 to Vinnie 15–20 minutes after the eight-key package. This establishes his account, not Ryan's receipt or application.
- Gmail secure-transfer search after Nov12 returned two notices, Nov13 12:42:40 and 1:20:13 PM ET: message IDs 1a1d60122872bb94 and 1a1d62382a3920d1, thread 1a1d60122872bb94. Both identify Boyan as sender and require sign-in to access the message/files. Their spacing is about 37.5 minutes, not the recalled 15–20; do not assume which contains v4. No filename or transfer contents verified. The later notice is a concrete candidate for internal retrieval.

## Read-only Studio verification and cost gap
Connected production Studio exposes pipeline configuration, not billing or completed-job usage endpoints. Servus Nov13 configuration pipeline k97e2p4qafb74tmwbvgk5axmnh8hyhbg is accessible: listing reports 18 files; configuration contains Parse then Extract. Parse uses r-1 / standard OCR; Extract has deep_extract and citations enabled. This verifies configuration only, not the processing history of particular files or a charge.

No account-specific rate card, dollar-per-credit conversion, per-job credits, billable page counts, or cost ledger was returned by available Studio reads. Consequently exact costs for two or three existing statements cannot be responsibly computed here. The 18-file count is not a count of billable pages or proof all files were processed.

Targeted exhausted Gmail search for Servus pricing/credits/invoice/quote found correspondence but no verified accepted rate card. The older Nov9 credit arithmetic discrepancy remains unresolved. Do not repeat either historical number as actual cost or claim credits apply only to testing.

## Required next evidence
Internally retrieve the later Nov13 protected transfer and confirm the Definitions tab was applied. Obtain the actual Servus billing terms and existing completed job records for 2–3 agreed statements: file/job identifier, page count, each charged processing step, credit debit, applicable dollar conversion and treatment of retries or trial credits. Separate evaluation usage cost from production commercial terms and any external Azure/Databricks charges. No new customer processing is needed merely to audit existing jobs.

No new extraction run, customer-file upload, share-link creation, message, draft, price commitment, or source-system mutation was made.
