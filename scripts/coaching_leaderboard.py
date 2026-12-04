#!/usr/bin/env python3
"""Rank reps on the Coach's rubric.

Codes by default. --names resolves codes through
shared/call-coaching-and-feedback/roster.json (the repository's only code-to-name map).
Names are printed to the terminal only; never write them into a scorecard, brain/ page
or the dashboard.

Usage:
  python3 scripts/coaching_leaderboard.py                     # overall, all phases
  python3 scripts/coaching_leaderboard.py --names             # with real names
  python3 scripts/coaching_leaderboard.py --dim advance       # rank on one dimension
  python3 scripts/coaching_leaderboard.py --phase discovery   # discovery | active
  python3 scripts/coaching_leaderboard.py --since 2026-11-01 --min 3 --group peers,leader
"""
import argparse
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
from coaching_rollup import DIMS, LABEL, ROOT, group_of, load, mean, score_of, weighted  # noqa: E402


def roster():
    p = os.path.join(ROOT, "roster.json")
    return {r["code"]: r for r in json.load(open(p))["people"]} if os.path.exists(p) else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--names", action="store_true", help="show real names from roster.json")
    ap.add_argument("--dim", choices=DIMS, help="rank on one dimension instead of the weighted overall")
    ap.add_argument("--phase", choices=["discovery", "active"], help="limit to one sample phase")
    ap.add_argument("--since", help="only calls on or after YYYY-MM-DD")
    ap.add_argument("--min", type=int, default=3, help="minimum scored calls to be ranked (default 3)")
    ap.add_argument("--group", default="vinnie,peers,leader", help="comma list of vinnie,peers,leader,ceo")
    a = ap.parse_args()

    groups = set(a.group.split(","))
    ros = roster()
    cards, _, _ = load()
    by = defaultdict(list)
    for c in cards:
        if not c.get("scores") or c.get("rep_role") in ("support", "excluded"):
            continue
        if group_of(c.get("rep")) not in groups:
            continue
        if a.phase and c.get("sample") != a.phase:
            continue
        if a.since and str(c.get("date", "")) < a.since:
            continue
        s = score_of(c, a.dim) if a.dim else weighted(c)
        if s is not None:
            by[c["rep"]].append((s, c))

    rows = []
    for rep, xs in by.items():
        if len(xs) < a.min:
            continue
        adv = mean([score_of(c, "advance") for _, c in xs])
        rows.append((mean([s for s, _ in xs]), rep, len(xs), adv, max(xs, key=lambda t: t[0])[1]))
    rows.sort(key=lambda r: -r[0])

    measure = LABEL[a.dim] if a.dim else "Overall (weighted)"
    print(f"Ranking on: {measure}" + (f", {a.phase}" if a.phase else "") + (f", since {a.since}" if a.since else "") + f", min {a.min} calls\n")
    print("| Rank | Rep | Role | Calls | Score | Advance | Best call |")
    print("|---|---|---|---|---|---|---|")
    for i, (s, rep, n, adv, best) in enumerate(rows, 1):
        r = ros.get(rep, {})
        who = r.get("name", rep) if a.names else rep
        print(f"| {i} | {who} | {r.get('role', '')} | {n} | {s} | {adv} | {best.get('date')} {best.get('account')} |")
    if not a.names:
        print("\n(codes only; add --names to resolve them from roster.json)")


if __name__ == "__main__":
    main()
