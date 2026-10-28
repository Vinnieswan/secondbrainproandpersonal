#!/usr/bin/env python3
"""Merge sanitized read_thread exports while retaining existing conversation history.

Input: .sync/chat-exports/<thread-id>.json with allowlisted user/assistant messages.
The app agent retrieves changed chats; this helper never reads private app databases.
Checkpoints distinguish observed updates, complete captures, and documented gaps.
"""
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def epoch(value):
    if isinstance(value, (int, float)):
        return value / 1000 if value > 1e11 else value
    try:
        return datetime.datetime.fromisoformat(value.replace('Z', '+00:00')).timestamp()
    except (ValueError, AttributeError):
        return 0


def messages(document):
    result = list(document.get('messages', []))
    for turn in document.get('turns', []):
        result.extend(dict(m, turn_id=turn.get('id', turn.get('turn_id')), turn_started_at=turn.get('startedAt', turn.get('started_at'))) for m in turn.get('messages', []))
    for update in document.get('incremental_updates', []):
        # Cloud captures may retain turn-shaped updates instead of flat messages.
        # Read both forms without rewriting either source representation.
        result.extend(messages(update))
    return result


def already_saved(message, existing):
    for old in existing:
        if message.get('id') and message['id'] in (old.get('id'), old.get('item_id'), old.get('message_id')):
            if message['text'] == old.get('text'):
                return True
        if message['role'] != old.get('role') or message['text'].strip() != old.get('text', '').strip():
            continue
        if old.get('turn_id') == message.get('turn_id') and old.get('turn_id'):
            return True
        if epoch(old.get('turn_started_at')) == epoch(message.get('turn_started_at')) and epoch(message.get('turn_started_at')):
            return True
        if epoch(message.get('turn_started_at')) <= epoch(old.get('timestamp')) <= epoch(message.get('turn_completed_at')):
            return True
    return False


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def main():
    state = ROOT / '.sync'
    index_path = ROOT / 'migration/transcript-index.json'
    index = json.loads(index_path.read_text())
    indexed = {item['thread_id']: item for item in index}
    accounts = json.loads((ROOT / 'migration/accounts.json').read_text())
    checkpoint_path = state / 'chat-checkpoints.json'
    checkpoints = json.loads(checkpoint_path.read_text()) if checkpoint_path.exists() else {'schema_version': 1, 'threads': {}}
    changes = []
    for source in sorted((state / 'chat-exports').glob('*.json')):
        capture = json.loads(source.read_text())
        tid = capture['thread']['id']
        previous = checkpoints['threads'].get(tid, {})
        if previous.get('captured_at', '') >= capture['retrieved_at']:
            continue
        account = capture['account']
        if account not in accounts:
            raise ValueError('Unknown account: ' + account)
        base = ROOT / accounts[account]['path']
        path = base / 'transcripts/codex' / (tid + '.json')
        doc = json.loads(path.read_text()) if path.exists() else {'thread_id': tid, 'account': account, 'title': capture['thread']['title'], 'source': 'Codex app read_thread', 'messages': []}
        # Execution views can have a null title, including after a partial import.
        doc['title'] = doc.get('title') or capture['thread'].get('title') or tid
        existing = messages(doc)
        additions = []
        repaired_markdown = False
        for turn in capture['turns']:
            for value in turn['messages']:
                if value['role'] not in ('user', 'assistant'):
                    raise ValueError('Non-visible role rejected')
                message = dict(value, turn_id=turn['id'], turn_started_at=turn.get('startedAt'), turn_completed_at=turn.get('completedAt'))
                if not already_saved(message, existing + additions):
                    additions.append(message)
        coverage = capture['coverage']
        if additions:
            doc.setdefault('incremental_updates', []).append({'retrieved_at': capture['retrieved_at'], 'coverage': coverage, 'messages': additions})
            doc['latest_observed_updated_at'] = capture['thread'].get('updatedAt')
            dump(path, doc)
            markdown = path.with_suffix('.md')
            old_text = markdown.read_text() if markdown.exists() else '# ' + doc['title'] + '\n\nSource: Codex app user-facing conversation history.\n'
            sections = ['\n## Updates captured ' + capture['retrieved_at'] + '\n', 'Coverage: ' + coverage['description'] + '\n']
            if coverage.get('error'):
                sections.append('Coverage gap: ' + coverage['error'] + '\n')
            for message in additions:
                sections.append('### ' + message['role'].title() + (' — ' + message['phase'] if message.get('phase') else '') + '\n\n' + message['text'] + '\n')
            markdown.write_text(old_text.rstrip() + '\n' + '\n'.join(sections))
            changes.append({'thread_id': tid, 'account': account, 'added_messages': len(additions)})
        elif not path.with_suffix('.md').exists():
            # A prior interrupted write may have saved JSON before the Markdown.
            # Rebuild only the missing view from the already-preserved messages.
            dump(path, doc)
            sections = ['# ' + doc['title'] + '\n',
                        'Rebuilt from preserved user-facing conversation JSON. See the JSON export for source coverage.\n']
            for message in existing:
                sections.append('### ' + message['role'].title() + (' — ' + message['phase'] if message.get('phase') else '') + '\n\n' + message['text'] + '\n')
            path.with_suffix('.md').write_text('\n'.join(sections))
            repaired_markdown = True
            changes.append({'thread_id': tid, 'account': account, 'added_messages': 0, 'repaired_markdown': True})
        record = indexed.get(tid)
        if record is None:
            record = {'account': account, 'thread_id': tid, 'title': capture['thread']['title'], 'path': str(path.with_suffix('.md').relative_to(ROOT))}
            index.append(record)
            indexed[tid] = record
        record['title'] = record.get('title') or doc['title']
        if additions or repaired_markdown:
            record.update(messages=len(existing) + len(additions), last_captured_at=capture['retrieved_at'], latest_observed_updated_at=capture['thread'].get('updatedAt'), source_host=capture['thread'].get('hostId'), latest_capture_coverage=coverage)
        complete = not coverage.get('error') and (coverage.get('older_history_already_preserved') or not coverage.get('has_more_older_pages'))
        checkpoint = {'account': account, 'observed_updated_at': capture['thread'].get('updatedAt'), 'baseline_updated_at': coverage.get('baseline_updated_at'), 'captured_at': capture['retrieved_at'], 'status': 'captured' if complete else 'partial-with-documented-gap', 'coverage_error': coverage.get('error'), 'path': str(path.relative_to(ROOT))}
        if complete:
            checkpoint['captured_updated_at'] = capture['thread'].get('updatedAt')
        checkpoints['threads'][tid] = checkpoint
    for t in json.loads((state / 'unchanged-chats.json').read_text()) if (state / 'unchanged-chats.json').exists() else []:
        checkpoints['threads'].setdefault(t['id'], {'account': t['account'], 'observed_updated_at': t['updatedAt'], 'captured_updated_at': t['baseline'], 'status': 'existing-export-unchanged'})
    dump(index_path, index)
    dump(checkpoint_path, checkpoints)
    print(json.dumps({'updated_chats': len(changes), 'added_messages': sum(x['added_messages'] for x in changes), 'changes': changes}))


if __name__ == '__main__':
    main()
