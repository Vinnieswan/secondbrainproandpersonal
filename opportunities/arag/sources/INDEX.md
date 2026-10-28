# ARAG source index

## October 16 Ryan briefing refresh

[Preserved evidence and coverage](2026-10-16-ryan-prep-refresh/evidence.json): live Granola account search and latest prep transcript; current calendar fields; four relevant Gmail messages. Monday October 19, 11:00–11:30 a.m. EDT is current. Synthetic demo and Review-tab issue now evidenced. Granola displayed date differs from creation/update date and contemporaneous email; see CONTEXT.md. Prior snapshots below remain preserved. [Final briefing](../outputs/2026-10-16-arag-ryan-se-brief.docx).

## Earlier coverage

Latest refresh attempt: October 13, 2026. Latest substantive account snapshot: September 24, 2026. Local snapshots are not automatically synchronized. Original September 22 snapshots and their coverage record below are preserved.

## October 13 call preparation coverage

- [Dated coverage and connector results](2026-10-13-prep-refresh/coverage.json): Gmail search failed with an access/rate-limit error. Granola listed 24 accessible meetings for September 24–October 13; no identifiable ARAG match in titles or participant metadata. Differently titled meeting content was not searched, so this does not prove no ARAG discussion occurred. Unrelated meeting metadata was not retained.
- User reports a Kelly call today, October 13, in this Codex chat. The schedule, attendees, and occurrence were not independently verified. No new substantive customer fact or agreement was added.
- [Kelly call guide](../outputs/2026-10-13-kelly-discovery-guide.md) derives the pain summary from the original September 14 transcript and keeps discovery hypotheses distinct from established pain.

## September 24 refresh

- [Coverage, connector limits, and interpretation corrections](2026-09-24-refresh/COVERAGE.md)
- [September 22 Vinnie / Nikhil full transcript](2026-09-24-refresh/2026-09-22-granola-transcript.md) — [original meeting](https://notes.granola.ai/d/eace446a-1d35-4be0-a723-8e2563e3c8d2)
- [Fresh notes for both ARAG meetings](2026-09-24-refresh/granola-notes.txt)
- [Refreshed full substantive email correspondence](2026-09-24-refresh/email-correspondence.md) and [search metadata](2026-09-24-refresh/email-search-index.json)
- [Live calendar event fields and links](2026-09-24-refresh/calendar-events.json): October 1, 10:00–10:30 a.m. EDT; Kelly and Vinnie accepted, Nikhil pending.

New material: internal V1 plan and review target; explicit Atlas ZDR limitation/TTL discussion; current invitation responses. Circleback was searched but no verified ARAG content was retrieved, and one connection requires reauthentication. September 22 build/review commitments are not evidence of completion. See coverage record for precise limits.

## September 22 search coverage — historical snapshot
- Granola natural-language search asked for the most recent ARAG meeting, searching ARAG text and participant/company references. It returned one matching meeting, September 14, and reported no newer ARAG match. Meetings under different wording may be missed.
- Retrieved that meeting’s full transcript and detailed notes/metadata.
- Gmail query `ARAG`: 18 message hits, 8 unique threads, no next page.
- Gmail query `{from:arag.ca to:arag.ca cc:arag.ca}`: 15 message hits, no next page, no additional threads beyond the first search.
- Read all 8 threads (up to 100 messages each). Two substantive account threads are saved in full plain text, including quoted history, in email-correspondence.md (12 messages).
- Four calendar response threads and one internal invitation are indexed below. A broad Confluence event-coordination thread was reviewed but not retained in full because it concerns other accounts and event logistics; its search-hit metadata is in email-search-index.json.
- Read Kelly’s accepted invite.ics to verify October 1, 10:00–10:30 a.m. Eastern, including daylight-saving rules. A scheduling excerpt is saved below; joining credentials omitted.
- No broker samples or customer reconciliation attachments were found in the substantive correspondence. The general Confluence spreadsheet was not downloaded.

## Local snapshots
- [Verbatim meeting transcript](2026-09-14-granola-transcript.md)
- [Granola notes and participant metadata](2026-09-14-granola-notes.md)
- [Substantive email correspondence](email-correspondence.md)
- [Search-hit metadata](email-search-index.json)

## Original sources
| Source | Date | Link |
| --- | --- | --- |
| Introduction: Reducto <> ARAG Canada — Granola | September 14 | [Meeting](https://notes.granola.ai/d/c0dfafe3-f03c-4a51-bf3a-e30ecbc1d760) |
| Confluence introduction and rescheduling | September 3–10 | [Thread](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a06873c3548955d) |
| Pleasure to meet you / Kelly follow-up | September 14–16 | [Thread](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0a0bb54ca56953) |
| Kelly accepted bordereaux follow-up | September 16 | [Email + calendar attachment](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0aa9c14fd8b887) |
| Peter accepted revised introduction | September 10 | [Email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a08bf44b6e4bd3b) |
| Peter accepted initial introduction | September 3 | [Email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a06981a23bc9b9f) |
| Ben declined old September 15 invitation | September 8 | [Email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a082a0991fb6d37) |
| Vinnie / Nikhil - ARAG, September 22 noon–12:30 EDT | Sent September 21 | [Invitation](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0c50a2b14ec8de) |

The September 15 introduction invitation was superseded by the September 14 meeting; do not confuse an earlier calendar response with the meeting that actually occurred.

## Accepted follow-up attachment excerpt
Source message: 1a0aa9c14fd8b887; filename: invite.ics; MIME: text/calendar; retrieved in full.
Unfolded scheduling fields:
```text
METHOD:REPLY
ATTENDEE;PARTSTAT=ACCEPTED;CN=Kelly Callachan:mailto:Kelly.Callachan@arag.ca
UID:1p11ueuu2irsngjqc137d1qduc@google.com
SUMMARY;LANGUAGE=en-US:Accepted: ARAG Canada<>Reducto Connect on bordereaux reconciliation
DTSTART;TZID=Eastern Standard Time:20261001T100000
DTEND;TZID=Eastern Standard Time:20261001T103000
DTSTAMP:20260916T142522Z
STATUS:CONFIRMED
```
The embedded timezone specifies daylight offset -0400 from the second Sunday in March to the first Sunday in November. Therefore October 1 is EDT, despite the timezone identifier and email shorthand “EST.”

## Interpretation limits
The meeting has a mixed audio channel and speech recognition errors. Granola notes are an AI summary. Customer estimates are not independently measured. Seller security statements are not security approval. Emails prove correspondence and invitation responses, not attendance or a completed evaluation.
# October 19 workflow build evidence

- [Configuration snapshots, supplied template, validation and synthetic test result](2026-10-19-workflow-update/README.md): Reducto Atlas MCP build of the user-specified [workflow](https://workflows.reducto.ai/workflows/01a15490-8729-7532-b471-d347e3b9252f?tab=workflow). Agent and Edit succeeded on ARAG-DEMO-002; existing human exception review remains pending. [Generated Word report](../outputs/2026-10-19-ARAG-DEMO-002-payment-status.docx). No customer correspondence refresh or real-file validation.

