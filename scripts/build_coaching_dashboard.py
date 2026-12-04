#!/usr/bin/env python3
"""Build the data file behind the Call Coaching Dashboard artifact.

Reads every scorecard JSON under shared/call-coaching-and-feedback/scorecards/ and
writes shared/call-coaching-and-feedback/data/dashboard-calls.json as {rows, meta}:
one row per scored call (lead or shared seat), codes only.

- Vinnie, AE peers (P01-P11) and sales leaders (L01-L03) are included.
- CEO cards, support seats and excluded calls are left out.
- No names: the code-to-name map (roster.json) is never read here.

The scheduled task "reducto-coaching-scoring" runs this after scoring new calls, uploads
the file to the dashboard artifact and points its dataset at the new upload.

Usage: python3 scripts/build_coaching_dashboard.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from coaching_rollup import DIMS, ROOT, group_of, load, score_of, weighted  # noqa: E402

OUT = os.path.join(ROOT, "data", "dashboard-calls.json")
TAGS = ["dated-next-step", "vague-next-step", "invite-sent-live", "long-monologue", "generic-pitch",
        "hypothesis-led", "insight-reframe", "asked-the-hard-question", "free-concession",
        "single-threaded", "ceded-control", "volume-not-value"]


def main():
    cards, _, _ = load()
    rows = []
    for c in cards:
        rep = c.get("rep")
        g = group_of(rep)
        if g == "ceo" or not c.get("scores") or c.get("rep_role") in ("support", "excluded"):
            continue
        ov = weighted(c)
        if ov is None:
            continue
        d = str(c.get("date", ""))[:10]
        row = {
            "call_id": str(c.get("call_id", "")),
            "date": d,
            "month": d[:7],
            "rep": rep,
            "group": g,
            "sample": c.get("sample"),
            "call_type": c.get("call_type"),
            "rep_role": c.get("rep_role"),
            "account": c.get("account"),
            "with_ceo": bool(c.get("with_ceo")),
            "overall": ov,
            "gong_url": c.get("gong_url"),
        }
        for dname in DIMS:
            row[dname] = score_of(c, dname)
        tags = set(c.get("tags") or [])
        for t in TAGS:
            row["tag_" + t.replace("-", "_")] = 1 if t in tags else 0
        rows.append(row)
    rows.sort(key=lambda r: (r["date"], r["call_id"]), reverse=True)
    src = open(__file__).read()
    meta = [
        {"label": "build_coaching_dashboard.py", "value": src, "type": "code", "lang": "python"},
        {"label": "Input", "value": "shared/call-coaching-and-feedback/scorecards/{vinnie,peers,leader}/*.json"},
        {"label": "Overall", "value": "Weighted mean of the ten dimensions with the rubric's weights by call type (scripts/coaching_rollup.py)"},
    ]
    with open(OUT, "w") as f:
        json.dump({"rows": rows, "meta": meta}, f, separators=(",", ":"))
    print(json.dumps({"rows": len(rows), "out": os.path.relpath(OUT, os.path.join(ROOT, "..", ".."))}))


if __name__ == "__main__":
    main()
