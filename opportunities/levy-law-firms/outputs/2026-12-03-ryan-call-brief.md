# LevyLaw Firms: Call Brief for Ryan (Dec 4, 2026)

Published copies: [Google Doc for Ryan](https://docs.google.com/document/d/1IYBG5bsn7KCOaIqok39frQ-ElA-y4X55iEw_KCfKlrw/edit) and [Claude doc](https://claude.ai/artifact/8VY2BkGLwcB1DoExXJGbaP), both private to Vinnie until shared. Vinnie removed the Jul–Aug timeline bullet on Dec 3. Prepared 2026-12-03 from CURRENT.md, Gong/Granola transcripts, the Dec 2–3 Gmail threads, Slack billing threads and the Deal Desk contract register.

**Call:** Fri Dec 4, 2:00–2:30 PM ET, Zoom (Vinnie's invite). Thomas Michael accepted. Nabyl Bennouri invited, RSVP not seen. Joseph declined, so Ryan covers the technical side.

**Goal:** Fix the page-count confusion, agree how they stop paying for a separate Parse step, collect what we need for court-notice normalization, and open the 4–5M page expansion conversation.

## The account in 30 seconds

- **Who:** Levy & Associates (LevyLaw LLC), high-volume collections-litigation firm, Columbus, OH. Thomas Michael (President) is champion, buyer and hands-on developer. Nabyl Bennouri (Rosewood Advisors) is the implementation partner. Erica Penrod is copied on invoice emails.
- **Contract:** Signed Sep 2, 2026, to Sep 1, 2027. $25K/yr platform fee ($2,083.33/mo) + $23K usage commit = $48K. Deep Extract $0.04/page, Extract $0.02/page, Agentic Parse $0.03/page (1 credit = $0.01).
- **Usage:** 42K pages Sep, 149K Oct, 164K Nov. About $12.1K of the $23K usage commit used; at November's pace it runs out around late January (estimate).

## Use cases

1. **PII redaction (live, core).** Deep Extract returns unmasked account/loan numbers, SSNs, DOBs, personal emails and phones with bounding boxes; Levy's app draws the boxes. Runs through a Studio pipeline (Parse, then Deep Extract).
2. **Court-notice extraction (live, small).** Standard Extract called directly; 2,858 pages in November.
3. **New: field normalization on court appearance notices.** ~10K pages/month, 8 fields. Map varied event wording to one of ~30 fixed event types in the JSON for the attorney scheduling app. Zendesk already does document routing. >80% accuracy acceptable; latency flexible.
4. **Expansion:** Replace Nanonets (~$25K/yr). Thomas estimates 4–5M pages/yr (his estimate; confirm pages vs. documents).

## How we got here

- Nov 24: Thomas flagged unpaid invoices, fast page growth, classifier questions.
- Nov 30: Thomas missed the 3 PM call, rejoined 3:38; normalization use case and 4–5M outlook.
- Dec 2: invoice breakdown sent (/pipeline bills Parse separately; /extract includes parsing); normalization email with 4M/5M package teaser; Thomas chose Fri 2 PM.
- Dec 3: Thomas says portal shows 164,474 pages; will stop calling Parse separately; asks us to fix the Studio pipeline and credit back unnecessary Parse calls.

## What Ryan needs to know

1. **Our page count was wrong; his is right.** Parse was 80,985 pages × $0.03, not 161,970 × $0.015. 80,985 + 80,631 Deep Extract + 2,858 Extract = 164,474. Total unchanged.
2. **Credit: acknowledge, don't commit.** November Parse was $2,429.55. Vinnie and Billing decide.
3. **Parse output needed?** Open. Without it, November usage would have been $3,282.40 instead of $5,711.95. Confirm nothing downstream reads Parse output; compare redaction output and bounding boxes side by side first.
4. **Normalization.** Fixed allowed values in the existing Extract call. Empty-on-no-match is untested on Levy docs: offer to test, don't promise. Ask for the ~30 labels, wording variants, 10–20 redacted notices with expected output. Keep raw text beside the normalized value; send blanks to review.
5. **Unpaid invoices.** ~$18.4K open across Sep, Oct, Nov (Nov due Jan 1). Auto-charges failed; Finance checking why. Ask who pays / update payment method. Separate from the credit.
6. **Pricing.** Vinnie promised preferential pricing on the newest Extract model and 12-month 4M/5M page packages. Get figures from Vinnie first. Test any cheaper model against Deep Extract on redaction before switching.

## Suggested 30 minutes

1. 5 min: corrected page count.
2. 10 min: pipeline, Parse output, switch plan and test; credit under review.
3. 10 min: normalization inputs, success measure, owner and date.
4. 5 min: expansion pricing, invoice logistics, next steps.

**Avoid:** promising a credit amount, guaranteeing savings or cheaper-model accuracy, quoting unapproved numbers.

## Sources

- [Thomas Dec 3 invoice reply](https://mail.google.com/mail/u/0/#all/1a23c294ec318a11) · [Vinnie Dec 2 breakdown](https://mail.google.com/mail/u/0/#all/1a238acd2774746d) · [Normalization email + Thomas's 2 PM pick](https://mail.google.com/mail/u/0/#all/1a238b3ff9c95a12)
- [Corrected Parse metering](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1796229504990929) · [Unpaid invoices thread](https://reductoai.slack.com/archives/C09UM59D9DY/p1796239927046899) · [Usage trend](https://reductoai.slack.com/archives/C0BDD08CXJS/p1796321154330269)
- Contract register (Deal Desk contract_status, read 2026-12-03): active, $25K platform + $23K usage commit, term 2026-09-02 to 2027-09-01.
- [Nov 30 Thomas call transcript](../transcripts/meetings/granola/7d569794-f360-42bd-aa47-389d67aafa9e.md) · [Gong archive](../transcripts/meetings/gong/INDEX.md)

Not verified: 4M/5M package figures (not found in Gmail/Slack checks), cause of failed payments, whether Levy needs the Parse output, empty-on-no-match behavior.
