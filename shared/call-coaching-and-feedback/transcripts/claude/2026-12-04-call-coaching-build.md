# Session record — call-coaching system build, 2026-12-04 (Claude Code)

**Coverage:** a summary of the visible requests, results and decisions. This is not a full chat export; hidden reasoning and tool output are not included.

## Requests (Vinnie)
1. "In this second brain, I want to learn how to get better at my sales conversations and start to uncover patterns and common threads... what would be the best way to do that?"
   - Claude recommended a fixed rubric, scorecards for each call with evidence, a backfill pass, a patterns page that compares calls with deal outcomes, and an ongoing weekly habit focus.
2. "Yes, build it, but let's also compare my discovery calls and customer calls along active opportunities with my peers from the get-go. I also want this rubric to come from the lens of a seasoned sales leader and trainer in the business for 40-plus years, well versed in Challenger Sale, Gap Selling and consultative McKinsey-type selling."

## Results
- **Built:**
  - [rubric](../../rubric.md), [scoring procedure](../../SCORING.md), [metrics method](../../metrics.md)
  - scripts: `scripts/call_metrics.py`, `scripts/coaching_rollup.py`, `scripts/render_scorecards.py`
  - skill: `.agents/skills/call-coaching/`
- **Sampled from Gong:** 31 of Vinnie's calls (discovery and active opportunities) and 36 calls from the 9 other enterprise AEs (2 discovery and 2 active each). 62 had usable speaker labels and were scored by 9 parallel scorers.
- **Distilled into:** [conversation patterns](../../../../brain/me/conversation-patterns.md) and the [peer benchmark](../../../../brain/me/peer-benchmark.md).
- **Wired into:**
  - the capture sweep, which scores new calls
  - the Friday to-do, which carries the coaching note
  - the daily to-do, which shows a focus-habit line under each customer meeting

## Decisions
- **Peer anonymity:** peers are anonymized as P01–P09 in every committed file, and the code-to-name map is not saved. Peer transcripts are not saved; scorecards link to Gong.
- **Plante Moran, Dec 3:** excluded from scoring because the prospect asked at 16:42 for note-taking to stop.
- **First focus habit:** "Own the last five minutes", starting Dec 7.
