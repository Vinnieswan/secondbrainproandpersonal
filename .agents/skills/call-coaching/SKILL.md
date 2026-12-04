---
name: call-coaching
description: Score Vinnie's sales calls with the Coach's rubric (Gap Selling, Challenger, McKinsey-style consultative), compare them with the enterprise AE peer benchmark, and keep the coaching pages in brain/me current. Use after a customer call, for "score my call", "how did that call go", "coach me", "what should I work on", the Friday coaching note, or a monthly peer-benchmark refresh.
---

# Call coaching

Home folder: `shared/call-coaching-and-feedback/`. Read these first:
- [rubric.md](../../../shared/call-coaching-and-feedback/rubric.md): the ten dimensions, anchors and weights.
- [SCORING.md](../../../shared/call-coaching-and-feedback/SCORING.md): the procedure for one call, the tags and the schema.
- [founder-lens.md](../../../shared/call-coaching-and-feedback/founder-lens.md): six extra dimensions, scored on every new Vinnie call and every CEO call.

The distilled results live in `brain/me/`:
- [conversation-patterns.md](../../../brain/me/conversation-patterns.md): Vinnie's recurring strengths and misses, and the current focus habit.
- [peer-benchmark.md](../../../brain/me/peer-benchmark.md): how he compares with the enterprise AE cohort, and exemplar calls to learn from.
- [ceo-comparison.md](../../../brain/me/ceo-comparison.md): Vinnie against the CEO on both rubrics, joint calls, and what to copy.

Scorecards are written as JSON first. Render the Markdown with `python3 scripts/render_scorecards.py --dir <folder>`; the JSON is authoritative. Folders: `scorecards/vinnie/`, `scorecards/peers/` (P01–P11), `scorecards/leader/` (L01), `scorecards/ceo/` (CEO).

## A. Score new calls (run by the capture sweep, or on request)
1. **Find the calls.** These are customer calls since the last checkpoint where Vinnie was on the call: Gong `list_calls` with `person: "Vinnie Vaswani"`, or the Granola meetings the sweep routed to an account. Skip internal calls, and skip calls shorter than 10 minutes.
2. **Score each call** using SCORING.md and the founder lens, and write its scorecard to `scorecards/vinnie/`. If the CEO was on the call, also write a CEO card to `scorecards/ceo/` and a `joint_note` on both cards.
   - **Talk mechanics, Gong calls:** use the SQL in [metrics.md](../../../shared/call-coaching-and-feedback/metrics.md).
   - **Talk mechanics, local transcripts:** run `scripts/call_metrics.py`.
   - **Where the results go:** append rows to `data/metrics-<YYYY-MM>.csv`.
3. **Roll up.** Run `python3 scripts/coaching_rollup.py`. If a call changes a pattern, update `brain/me/conversation-patterns.md`:
   - a new recurring miss, or
   - the focus habit showing up three times in a row,

   and log the change in `brain/log.md`.
4. **Account follow-ups.** If the coaching moment names a follow-up the deal needs (for example, the next step was never dated), add it to `commitments/open.md`.

## B. Friday coaching note (inside the Friday daily to-do run)
Add a "Coaching this week" thread reply to the Friday to-do post. Keep it under 1,200 characters:
- **Calls scored this week:** how many, and Vinnie's average grade compared with his trailing average.
- **Best moment:** with a link to the scorecard.
- **The one coaching moment:** what was said, then what a master would have said.
- **The focus habit:** how often it showed up in this week's calls.
- **Next week:** keep the habit, or move on to the next one. A habit graduates after two straight weeks at 4 or above on its dimension.

Also save the note as `internal/coaching/YYYY-Www.md`.

## C. Peer benchmark refresh (first Monday of each month)
1. **Sample the calls.** Re-run the sample query in metrics.md over the last 60 days: 2 discovery calls and 2 active-opportunity calls for each enterprise AE in the cohort.
2. **Score and roll up.** Score the new calls into `scorecards/peers/` and rerun the rollup.
3. **Refresh the benchmark.** Update `brain/me/peer-benchmark.md` with the new peer averages and the top-quartile line.

The cohort is the enterprise AEs on Monday's forecast call, minus Vinnie. Peers are anonymized as P01–P11 in every file, the sales leader as L01, and the CEO is written as `CEO`. The code-to-name map lives only on this Mac at `~/.config/reducto-coaching/peer-codes.json` and is never committed; a new AE gets the next free code. Grep new scorecards for real names and nicknames before syncing. Name a peer only next to an exemplar call they would be glad to have shared, and only in conversation, not in files.

## C2. CEO comparison refresh (with the monthly benchmark)
Score the CEO's new external sales calls (Gong `person: "Adit Abraham"`) into `scorecards/ceo/` on both rubrics, rerun the rollup, and update `brain/me/ceo-comparison.md`. Skip recruiting, investor and internal calls; never store recruiting or personnel content.

## D. Pre-call reminder
Daily dossiers, call prep and the daily to-do list each put one line under every customer meeting:

> "Focus habit: <habit>. Watch for: <the miss it targets>."

Take the habit from the "Current focus" section of conversation-patterns.md.

## Boundaries
- Read-only toward Gong, Granola, Slack and the CRM.
- Never message peers or managers about scores.
- Never put a peer's name in a file.
- No transcripts in `brain/`; link to the scorecards. Quotes stay short (25 words or fewer).
- Coaching is for Vinnie. Nothing here is a performance review of anyone else. The L01 and CEO scorecards are private learning material: never share or quote them outside this repository.
- Never score or quote content recorded after a participant asked for recording to stop.
