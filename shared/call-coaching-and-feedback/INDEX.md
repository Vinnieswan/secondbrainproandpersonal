# Call Coaching and Feedback

This opportunity is part of the private Reducto sales workspace.

## Call-coaching system (2026-12-04)

- [Rubric: the Coach's scorecard](rubric.md): ten dimensions drawn from Gap Selling, Challenger and McKinsey-style consultative selling, with weights by call type
- [How to score a call](SCORING.md): procedure, tags and JSON schema · [Talk mechanics](metrics.md): definitions and Gong SQL
- [Founder lens](founder-lens.md): a supplemental six-dimension rubric comparing Vinnie with the CEO and co-founder
- [Vinnie's scorecards](scorecards/vinnie/) (99 cards, 84 scored) · [Peer scorecards](scorecards/peers/) (77 cards, anonymized P01–P11) · [Sales leader](scorecards/leader/) (L01, 7 cards) · [CEO](scorecards/ceo/) (38 cards)
- Talk metrics: [first batch](data/metrics-2026-12-04.csv) and [expansion](data/metrics-2026-12-04-expansion.csv) · [Rollup](data/rollup.json) · [Deal outcomes used in the rollup](data/outcomes.json)
- The distilled results are [conversation patterns](../../brain/me/conversation-patterns.md), the [peer benchmark](../../brain/me/peer-benchmark.md) and [me and the CEO](../../brain/me/ceo-comparison.md)
- Manager 1:1 document (Claude Docs, private until shared): [Call Coaching Scorecard — Vinnie](https://claude.ai/artifact/KMt7hg8ZU5YgUuK8AUC95K), baseline as of 2026-12-04, with a monthly progress tracker
- Session records: [backfill and expansion, Dec 4](transcripts/claude/2026-12-04-call-coaching-expansion.md)
- Skill: [.agents/skills/call-coaching](../../.agents/skills/call-coaching/SKILL.md) · scripts: `scripts/call_metrics.py`, `scripts/coaching_rollup.py`, `scripts/render_scorecards.py`

## Current context

- [Current context and recent conversations](CURRENT.md)

The local project folder had no current brief. Review the imported conversation history and recover any isolated cloud files before stating current deal facts.

## Evidence and history

- [Cloud recovery reports](sources/cloud-recovery/)
- [Conversation transcripts](transcripts/)
- [Source material](sources/)
- [Workspace migration status](../../migration/STATUS.md)

Keep meeting transcripts and email evidence dated and attributed. A conversation export is distinct from the original meeting transcript.

[Project mappings and source folders](../../migration/PROJECTS.md)

## Team roster and dashboard feed (2026-12-04)
- [roster.json](roster.json): the only code-to-name map. It covers the #team-sales-enterprise AEs (P01–P11) and leaders (L01–L03).
- [DASHBOARD-DATA.md](DASHBOARD-DATA.md): the data contract for the internal dashboard and how repo pushes reach it.
- [data/dashboard-calls.json](data/dashboard-calls.json): the feed itself, built by `scripts/build_coaching_dashboard.py`. Codes only.
- Rank reps with `python3 scripts/coaching_leaderboard.py` (add `--names` to resolve the codes locally).

## Team backfill (2026-12-04)
At Vinnie's request, peer scoring was expanded back to March 2026 (or to each rep's earliest call in Gong). There are now 397 scored AE-peer calls; the leaderboard lists the count per rep. Reps with fewer calls (P02, P03, P01, P07, P06) have only that many qualifying external calls in Gong. Six duplicate cards were removed (the `-pXX` suffixed copy was kept), and Reducto staff names were replaced with codes or roles. Leader sample sizes were not expanded.
