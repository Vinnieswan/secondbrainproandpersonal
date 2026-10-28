#!/usr/bin/env python3
"""Validate and preserve agent-fetched Gong captures; never accesses credentials or Gong.

The agent supplies reviewed account matches and exhaustive discovery metadata in
.sync/gong-backfill/discovery.json, plus one full get_transcript capture per call.
Run --check-only before import. All source changes retain the prior JSON/Markdown.
"""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from sync_personal_skills import sanitize

ROOT = Path(__file__).resolve().parents[1]


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def read(path):
    return json.loads(path.read_text())


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


def write(path, text, changed):
    if path.exists() and path.read_text() == text:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    changed.append(str(path.relative_to(ROOT)))


def safe_title(text):
    return str(text).replace('\n', ' ').replace('|', '\\|').replace('[', '(').replace(']', ')')


def segments(text):
    result = []
    pattern = r'^\[(\d+:\d+(?::\d+)?)\] ([^\n:]+): (.*?)(?=^\[\d+:\d+(?::\d+)?\] |\Z)'
    for m in re.finditer(pattern, text, re.M | re.S):
        seconds = 0
        for part in m[1].split(':'):
            seconds = seconds * 60 + int(part)
        result.append({'timestamp': m[1], 'start_seconds': seconds,
                       'speaker': m[2], 'text': m[3].rstrip('\n')})
    return result


def preflight(stage, discovery, accounts):
    if not discovery.get('pagination_exhausted'):
        raise ValueError('Discovery pagination has not been exhausted')
    calls = discovery['verified']
    if sorted(discovery.get('project_slugs', [])) != sorted(accounts):
        raise ValueError('Account inventory changed: refresh discovery before importing')
    if len({c['id'] for c in calls}) != len(calls):
        raise ValueError('Duplicate call assignment: resolve ownership first')
    manifest_ids = {c['id'] for c in calls}
    for account in accounts.values():
        registry = ROOT / account['path'] / 'sources/gong-index.json'
        if registry.exists():
            old_ids = {c['call_id'] for c in read(registry).get('calls', [])}
            if not old_ids.issubset(manifest_ids):
                raise ValueError('Discovery would omit previously imported calls: preserve their assignments first')
    result = []
    for call in calls:
        cid, slug = call['id'], call['slug']
        if not re.fullmatch(r'\d+', cid) or slug not in accounts:
            raise ValueError('Invalid call ID or account')
        if not accounts[slug]['path'].startswith('opportunities/'):
            raise ValueError('Not an opportunity account')
        record = read(stage / (cid + '.json'))
        meta, stats = record['metadata'], record['chunk_stats']
        if (record['call_id'], record['slug'], meta['id']) != (cid, slug, cid):
            raise ValueError('Capture identity mismatch: ' + cid)
        if record['match'] != call['match']:
            raise ValueError('Capture has an unreviewed account match: ' + cid)
        match_id = call['match'].get('salesforce_account_id')
        if match_id and meta['account_id'] != match_id:
            raise ValueError('CRM account changed: ' + cid)
        if meta.get('synced_at') != call.get('synced_at'):
            raise ValueError('Call changed since capture; refetch full evidence: ' + cid)
        text = record['transcript_text']
        expected = stats['text_characters'] + max(0, stats['chunk_count'] - 1)
        if record['original_body_characters'] != expected:
            raise ValueError('Incomplete source response: ' + cid)
        if stats['first_idx'] != 0 or stats['last_idx'] + 1 != stats['chunk_count']:
            raise ValueError('Non-contiguous transcript chunks: ' + cid)
        if record['request'] != {'call_id': cid}:
            raise ValueError('A range-limited transcript cannot establish full coverage')
        if not record.get('redaction_count') and digest(text) != record['original_transcript_sha256']:
            raise ValueError('Source hash mismatch: ' + cid)
        if len(text.encode()) >= 95 * 1024 * 1024:
            raise ValueError('Repository file-size guard: ' + cid)
        clean, redactions = sanitize(encoded(record).encode())
        if redactions:
            raise ValueError('Capture contains unredacted credentials: ' + cid)
        turns = segments(text)
        if not turns:
            raise ValueError('No timestamped utterances: ' + cid)
        if any(b['start_seconds'] < a['start_seconds'] for a, b in zip(turns, turns[1:])):
            raise ValueError('Transcript timestamps out of order: ' + cid)
        # Read account files before appending imported historical evidence.
        for name in ('AGENTS.md', 'INDEX.md', 'CURRENT.md'):
            (ROOT / accounts[slug]['path'] / name).read_text()
        result.append((record, turns))
    return result


def preserve_old(target, changed):
    if not target.exists():
        return
    old_hash = hashlib.sha256(target.read_bytes()).hexdigest()
    dest = target.parent / 'versions' / target.stem / old_hash
    for ext in ('.json', '.md'):
        old = target.with_suffix(ext)
        if old.exists():
            backup = dest.with_suffix(ext)
            if backup.exists() and backup.read_bytes() != old.read_bytes():
                raise ValueError('Version archive collision: ' + str(backup))
            write(backup, old.read_text(), changed)


def append_evidence(path, block, changed, revision, source_changed):
    """Keep human/agent reconciliations intact; append only new source evidence."""
    text = path.read_text() if path.exists() else ''
    if text and not source_changed:
        return
    marker = '<!-- gong-archive-revision:' + revision + ' -->'
    if marker in text:
        return
    addition = marker + '\n' + block.rstrip() + '\n'
    write(path, (text.rstrip() + '\n\n' if text else '') + addition, changed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', default='.sync/gong-backfill')
    parser.add_argument('--check-only', action='store_true')
    args = parser.parse_args()
    stage = ROOT / args.stage
    discovery = read(stage / 'discovery.json')
    accounts = {k: v for k, v in read(ROOT / 'migration/accounts.json').items()
                if v['path'].startswith('opportunities/')}
    captures = preflight(stage, discovery, accounts)
    if args.check_only:
        print(encoded({'validated_transcripts': len(captures), 'accounts': len(accounts)}).strip())
        return
    changed, grouped = [], defaultdict(list)
    snapshot_at = discovery['retrieved_at']
    snapshot_date = datetime.fromisoformat(snapshot_at.replace('Z', '+00:00')).astimezone(ZoneInfo('America/New_York')).strftime('%B %-d, %Y')
    for raw, turns in captures:
        cid, slug, meta = raw['call_id'], raw['slug'], raw['metadata']
        directory = ROOT / accounts[slug]['path'] / 'transcripts/meetings/gong'
        partial = bool(re.search(r'partial recording', meta['title'], re.I))
        coverage = {
            'type': 'complete-available-archive-transcript',
            'full_get_transcript_request': True,
            'all_source_chunks_verified': True,
            'chunk_count': raw['chunk_stats']['chunk_count'],
            'source_chunk_characters': raw['chunk_stats']['text_characters'],
            'original_response_body_characters': raw['original_body_characters'],
            'source_chunk_sequence_contiguous': True,
            'recording_explicitly_partial': partial,
            'meeting_completeness': 'partial recording' if partial else 'not independently established',
            'first_utterance': turns[0]['timestamp'],
            'last_utterance': turns[-1]['timestamp'],
            'utterance_count': len(turns),
            'recorded_duration_seconds': meta['duration_s'],
            'redaction_count': raw['redaction_count'],
            'limitation': 'All text exposed by this custom archive is preserved; this does not prove the recording covers the entire meeting or the archive contains every historical Gong call.'
        }
        record = {
            'schema_version': 2, 'provider': 'Gong', 'call_id': cid,
            'account': slug, 'title': meta['title'], 'started_at': meta['started'],
            'source_url': meta['url'], 'source_tool': raw['source'],
            'source_request': raw['request'], 'retrieved_at': raw['retrieved_at'],
            'provider_synced_at': meta.get('synced_at'), 'account_match': raw['match'],
            'source_account': raw.get('account'), 'participants': meta.get('parties', []),
            'coverage': coverage, 'original_transcript_sha256': raw['original_transcript_sha256'],
            'saved_transcript_sha256': digest(raw['transcript_text']),
            'speakers': list(dict.fromkeys(s['speaker'] for s in turns)),
            'segments': turns, 'source_export_text': raw['transcript_text'],
            'provider_generated_summary': {k: meta[k] for k in ('brief', 'key_points', 'highlights', 'outline') if k in meta},
            'summary_caution': 'Provider-generated summaries may contain errors. The full timestamped transcript is preserved separately below and is the primary call evidence.'
        }
        target = directory / (cid + '.json')
        if target.exists():
            old = read(target)
            if (old.get('schema_version') == 2 and
                old.get('saved_transcript_sha256') == record['saved_transcript_sha256'] and
                old.get('provider_generated_summary') == record['provider_generated_summary'] and
                old.get('account_match') == record['account_match']):
                record = old
            elif old != record:
                preserve_old(target, changed)
        write(target, encoded(record), changed)
        coverage = record['coverage']
        md = f"# {meta['title']}\n\nProvider: Gong. Call ID: `{cid}`.\n\n"
        md += f"Source: [{meta['title']}]({meta['url']})\n\n"
        md += f"Provider event time: {meta['started']}. Retrieved: {record['retrieved_at']}.\n\n"
        md += f"Coverage: all {coverage['chunk_count']} archive chunks checked; {coverage['utterance_count']} timestamped utterances ({coverage['first_utterance']}–{coverage['last_utterance']}). "
        md += ('The source explicitly labels this a partial recording. ' if partial else '')
        md += coverage['limitation'] + '\n\n'
        if raw['match'].get('caveats'):
            md += 'Account/date notes: ' + ' '.join(raw['match']['caveats']) + '\n\n'
        md += f"Saved text SHA-256: `{record['saved_transcript_sha256']}`. [Metadata, speakers and source summaries]({cid}.json).\n\n"
        md += '## Full available source text\n\n' + record['source_export_text'] + '\n'
        write(directory / (cid + '.md'), md, changed)
        grouped[slug].append(record)

    status_accounts = {}
    for slug, account in accounts.items():
        root = ROOT / account['path']
        calls = sorted(grouped[slug], key=lambda x: x['started_at'], reverse=True)
        ids = [x['call_id'] for x in calls]
        registry_calls = [{k: c[k] for k in ('call_id', 'title', 'started_at', 'source_url', 'retrieved_at', 'provider_synced_at', 'saved_transcript_sha256', 'coverage')} |
                          {'path': account['path'] + '/transcripts/meetings/gong/' + c['call_id'] + '.json'} for c in calls]
        registry_path = root / 'sources/gong-index.json'
        previous_calls = {c['call_id']: c for c in read(registry_path).get('calls', [])} if registry_path.exists() else {}
        changed_ids = {c['call_id'] for c in registry_calls if c != previous_calls.get(c['call_id'])}
        revision = digest(encoded(registry_calls))
        registry = {'schema_version': 2, 'account': slug, 'snapshot_at': snapshot_at,
                    'discovery_complete': True, 'discovery_scope': 'Entire currently exposed custom archive metadata; verified account and domain matches only.',
                    'calls': registry_calls,
                    'limitation': 'No verified match is not proof no calls exist. Unlinked records with insufficient identity and calls absent from the source archive cannot be assigned.'}
        write(registry_path, encoded(registry), changed)
        index = f"# {account['name']} — Gong call archive\n\nChecked {snapshot_at}. {len(calls)} verified matching calls. Full text is stored in this private repository.\n\n"
        index += registry['limitation'] + '\n\n'
        if calls:
            index += '| Provider date | Call | Coverage |\n| --- | --- | --- |\n'
            for c in calls:
                coverage_label = 'Complete available text; partial recording' if c['coverage']['recording_explicitly_partial'] else 'Complete available archive text'
                index += f"| {c['started_at'][:10]} | [{safe_title(c['title'])}]({c['call_id']}.md) | {coverage_label} |\n"
            index += '\n[Dated source summaries and next-step references](../../../sources/GONG-CONTEXT.md).\n'
        write(root / 'transcripts/meetings/gong/INDEX.md', index, changed)
        if calls:
            context = f"# {account['name']} — historical Gong source context\n\nImported {snapshot_at}. These are Gong-generated summaries, not newly verified deal status. Later customer evidence takes precedence. Seller product/pricing claims are historical statements, not validated commitments. Follow the full transcripts for speaker attribution and timestamps. An action mentioned on a call is not evidence it was completed.\n\n"
            context_path = root / 'sources/GONG-CONTEXT.md'
            updates = [c for c in calls if c['call_id'] in changed_ids]
            for c in (updates if context_path.exists() else calls):
                rel = '../transcripts/meetings/gong/' + c['call_id'] + '.md'
                context += f"## {c['started_at']} — {c['title']}\n\n[Full available transcript]({rel}) · [Original Gong call]({c['source_url']})\n\n"
                summary = c['provider_generated_summary']
                context += 'Gong-generated summary: ' + str(summary.get('brief') or 'No summary supplied.') + '\n\n'
                for item in summary.get('key_points') or []:
                    context += '- ' + str(item) + '\n'
                context += '\n'
                for highlight in summary.get('highlights') or []:
                    if 'next' in highlight.get('title', '').lower():
                        context += 'Gong-indexed next steps (historical; completion unverified):\n\n'
                        for item in highlight.get('items', []):
                            context += '- ' + str(item.get('text', '')) + ' — source seconds ' + str(item.get('startTimes', [])) + '\n'
                        context += '\n'
            append_evidence(context_path, context, changed, revision, bool(changed_ids))
            latest = (updates or calls)[0]
            block = f'## {snapshot_date} — Gong archive evidence added\n\n'
            block += f"Preserved {len(calls)} verified matching call transcripts, dated {calls[-1]['started_at'][:10]} through {calls[0]['started_at'][:10]}. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).\n\n"
            block += f"Newly preserved or updated source: [{latest['title']}](transcripts/meetings/gong/{latest['call_id']}.md), provider date {latest['started_at']}.\n\n"
            block += 'Gong-generated historical summary: ' + str(latest['provider_generated_summary'].get('brief') or 'No summary supplied.') + '\n\n'
            block += 'The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.'
            append_evidence(root / 'CURRENT.md', block, changed, revision, bool(changed_ids))
        link = '[Gong call archive and coverage](transcripts/meetings/gong/INDEX.md)'
        if link not in (root / 'INDEX.md').read_text():
            write(root / 'INDEX.md', (root / 'INDEX.md').read_text().rstrip() + '\n\n- ' + link + '\n', changed)
        status_accounts[slug] = {'path': account['path'], 'status': 'imported-available-archive' if calls else 'no-verified-matches-in-accessible-archive',
                                 'discovery_complete': True, 'matched_calls': len(calls), 'imported_call_ids': ids,
                                 'source_account_ids': sorted({c['account_match']['salesforce_account_id'] for c in calls if c['account_match'].get('salesforce_account_id')})}

    all_calls = {c['id']: c for c in discovery['calls']}
    verified = {c['id']: c['slug'] for c in discovery['verified']}
    resolutions = []
    for ref in read(ROOT / 'migration/gong-call-candidates.json')['candidates']:
        cid = ref['call_id']
        c = all_calls.get(cid)
        row = dict(ref)
        if '/account?' in ref['source_url']:
            row['resolution'] = 'account-link-not-a-call-reference'
        elif c:
            row['verified_source_account'] = c['account_name']
            row['verified_source_call_title'] = c['title']
            row['correct_project'] = verified.get(cid)
            row['resolution'] = 'verified-and-imported' if verified.get(cid) == ref['candidate_account'] else 'reference-belongs-to-another-account'
        else:
            row['resolution'] = 'call-id-not-found-in-accessible-archive'
        resolutions.append(row)
    write(ROOT / 'migration/gong-reference-resolution.json', encoded({'schema_version': 1, 'checked_at': snapshot_at, 'references': resolutions}), changed)
    uncertain = [{'call_id': c['id'], 'title': c['title'], 'status': 'unassigned-insufficient-account-evidence'}
                 for c in discovery['unlinked'] if not c.get('brief') and c['id'] not in verified]
    old = read(ROOT / 'migration/gong-sync-status.json')
    if 'previous_connection_evidence' not in old:
        old['previous_connection_evidence'] = old.get('connection_evidence', {})
    old.update({'schema_version': 2, 'updated_at': snapshot_at,
                'status': 'complete-accessible-verified-archive-with-gaps',
                'backfill_complete': True, 'backfill_scope': 'Verified matches in the custom archive snapshot only; inaccessible/unidentified records remain explicit gaps.',
                'new_transcripts_imported': len(captures),
                'total_transcripts_preserved': len(captures),
                'initial_backfill_new_calls': old.get('initial_backfill_new_calls', 71),
                'connection_evidence': {'active_chat_tools_available': True, 'successful_source_reads': True,
                                        'verified_at': snapshot_at, 'tools_used': ['list_calls', 'sql', 'get_call', 'get_transcript']},
                'discovery': {'snapshot_at': snapshot_at, 'archive_call_count': len(all_calls),
                              'archive_linked_account_count': len(discovery['accounts']),
                              'archive_first_call': min(c['started'] for c in all_calls.values()),
                              'archive_latest_call': max(c['started'] for c in all_calls.values()),
                              'account_page_sizes': discovery['account_pages'], 'call_page_sizes': discovery['call_pages'],
                              'pagination_exhausted': True, 'project_count': len(accounts),
                              'projects_with_verified_calls': sum(bool(v['imported_call_ids']) for v in status_accounts.values()),
                              'projects_without_verified_calls': [s for s,v in status_accounts.items() if not v['imported_call_ids']],
                              'unlinked_metadata_rows_reviewed': len(discovery['unlinked'])},
                'unassigned_records': uncertain,
                'limitations': ['This custom archive is not proof of complete Gong-company history.',
                               f"{sum(not v['imported_call_ids'] for v in status_accounts.values())} project folders have no verified matching calls in this snapshot; preserve their existing non-Gong evidence.",
                               'Unnamed unlinked uploads with insufficient identity remain unassigned.',
                               'Dodge call 7639354024900308988 is a partial recording; event title and upload date differ.',
                               'Provider summaries may misidentify speakers or companies; full source text is authoritative.'],
                'next_action': 'Discover new or changed calls using provider synced_at, recheck new account mappings, retry unresolved identity gaps when evidence changes; stage full captures and run import_gong_captures.py then workspace_sync.py.',
                'accounts': status_accounts})
    write(ROOT / 'migration/gong-sync-status.json', encoded(old), changed)
    checkpoint_path = ROOT / '.sync/gong-checkpoint.json'
    checkpoint = read(checkpoint_path) if checkpoint_path.exists() else {}
    versions = checkpoint.get('call_versions', {}).copy()
    for cid, c in all_calls.items():
        versions[cid] = max(versions.get(cid) or 0, c.get('synced_at') or 0)
    checkpoint.update({'schema_version': 1, 'snapshot_at': snapshot_at,
                       'call_versions': versions,
                       'imported_call_ids': list(verified), 'account_slugs': sorted(accounts),
                       'pagination_exhausted': True})
    write(ROOT / '.sync/gong-checkpoint.json', encoded(checkpoint), changed)
    print(encoded({'transcripts': len(captures), 'accounts_with_calls': sum(bool(v) for v in grouped.values()),
                   'accounts_checked': len(accounts), 'changed_files': len(changed)}).strip())


if __name__ == '__main__':
    main()
