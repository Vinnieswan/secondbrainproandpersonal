# Slack thread: Levy Parse vs Extract billing (internal)

- Provider: Slack (reductoai), channel C08U6KF4AGM, parent ts 1796239937.766569
- Link: https://reductoai.slack.com/archives/C08U6KF4AGM/p1796239937766569
- Event time: Dec 2, 2026 2:32 PM ET to Dec 4, 2026 12:48 PM ET (parent + 14 replies)
- Retrieved: Dec 4, 2026 ~12:50 PM ET via Slack connector (slack_read_thread). No more pages.
- Coverage: the human messages below are verbatim. The Devin bot replies are condensed: their facts and figures are kept, and their wording is shortened. The email drafts in replies 3, 4, 6 and 8 are not reproduced. Attached screenshots (F0CQEL44XLG, F0CQEL68WRE, F0CPNSZBZ3K) were not opened.

## Messages

1. **Joseph, Dec 2 2:32 PM:** "@Devin did levy law associates ever say they need the parsed outputs? or do they only need extract @Vinnie Vaswani"
2. **Devin, Dec 2 2:34 PM (condensed):**
   - For redaction, no. On the Aug 27 Gong call (12:01–12:14) Thomas said he uses only the PII bounding boxes. At 08:36 he agreed that parsed output is irrelevant.
   - The Aug 12 sync (23:33–24:12) set them up to call parse and then pass the job_id to extract.
   - On Aug 31 (18:09) he mentioned Parse + Extract for future attorney-review agents.
   - The court-notice use case needs only JSON.
3. **Joseph, Dec 2 2:36 PM:** "@Vinnie Vaswani last bullet point, i remember now that he wanted to save the parsed outputs anyways. but lets confirm w him"
4. **Vinnie, Dec 2 3:40 PM:** asked Devin to add to his November invoice breakdown email (B0NVJ9VC-0003, $7,795.28) a question about whether Thomas needs to retain parsed output. Email draft not reproduced.
5. **Vinnie, Dec 2 4:27 PM:** asked Devin to explain in the email that /pipeline bills Parse and Extract separately ($0.03 Agentic Parse + $0.04 Deep Extract = $0.07/pg). /extract includes parse at $0. The 749 Standard Extract calls in November hit /extract and paid $0 for parse.
6. **Vinnie, Dec 4 11:22 AM:** "I received the following note from Thomas, along with the attached screenshot he sent by email. Please review and answer his question." (2 screenshots)
7. **Devin, Dec 4 11:23 AM (condensed):**
   - The portal shows physical pages: Deep Extract 80,631 + Standard Extract 2,858 + Parse 80,985 = 164,474. Parse was billed as 161,970 units at $0.015 (2x for agentic), which is $2,429.55. The invoice total is unchanged.
   - A Studio /pipeline with Extract always bills parse and extract as separate steps. To stop the Parse charge, he has to call /extract directly. We could send the /extract JSON config.
   - The credit request ($2,429.55 for Nov, plus Sep/Oct Parse) is Vinnie's commercial call.
8. **Vinnie, Dec 4 12:27 PM:** "look at this screenshot, what is the annual run rate in terms of pages processed? and if we were to remove parse entirely and just stick with extract, what would the total annual run rate be in terms of pages processed" (1 screenshot)
9. **Devin, Dec 4 12:28 PM (condensed):**
   - 30-day pace of 181K gives ~2.2M/yr, or ~1.1M Extract-only.
   - The Oct–Nov average of 159.5K/mo gives ~1.9–2.0M/yr, or ~960K–1.0M Extract-only.
   - The 90-day pace gives ~1.54M/yr, or ~770K Extract-only.
   - Extract-only is ~1.0–1.1M/yr, about $40–44K/yr at $0.04.
10. **Vinnie, Dec 4 12:32 PM:** "@Devin at $23K annual commit at their current rate, how many pages of extract would they have technically committed to?"
11. **Devin, Dec 4 12:32 PM (condensed):** 575,000 Deep Extract pages/yr at $0.04, or 1,150,000 Standard Extract pages/yr at $0.02. About 97% of the volume is Deep, so effectively ~575K–585K pages/yr.
12. **Vinnie, Dec 4 12:47 PM:** "@Devin what is the difference between parse and agentic parse? i thought everything was agentic parse"
13. **Devin, Dec 4 12:48 PM (condensed):**
    - Legacy standard Parse is $0.015/pg.
    - Legacy Agentic Parse is $0.03/pg (2x). It's an optional VLM correction pass.
    - The new r-1 Parse is $0.01/pg flat with no agentic multiplier and becomes the default on Dec 7. r-1 mini is $0.001/pg.
    - /extract includes parse at $0 either way.
