#!/usr/bin/env python3
"""Talk mechanics for one call transcript.

Reads a transcript whose turns look like "[mm:ss] Speaker Name: words" (Gong
exports in this repo) or "[hh:mm:ss] ..." and prints JSON with the same fields as
shared/call-coaching-and-feedback/data/metrics-*.csv.

Usage:
  python3 scripts/call_metrics.py <transcript.md> --rep "Vinnie Vaswani" \
      [--internal "Ryan Clymer,Adit Abraham"]

For Granola transcripts, pass --rep Microphone: the "Microphone" source is the
recording user and "System audio" is everyone else.
"""
import argparse
import json
import re
import sys

LINE = re.compile(r"^\[(\d{1,2}):(\d{2})(?::(\d{2}))?\]\s+([^:]{1,80}):\s?(.*)$")


def parse(path):
    turns = []
    for raw in open(path, encoding="utf-8"):
        m = LINE.match(raw.strip())
        if not m:
            continue
        a, b, c, spk, txt = m.groups()
        secs = int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
        turns.append((secs, spk.strip(), txt))
    return turns


def metrics(turns, rep, internal):
    if not turns:
        return {"metrics_valid": False, "reason": "no timestamped turns found"}

    def role(s):
        return "R" if s == rep else ("I" if s in internal else "X")

    rows = [(t, role(s), len(x), "?" in x) for t, s, x in turns]
    dur = max(1, rows[-1][0])
    tc = sum(r[2] for r in rows) or 1
    rc = sum(r[2] for r in rows if r[1] == "R")
    ic = sum(r[2] for r in rows if r[1] == "I")
    f15 = [r for r in rows if r[0] < 900]
    tc15 = sum(r[2] for r in f15) or 1
    rc15 = sum(r[2] for r in f15 if r[1] == "R")
    ic15 = sum(r[2] for r in f15 if r[1] != "X")

    # Islands: consecutive turns by the same role, timed to the next island's start.
    islands = []
    for i, (t, ro, ch, _) in enumerate(rows):
        nxt = rows[i + 1][0] if i + 1 < len(rows) else t + ch / 15
        if islands and islands[-1][0] == ro:
            islands[-1][2] = nxt
        else:
            islands.append([ro, t, nxt])

    def longest(pred):
        vals = [e - s for ro, s, e in islands if pred(ro)]
        return round(max(vals)) if vals else None

    mins = dur / 60
    rq = sum(1 for r in rows if r[1] == "R" and r[3])
    return {
        "minutes": round(mins, 1),
        "rep_share": round(rc / tc, 3),
        "reducto_share": round((rc + ic) / tc, 3),
        "rep_share_first15": round(rc15 / tc15, 3),
        "reducto_share_first15": round(ic15 / tc15, 3),
        "rep_longest_monologue_s": longest(lambda r: r == "R"),
        "reducto_longest_monologue_s": longest(lambda r: r != "X"),
        "customer_longest_stretch_s": longest(lambda r: r == "X"),
        "rep_question_turns": rq,
        "rep_question_turns_per_10min": round(rq / mins * 10, 1),
        "customer_question_turns": sum(1 for r in rows if r[1] == "X" and r[3]),
        "speaker_switches_per_min": round(len(islands) / mins, 2),
        "metrics_valid": rc / tc >= 0.03 and len(islands) >= 10,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript")
    ap.add_argument("--rep", required=True)
    ap.add_argument("--internal", default="", help="comma-separated other Reducto speakers")
    a = ap.parse_args()
    internal = {s.strip() for s in a.internal.split(",") if s.strip()}
    json.dump(metrics(parse(a.transcript), a.rep, internal), sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
