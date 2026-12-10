# Prep: Instead — "Reducto <> Instead", Thu Dec 10, 3:00–3:30 PM PT (6:00 ET)
**Where it stands:** Closed Won Sep 11 2026: $240K usage commit + $25K Growth fee, term to Sep 11 2027 ([CURRENT.md](../CURRENT.md)). SFDC has an open **Instead | Renewal | Q3 2027** opp, owned by Grace, 1. Discovery, $265K, close 2027-09-11 (SFDC read Dec 10). Production moved to the autorouter Dec 8.
**Goal:** leave with Michael's tax-season numbers and a date to plan capacity before February.
**The one ask:** Michael sends a written Feb–Apr 15 forecast (pages a day, peak hour, planned backfills) by **Fri Dec 18**, and we book a capacity-planning session for the **week of Jan 4** while everyone is still on the call.

## The 3 things that matter
1. **The real problem is the cap, not quality.** Dec 8–9: 89.1% of pages stayed on r-1 mini, 3.5% went to r-1 for quality, and 6.9% (246 whole jobs) went because the 1,000-page mini cap was full. That means 64% of pages sent to r-1 went because of the cap. A 3–5x tax-season morning rush fills mini every day, and the savings shrink. *(Devin, #internal-instead, Dec 9 7:16 PM PT)*
2. **They'll use far less of the commit than they paid for. That's a renewal risk, not an overage.** $82.7K used (34.5%). At December's pace on mini, the full year comes to $152–162K, leaving **$78–88K unused**. Using it all needs 2.0–2.3x December's volume. *(Devin, #vibe-analytics, Dec 9)*
3. **Enterprise only sells if speed at peak matters to them.** Enterprise is $50K vs $25K (+$25K a year). It doubles the caps to 2,000 mini / 4,000 r-1 and allows custom caps. While they're under the commit, the overflow costs them only about $10K over the term. *(Devin, citing Pricing Source of Truth)* Any mid-term upgrade, proration or seasonal cap raise is **[NEEDS APPROVAL]**.

**Opening move (Grace):** "You asked for concurrency analytics, so here's day one on the autorouter: credits per page are down about two-thirds, but most of what spilled to r-1 was the cap, not quality. Tax season will make that worse, so help us size it. What peak do you expect between February and April 15?"

## Who leads commercials
**Grace leads.** She owns the SFDC renewal opp and proposed it herself (#internal-instead, Dec 9 7:07 PM PT). At current volume there's no growth to sell. **Vinnie takes over only if** Michael's forecast is at least 2x today's run rate, or he opens a new workflow (/extract, /split, the Office editor). Agree this with Grace before 3:00 PM. Joseph covers concurrency and throttling.

## Ask Michael (one at a time)
1. Expected peak between February and April 15: pages a day, peak hour, and how many times today's volume (about 125K a day, about 23K an hour)?
2. Is the 6–8 AM PT rush a scheduled batch or users uploading? Could it go to the batch queue (20% off)?
3. Which flows have a user waiting on the result? What latency does each need?
4. At peak, would you rather overflow to r-1 (faster, costs more) or queue on mini (cheaper, slower)?
5. Any backfills like Oct 28 (2.16M pages)? When?
6. Which other document workflows could run through the commit you've already paid for?
7. Who besides you signs off on the renewal and on any change to the plan? *(The economic buyer isn't known yet.)*

## What we owe them
- Better visibility into usage, rate limits and concurrency (promised Oct 12). **Delivery not verified.**
- A correction: the Oct 12 recap quoted "350 batches × 10 = 3,500 pages in parallel". That has been out of date since the Nov 5 page caps (Devin). Joseph should correct it.

## Watch-outs
- Don't open with the unused-commit dollar figure. Frame it as "headroom you've already paid for." The [platform-fee objection](../../../brain/objections/platform-fee-too-high.md) says to show value before discussing price. Trade any concession for something (the [land small, then expand](../../../brain/plays/land-small-then-expand.md) play).
- The Nov 23 renewal note to Michael is unsent, and its math (about $340K a year) is now out of date. Don't use it.
- **Focus habit:** take what's offered. When Michael gives a number, ask "help me size that". Book the January session before the pleasantries.
