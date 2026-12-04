# Session record: call-coaching expansion and founder lens (2026-12-04)

**Coverage:** this is a summary of the visible requests, results and decisions in a Claude Code session. The full chat history could not be exported from this app, so this record is not a verbatim transcript. Hidden reasoning, system instructions and tool payloads are omitted.

## Requests (Vinnie)
1. **Build the call-coaching system and backfill it** (morning). The result was committed in 7fb568e3.
2. **Plante Moran transcript:** "Leave it." The transcript is kept untrimmed and excluded from coaching (8dd3d183).
3. **Expand it** (afternoon). The request, verbatim: "can you also add all of my calls and increase the sample size from my peers? specifically from [ten AE and sales-leader first names, coded P01–P11 and L01]. I would also like for you to critique [the CEO] and see how we compares. Put that in the rubric or even create a seperate rubric that compares me to the CEO and Co-Founder. What are your thoughts?" Names in the quote are redacted to codes.

## Decisions
- **Main rubric unchanged** for comparability. A separate [founder lens](../../founder-lens.md) has six dimensions and is scored on CEO calls and on Vinnie's newly scored calls.
- **Joint calls** get one card per person, plus a `joint_note`.
- **Codes:** P10 and P11 were added for the two new AEs, the sales leader is L01, and the CEO is written as `CEO`. The map is kept outside the repository at `~/.config/reducto-coaching/peer-codes.json`.
- **Removed and not stored:** recruiting calls (two of the CEO's, one of L01's), because they are personnel content.
- **A duplicate recording** (Hexaware) is marked excluded.
- **Opt-outs:** content after an opt-out is not scored, at EQ Collab (40:20) and DHL Oct 12 (10:23).

## Results
- **Scorecards:** 221 JSON files with rendered Markdown: Vinnie 99, peers 77, leader 7, CEO 38.
- **Metrics:** the expansion metrics CSV has 138 rows, 44 of them marked invalid because of diarization or opt-outs.
- **Brain pages:**
  - `brain/me/conversation-patterns.md` and `brain/me/peer-benchmark.md` were revised.
  - `brain/me/ceo-comparison.md` is new.
  - Updated alongside them: `how-i-work.md`, `index.md` and `log.md`.
- **Code:** the call-coaching skill was updated, and so were the renderer and rollup scripts. The renderer and rollup now handle the founder lens, codes keyed by call and rep, and the CEO section.
- **Headlines:**
  - Vinnie scores 2.69 overall, peers 2.65 and the CEO 2.67.
  - Founder lens: Vinnie 2.70, CEO 3.42.
  - Vinnie's gaps: Advance on discovery, discovery control and insight.
  - His strengths: synthesis and asking the hard question.
  - On joint calls he defers to the CEO unless he opens with his own upfront contract.

## Privacy follow-up
L01's first name appeared in the DHL Nov 3 scorecard Markdown committed in 7fb568e3. It was replaced with the code in this version. Git history still contains the old text; nothing was force-pushed or rewritten.
