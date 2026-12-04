# Slack bullets for Ryan before the Dec 4 Thomas call

- Drafted: December 4, 2026, ~12:50 PM ET, for Vinnie to send Ryan before the 2:00 PM ET call.
- Source: internal Slack thread in C08U6KF4AGM, parent ts 1796239937.766569 (Joseph, Devin, Vinnie, Dec 2–4). Copy: [sources/slack/2026-12-02-parse-vs-extract-thread.md](../sources/slack/2026-12-02-parse-vs-extract-thread.md).
- Run-rate figures and the r-1 Parse change are Devin's answers in the thread, not independently verified. Not sent by Claude.

---

Ryan, context from the internal thread for the 2pm with Thomas:

• *Why he's paying for Parse:* Levy calls our Studio `/pipeline`, which bills Parse as its own step ($0.03/pg, Agentic Parse is on) and then Deep Extract ($0.04/pg) = $0.07/pg. Calling `/extract` directly includes parse at $0, so he'd only pay $0.04 (Deep) / $0.02 (Standard). His court-notice Standard Extract calls already hit `/extract` and paid nothing for parse.
• *Does he need the parsed output?* On the Aug 27 call he said that for redaction he only uses the PII bounding boxes. But Joseph remembers him wanting to save parsed outputs anyway, and on Aug 31 he mentioned Parse + Extract for future attorney-review agents. Ask him directly before anyone changes anything.
• *Can we fix it on our side?* No. A Studio pipeline with Extract always runs parse → extract as two billed steps. The fix is on his side: swap `/pipeline` for `/extract`. Offer to send the exact `/extract` JSON config exported from his Studio pipeline, and ask who owns that code change (him or Nabyl).
• *His 164,474 page count is right:* Deep Extract 80,631 + Standard Extract 2,858 + Parse 80,985 = 164,474 physical pages. My Dec 2 email showed 161,970 for Parse because Agentic Parse bills as 2 units/page at $0.015. Same $2,429.55, and the $7,795.28 invoice total doesn't change.
• *Credit request:* He's asking us to credit the unneeded Parse ($2,429.55 for Nov, plus whatever was on Sep/Oct). No decision yet. Acknowledge it, don't commit, and say I'll follow up.
• *Run rate:* Through `/pipeline` they're at ~1.9–2.2M pages/yr. Extract-only roughly halves that to ~1.0–1.1M pages/yr (~$40–44K/yr at $0.04). That's still well above the $23K usage commit, which only covers ~575K Deep Extract pages/yr. His 4–5M/yr number is the Nanonets-replacement expansion, not today's volume.
• *Parse pricing is changing:* the new `r-1` Parse ($0.01/pg flat, no 2x agentic charge) reportedly becomes default Dec 7. It only matters if he keeps Parse. Don't quote it until we've confirmed it.

Full brief: https://docs.google.com/document/d/1IYBG5bsn7KCOaIqok39frQ-ElA-y4X55iEw_KCfKlrw/edit
