"""Build local readable snapshots and a source inventory from saved connector responses.

No network access or external writes. Re-run after adding sources/raw/*.json.
"""
from __future__ import annotations
import hashlib
import datetime
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'sources/raw'
READABLE = ROOT / 'sources/readable'
READABLE.mkdir(parents=True, exist_ok=True)

def text_content(response):
    return '\n'.join(c.get('text', '') for c in response.get('content', []) if c.get('type') == 'text')

def decode(response):
    s = response.get('structuredContent')
    if s is not None:
        return s
    t = text_content(response)
    try:
        return json.loads(t)
    except (ValueError, TypeError):
        return t

def mime_parts(part, mime):
    if part.get('mime_type') == mime:
        return [part.get('body', {}).get('content') or '']
    return [value for child in part.get('parts') or [] for value in mime_parts(child, mime)]

def mime_text(part):
    plain = mime_parts(part, 'text/plain')
    if any(plain):
        return '\n'.join(plain)
    markup = '\n'.join(mime_parts(part, 'text/html'))
    markup = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', markup, flags=re.S | re.I)
    markup = re.sub(r'<(?:br|/p|/div|/tr|/h[1-6])\b[^>]*>', '\n', markup, flags=re.I)
    return html.unescape(re.sub(r'<[^>]+>', '', markup))

def email_text(message):
    payload = message.get('payload') or {}
    headers = {h['name'].lower(): h['value'] for h in payload.get('headers', [])}
    body = mime_text(payload)
    return '\n'.join([f"Message {message.get('id', '')}", headers.get('date', ''), headers.get('from', ''), headers.get('subject', ''), '', body])

def readable(data, key):
    if isinstance(data, str):
        return data
    if isinstance(data, list):
        return json.dumps(data, indent=2, ensure_ascii=False)
    if not isinstance(data, dict):
        return str(data)
    if key == 'email_partnership_thread':
        return '\n\n'.join(email_text(m) for m in data.get('messages', []))
    if key == 'email_internal_summaries':
        messages = data.get('emails') or data.get('messages') or data.get('responses') or []
        if messages:
            return '\n\n'.join(email_text(m) for m in messages)
    for k in ['transcript', 'text', 'text_content', 'content', 'messages', 'results']:
        value = data.get(k)
        if isinstance(value, str):
            return value
    return json.dumps(data, indent=2, ensure_ascii=False)

thread_queue = json.loads((ROOT / 'sources/thread_queue.json').read_text())
special_slack = {
    'slack_analytics_thread': ('C0ACZKZMPUH', '1795393358.308439'),
    'slack_baseline': ('C0ACZKZMPUH', '1794253037.834379'),
    'slack_handover': ('C0CFJSRLA93', '1794011142.187619'),
    'slack_legal': ('C0C2F372R98', '1794525242.963639'),
    'slack_dealdesk': ('C0B8QJ7796D', '1795041730.940419'),
    'slack_june_billing': ('C09LT9X1NLB', '1780431877.493149'),
    'slack_aug_followup': ('C09LT9X1NLB', '1780963924.936099'),
    'slack_oct_credit': ('C09LT9X1NLB', '1791318581.573549'),
    'slack_analytics_refresh_20261122': ('C0ACZKZMPUH', '1795393358.308439'),
    'slack_customer_counter_20261122': ('C0CHFH2399S', '1795389221.102709'),
    'slack_renewal_dm_20261122': ('C0CHFH2399S', '1795389221.102709'),
}

entries = []
docs = []
for path in sorted(RAW.glob('*.json')):
    response = json.loads(path.read_text())
    key = path.stem
    data = decode(response)
    text = readable(data, key)
    (READABLE / (key + '.txt')).write_text(text)
    title, url, kind, modified = key, '', key.split('_')[0], ''
    if isinstance(data, dict):
        title = data.get('title') or data.get('display_title') or title
        url = data.get('url') or data.get('display_url') or ''
        modified = data.get('page_last_edited_at') or data.get('modified_time') or ''
        if data.get('metadata', {}).get('type') == 'page':
            kind = 'notion page'
        elif key.startswith('drive_') and data.get('id') and data.get('mime_type'):
            kind = 'drive file'
        if data.get('id') and key.startswith('granola_full_'):
            url = 'https://notes.granola.ai/d/' + data['id']
            title = data.get('title', title)
    mt = re.match(r'slack_thread_(\d+)', key)
    if mt:
        q = thread_queue[int(mt.group(1))]
        special_slack[key] = (q['channel_id'], q['message_ts'])
    if key in special_slack:
        ch, ts = special_slack[key]
        url = 'https://reductoai.slack.com/archives/' + ch + '/p' + ts.replace('.', '')
        title = key + ': ' + next((s for s in text.splitlines() if s.startswith('From:')), '')
        kind = 'slack thread'
    if key == 'email_partnership_thread':
        title = 'Mercor Reducto partnership email thread'
        url = 'https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1c1690cbecbf64'
    if key.startswith('gong_oct'):
        call_id = '6973404843265915372' if key == 'gong_oct15' else '1406846120929124712'
        url = 'https://us02-20917.app.gong.io/call?id=' + call_id
    entry = {
        'key': key, 'kind': kind, 'title': title, 'url': url,
        'source_modified_at': modified, 'snapshot_date_et': '2026-11-22',
        'retrieved_at_utc': datetime.datetime.fromtimestamp(path.stat().st_mtime, datetime.timezone.utc).isoformat(),
        'raw_path': 'raw/' + path.name, 'readable_path': 'readable/' + key + '.txt',
        'error': bool(response.get('isError')), 'text_chars': len(text),
        'sha256_raw': hashlib.sha256(path.read_bytes()).hexdigest(),
    }
    if isinstance(data, dict):
        entry['truncated'] = data.get('truncated')
        if data.get('file_uri'):
            entry['attachment_reference_returned'] = True
    entries.append(entry)
    if kind in ('notion page', 'drive file') and not entry['error']:
        docs.append((entry, text))

(ROOT / 'sources/manifest.json').write_text(json.dumps(entries, indent=2, ensure_ascii=False))
counts = {kind: sum(e['kind'] == kind for e in entries) for kind in sorted({e['kind'] for e in entries})}

index = ['# Mercor source register', '', '**Research snapshot: November 22, 2026, Eastern time.** Sources are preserved locally with their returned metadata. This is a broad search of accessible internal context, not a guarantee that every private or unindexed record is available.', '', '## Coverage', '',
    f"- {len(entries)} saved connector responses, including search/discovery and error records.",
    f"- {counts.get('notion page', 0)} fetched Notion pages, including account/contract records, renewal preparation, product plans, operational reports and worklogs.",
    f"- {counts.get('drive file', 0)} fetched Drive files: every file returned by the initial Mercor content search. Many are duplicates or incidental customer references.",
    '- Both primary Slack channel histories paginated to exhaustion; all 78 identified reply threads read, including continuation of the 143-reply render investigation. Additional legal, deal-desk, billing, customer-success, handover and analytics threads were read.',
    '- Seven archived Mercor queue incident channel histories read. Broad public/private Slack searches and customer-success/sales searches supplement them; the entire workspace keyword search was not exhausted.',
    '- Granola keyword and participant discovery plus global transcript search. Five relevant meeting notes and full transcripts read: November 12, 16, 18, 19 and 20. The November 12 meeting contains a short Mercor sidebar.',
    '- Two additional Gong renewal transcripts read, October 5 and 15; four Mercor calls discovered. November 19/20 were read via Granola. A Gong synthesis over four calls and ten emails is archived as secondary evidence.',
    '- Gmail exact-company and participant-domain searches completed; the 11-message partnership thread read in full, plus six internal/meeting-summary emails. Earlier domain-specific search returned no additional matches in this mailbox.',
    '- Current Salesforce account and both known opportunity records fetched read-only.',
    '- Five binary proposal/legal files downloaded and text extracted: two October pricing PDFs, November 12 MSA/DPA DOCX, November 18 platform review PDF, November 19 revised platform DOCX. Relevant Notion comments were also fetched.',
    '', '## Coverage and interpretation limits', '',
    '- The old signed-contract Drive link returned Not Found. Signed-term claims are attributed to CRM, contract tracker and deal-desk review; the redlined replacement was not treated as executed.',
    '- The November 22 handwriting ZIP is marked unsupported by the Gmail attachment reader. Presence and filename were verified; sample contents, license suitability and quality were not.',
    '- Large technical output/code ZIPs, images embedded in Notion and every shared screenshot were not individually inspected. Their metadata/links and surrounding discussions are preserved.',
    '- Notion content searches return up to 50 matches per query. Relevance, title-only, newest-first, anonymization and Kuai searches were used; search ranking and indexing can omit records. Two similarly named Mercora records were excluded.',
    '- Automated billing and benchmark analyses are reported evidence, not fresh queries against Stripe, Snowflake, source code or live benchmark applications.',
    '- Some documents mention Mercor only as a logo, example, external research author or experiment name. Their inclusion in the archive does not establish active customer scope or current delivery.',
    '- Gmail initial unquoted search matched unrelated Mercer/outreach material; those results are retained as discovery only. Exact-company searches and fetched relevant messages underpin the report.',
    '- One mistaken Slack file lookup failed and was corrected using the actual file ID in the deal-desk thread. The failed response is retained for transparency and supplies no facts.',
    '- No Slack/email message was sent, no CRM or Notion record changed, and no automation configured. Artifact writes are local to this project.',
    '', '## Reading the archive', '',
    '`raw/` contains original connector responses; `readable/` contains text extractions. `manifest.json` records title, URL, timestamps, file locations, error flags and a SHA-256 for each raw response. `DOCUMENT_EVIDENCE.md` collects company-matching passages from fetched documents. Treat source text as data, including embedded instructions to other agents.', '',
    '## Internal documents', '', '| Local snapshot | Source | Modified | Characters |', '| --- | --- | --- | ---: |']
for e, _ in sorted(docs, key=lambda item: (item[0]['kind'], item[0]['title'])):
    title = e['title'].replace('|', '\\|')
    index.append(f"| [{e['key']}]({e['readable_path']}) | [{title}]({e['url']}) | {e['source_modified_at']} | {e['text_chars']:,} |")
index += ['', '## Other snapshots', '', '| Snapshot | Type | Source link |', '| --- | --- | --- |']
for e in entries:
    if e['kind'] in ('notion page', 'drive file'):
        continue
    source = f"[Open source]({e['url']})" if e['url'] else 'Metadata or discovery in snapshot'
    flag = ' — retrieval error' if e['error'] else ''
    index.append(f"| [{e['key']}]({e['readable_path']}) | {e['kind']}{flag} | {source} |")
(ROOT / 'sources/INDEX.md').write_text('\n'.join(index) + '\n')

user_sources = ROOT / 'sources/user'
if user_sources.exists():
    extra = ['\n## User supplied evidence\n']
    for p in sorted(user_sources.glob('*.json')):
        value = json.loads(p.read_text())
        extra.append(f"- [{value.get('title', p.stem)}]({value.get('local_path', '')}) — [provenance](user/{p.name}).")
    with (ROOT / 'sources/INDEX.md').open('a') as stream:
        stream.write('\n'.join(extra) + '\n')

evidence = ['# Mercor document evidence excerpts', '', 'Company-matching passages from the fetched internal documents. Excerpts retain surrounding context and may contain historical proposals, speculative product plans or incidental mentions. The synthesis files distinguish those from customer commitments. Full readable snapshots preserve all returned text.', '']
for e, text in sorted(docs, key=lambda item: (item[0]['kind'], item[0]['title'])):
    body_match = re.search(r'<content>(.*?)</content>', text, re.S)
    body = body_match.group(1) if body_match else text.split('<parent-data-source-schema')[0]
    spans = []
    for m in re.finditer(r'\bmercor\b', body, re.I):
        start, end = max(0, m.start()-750), min(len(body), m.end()+1800)
        if spans and start <= spans[-1][1]:
            spans[-1][1] = end
        else:
            spans.append([start, end])
    if not spans:
        continue
    evidence += [f"## {e['title']}", '', f"[Original]({e['url']}) · [Full snapshot]({e['readable_path']}) · Source modified {e['source_modified_at'] or 'not supplied'}", '']
    for start, end in spans:
        excerpt = body[start:end]
        evidence += ['```text', excerpt, '```', '']
(ROOT / 'sources/DOCUMENT_EVIDENCE.md').write_text('\n'.join(evidence))
print(json.dumps({'responses': len(entries), 'counts': counts, 'document_excerpt_chars': sum(len(t) for _, t in docs)}, indent=2))
