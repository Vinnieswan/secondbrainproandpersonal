#!/usr/bin/env python3
"""Read, check and summarize the deal snapshots at the top of each account's CURRENT.md.

  python3 scripts/snapshots.py check [slug ...]   # parse + flag problems (exit 1 if a snapshot is missing or malformed)
  python3 scripts/snapshots.py board              # rewrite ACCOUNTS.md and mirror status into migration/accounts.json
  python3 scripts/snapshots.py show <slug>        # print one snapshot block
  python3 scripts/snapshots.py json               # dump parsed snapshots as JSON

Format and rules: .agents/skills/account-snapshot/SKILL.md
"""
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
OPP = ROOT / "opportunities"
ACCOUNTS = ROOT / "migration" / "accounts.json"
BOARD = ROOT / "ACCOUNTS.md"
TZ = ZoneInfo("America/New_York")

START, END = "<!-- snapshot:start -->", "<!-- snapshot:end -->"
STATUSES = ["active", "nurture", "paused", "closed", "stub", "program"]
MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"], 1)}
ISO = re.compile(r"(20\d\d)-(\d\d)-(\d\d)")
LONG = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2}),\s*(20\d\d)", re.I)
FIELD = re.compile(r"^\s*-\s*\*\*(.+?):\*\*\s*(.*)$")


def today():
    return datetime.now(TZ).date()


def dates_in(text):
    out = []
    for y, m, d in ISO.findall(text):
        try:
            out.append(date(int(y), int(m), int(d)))
        except ValueError:
            pass
    for mon, d, y in LONG.findall(text):
        try:
            out.append(date(int(y), MONTHS[mon.lower()], int(d)))
        except ValueError:
            pass
    return out


def parse(slug):
    cur = OPP / slug / "CURRENT.md"
    info = {"slug": slug, "path": str(cur.relative_to(ROOT)), "exists": cur.exists(), "problems": []}
    if not cur.exists():
        info["problems"].append("no CURRENT.md")
        return info
    text = cur.read_text(errors="ignore")
    s, e = text.find(START), text.find(END)
    rest = text
    if s == -1 or e == -1 or e < s:
        info["problems"].append("no snapshot")
    else:
        block = text[s + len(START):e]
        rest = text[:s] + text[e + len(END):]
        info["block"] = text[s:e + len(END)]
        head = re.search(r"as of\s+(20\d\d-\d\d-\d\d)", block)
        info["as_of"] = head.group(1) if head else None
        fields = {}
        for line in block.splitlines():
            m = FIELD.match(line)
            if m:
                fields[m.group(1).strip().lower()] = m.group(2).strip()
        info["fields"] = fields
        st = fields.get("status", "").split()[0].lower().strip(".") if fields.get("status") else ""
        info["status"] = st
        if st not in STATUSES:
            info["problems"].append(f"status '{fields.get('status','')}' not one of {STATUSES}")
        if not info["as_of"]:
            info["problems"].append("no 'as of YYYY-MM-DD' in heading")
        ns = fields.get("next step", "")
        due = re.search(r"due\s+(20\d\d-\d\d-\d\d)", ns)
        info["next_step"] = ns
        info["due"] = due.group(1) if due else None
        # first date in the field, ignoring dates inside link targets
        lt = dates_in(re.sub(r"\]\([^)]*\)", "]", fields.get("last customer touch", "")))
        info["last_touch"] = lt[0].isoformat() if lt else None
        info["outcome"] = fields.get("outcome", "")
        info["stage"] = fields.get("stage / forecast", "")
        for req in ["status", "outcome", "stage / forecast", "next step", "last customer touch"]:
            if req not in fields:
                info["problems"].append(f"missing field: {req}")
    # newest dated heading in the log (excluding the snapshot)
    heads = [l for l in rest.splitlines() if l.startswith("#")]
    hd = [d for l in heads for d in dates_in(l) if d <= today()]
    info["newest_log"] = max(hd).isoformat() if hd else None
    return info


def all_slugs():
    return sorted(p.name for p in OPP.iterdir() if p.is_dir() and not p.name.startswith("."))


def warnings(i):
    w = []
    if "block" not in i:
        return w
    t = today()
    if i.get("as_of") and i.get("newest_log") and i["newest_log"] > i["as_of"]:
        w.append(f"stale: log has {i['newest_log']} entry after snapshot as of {i['as_of']}")
    if i.get("status") == "active":
        if not i.get("due"):
            w.append("active with no dated next step")
        elif date.fromisoformat(i["due"]) < t:
            w.append(f"next step overdue (due {i['due']})")
        if i.get("last_touch") and (t - date.fromisoformat(i["last_touch"])).days > 30:
            w.append(f"active but last customer touch {i['last_touch']} (>30 days): nurture?")
    return w


def cmd_check(slugs):
    bad = 0
    for slug in slugs or all_slugs():
        i = parse(slug)
        w = warnings(i)
        if i["problems"]:
            bad += 1
            print(f"FAIL  {slug}: " + "; ".join(i["problems"]))
        elif w:
            print(f"WARN  {slug}: " + "; ".join(w))
        else:
            print(f"ok    {slug} [{i['status']}] as of {i['as_of']}")
    return 1 if bad else 0


def cell(s, n=90):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s or "").replace("|", "/").strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def link(i):
    return f"[{i['slug']}](opportunities/{i['slug']}/CURRENT.md)"


def cmd_board():
    infos = [parse(s) for s in all_slugs()]
    t = today()
    by = {k: [] for k in STATUSES + ["missing"]}
    for i in infos:
        by[i.get("status") if i.get("status") in STATUSES else "missing"].append(i)
    L = ["# Accounts board", "",
         f"Generated {datetime.now(TZ).strftime('%a %b %-d, %Y %-I:%M %p')} ET by `scripts/snapshots.py board` from the snapshot at the top of each account's CURRENT.md. "
         "Don't edit this file; fix the snapshot instead ([how](.agents/skills/account-snapshot/SKILL.md)).", ""]
    counts = " · ".join(f"{k} {len(by[k])}" for k in STATUSES + ["missing"] if by[k])
    L += [f"**{len(infos)} accounts:** {counts}", ""]
    attn = []
    for i in infos:
        for w in (["no snapshot"] if "block" not in i else []) + warnings(i):
            if i.get("status") in ("stub", "program", "closed") and w.startswith("stale"):
                continue
            attn.append(f"- {link(i)}: {w}")
    L += ["## Needs attention", ""] + (attn or ["- Nothing flagged."]) + [""]
    act = sorted(by["active"], key=lambda i: (i.get("due") or "9999", i["slug"]))
    L += ["## Active", "", "| Account | Stage / forecast | Next step | Due | Last touch |", "|---|---|---|---|---|"]
    for i in act:
        due = i.get("due") or "—"
        if i.get("due") and date.fromisoformat(i["due"]) < t:
            due = f"**{due} overdue**"
        ns = re.sub(r"\s*—\s*due\s+20\d\d-\d\d-\d\d.*$", "", i.get("next_step", ""))
        L.append(f"| {link(i)} | {cell(i.get('stage'), 60)} | {cell(ns)} | {due} | {i.get('last_touch') or '—'} |")
    L.append("")
    for k, title in [("nurture", "Nurture"), ("paused", "Paused")]:
        if by[k]:
            L += [f"## {title}", "", "| Account | Stage / forecast | Next step | Last touch |", "|---|---|---|---|"]
            for i in sorted(by[k], key=lambda i: i["slug"]):
                L.append(f"| {link(i)} | {cell(i.get('stage'), 60)} | {cell(i.get('next_step'))} | {i.get('last_touch') or '—'} |")
            L.append("")
    if by["closed"] or any(i.get("outcome", "").startswith(("won", "lost")) for i in infos):
        L += ["## Outcomes (won and lost)", "", "| Account | Status | Outcome |", "|---|---|---|"]
        for i in sorted(infos, key=lambda i: i["slug"]):
            if i.get("outcome", "").lower().startswith(("won", "lost")):
                L.append(f"| {link(i)} | {i.get('status')} | {cell(i['outcome'], 120)} |")
        L.append("")
    for k, title in [("program", "Programs"), ("stub", "Stubs (no customer evidence yet)"), ("missing", "No snapshot yet")]:
        if by[k]:
            L += [f"## {title}", "", ", ".join(link(i) for i in sorted(by[k], key=lambda i: i["slug"])), ""]
    BOARD.write_text("\n".join(L) + "\n")
    # mirror status into accounts.json
    acc = json.loads(ACCOUNTS.read_text())
    changed = 0
    for i in infos:
        for key, a in acc.items():
            if isinstance(a, dict) and a.get("path") == f"opportunities/{i['slug']}":
                st = i.get("status") if i.get("status") in STATUSES else None
                if st and a.get("status") != st:
                    a["status"] = st
                    changed += 1
    if changed:
        ACCOUNTS.write_text(json.dumps(acc, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"board": str(BOARD.relative_to(ROOT)), "accounts": len(infos),
                      **{k: len(v) for k, v in by.items() if v}, "needs_attention": len(attn),
                      "accounts_json_status_updates": changed}))
    return 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    if cmd == "check":
        return cmd_check(args)
    if cmd == "board":
        return cmd_board()
    if cmd == "show":
        i = parse(args[0])
        print(i.get("block") or f"No snapshot in {i['path']}")
        return 0
    if cmd == "json":
        print(json.dumps([dict(parse(s), warnings=warnings(parse(s))) for s in (args or all_slugs())], indent=1, default=str))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
