# Supplemental research and local-run reconciliation

Research date: November 11, 2026 (America/New_York). This folder preserves the public-source and Nooks research collected in cloud chat `6af4b363-8f10-8191-bfdc-6f711728f0f2` and reconciles it with the completed local chat, **Find 50 Elevance Health contacts** (`01a1cbdd-fdca-7243-bc90-4e3f58753800`).

The canonical seller deliverables are the [50-contact workbook](../../deliverables/2026-11-11-atlas-prospecting/elevance-health-50-contacts.xlsx), [CSV](../../deliverables/2026-11-11-atlas-prospecting/elevance-health-50-contacts.csv) and [individual dossiers](../../deliverables/2026-11-11-atlas-prospecting/elevance-health-50-contact-dossiers.md). This folder is supplementary evidence and a candidate bench, not a second selected list. Research files include exclusions, duplicate cross-research appearances, historical work and explicitly unverified candidates; do not import all rows as current prospects.

## Execution and source coverage

- Cloud discovery: installed Deepline in `/tmp`, but auth status was disconnected and no API key was available. No cloud Deepline search or paid enrichment ran.
- After the user asked to use their local PC, read the existing local chat and fetched its completed, saved results from the private repository. The local run used authenticated Deepline, Nooks, the lead hunting skill and public-source research. Run receipts, raw output and run-scoped billing are preserved under [sources/lead-hunt/2026-11-11](../../sources/lead-hunt/2026-11-11/README.md).
- The local run returned 43 title-matched people; attributed Deepline charges total 3.87 credits. Shared-wallet movement was not used to attribute this task's cost. No paid search was repeated after finding the completed local run.
- Cloud Nooks reads covered the 22-record exact Elevance account, 18 email metadata records, 13 call records and six available call-detail notes. The local saved review additionally covered Anthem, totaling 43 contacts and 27 call records. These scopes must not be summed as unique records.
- `getCallTranscript` returned tool-not-found errors despite being advertised. Call notes are Nooks AI summaries, not full transcripts or verified quotations. Ashok Nandepu's no-interest summary remains an exclusion; Bryce Ott's brief busy call does not establish interest.
- Public research used web search and signed-out indexed snippets; no seller LinkedIn session, email sending, CRM edits or sequence enrollment occurred. Professional profile project claims are self-reported unless corroborated by a company or other primary source. Publication/event/retrieval dates are distinguished.

## Current-employer correction

The completed local selection initially included Shane Hochradel based on a stale Elevance directory. First-party Alignment appointment and SEC evidence establish his move. [Correction evidence](shane-correction.json) preserves the announcement, June 1 officer event and June 2 Form 3 filing; the precise last day at Elevance is not established here.

Removed Shane from the selected 50 and added **Jing Xu**, priority 4, based on her own Elevance hiring post describing GenAI work with claims, medical records, policy and appeals data. Reconciled the workbook, selected JSON/CSV, all dossiers, master audit, audit CSV, state, manifest and verification receipt. The canonical audit now has 136 candidates, including 50 selected; 46 selections have work-specific evidence and four have role/product evidence. Seven match the saved Nooks review and three are in active sequences. Forty-eight LinkedIn URLs are supplied; two are unresolved.

No request was dispatched to a new local chat: an existing local run had already completed the user's original request. This cloud chat cannot directly execute a shell command on the local host with the tools currently offered. The corrected files are saved and synced through the private shared repository; local filesystem copies receive the correction when the local workspace next syncs.

## Files and resumption

`research_ai.json`, `research_operations.json`, `research_technology.json`, `research_nlp.json`, and `research_extra.json` retain person-specific evidence, proposed outreach angles, questions and caveats. The technology file is an array; other research files use a `contacts` array. Exclusion files remain separate. `raw/` preserves Nooks results and their coverage.

`reconcile_local_results.py` applies the specific dated correction and rebuilds derived views from canonical selected JSON. Its structural verification checks 50 unique selections, CSV/workbook agreement, populated research/questions/sources, no departed Shane selection, hyperlink counts and zero formulas. The source manifest hashes were refreshed after the correction. Research hypotheses do not establish document queue ownership, buyer authority, customer need, production deployment, or Atlas-specific patient-data eligibility.
