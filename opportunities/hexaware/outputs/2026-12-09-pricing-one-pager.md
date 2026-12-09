# Hexaware: Atlas Year-1 pricing one-pager, for Wed Dec 9, 9:00 AM ET
Updated Tue Dec 8, 2026, evening. For the call with Jith. **Not a quote.** Nothing sent. Pricing approval is still open under C-0091.

## Customer-facing

Year 1 at 20,000 pages a month (Santhosh, Dec 8).

| Line | Amount |
|---|---:|
| Platform fee | $25,000 |
| Document processing (Deep Split + Extract, list) | about $12,950 |
| Agent processing ($20 per 1,000 pages) | about $4,800 |
| **Total** | **about $42,750 a year (about $3,560 a month)** |

Agent processing is the step that checks and routes each packet. It is priced per page, at $20 per 1,000 pages.

### Talk track
- Lead with the total and the end-to-end mortgage-packet outcome.
- Explain agent processing as the step that checks and routes each packet, priced per page.
- Close on the partnership: this is the internal land, and partner pricing is set separately.

Endpoints stay at list: Deep Split $40 per 1,000 pages, Extract $20 per 1,000 pages. No charge for Aggregate or Lookup nodes. Edit is $0.06 per page only when it runs; this workflow does not use it.

## INTERNAL — do not show or say this

Cost, margin and markup stay in this section.

Vinnie set a **50% margin** on 2026-12-08, after Deal Desk (Ibrahim, no roster code) said agent usage is priced at about 50–60% margin and is flexible by deal. He is not sure agent billing is built. This replaces the earlier no-markup and 20%-markup options.

### Precise recomputation

Devin's Dec 8 stack, already in the account log: at 20,000 pages a month and a $25,000 platform fee, **$3,366.49 a month ($40,397.92 a year) with agents at cost**, and **$3,407.33 a month with a 20% markup**.

The markup gap is the cost basis:

- $3,407.33 − $3,366.49 = $40.84 a month.
- $40.84 is 20% of cost, so cost = $40.84 / 0.20 = **$204.20 a month**.
- $204.20 / 20,000 pages = **$0.01021 per page** (the log states this as about $0.0102 per page).
- $204.20 × 12 = **$2,450.40 a year** at cost.

At a 50% margin, price = cost / (1 − 0.50) = 2 × cost:

- $204.20 × 2 = **$408.40 a month**.
- $408.40 / 20 = **$20.42 per 1,000 pages**, which rounds to **$20 per 1,000 pages**.
- At that page rate: 20 × $20 = **$400.00 a month = $4,800.00 a year**.

Document processing, backed out of the same stack. The platform month is $25,000 / 12 = $2,083.33:

- $3,366.49 − $2,083.33 − $204.20 = **$1,078.96 a month**.
- $1,078.96 × 12 = **$12,947.52 a year** (about $12,950).
- The earlier one-pager line of about $12.8K was the flat estimate (Deep Split on every page at $40/1K = $9,600, plus Extract on about 68% at $20/1K = $3,264, together $12,864). The call uses the $12,947.52 back-out, not that flat estimate.

Customer-facing total, exact:

- $25,000 + $12,947.52 + $4,800.00 = **$42,747.52 a year**.
- Month: $2,083.33 + $1,078.96 + $400.00 = **$3,562.29** (about $3,560).

$42,747.52 does not carry the $100K Salesforce amount. A second team or a written step-up would. Do not quote another account's rates.

## Open items
- [ ] **After the call:** confirm with Ibrahim that $20 per 1,000 pages can go on the order form as a plain page rate. Agent billing may not be built. (C-0091)
- [ ] **Roadmap deck for Santhosh (C-0022):** still unsent. The deck goes to Santhosh before the call.
- [ ] **SE confirmation:** Ryan Clymer (no roster code) declined. Abhi was offered a seat and has not confirmed. Go commercial, and park technical questions for Fri Dec 11 if he is not there.
- [ ] **Live credit balance (C-0052):** no runs since Nov 26.

Sources: this file's prior draft; Devin's Dec 8 stack in `CURRENT.md` and C-0091; [v2 prep](2026-12-09-prep-commercial-discussion.md); Granola `not_ml21p62ry6nhkp` (P04, Dec 8); Slack `#vibe-coding` `p1796739027639799`.
