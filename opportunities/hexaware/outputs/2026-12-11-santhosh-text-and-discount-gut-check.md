# Hexaware: text to Santhosh and discount gut check (internal)

Prepared Fri Dec 11, 2026 in a Claude chat at Vinnie's request. **Text: Vinnie confirmed in chat on Dec 11 that he sent it to Santhosh. The sent wording wasn't seen and may differ from the draft below.** The pricing section is internal only. Never share it with Hexaware, and never say the platform fee is flexible.

Sources: [Dec 9 commercial call transcript](../transcripts/meetings/granola/2026-12-09-commercial-discussion.md) · [Dec 9 Vinnie/Mel 1:1](https://notes.granola.ai/d/not_qsr833nqxlf677) · [pricing one-pager](2026-12-09-pricing-one-pager.md) · C-0091 (Devin's Dec 8 usage math) · [scorecard](../../../shared/call-coaching-and-feedback/scorecards/vinnie/2026-12-09-hexaware-commercial-not_on2cld80njfdpu.md)

Status check: Santhosh's tier mix (C-0117, due Dec 10) hadn't arrived in Gmail as of the Dec 10 EOD report or this check. WhatsApp isn't visible to Claude.

## Text draft (WhatsApp)

> Hi Santhosh, hope the week's been good. I'm working on the extraction number for Jith and want to make the strongest case internally. Two quick things would help:
> 1. Roughly how your Unstructured pages split across fast / rich text / VLM on recent runs
> 2. On a typical POC, about how many engineer-days go into tuning Unstructured before it's client-ready?
> Ballpark is fine. If it's easier to talk it through, I'm free for 15 min Monday.

Why it's written this way:
- It doesn't mention the platform fee or a discount.
- Question 2 is the value case. It turns the comparison from 1–3¢ against 17.8¢ a page into page fees plus engineering time.
- The Monday offer is a booked next step, which the call didn't get.

## What they pay: the gut check

Jith's figures (self-reported partner pricing, unverified): about 1¢ text, 1.5¢ rich text and 3¢ VLM a page, extraction and rules included, no platform fee. Volume: about 20K pages a month, so 240K a year.

| | Per year | Per page |
|---|---:|---:|
| Unstructured, all text (1¢) | $2,400 | 1.0¢ |
| Unstructured, all rich text (1.5¢) | $3,600 | 1.5¢ |
| Unstructured, all VLM (3¢) | $7,200 | 3.0¢ |
| Unstructured, plausible blend (e.g. 50/30/20) | ~$3,700 | ~1.55¢ |
| Reducto as quoted (fee $25K + processing $12,950 + agent $4,800) | $42,750 | 17.8¢ |
| Reducto without the platform fee | $17,750 | 7.4¢ |
| Reducto split + extract only | $12,950 | 5.4¢ |

- **They're likely paying $3–7K a year. The quote is $42,750, so the gap is about $35–40K.**
- The platform fee is 58% of the quote, and it's the line with nothing to compare against on the Unstructured side.
- Even with no platform fee, Reducto costs 2–5× Unstructured per page. Discounting won't close that gap. Only the engineering-time argument can.

## How to discount without showing the flexibility

1. **Protect the per-page rates.** Hexaware will resell or white-label Reducto. Whatever extract rate goes on this paper becomes the reference price for every client deal they bring. Cutting the per-page rate costs far more than this deal is worth.
2. **Concede on the fixed fee, and make it look earned.** On the call you said the platform fee "might be tough" to discount. That helps: a cut now reads as a leadership exception, not slack.
3. **Use Jith's own words.** He asked to "buy X amount of consumption credits." Turn the platform fee into a prepaid credit pool, so every dollar is spendable usage. That removes the line he can't benchmark.
4. **Free technical levers first.** Devin's Dec 8 math says regular Split instead of Deep Split, where accuracy holds, takes usage from about $1,070 to about $770 a month (about $3.6K a year). That's solutioning, not discounting.
5. **Trade every give.** Get signature before the Jan 27 Unstructured expiry, two named client POCs or referrals in Q1 (Santhosh already agreed in principle), a purchase board date, and ideally a logo or case study.

**Gut-check range (needs Deal Desk; the plan floors weren't readable today):**
- Open around $28–30K: a reduced fee plus usage.
- Target about $22–25K: a credit pool that covers usage plus some fee.
- Walk away near $18–20K: usage plus agent at quoted rates, with the fee fully converted to credits.

Below that, you're pricing to Unstructured, and Atlas won't win that comparison.

**What would make $20–25K defensible to Jith's board:** if a POC costs even 1–2 engineer-weeks of tuning and they run 8–12 POCs a year, the saved time is worth more than the $15–20K difference. This is illustrative only. Santhosh's answer to question 2 supplies the real number.

## For Mel (C-0119)
The Q4-or-Q1 answer is already on the record. Jith said "January for sure, not before that": Q4 budgets are locked and a PO books immediately. A discount won't buy December, so don't use one to try.
