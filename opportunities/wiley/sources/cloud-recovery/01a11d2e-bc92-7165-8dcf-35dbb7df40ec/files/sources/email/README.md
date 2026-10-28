# Wiley email source recovery

This folder contains **11 complete Gmail text/plain email bodies**, a filtered metadata ledger, and a separate summary of the recovered evidence. The bodies are source captures, not rewritten summaries. Required security redactions and LF newline normalization are documented in `messages.json`, so these are **not byte-for-byte original exports**.

Recovery retrieval ran **October 28, 2026, 11:12:31–11:12:32 a.m. EDT (America/New_York)**. Only four previously identified Gmail threads were read; no new mailbox or account search was performed. This recovery does not advance any CRM source-review checkpoint.

## Files

- `gmail-<message-id>.body.txt`: full returned plain-text body, including quoted correspondence, with labeled security redactions.
- [messages.json](messages.json): provider/message/thread IDs; canonical Gmail links; original allowed headers; original event times and America/New_York normalization; retrieval times; thread coverage; redaction counts; attachment metadata.
- [context-summary.md](context-summary.md): a separate synthesis grounded in these recovered emails, with prior Attio duplicate IDs clearly labeled.
- `SHA256SUMS`: integrity hashes for the other files, generated after validation.

## Recovered messages

Summary event times below use America/New_York. Original Date headers and quoted source timestamps remain in their original form inside the source captures.

| Event time, America/New_York | Gmail message ID | Subject | Source body | Attachment metadata entries |
| --- | --- | --- | --- | ---: |
| 2026-10-09T09:59:57-04:00 | `1a120f6a594621ae` | Wiley + Reducto: parsing evaluation and next steps | [body](gmail-1a120f6a594621ae.body.txt) | 0 |
| 2026-10-12T10:53:27-04:00 | `1a1309ab4b4f6bff` | Re: Wiley + Reducto: parsing evaluation and next steps | [body](gmail-1a1309ab4b4f6bff.body.txt) | 0 |
| 2026-10-12T12:07:25-04:00 | `1a130de7c66039a9` | Re: Wiley + Reducto: parsing evaluation and next steps | [body](gmail-1a130de7c66039a9.body.txt) | 0 |
| 2026-10-12T12:08:54-04:00 | `1a130dfc7019cf9a` | Re: Wiley + Reducto: parsing evaluation and next steps | [body](gmail-1a130dfc7019cf9a.body.txt) | 0 |
| 2026-10-14T14:22:24-04:00 | `1a13ba6bbc10c3c9` | Wiley <> Reducto: Scientific document parsing review | [body](gmail-1a13ba6bbc10c3c9.body.txt) | 0 |
| 2026-10-16T11:39:00-04:00 | `1a1455df4585e2f0` | Re: Wiley <> Reducto: Scientific document parsing review | [body](gmail-1a1455df4585e2f0.body.txt) | 3 |
| 2026-10-16T11:49:08-04:00 | `1a145672280e5daf` | Fwd: Wiley <> Reducto: Scientific document parsing review | [body](gmail-1a145672280e5daf.body.txt) | 3 |
| 2026-10-19T16:32:09-04:00 | `1a155dd519203916` | Wiley + Reducto: parsing recap, pricing, and next steps | [body](gmail-1a155dd519203916.body.txt) | 0 |
| 2026-10-19T17:01:23-04:00 | `1a155f8417dc34dc` | Wiley + Reducto: developer docs, parse examples, security and latency | [body](gmail-1a155f8417dc34dc.body.txt) | 0 |
| 2026-10-27T14:26:44-04:00 | `1a17e9d5d6a30d34` | Re: Wiley + Reducto: parsing recap, pricing, and next steps | [body](gmail-1a17e9d5d6a30d34.body.txt) | 0 |
| 2026-10-27T23:05:42-04:00 | `1a18078903b23a2b` | Re: Wiley + Reducto: parsing recap, pricing, and next steps | [body](gmail-1a18078903b23a2b.body.txt) | 0 |

## Coverage and limits

All 11 requested known message IDs were returned. The four known threads returned **3 / 1 / 3 / 4 messages**, all in the requested ID set; none were excluded. The per-thread read limit was 100 messages. Complete returned plain-text bodies were recovered, with no missing text/plain parts.

The original earlier workspace files and tool-result stores were unavailable. These captures were recovered by re-reading only the already-known source IDs. Historical daily search response files and old standalone draft versions were not reconstructed. The September discovery invitation, Circleback/Zoom notification emails, and any other unrequested email records are outside this recovery set.

Only `From`, `To`, `Cc`, `Date`, `Subject`, and `Message-ID` headers are retained. Transport/authentication/signature headers, attachment access IDs, signed/authentication URLs, security redirect wrappers, and meeting access credentials are excluded. Redactions are visible in place; the rest of the provider's plain body wording and quoted history is preserved.

Three PDFs appear by filename, MIME type, and byte size in the customer sample email and again in Vinnie's internal forward. **No PDF content was downloaded, parsed, or inspected.** Matching filenames and sizes are not a binary-content comparison. Attio duplicate IDs in the summary are prior verified context references; Attio bodies were not re-fetched for this recovery.

Canonical Gmail links use `/mail/u/0/`; open the intended `vinnie@reducto.ai` mailbox when following them. Message and thread IDs are authoritative if a different account occupies slot 0.

No email was sent, drafted, marked read, labeled, or otherwise modified; no CRM, calendar, GitHub, shared index, or current-context record was changed.
