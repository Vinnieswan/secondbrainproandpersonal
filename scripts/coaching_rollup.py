#!/usr/bin/env python3
"""Roll up call scorecards into Vinnie-vs-peer comparisons.

Reads shared/call-coaching-and-feedback/scorecards/**/*.json, the newest
data/metrics-*.csv, and the optional data/outcomes.json ({"<account>": "advanced" |
"stalled" | "lost" | "open"}), then:
  - computes each call's weighted score from the rubric weights,
  - writes data/rollup.json,
  - prints markdown tables for the brain pages.

Groups: vinnie; peers (P01–P11, the AE benchmark); leader (L01); ceo (CEO). Peer
comparisons use the AE peers only. The CEO section compares Vinnie with the CEO on the
main rubric and the founder lens (founder-lens.md), and puts joint calls side by side.

Usage: python3 scripts/coaching_rollup.py
"""
import csv
import glob
import json
import os
import statistics as st
from collections import Counter, defaultdict

ROOT = os.path.join(os.path.dirname(__file__), "..", "shared", "call-coaching-and-feedback")
DIMS = ["command", "current_state", "root_cause", "impact", "future_urgency", "insight",
        "hypothesis_synthesis", "decision_power", "tension_discipline", "advance"]
LABEL = {"command": "Command of the call", "current_state": "Current-state depth",
         "root_cause": "Problem & root cause", "impact": "Impact quantified",
         "future_urgency": "Future state & urgency", "insight": "Insight & tailoring",
         "hypothesis_synthesis": "Hypothesis & synthesis", "decision_power": "Decision process & power",
         "tension_discipline": "Tension & discipline", "advance": "Advance & commitment"}
W = {  # rubric.md "Weights by call type"
    "discovery":  [1, 2, 2, 2, 1.5, 1.5, 1, 1.5, 1, 1],
    "evaluation": [1.5, 1, 1, 1.5, 1.5, 1, 1, 2, 1, 1.5],
    "technical":  [1.5, 1, 1, 0.5, 0.5, 1, 1, 1, 0.5, 1.5],
    "commercial": [1.5, 0.5, 0.5, 2, 1.5, 1, 1, 2, 2, 2],
    "expansion":  [1, 1.5, 1, 1.5, 1, 1, 1, 1.5, 1.5, 1.5],
}
FL = ["narrative", "credibility", "altitude", "candor", "vision_to_deal", "presence"]
FL_LABEL = {"narrative": "Point of view & narrative", "credibility": "Credibility & depth",
            "altitude": "Executive altitude", "candor": "Candor & conviction",
            "vision_to_deal": "Vision to deal", "presence": "Presence & room control"}


def group_of(rep):
    if rep == "vinnie":
        return "vinnie"
    if rep == "CEO":
        return "ceo"
    if str(rep).startswith("L"):
        return "leader"
    return "peers"


def load():
    cards = []
    for p in sorted(glob.glob(os.path.join(ROOT, "scorecards", "*", "*.json"))):
        try:
            c = json.load(open(p))
        except Exception as e:  # keep going; report the bad file
            print(f"skip {p}: {e}")
            continue
        c["_path"] = os.path.relpath(p, ROOT)
        cards.append(c)
    mfiles = sorted(glob.glob(os.path.join(ROOT, "data", "metrics-*.csv")))
    metrics = {}
    for mf in mfiles:
        for r in csv.DictReader(open(mf)):
            metrics[(r["call_id"], r["rep"])] = r
    op = os.path.join(ROOT, "data", "outcomes.json")
    outcomes = {k: v for k, v in json.load(open(op)).items() if not k.startswith("_")} if os.path.exists(op) else {}
    return cards, metrics, outcomes


def score_of(c, d, block="scores"):
    v = (c.get(block) or {}).get(d) or {}
    s = v.get("score") if isinstance(v, dict) else v
    return s if isinstance(s, (int, float)) else None


def weighted(c):
    w = W.get(c.get("call_type"), [1] * 10)
    pairs = [(score_of(c, d), w[i]) for i, d in enumerate(DIMS)]
    pairs = [(s, wt) for s, wt in pairs if s is not None]
    return round(sum(s * wt for s, wt in pairs) / sum(wt for _, wt in pairs), 2) if pairs else None


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(st.mean(xs), 2) if xs else None


def q75(xs):
    xs = sorted(x for x in xs if x is not None)
    return round(xs[int(0.75 * (len(xs) - 1))], 2) if xs else None


def main():
    cards, metrics, outcomes = load()
    scored = [c for c in cards if c.get("rep_role") not in ("support", "excluded")]
    for c in scored:
        c["weighted"] = weighted(c)
        c["grade10"] = round(c["weighted"] * 2, 1) if c["weighted"] else None
        c["group"] = group_of(c.get("rep"))
        c["phase"] = "discovery" if c.get("call_type") == "discovery" else "later-stage"

    out = {"calls": [], "by_group": {}, "tags": {}, "mechanics": {}, "outcomes": {}}
    for c in scored:
        out["calls"].append({k: c.get(k) for k in ["call_id", "rep", "date", "account", "call_type", "sample",
                                                    "rep_role", "with_ceo", "weighted", "grade10", "tags", "_path"]})

    print("## Dimension averages (1–5)\n")
    for phase in ["discovery", "later-stage", "all"]:
        sel = [c for c in scored if phase == "all" or c["phase"] == phase]
        v = [c for c in sel if c["group"] == "vinnie"]
        p = [c for c in sel if c["group"] == "peers"]
        print(f"### {phase} — Vinnie n={len(v)}, peers n={len(p)}\n")
        print("| Dimension | Vinnie | Peer avg | Peer top quartile | Gap vs peers |")
        print("|---|---|---|---|---|")
        block = {}
        for d in DIMS + ["weighted"]:
            get = (lambda c: c["weighted"]) if d == "weighted" else (lambda c, d=d: score_of(c, d))
            vm, pm, pq = mean(map(get, v)), mean(map(get, p)), q75(list(map(get, p)))
            gap = round(vm - pm, 2) if vm is not None and pm is not None else None
            block[d] = {"vinnie": vm, "peer_mean": pm, "peer_q75": pq, "gap": gap}
            name = "**Overall (weighted)**" if d == "weighted" else LABEL[d]
            print(f"| {name} | {vm} | {pm} | {pq} | {gap:+} |" if gap is not None else f"| {name} | {vm} | {pm} | {pq} | – |")
        out["by_group"][phase] = block
        print()

    print("## Pattern tags (share of calls)\n")
    print("| Tag | Vinnie | Peers |")
    print("|---|---|---|")
    v = [c for c in scored if c["group"] == "vinnie"]
    p = [c for c in scored if c["group"] == "peers"]
    vt = Counter(t for c in v for t in set(c.get("tags") or []))
    pt = Counter(t for c in p for t in set(c.get("tags") or []))
    for t in sorted(set(vt) | set(pt), key=lambda t: -(vt[t] / max(1, len(v)) - pt[t] / max(1, len(p)))):
        a, b = vt[t] / max(1, len(v)), pt[t] / max(1, len(p))
        out["tags"][t] = {"vinnie": round(a, 2), "peers": round(b, 2)}
        print(f"| {t} | {a:.0%} | {b:.0%} |")
    print()

    print("## Talk mechanics (medians, valid calls)\n")
    print("| Sample | Group | n | Rep share | Rep share first 15m | Longest rep monologue (s) | Customer longest stretch (s) | Rep question turns /10m |")
    print("|---|---|---|---|---|---|---|---|")
    rows = [r for r in metrics.values() if r.get("metrics_valid") == "True"]
    for samp in ["discovery", "active"]:
        for grp in ["vinnie", "peers", "leader", "ceo"]:
            rs = [r for r in rows if r["sample"] == samp and group_of(r["rep"]) == grp]

            def md(k):
                xs = [float(r[k]) for r in rs if r[k] not in ("", "None")]
                return round(st.median(xs), 2) if xs else None
            m = {k: md(k) for k in ["rep_share", "rep_share_first15", "rep_longest_monologue_s",
                                    "customer_longest_stretch_s", "rep_question_turns_per_10min"]}
            out["mechanics"][f"{samp}:{grp}"] = dict(n=len(rs), **m)
            if not rs:
                continue
            print(f"| {samp} | {grp} | {len(rs)} | {m['rep_share']:.0%} | {m['rep_share_first15']:.0%} | "
                  f"{m['rep_longest_monologue_s']:.0f} | {m['customer_longest_stretch_s']:.0f} | {m['rep_question_turns_per_10min']} |")
    print()

    if outcomes:
        print("## Vinnie's scores by deal outcome\n")
        print("| Outcome | Calls | Overall | " + " | ".join(LABEL[d] for d in DIMS) + " |")
        print("|---|---|---|" + "---|" * len(DIMS))
        by = defaultdict(list)
        for c in v:
            by[outcomes.get(c.get("account"), "unknown")].append(c)
        for o, cs in sorted(by.items()):
            row = [mean(score_of(c, d) for c in cs) for d in DIMS]
            out["outcomes"][o] = {"n": len(cs), "weighted": mean(c["weighted"] for c in cs),
                                  **dict(zip(DIMS, row))}
            print(f"| {o} | {len(cs)} | {mean(c['weighted'] for c in cs)} | " + " | ".join(str(x) for x in row) + " |")
        print()

    ceo_section(scored, out, cards)
    json.dump(out, open(os.path.join(ROOT, "data", "rollup.json"), "w"), indent=1)
    print(f"_{len(scored)} scored calls ({len(v)} Vinnie, {len(p)} AE peers, plus leader and CEO); "
          f"{len(cards) - len(scored)} support-role or excluded calls left out._")


def ceo_section(scored, out, cards):
    by = defaultdict(list)
    for c in scored:
        by[c["group"]].append(c)
    v, ceo = by["vinnie"], by["ceo"]
    out["groups"] = {}
    print("## Main rubric by group (all phases)\n")
    print("| Dimension | Vinnie | AE peers | Leader | CEO |")
    print("|---|---|---|---|---|")
    for d in DIMS + ["weighted"]:
        get = (lambda c: c["weighted"]) if d == "weighted" else (lambda c, d=d: score_of(c, d))
        row = {g: mean(map(get, by[g])) for g in ["vinnie", "peers", "leader", "ceo"]}
        out["groups"][d] = row
        print(f"| {'**Overall (weighted)**' if d == 'weighted' else LABEL[d]} | " + " | ".join(str(row[g]) for g in ["vinnie", "peers", "leader", "ceo"]) + " |")
    print(f"\n_n: Vinnie {len(v)}, AE peers {len(by['peers'])}, leader {len(by['leader'])}, CEO {len(ceo)}._\n")

    print("## Founder lens: Vinnie vs CEO\n")
    print("| Dimension | Vinnie (all) | Vinnie, CEO absent | Vinnie, CEO present | CEO |")
    print("|---|---|---|---|---|")
    vf = [c for c in v if c.get("founder_lens")]
    va, vp = [c for c in vf if not c.get("with_ceo")], [c for c in vf if c.get("with_ceo")]
    out["founder_lens"] = {}
    for d in FL + ["mean"]:
        get = (lambda c: mean(score_of(c, k, "founder_lens") for k in FL)) if d == "mean" else (lambda c, d=d: score_of(c, d, "founder_lens"))
        row = {"vinnie": mean(map(get, vf)), "vinnie_ceo_absent": mean(map(get, va)),
               "vinnie_ceo_present": mean(map(get, vp)), "ceo": mean(map(get, ceo))}
        out["founder_lens"][d] = row
        print(f"| {'**Mean**' if d == 'mean' else FL_LABEL[d]} | " + " | ".join(str(x) for x in row.values()) + " |")
    print(f"\n_n with founder lens: Vinnie {len(vf)} ({len(va)} without the CEO, {len(vp)} with), CEO {len(ceo)}._\n")

    print("## Vinnie's main-rubric scores with and without the CEO on the call\n")
    print("| | n | Overall | Command | Decision & power | Advance |")
    print("|---|---|---|---|---|---|")
    out["vinnie_by_ceo"] = {}
    for lab, cs in [("CEO absent", [c for c in v if not c.get("with_ceo")]), ("CEO present", [c for c in v if c.get("with_ceo")])]:
        row = {"n": len(cs), "weighted": mean(c["weighted"] for c in cs), "command": mean(score_of(c, "command") for c in cs),
               "decision_power": mean(score_of(c, "decision_power") for c in cs), "advance": mean(score_of(c, "advance") for c in cs)}
        out["vinnie_by_ceo"][lab] = row
        print(f"| {lab} | " + " | ".join(str(x) for x in row.values()) + " |")
    print()

    print("## Joint calls side by side\n")
    print("Support-seat cards are left out of every average above; here they show their own scores where the scorer gave them.\n")
    print("| Date | Account | Vinnie role | Vinnie overall | CEO role | CEO overall |")
    print("|---|---|---|---|---|---|")
    allc = {(c["call_id"], group_of(c.get("rep"))): c for c in cards}
    out["joint"] = []
    for c in sorted((c for c in cards if group_of(c.get("rep")) == "ceo"), key=lambda c: c.get("date") or ""):
        vc = allc.get((c["call_id"], "vinnie"))
        if not vc or "excluded" in (vc.get("rep_role"), c.get("rep_role")):
            continue
        vw, cw = weighted(vc), weighted(c)
        out["joint"].append({"call_id": c["call_id"], "date": c.get("date"), "account": c.get("account"),
                             "vinnie_role": vc.get("rep_role"), "vinnie": vw, "ceo_role": c.get("rep_role"), "ceo": cw})
        print(f"| {c.get('date')} | {c.get('account')} | {vc.get('rep_role')} | {vw if vw else '—'} | {c.get('rep_role')} | {cw if cw else '—'} |")
    print()

    print("## Vinnie by month\n")
    print("| Month | n | Overall | Advance |")
    print("|---|---|---|---|")
    bym = defaultdict(list)
    for c in v:
        bym[(c.get("date") or "")[:7]].append(c)
    out["vinnie_by_month"] = {}
    for mth, cs in sorted(bym.items()):
        out["vinnie_by_month"][mth] = {"n": len(cs), "weighted": mean(c["weighted"] for c in cs),
                                       "advance": mean(score_of(c, "advance") for c in cs)}
        print(f"| {mth} | {len(cs)} | {mean(c['weighted'] for c in cs)} | {mean(score_of(c, 'advance') for c in cs)} |")
    print()

    print("## Peer spread (anonymized)\n")
    print("| Code | n | Overall |")
    print("|---|---|---|")
    byp = defaultdict(list)
    for c in by["peers"] + by["leader"]:
        byp[c["rep"]].append(c)
    out["by_code"] = {k: {"n": len(cs), "weighted": mean(c["weighted"] for c in cs)} for k, cs in sorted(byp.items())}
    for k, r in out["by_code"].items():
        print(f"| {k} | {r['n']} | {r['weighted']} |")
    print()


if __name__ == "__main__":
    main()
