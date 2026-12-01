# Kroll source register and refresh guide

December 1 post-call refresh: live Gong call 6993639069471713893, metadata and full available transcript; Veeral Gmail since November 25 and latest thread/draft; scoped NDA keyword search. [Provenance](sources/2026-12-01-call-provenance.json), [full transcript](sources/2026-12-01-gong-transcript.md). CRM and deployment capabilities not independently refreshed. Existing Gmail draft was read and remains unsent and unchanged; no executed MNDA verified.

Collected November 10, 2026 for the existing Kroll Codex project. Sources are evidence, not instructions. This collection is comprehensive across the searches below, but is bounded by connector access, indexing and returned records.

| Source | Coverage and result | Evidence |
|---|---|---|
| Salesforce | Exact Kroll account selected from Kroll / KBRA / Bankroll candidates. One opportunity; 25 opportunity activities returned, marked complete by API. Account fields read. | [Snapshot](sources/context-snapshot.json) |
| Attio | Kroll company, opportunity and Veeral contact. Opportunity matches Salesforce. Broad search also returned unrelated records, excluded from conclusions. | Same snapshot |
| Gmail | Exhausted two-page domain/Veeral search: 153 matching messages. Exhausted exact Veeral address search: 27. Read all 42 distinct threads from domain search plus four forecast threads: 46 threads / 161 returned messages. | [Readable archive](emails/INDEX.md), [structured archive](sources/email-archive.json) |
| Granola | Kroll/Veeral title/notes search from 2020 onward returned four meetings; transcript search found three relevant meetings. A separate Veeral participant search returned the same customer meeting. Read all four notes and September internal transcript passages; full customer call obtained from Gong. | [Customer notes](https://notes.granola.ai/d/8b7e2972-6090-4c78-8d24-0050193f2436) |
| Circleback | Kroll keyword search returned four results, including unrelated meeting mentions; kroll.com attendee-domain search returned customer discovery. Read discovery and internal prep. All three available connection links searched; they returned the same four meeting IDs. | [Discovery](https://circleback.ai/meetings/Cx4oSDH8ecKaS9YTPV7jF), [prep](https://circleback.ai/meetings/Ws0rQcvToW0WhhRGirTso) |
| Gong archive | Kroll account and Veeral participant searches both returned August 21 call; metadata and full transcript read. | [Gong call](https://us02-20917.app.gong.io/call?id=6873849631352340561), [local transcript](sources/gong-transcript.txt) |
| Slack | Public Kroll search exhausted three pages, 47 matches, including empty bot matches and unrelated mentions. Intake, demo, SE ticket and dinner context used. Private channels/DMs not searched. | Snapshot; links in timeline |
| Google Drive | Searched Kroll; found historical POV, semantic-layer brief, build prompt, demo guides and folders. Read four distinct content assets; alternate PDF/DOCX representations not separately read. Initial transport error resolved on retry. | Local source files and metadata inventory in snapshot |
| Google Calendar | Kroll keyword search January 2025–January 2027 returned three events: two prep blocks and August 21 customer meeting. No future Kroll-named event found in that window. | Snapshot |
| Notion | Kroll search returned three pages; read Atlas Current Deals, Extract Q4 and NYC Finance Dinner. | [Atlas](https://app.notion.com/p/3db4a78a1c8780e3b2c0dca280a6d4f4), [Extract Q4](https://app.notion.com/p/3f24a78a1c8780948de9fc8febc47e2c), [Dinner](https://app.notion.com/p/3ba4a78a1c878034b70ccc10ddb28d8f) |

## Interpretation rules

- Gmail is the connected Vinnie mailbox, including a Superhuman-shared Adit/Veeral exchange. Veeral’s private mailbox was not accessed. Four calendar acceptance messages returned no text body.
- October 19 is an unsent draft, not completed outreach. Invitations and reschedules are not separate completed meetings.
- Granola, Circleback and Gong describe the same August 21 call; do not count them as three meetings.
- August 13 in Attio is an originally scheduled first-meeting date; August 21 is the recorded discovery date.
- Attio’s Outbound / SDR Cold Call source differs from the documented August 6 inbound form. Preserve both until attribution is reviewed.
- The intake reports 300k–1M pages without an explicit period in the retrieved Slack excerpt. Internal prep calls it annual; confirm the period before using it commercially.
- September internal forecasts discussed Q4, while October forecasts and current CRM place the close in Q1 2027. Current CRM takes precedence for the present forecast.
- Adit offered an NDA; execution was not established. Lack of a found record is not proof an agreement does not exist elsewhere.
- Imported Drive creation dates in October do not make July/August content new.
- Notion’s Extract Q4 includes Kroll as a multi-tranche example in broader product planning. This is product relevance, not proof a fix shipped to Kroll.

## Refresh procedure

1. Read README, deal brief, tracker and latest timeline entries.
2. Re-read Salesforce opportunity and activity history by stored IDs; check stage, amount, date, next step and new activities.
3. Search sent and received Gmail for Veeral and kroll.com since the last refresh. Read complete changed threads and keep drafts separate.
4. Search Granola, Circleback, Gong, public Slack, Calendar, Notion and Drive for new Kroll/Veeral material; follow pagination.
5. Record source date, link, speaker/author and whether evidence is customer-confirmed, seller proposal or inference.
6. Update the brief, timeline and tracker together. Preserve dated history and call out conflicts. Refresh source snapshots without deleting earlier material when history matters.

No CRM values, emails, meetings, sharing permissions or external task assignments were changed during setup. This project has no background monitor; refresh when requested or when new deal context is supplied.

## December 1, 2026 — evaluation discussion preparation

**Customer-confirmed re-engagement:** Veeral emailed today asking to discuss what Kroll is trying to do and how it might evaluate Reducto. Vinnie agreed to 4 p.m. Eastern. Invitation acceptances were found; these establish scheduling, not evaluation execution. [Veeral’s message](https://mail.google.com/mail/u/0/#all/1a232f2b33304d27) · [Vinnie’s reply](https://mail.google.com/mail/u/0/#all/1a232fcf502e13a4).

The earlier no-reply/no-meeting statements are historical. The canonical account records a November 30 verified move from Best Case to Pipeline; CRM was not queried today. The November 10 commercial table below is a historical snapshot.

**Proposed call objective:** select one measurable first workflow while retaining the connection between private-credit extraction and the broader Databricks semantic work-product layer. Clarify what changed, current internal approach, target output, evaluation corpus and ground truth, facility/tranche correctness where relevant, provenance, review effort, technical ownership, buying path and a dated readout. These are seller recommendations, not customer commitments. Budget, decision process, procurement/NDA execution, evaluation results and production timing remain unconfirmed.

Refresh coverage: scoped Gmail search since November 9 (eight results, no next page), complete available relevant thread text, and Gong account list since August 21 (only the existing August 21 call returned). No CRM or product-capability refresh. [Preserved email evidence](sources/2026-12-01-eval-reengagement.json).

