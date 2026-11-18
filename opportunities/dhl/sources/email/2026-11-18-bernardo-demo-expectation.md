# Bernardo GSC demo expectation refresh — November 18, 2026

Read on November18 before the 3 PM ET meeting. Provider evidence: Gmail full thread, Google Calendar full event, Slack full build thread (parent and all11 replies). No new demo run, page mutation or outreach.

## New customer-facing seller message
[James message](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1ef52e58e07e2f), sent November18 at15:42:29 UTC /10:42:29 AM ET to Bernardo, Vinnie and James:

> Hi Bernardo, Hope you enjoyed your holiday on Monday. We've been preparing a tailored demo for how Reducto can automate the processing of bills of lading and clearance documents. We also just yesterday talked with the Global Forwarding branch in New Zealand and found some interesting use cases for them. Excited to explore more. Best, James

The calendar message states November18 3–3:30 PM Eastern and includes Zoom. Existing agenda promises10 minutes current setup,10 minutes live demo with relevant documents (customer documents if supplied),10 minutes fit/next steps. This is a seller-created expectation, not evidence a live demo was rehearsed or a customer sample received.

## Current calendar / reply status
Event6907ujjuvr19oaj6igpuohqirp remains November18 3–3:30 PM ET; Vinnie organizer; James/Vinnie accepted; Bernardo needsAction. Zoom remains in description/location. Calendar status confirmed does not establish attendance. Targeted Gmail afterNovember17 returned this reminder, James's acceptance and Bernardo's prior counterproposal, no newer customer reply or attachments.

## Internal evidence and readiness
The full November6 build thread below corroborates yesterday's rendered page: API Parse/Split/Extract were run, but the Atlas workflow only typechecked/compiled and was not invoked. No later Bernardo build confirmation surfaced in bounded Slack Bernardo search afterNovember5 or DHL search afterNovember16. Scope is accessible search evidence, not proof no work exists elsewhere.

Important link distinction: Devin reports https://apps.reducto.ai/pTmJ09lGfS1230BK7PfgcA is the customer share URL, expiring November20. The canonical /external/dhl-gsc-americas/ URL is internal-only without temporary access. Expiry is builder-reported, not independently checked against current share metadata. Yesterday's browser successfully opened the short URL and rendered the page. Today's web-fetch tool could not access it; no claim of fresh live accessibility is made.

Stale November11 11:30 CTA was visible yesterday and matches November6 build instructions. No evidence of correction found. Do not present old page timing as current invitation.

Recommended pre-call actions (not completed): open/rehearse the exact intended demo with James, confirm whether screen-sharing precomputed API results or executing an Atlas workflow, correct stale CTA through authorized owner if re-sharing, keep sample provenance clear, and verify the share URL before sending. Do not promise customer-specific savings or transfer Todd's economics to Bernardo. Preserve discovery-first conversation and human customs judgment.

## Full accessible build thread
=== THREAD PARENT MESSAGE ===
From: James Gashi <james@reducto.ai> (U0BQMCRHVHQ)
Time: 2026-11-06 12:11:46 EST
Message TS: 1793985106.248959
<@U084JJSNTK5|Devin> Create me a landing page for <https://www.linkedin.com/in/bernardo-londono-94643323/|linkedin.com/in/bernardo-londono-94643323>, who heads GSC at DHL Americas. It should contain an example Atlas pipeline showing how Reducto can cut time on manual review for documents like bills of landing, invoices and customs documents. Find real public documents online, do not synthesize.

=== THREAD REPLIES (11 total) ===

--- Reply 1 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:11:54 EST
Message TS: 1793985114.461369
On it — building a landing page for Bernardo Londoño (DHL GSC Americas) with an Atlas pipeline demo over real public BOLs, invoices and customs docs. <https://app.devin.ai/sessions/6695a9d960bd4ba7ae8b21d2fa28f560?ts=1793985111943&event=AaGx2GeHcGG5KLs3|[↗︎]>

--- Reply 2 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:36:15 EST
Message TS: 1793986575.087319
:globe_with_meridians: <https://dhl-gsc-am-ricas-page--057a499f.preview.devinapps.com|Open preview: DHL GSC Américas page>

--- Reply 3 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:37:51 EST
Message TS: 1793986671.364679
The page for Bernardo is ready to preview. It is not published yet. I sent the preview link as a separate card in this session.

*The documents:* a real import packet from a public court exhibit, _L.F.R. Carli v. Pacific Lumber_, S.D. Tex. 4:22-cv-03582, Doc 1-1, pages 5 to 13 (<https://storage.courtlistener.com/recap/gov.uscourts.txsd.1892515/gov.uscourts.txsd.1892515.1.1.pdf|source PDF>). It's 9 pages for one shipment from Brazil to Houston:
• purchase order
• commercial invoice
• forwarder invoice
• delivery order
• packing list
• house bill of lading (3 pages)
• CBP 7501 entry summary
Nothing is synthesized, and the page labels the documents as a public sample, not DHL records.

*What I ran:* real Reducto Parse, Split and Extract on the packet. Parse is `e250f67d`, Split is `545b734f` and Extract is `d9078e76`. Extract returned 176 cited values.

*The Atlas pipeline:* the workflow goes split, then extract, then cross-checks, then a branch that sends failures to a broker review step. It typechecks and compiles with the Atlas SDK. It has not been invoked on Atlas; the values on the page come from the API runs, and the page says so.

*What it found:* 7 checks pass and 5 go to a broker. All 5 are real disagreements in the filed documents:
• *Quantity:* the entry says "570 M3", but the invoice is 152.71 m³. 570 is the unit price.
• *Weight:* the entry's gross weight is the invoice's net weight.
• *Thickness:* the tariff description says "<6MM", but the goods are 12.5 mm.
• *Export date:* it equals the import date, but the bill of lading shows "on board 01-Feb-22".
• *Duties:* the forwarder billed USD 7,373.93 in duties, while the entry totals USD 4,849.63.
*On time saved:* the page doesn't claim a figure. It proposes measuring review minutes per entry, clean-pass rate, misses and cost per accepted entry on a sample of 20 to 50 of DHL's packets.

*Checks on the page:*
• The QA script passes, with two warnings about hard-coded logos and no story cards.
• No console errors and no horizontal scroll at 1440px or 390px wide.
• No em dashes.
*How it's pitched to Bernardo:* the page says "Prepared for DHL Global Service Center Américas" and doesn't use an exact title. It's signed by you and Vinnie, with your booking link.

Reply "publish" and I'll deploy it at the `dhl-gsc-americas` route with temporary auth and register it in VibeContent. <https://app.devin.ai/sessions/6695a9d960bd4ba7ae8b21d2fa28f560?ts=1793986661647&event=AaGx8A0PcRC9OLkQ|[↗︎]>

--- Reply 4 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:37:54 EST
Message TS: 1793986674.092499

Files: desktop-top.png (ID: F0CGFC12TFS, image/png, 339.1 KB), desktop-flags.png (ID: F0CFQMLTWHJ, image/png, 137.5 KB), mobile-top.png (ID: F0CGFC1PZLY, image/png, 92.8 KB)

--- Reply 5 of 11 ---
From: James Gashi <james@reducto.ai> (U0BQMCRHVHQ)
Time: 2026-11-06 12:42:09 EST
Message TS: 1793986929.498239
Replace the content of the "Next Step" card with information about our meeting next Wednesday at 11:30, with a reminder to accept the invitation if he found the content of the page interesting. On top of that, cut some of the technical jargon as this is a non-technical prospect.

--- Reply 6 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:42:20 EST
Message TS: 1793986940.866749
On it. I'll replace the next-step card with the meeting on Wednesday, November 11 at 11:30 and a reminder to accept the invite, and I'll simplify the copy for a non-technical reader. <https://app.devin.ai/sessions/6695a9d960bd4ba7ae8b21d2fa28f560?ts=1793986939663&event=AaGx9EsPdgGWMaa8|[↗︎]>

--- Reply 7 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:46:39 EST
Message TS: 1793987199.725299
I've made both changes. The preview link in this session now shows the new version. Nothing is published.

*Next step card:* it now reads "See you Wednesday, November 11 at 11:30". The text says we'll walk through the example and talk about where document review takes the most time in the Global Service Center Américas. It then asks him, in bold, to accept the calendar invitation if the page was useful. I took the booking link out so it doesn't compete with the invite. The only button left is "Email James and Vinnie". The nav button now says "Wednesday 11:30".

*Plainer language:*
• The six steps are now called Receive, Sort, Read, Compare, Route and Broker review. The code names are gone.
• The workflow code, job IDs and raw output files moved into an optional "For your technical team" section at the bottom. The code itself is folded away there.
• The check cards use everyday wording. For example, "Customs entry is matched to the shipment" replaces "tied through the master bill", and "Duty and fees add up" replaces "MPF/HMF recompute". The extracted fields have readable labels.
*Please check one thing:* I wrote the time as 11:30 a.m. Bogotá and New York time. The two are the same in November. Tell me if the invite is in another time zone.

The QA script passes, and there's no horizontal scroll at 390px. Say "publish" when you're ready. <https://app.devin.ai/sessions/6695a9d960bd4ba7ae8b21d2fa28f560?ts=1793987192733&event=AaGx-CeddHCK_Dev|[↗︎]>

--- Reply 8 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:46:41 EST
Message TS: 1793987201.464459

Files: desktop-next.png (ID: F0CFP0DR2D7, image/png, 137.7 KB), mobile-next.png (ID: F0CFQQ3LYVA, image/png, 88.7 KB)

--- Reply 9 of 11 ---
From: James Gashi <james@reducto.ai> (U0BQMCRHVHQ)
Time: 2026-11-06 12:48:04 EST
Message TS: 1793987284.458049
publish

--- Reply 10 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:48:11 EST
Message TS: 1793987291.332119
Publishing now at the `dhl-gsc-americas` route with temporary auth. I'll send the link when it's live. <https://app.devin.ai/sessions/6695a9d960bd4ba7ae8b21d2fa28f560?ts=1793987289473&event=AaGx-aGBf1GTyGnp|[↗︎]>

--- Reply 11 of 11 ---
From: Devin <botuser-T061S1UNK6C-B084M71MLDS@slack-bots.com> (U084JJSNTK5)
Time: 2026-11-06 12:50:06 EST
Message TS: 1793987406.790539
The page is live. Send Bernardo this share link: <https://apps.reducto.ai/pTmJ09lGfS1230BK7PfgcA|apps.reducto.ai/…>

It expires on November 20, so it covers Wednesday's meeting with a week to spare. The plain address, <https://apps.reducto.ai/external/dhl-gsc-americas/|apps.reducto.ai/external/dhl-gsc-americas>, returns "not found" to anyone outside Reducto; that's how the temporary access is meant to work. People signed in to Reducto can still open it.

I opened the link and the new version of the page loads.

Visits and clicks on the "Email James and Vinnie" and "Wednesday 11:30" buttons are being counted. They'll show up in the VibeContent studio's Impact tab under `site_dhl-gsc-americas`, which is also how the page is now listed in the studio library. <https://app.devin.ai/sessions/6695a9d960bd4ba7ae8b21d2fa28f560?ts=1793987402326&event=AaGx-1pWcSCF9_gI|[↗︎]>

