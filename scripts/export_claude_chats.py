#!/usr/bin/env python3
"""Export Claude desktop/Code chats into the account folders of this repository.

Only the visible conversation is kept: the user's messages and Claude's text
replies. Tool calls, tool output, internal reasoning, system instructions,
subagent chats and injected reminders are dropped, and recognizable
credentials are redacted.

Each chat goes to <account path>/transcripts/claude/<session-id>.md (+ .json).
The account comes from, in order:
  1. the chat's sidebar section (.sync/claude-session-sections.json, written by
     the hourly sync task from the app's session list),
  2. the account folder the chat clearly worked in (opportunities/<slug>/...),
  3. a single account name in the chat's title.
Chats started in this repository that match no account go to the
unassigned_repo_chats_path. Chats started elsewhere that match no account are
skipped (they may be personal).

Usage:
  python3 scripts/export_claude_chats.py            # all changed chats
  python3 scripts/export_claude_chats.py --hook     # Stop hook: read hook JSON on stdin, export that chat
  python3 scripts/export_claude_chats.py --dry-run  # report assignments, write nothing
  python3 scripts/export_claude_chats.py --force    # re-export even unchanged chats

Never fails loudly: as a hook it always exits 0.
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / 'migration/claude-chat-export.json'
ACCOUNTS = ROOT / 'migration/accounts.json'
INDEX = ROOT / 'migration/transcript-index.json'
SECTIONS = ROOT / '.sync/claude-session-sections.json'
STATE = ROOT / '.sync/claude-chat-export-state.json'
HOME = Path.home()
PROJECTS = HOME / '.claude/projects'
APP_SESSIONS = HOME / 'Library/Application Support/Claude/claude-code-sessions'
SOURCE_HOST = 'claude-desktop'

try:
    from zoneinfo import ZoneInfo
    NY = ZoneInfo('America/New_York')
except Exception:  # pragma: no cover
    NY = None

ROSTER = ROOT / 'shared/call-coaching-and-feedback/roster.json'


def roster_codes():
    """Colleague full name -> coaching code. Names may only live in roster.json."""
    out = []
    for person in (load_json(ROSTER, {}) or {}).get('people', []) if ROSTER.exists() else []:
        name, code = (person.get('name') or '').strip(), person.get('code')
        if name and code and code != 'vinnie' and ' ' in name:
            out.append((re.compile(r'\b' + re.escape(name) + r'\b', re.I), code))
    return out


SECRET_PATTERNS = [
    re.compile(r'\b(?:sk-(?:proj-|ant-)?[A-Za-z0-9_-]{30,}|gh[pousr]_[A-Za-z0-9_]{30,}|github_pat_[A-Za-z0-9_]{30,}|xox[baprs]-[A-Za-z0-9-]{20,})\b'),
    re.compile(r'\bAKIA[0-9A-Z]{16}\b'),
    re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----'),
    re.compile(r'\bBearer\s+[A-Za-z0-9._~+/=-]{20,}'),
    re.compile(r'(?i)\b(api[_-]?key|access[_-]?token|secret|password|passwd|client[_-]?secret)\b(\s*[:=]\s*)["\']?[^\s"\']{8,}'),
]
STRIP_BLOCKS = re.compile(r'<(system-reminder|command-message|local-command-stdout|local-command-stderr|ide_opened_file|ide_selection|user-prompt-submit-hook)>[\s\S]*?</\1>')


def redact(text, roster=()):
    for pat, code in roster:
        text = pat.sub(code, text)
    for pat in SECRET_PATTERNS:
        if pat.groups >= 2:
            text = pat.sub(lambda m: m.group(1) + m.group(2) + '[REDACTED]', text)
        else:
            text = pat.sub('[REDACTED]', text)
    return text


def norm(s):
    s = s.lower().replace('&', ' and ')
    s = re.sub(r'\(\d{4}-\d{2}-\d{2}\)', ' ', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s)
    return ' ' + ' '.join(s.split()) + ' '


def load_json(path, default):
    try:
        return json.loads(Path(path).read_text())
    except Exception:
        return default


def to_ny(ts):
    if not ts:
        return ''
    try:
        t = dt.datetime.fromisoformat(ts.replace('Z', '+00:00'))
        if NY:
            t = t.astimezone(NY)
        return t.strftime('%Y-%m-%d %H:%M %Z').strip()
    except Exception:
        return ts


class Resolver:
    def __init__(self, cfg):
        self.accounts = load_json(ACCOUNTS, {})
        self.cfg = cfg
        self.aliases = {}
        for slug, info in self.accounts.items():
            names = {slug.replace('-', ' '), info.get('name', '')}
            names |= set(cfg.get('title_aliases', {}).get(slug, []))
            self.aliases[slug] = {norm(n) for n in names if n and len(norm(n).strip()) >= 3}
        self.title_block = set(cfg.get('title_only_blocklist', []))
        self.path_of = {slug: info.get('path', f'opportunities/{slug}') for slug, info in self.accounts.items()}
        self.slug_of_path = {p.rstrip('/'): s for s, p in self.path_of.items()}

    def from_section(self, section):
        if not section:
            return None
        n = norm(re.sub(r'^\s*atlas abm\s*[·:-]\s*', '', section, flags=re.I))
        hits = [s for s, al in self.aliases.items() if n in al or any(a == n for a in al)]
        if len(hits) == 1:
            return hits[0]
        hits = [s for s, al in self.aliases.items() if any(a in n or n in a for a in al)]
        return hits[0] if len(hits) == 1 else None

    def from_paths(self, counter):
        if not counter:
            return None
        ranked, total = counter.most_common(2), sum(counter.values())
        top, n = ranked[0]
        runner_up = ranked[1][1] if len(ranked) > 1 else 0
        if n >= 3 and n / total >= 0.75 and n >= runner_up + 2:
            return top
        return None

    def from_title(self, title):
        t = norm(title or '')
        hits = {s for s, al in self.aliases.items() if s not in self.title_block and any(a in t for a in al)}
        return hits.pop() if len(hits) == 1 else None


def app_metadata():
    """cliSessionId -> desktop record (title, local id, cwd, shellFolders)."""
    out = {}
    for f in glob.glob(str(APP_SESSIONS / '*/*/local_*.json')):
        d = load_json(f, None)
        if not isinstance(d, dict) or not d.get('cliSessionId'):
            continue
        prev = out.get(d['cliSessionId'])
        if prev and (prev.get('lastActivityAt') or 0) > (d.get('lastActivityAt') or 0):
            continue
        out[d['cliSessionId']] = d
    return out


def project_key(path):
    return re.sub(r'[^A-Za-z0-9]', '-', str(path))


def candidate_files(cfg):
    files = {}
    for root in cfg.get('chat_roots', []):
        for f in glob.glob(str(PROJECTS / project_key(root)) + '/*.jsonl'):
            files[Path(f).stem] = Path(f)
    return files


def find_file(cli_id):
    hits = glob.glob(str(PROJECTS / '*' / f'{cli_id}.jsonl'))
    return Path(hits[0]) if hits else None


ACCOUNT_PATH = re.compile(r'(opportunities/[a-z0-9-]+|shared/[a-z0-9-]+)/')


def parse(path, resolver, roster=()):
    msgs, titles, counter, first_cwd = [], [], Counter(), None
    scheduled = False
    with open(path, errors='replace') as fh:
        for line in fh:
            try:
                e = json.loads(line)
            except Exception:
                continue
            typ = e.get('type')
            if typ == 'custom-title' and e.get('customTitle'):
                titles.append(e['customTitle'])
            if typ == 'queue-operation' and str(e.get('content', '')).lstrip().startswith('<scheduled-task'):
                scheduled = True
            if typ not in ('user', 'assistant') or e.get('isSidechain'):
                continue
            first_cwd = first_cwd or e.get('cwd')
            m = e.get('message') or {}
            content = m.get('content')
            if typ == 'assistant':
                for b in content if isinstance(content, list) else []:
                    if b.get('type') == 'tool_use':
                        for hit in ACCOUNT_PATH.findall(json.dumps(b.get('input', {}))):
                            slug = resolver.slug_of_path.get(hit)
                            if slug:
                                counter[slug] += 1
                text = '\n\n'.join(b.get('text', '') for b in (content if isinstance(content, list) else []) if b.get('type') == 'text').strip()
                role = 'Claude'
            else:
                if e.get('isMeta') or e.get('isCompactSummary') or e.get('isVisibleInTranscriptOnly'):
                    continue
                if isinstance(content, str):
                    parts = [content]
                elif isinstance(content, list):
                    if any(b.get('type') == 'tool_result' for b in content):
                        continue
                    parts = [b.get('text', '') if b.get('type') == 'text' else '[image]' if b.get('type') == 'image' else '' for b in content]
                else:
                    continue
                text = STRIP_BLOCKS.sub('', '\n\n'.join(p for p in parts if p)).strip()
                if text.startswith('<scheduled-task'):
                    scheduled = True
                role = 'User'
            if not text:
                continue
            text = redact(text, roster)
            if msgs and msgs[-1]['role'] == role == 'Claude':
                msgs[-1]['text'] += '\n\n' + text  # one reply split across tool calls
                msgs[-1]['last_at'] = e.get('timestamp')
            else:
                msgs.append({'role': role, 'at': e.get('timestamp'), 'last_at': e.get('timestamp'), 'text': text})
    return msgs, (titles[-1] if titles else None), counter, first_cwd, scheduled


def render_md(doc):
    lines = [f"# {doc['title']}", '',
             f"Claude chat `{doc['session_id']}`" + (f" (desktop `{doc['desktop_session_id']}`)" if doc.get('desktop_session_id') else ''),
             f"Account: `{doc['account']}` (assigned by {doc['assigned_by']}) · Started {to_ny(doc['started_at'])} · Last message {to_ny(doc['last_message_at'])}",
             '', '**Coverage:** ' + doc['coverage'], '']
    for m in doc['messages']:
        lines += ['---', '', f"## {m['role'].capitalize()} — {to_ny(m['at'])}", '', m['text'], '']
    return '\n'.join(lines).rstrip() + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--hook', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--session', help='CLI session id to export')
    args = ap.parse_args()

    cfg = load_json(CONFIG, {})
    resolver = Resolver(cfg)
    sections = load_json(SECTIONS, {}).get('sessions', {})
    meta = app_metadata()
    state = load_json(STATE, {})
    repo_root = cfg.get('repo_root', str(ROOT))
    excluded = set(cfg.get('exclude_session_ids', []))
    roster = roster_codes()
    skip_titles = [re.compile(p) for p in cfg.get('skip_title_patterns', [])]

    if args.hook:
        hook = load_json_stdin()
        sid = hook.get('session_id')
        tp = hook.get('transcript_path')
        targets = {sid: Path(tp)} if sid and tp and Path(tp).exists() else {}
    elif args.session:
        f = find_file(args.session)
        targets = {args.session: f} if f else {}
    else:
        targets = candidate_files(cfg)
        for cli_id, rec in meta.items():  # chats filed in a section but run from elsewhere (scratch folders)
            if cli_id not in targets and sections.get(rec.get('sessionId')):
                f = find_file(cli_id)
                if f:
                    targets[cli_id] = f

    index = load_json(INDEX, [])
    by_id = {item.get('thread_id'): item for item in index}
    report = Counter()
    rows = []
    for cli_id, path in sorted(targets.items()):
        try:
            stat = path.stat()
            sig = f'{stat.st_mtime_ns}:{stat.st_size}'
            prev = state.get(cli_id, {})
            rec = meta.get(cli_id, {})
            local_id = rec.get('sessionId')
            section = sections.get(local_id)
            if not args.force and prev.get('sig') == sig and prev.get('section') == section:
                report['unchanged'] += 1
                continue
            if cli_id in excluded or local_id in excluded:
                report['excluded'] += 1
                continue
            msgs, custom_title, counter, first_cwd, scheduled = parse(path, resolver, roster)
            title = rec.get('title') or custom_title or (msgs[0]['text'][:80] if msgs else cli_id)
            cwd = rec.get('originCwd') or rec.get('cwd') or first_cwd or ''
            if scheduled or any(p.search(title) for p in skip_titles):
                report['skipped_scheduled'] += 1
                state[cli_id] = {'sig': sig, 'section': section, 'skipped': 'scheduled'}
                continue
            if not any(m['role'] == 'User' for m in msgs):
                report['skipped_empty'] += 1
                state[cli_id] = {'sig': sig, 'section': section, 'skipped': 'empty'}
                continue
            for folder in rec.get('shellFolders') or []:
                for hit in ACCOUNT_PATH.findall(folder.rstrip('/') + '/'):
                    if resolver.slug_of_path.get(hit):
                        counter[resolver.slug_of_path[hit]] += 3
            slug, how = None, None
            if section:
                slug, how = resolver.from_section(section), 'sidebar section'
            if not slug:
                slug, how = resolver.from_paths(counter), 'account folder it worked in'
            if not slug:
                slug, how = resolver.from_title(title), 'chat title'
            in_repo = cwd.startswith(repo_root)
            if slug:
                base = resolver.path_of[slug]
            elif in_repo:
                slug, how, base = 'workspace', 'no single account (workspace chat)', cfg.get('unassigned_repo_chats_path', 'shared/workspace-chats')
            else:
                report['skipped_no_account'] += 1
                state[cli_id] = {'sig': sig, 'section': section, 'skipped': 'no account outside repo'}
                rows.append((cli_id, title, 'SKIP (outside repo, no account)'))
                continue
            rel = f'{base}/transcripts/claude/{cli_id}.md'
            rows.append((cli_id, title, f'{slug} via {how}'))
            if args.dry_run:
                report['would_write'] += 1
                continue
            doc = {
                'session_id': cli_id, 'desktop_session_id': local_id, 'title': title, 'account': slug,
                'assigned_by': how, 'source': 'Claude chat log (~/.claude/projects)', 'source_host': SOURCE_HOST,
                'started_at': msgs[0]['at'], 'last_message_at': msgs[-1]['last_at'] or msgs[-1]['at'],
                'exported_at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'),
                'coverage': 'visible user messages and Claude replies only. Tool calls and their output, internal reasoning, system instructions, subagent work and injected reminders are left out; recognizable credentials are redacted, and colleagues\' full names are replaced with their coaching codes. Files the chat created are in the account folder, not here.',
                'messages': [{'role': m['role'].lower(), 'at': m['at'], 'text': m['text']} for m in msgs],
            }
            out = ROOT / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render_md(doc))
            out.with_suffix('.json').write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n')
            old = prev.get('path')
            if old and old != rel:  # chat was re-filed: move it
                for suffix in ('.md', '.json'):
                    p = (ROOT / old).with_suffix(suffix)
                    if p.exists():
                        p.unlink()
            entry = {'account': slug, 'thread_id': cli_id, 'title': title, 'messages': len(msgs), 'path': rel,
                     'source_host': SOURCE_HOST, 'last_captured_at': doc['exported_at'],
                     'latest_observed_updated_at': doc['last_message_at'], 'latest_capture_coverage': 'visible messages; tools and reasoning excluded'}
            if cli_id in by_id:
                by_id[cli_id].update(entry)
            else:
                index.append(entry)
                by_id[cli_id] = entry
            state[cli_id] = {'sig': sig, 'section': section, 'path': rel, 'account': slug}
            report['written'] += 1
        except Exception as exc:  # keep going; never break a hook
            report['errors'] += 1
            rows.append((cli_id, '', f'ERROR {type(exc).__name__}: {exc}'))

    if not args.dry_run:
        STATE.parent.mkdir(exist_ok=True)
        STATE.write_text(json.dumps(state, indent=1) + '\n')
        if report['written']:
            INDEX.write_text(json.dumps(index, indent=2, ensure_ascii=False) + '\n')
    if not args.hook:
        for r in rows:
            print(f'{r[0][:8]}  {r[1][:60]:60}  {r[2]}')
        print(json.dumps(dict(report)))


def load_json_stdin():
    try:
        return json.loads(sys.stdin.read() or '{}')
    except Exception:
        return {}


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        if '--hook' in sys.argv:
            sys.exit(0)
        raise
