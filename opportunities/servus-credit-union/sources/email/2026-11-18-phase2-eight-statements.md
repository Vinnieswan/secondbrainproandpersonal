# Phase 2 eight statements and Treasury volume assumptions — November 18, 2026

## Evidence
Gmail message 1a1ef419c08e5040, thread 1a18520d16844a39, Boyan to Vinnie and existing technical group, received 10:23:13 AM ET. [Email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1ef419c08e5040). Retrieved Nov18. Original new message text, excluding signature and quoted history:

Hey Vinnie,

I sent you a batch of 8 Financial Statements for phase 2. Please let me know if you have any questions about them. Please record the following for each of the 8 statements:
1. Cost to process and generate the json output
2. Time to process and generate the json output
3. Same outputs as the previous files processed
4. Any red flags identified in the extraction process

We will work on our end to produce the same.

Regarding your questions, let's assume we'd process 10,000 Financial Statements documents and 10,000 Credit Applications documents upfront, then 3k/3k annually. All PDFs/word files, no spreadsheets. Assume FSs are 10 pages and Credit Apps are 20 pages on average. These are very rough assumptions, but they give us something to work with. These are just for our Treasury use case, I would hope other areas create additional database integrated document extraction pipelines. Thanks,

Boyan

## Secure transfer status
A separate [Kiteworks notice](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1ef318d5845d16), received 10:06:03 AM ET, is titled “RE: Sample Files for Servus/Reducto Phase 2,” from securefile@securefile.servus.ca, identifying Boyan as sender. It addresses Vinnie/Rajat and copies Muhammad, Robert and Thomas. The notice explicitly requires sign-in to access message/files. No document attachments are present in Gmail. No login, download, upload or processing attempted. Do not store the protected access URL or tokens in this repository.

Boyan's statement is evidence of a reported eight-file transfer, not independently verified content/receipt. Eight phase-2 financial statements must not be confused with eight earlier KEY files, or silently described as ten new files received. No fresh per-file results or completion time established.

## Derived planning volumes, not committed usage
- Upfront FS: 10,000 documents × 10 pages = 100,000 pages.
- Upfront credit applications: 10,000 × 20 = 200,000 pages.
- Total upfront: 20,000 documents / 300,000 pages.
- Annual ongoing FS: 3,000 × 10 = 30,000 pages.
- Annual ongoing credit applications: 3,000 × 20 = 60,000 pages.
- Total annual ongoing: 6,000 documents / 90,000 pages.
- Arithmetic monthly average: 500 documents / 7,500 pages. Customer supplied annual figures, not a monthly schedule.
- First year, if full backfill plus one full recurring year: 26,000 documents / 390,000 pages. Planning scenario only; timing unspecified.
- PDFs/Word, no spreadsheets. Treasury only. Wider-business expansion is aspiration, not forecast or purchase commitment. These rough new assumptions supersede the older 50,000-document assumption for this pricing exercise.

## Read-only Studio check
Pipeline k97e2p4qafb74tmwbvgk5axmnh8hyhbg, “Servus - Financial statements (configuration 2026-11-13),” currently has 18 files in list metadata and two processors: Parse r-1 (OCR) plus deep Extract with citations and numerical confidence. Extraction returns key_details, records, notes. Last pipeline update shown is Nov13; this and file count do not demonstrate phase-2 ingestion or results. No billing-ledger/rate-card, file-output retrieval or job-timing read endpoint is exposed by the available Beta tools. Do not rerun old files merely to obtain numbers.

## Practical handoff checklist — proposed, not sent
1. Vinnie or authorized internal operator retrieves the eight files via the approved transfer; verify count, filenames and actual page counts, and whether these are held-out new borrowers.
2. Ryan confirms mapping v4 definitions receipt/incorporation internally, freezes configuration/model versions and preserves the same output package as prior run (JSON plus agreed review format). Do not silently substitute r-1 mini or change schema for the cost comparison.
3. For each file record source alias, file hash/page count, pipeline/config version, Parse and Extract job IDs, submit/completion timestamps, wall-clock latency including polling, processor durations if exposed, billable units/debits per stage, proposed rates/currency, extras/retries, and total dollar cost. Distinguish first-pass latency/cost from retries and human review. No rate or dollar total is yet verified.
4. Return raw JSON/citations, preserve key_details/records/notes, and keep raw extraction versus post-mapping outputs explicitly separate. Confirm what “same outputs” includes from existing runbook/package rather than inventing deliverables.
5. Record red flags with page/citation evidence: corrupt/missing pages or statement components, inconsistent periods/units/signs, uncertain mappings/PROPOSE_NEW, tie-out failures and low-confidence extraction. These are proposed checks, not findings in unseen files.
6. Cost = verified billable Parse units × applicable Parse rate + verified Extract units × applicable Extract rate + explicit applicable extras. Trial debit and production quote are different concepts. Do not apply one per-page parsing price to the whole workflow.
7. Compare same files, configuration, scoring stage and measurement boundaries against Servus results. Any tuning after seeing phase-2 answers must be disclosed and held out from an untouched test.
