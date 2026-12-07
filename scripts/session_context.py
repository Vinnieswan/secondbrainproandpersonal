#!/usr/bin/env python3
"""Hook helper: put the right context in front of Claude automatically.

SessionStart  -> today's date, the five commands, overdue / due-soon commitments, and the
                 snapshot of the account whose folder the chat was started in (if any).
UserPromptSubmit -> when a message names an account for the first time in a chat, inject
                 that account's snapshot (at most 3 accounts per message).

Reads the hook JSON on stdin, prints hook JSON on stdout, always exits 0.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
STATE = ROOT / ".sync" / "session-context-state.json"
TZ = ZoneInfo("America/New_York")
MAX_ACCOUNTS = 3

COMMANDS = ("/prep <account> before a call · /debrief <account> after a call · "
            "/followup <account> to draft the email · /weekly for the Friday reset · /forecast for the numbers")


def emit(event, text):
    if text:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}))


def commitments_summary(limit=8):
    p = ROOT / "commitments" / "open.md"
    if not p.exists():
        return ""
    section, items = None, {"overdue": [], "soon": []}
    for line in p.read_text(errors="ignore").splitlines():
        if line.startswith("## "):
            low = line.lower()
            section = "overdue" if "overdue" in low else "soon" if "next 7 days" in low else None
        elif line.startswith("### C-") and section:
            items[section].append(line[4:].strip())
    if not items["overdue"] and not items["soon"]:
        return ""
    out = [f"Commitments (commitments/open.md): {len(items['overdue'])} overdue, {len(items['soon'])} due in the next 7 days."]
    for t in items["overdue"][:limit]:
        out.append(f"  overdue: {t}")
    if len(items["overdue"]) > limit:
        out.append(f"  …and {len(items['overdue']) - limit} more overdue")
    return "\n".join(out)


def snapshot_text(slug):
    try:
        import snapshots
        i = snapshots.parse(slug)
    except Exception:
        return ""
    if "block" in i:
        warn = snapshots.warnings(i)
        tail = f"\n(Snapshot warnings: {'; '.join(warn)}. Check the newest evidence before stating status.)" if warn else \
            "\n(Check the newest dated evidence before stating anything as sent or done.)"
        return f"Account snapshot for {slug} (opportunities/{slug}/CURRENT.md):\n{i['block']}{tail}"
    return (f"Account {slug}: no snapshot yet in opportunities/{slug}/CURRENT.md. Read its newest dated sections, "
            f"and write one with the account-snapshot skill.")


def account_aliases():
    acc = json.loads((ROOT / "migration" / "accounts.json").read_text())
    cfg_p = ROOT / "migration" / "claude-chat-export.json"
    cfg = json.loads(cfg_p.read_text()) if cfg_p.exists() else {}
    block = {b.lower() for b in cfg.get("title_only_blocklist", [])}
    aliases = {}
    for key, a in acc.items():
        if not isinstance(a, dict) or not str(a.get("path", "")).startswith("opportunities/"):
            continue
        slug = a["path"].split("/", 1)[1]
        if not (ROOT / a["path"]).is_dir():
            continue
        cands = {slug.replace("-", " "), re.sub(r"\.(com|io|ai)$", "", str(a.get("name", "")).lower()).strip()}
        cands |= {x.lower() for x in cfg.get("title_aliases", {}).get(slug, [])}
        for c in cands:
            c = re.sub(r"[^a-z0-9&.' ]+", " ", c).strip()
            c = re.sub(r"\s+", " ", c)
            if len(c) >= 3 and c not in block:
                aliases[c] = slug
    return aliases


def mentioned_accounts(prompt):
    low = " " + re.sub(r"\s+", " ", prompt.lower()) + " "
    hits = []
    for alias, slug in sorted(account_aliases().items(), key=lambda kv: -len(kv[0])):
        if slug in hits:
            continue
        if re.search(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])", low):
            hits.append(slug)
    return hits


def load_state():
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def save_state(st):
    STATE.parent.mkdir(exist_ok=True)
    # keep the 200 most recent sessions
    items = sorted(st.items(), key=lambda kv: kv[1].get("t", ""), reverse=True)[:200]
    STATE.write_text(json.dumps(dict(items), indent=1))


def main():
    try:
        data = json.loads(sys.stdin.read() or "{}")
    except Exception:
        data = {}
    event = data.get("hook_event_name") or (sys.argv[1] if len(sys.argv) > 1 else "")
    sid = data.get("session_id", "")
    now = datetime.now(TZ)
    st = load_state()
    sess = st.setdefault(sid, {"accounts": []})
    sess["t"] = now.isoformat()

    if event == "SessionStart":
        parts = [f"Reducto sales workspace. Today is {now.strftime('%A %B %-d, %Y')} (ET).",
                 f"Commands: {COMMANDS}.",
                 "Where things are: ACCOUNTS.md (one-line status of every deal), brain/index.md (what works across deals), commitments/open.md."]
        c = commitments_summary()
        if c:
            parts.append(c)
        cwd = Path(data.get("cwd") or ".").resolve()
        m = re.search(r"/opportunities/([^/]+)", str(cwd))
        if m and (ROOT / "opportunities" / m.group(1)).is_dir():
            parts.append(snapshot_text(m.group(1)))
            if m.group(1) not in sess["accounts"]:
                sess["accounts"].append(m.group(1))
        save_state(st)
        emit("SessionStart", "\n".join(parts))
        return

    if event == "UserPromptSubmit":
        prompt = data.get("prompt") or ""
        # messages from subagents, other sessions and background tasks are not the user naming an account
        if any(m in prompt for m in ("[Subagent hand-back]", "<task-notification>", "<agent-message", "<side-sessions-event>")):
            save_state(st)
            return
        new = [s for s in mentioned_accounts(prompt) if s not in sess["accounts"]][:MAX_ACCOUNTS]
        if not new:
            save_state(st)
            return
        sess["accounts"].extend(new)
        save_state(st)
        emit("UserPromptSubmit", "\n\n".join(snapshot_text(s) for s in new))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
