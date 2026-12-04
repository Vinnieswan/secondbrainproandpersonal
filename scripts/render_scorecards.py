#!/usr/bin/env python3
"""Render scorecard Markdown from scorecard JSON, in one consistent layout.

Usage: python3 scripts/render_scorecards.py <scorecard.json> [...]
       python3 scripts/render_scorecards.py --dir shared/call-coaching-and-feedback/scorecards/peers

The JSON is the source of truth. Pass only the files you mean to re-render:
hand-written notes that live only in the Markdown are overwritten.
"""
import csv
import glob
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "shared", "call-coaching-and-feedback")
DIMS = [("command", "1. Command of the call"), ("current_state", "2. Current state"),
        ("root_cause", "3. Problem and root cause"), ("impact", "4. Business impact, quantified"),
        ("future_urgency", "5. Future state, gap and urgency"), ("insight", "6. Commercial insight and tailoring"),
        ("hypothesis_synthesis", "7. Hypothesis and synthesis"), ("decision_power", "8. Decision process, power and mobilizers"),
        ("tension_discipline", "9. Constructive tension and discipline"), ("advance", "10. Advance with mutual commitment")]


def metrics():
    m = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "metrics-*.csv"))):
        for r in csv.DictReader(open(f)):
            m[r["call_id"]] = r
    return m


def cell(s):
    return str(s or "").replace("|", "/").replace("\n", " ")


def render(c, m):
    r = m.get(c.get("call_id"), {})
    mech = "n/a"
    if r:
        mech = (f"{r['minutes']} min; rep share {float(r['rep_share']):.0%} (Reducto side {float(r['reducto_share']):.0%}); "
                f"first 15 min {float(r['rep_share_first15']):.0%}; longest rep monologue {r['rep_longest_monologue_s']}s; "
                f"customer longest stretch {r['customer_longest_stretch_s']}s; rep question turns {r['rep_question_turns_per_10min']}/10 min")
        if r.get("note"):
            mech += f" — caveat: {r['note']}"
    L = [f"# Scorecard: {c.get('account')} — {c.get('date')}", "", "| Field | Value |", "|---|---|",
         f"| Call | {cell(c.get('title'))} (`{c.get('call_id')}`) |", f"| Rep | {c.get('rep')} |",
         f"| Call type | {c.get('call_type')} (sampled as {c.get('sample')}) |", f"| Rep role | {c.get('rep_role')} |",
         f"| Other Reducto | {', '.join(c.get('other_reducto') or []) or '—'} |",
         f"| Gong | [{c.get('call_id')}]({c.get('gong_url')}) |", f"| Talk mechanics | {mech} |", ""]
    if c.get("note"):
        L += [f"_Note:_ {c['note']}", ""]
    sc = c.get("scores") or {}
    if sc:
        L += ["## Scores", "", "| Dimension | Score | Evidence | Rewrite (what a master would have said) |", "|---|---|---|---|"]
        for k, name in DIMS:
            v = sc.get(k) or {}
            s = v.get("score")
            L.append(f"| {name} | {'N/A' if s is None else s} | {cell(v.get('evidence'))} | {cell(v.get('rewrite')) or '—'} |")
        L.append("")
    bm, cm = c.get("best_moment") or {}, c.get("coaching_moment") or {}
    if bm:
        L += ["## Best moment", "", f"**[{bm.get('ts')}]** \"{bm.get('quote')}\" — {bm.get('why')}", ""]
    if cm:
        L += ["## The one coaching moment", "", f"**[{cm.get('ts')}] What was said:** {cm.get('said')}", "",
              f"**What a master would have said:** {cm.get('master')}", "", f"**Why it matters:** {cm.get('why')}", ""]
    if c.get("habit"):
        L += ["## One habit to practice", "", c["habit"], ""]
    if c.get("verdict"):
        L += ["## Verdict", "", c["verdict"], ""]
    if c.get("tags"):
        L += ["Tags: " + ", ".join(f"`{t}`" for t in c["tags"]), ""]
    return "\n".join(L)


def main():
    args = sys.argv[1:]
    files = sorted(glob.glob(os.path.join(args[1], "*.json"))) if args[:1] == ["--dir"] else args
    m = metrics()
    for f in files:
        c = json.load(open(f))
        open(f[:-5] + ".md", "w").write(render(c, m))
    print(f"rendered {len(files)}")


if __name__ == "__main__":
    main()
