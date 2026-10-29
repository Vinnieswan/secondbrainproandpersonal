# Workspace migration status

Updated October 28, 2026. The user selected GitHub / Codex Cloud and approved private storage of opportunity deliverables, meeting transcripts, relevant email context and conversation history.

## Recovered locally

- 1,254 source files across 56 opportunity and shared-work folders.
- 158 conversation coverage records, including 156 with recovered user-facing messages. The Conduent history has now been recovered through app pagination; two original histories remain empty. See transcript-index.json and the initial conversation-coverage.json.
- Retrieved email/meeting/source context from 18 locally recorded chats, plus original evidence already saved in project folders.
- Three custom sales skills and the opportunity-persistence skill under `.agents/skills/`.
- The later skill audit also preserved `project-kickoff-research` and its three supporting files. Four custom skills plus the opportunity-persistence helper are now available in the repository. Alternate account-POV copies from the Claude and Reducto authoring folders are archived under `skill-variants/`. The configured personal skill folders are included in the recurring sync; see custom-skill-sources.json and custom-skill-manifest.json.
- All 192 members of the excluded 491 MB archive verified against preserved expanded files. No archive member is missing.

The exported conversation tool has a 20,000-character per-message limit. Meeting notes are not relabeled as full meeting transcripts. Attachments and inaccessible source records remain explicit coverage gaps until recovered.

## Connection status

All 27 cloud recovery folders have been uploaded and verified, containing 632 files. Each recovery preserves available work and explicitly identifies unavailable originals, partial records and missing full transcripts. The desktop checkout has pulled these recoveries.

The initial 1,881-file workspace commit `62e508d1ee7c16ceb3f52399f95a4535ad81b2a7` was pushed and its remote head verified on October 28, 2026. The repository is private. GitHub CLI authentication is configured only for this checkout.

72 local opportunity/source folder paths now point to the canonical checkout, with originals retained under `/Users/vinniesfolder/Documents/Codex/migration-backups/2026-10-28`. The 71 original folders were backed up; the missing Servus project path was repaired. Each link and existing backup was verified; see folder-links.json. Managed ChatGPT project mirrors were not redirected.

The active `Sync Reducto opportunity workspace` heartbeat checks every 30 minutes while this Mac and Codex are available. Root instructions request an immediate sync after substantive account work. The sync script passed isolated tests covering initial upload, preservation of independent concurrent edits, safe conflict handling and blocking public destinations.

All 27 accepted cloud recovery requests are complete and their uploaded paths are verified in per-chat subfolders under each opportunity's `sources/cloud-recovery/`. See [cloud recovery progress](CLOUD-RECOVERY.md) and cloud-recovery-status.json for the verified inventory. Recovered briefs and deliverables are linked from each account's INDEX.md and RECOVERED-WORK.md.

Original folders are retained in backups when linked to the new workspace. Source and saved file hashes are recorded in file-manifest.json. Credential-like tokens were redacted from exported text while originals remained unchanged.

## Evidence handling

### New account research

The October 28 19:12 UTC check preserved the new Healthfirst (NYC) prospect research in its own account folder, including all returned visible messages from the ChatGPT conversation and its Codex execution view. These are two views of one conversation. Unresolved job-posting citations and unverified workflow hypotheses remain explicit; no qualified opportunity or customer commitment is asserted. The account mapping and pending Gong discovery now include 55 prospect/opportunity folders.

### Cross-account daily planning

The October 28 evening recap and checkpoint are preserved in shared/daily-planning, with attributed excerpts linked into nine existing opportunity folders. The full available planning history was exported from 57 Codex pages and one ChatGPT page (223 visible messages across two views of the same workflow). Runtime/system instructions and tool internals were excluded. Underlying email, calendar and CRM claims in the planner's recap are labelled secondary evidence until their original records are checked; this sync did not perform the reported actions or change source systems.

### Cross-account sales prospecting

The October 28 evening Nooks event-sequence batch is preserved in shared/sales-prospecting, with all six returned conversation pages (20 visible messages). The conversation reports 13 of 15 contacts active and three remaining email gaps. Nooks, CRM and enrichment outcomes are attributed to that conversation and were not independently rechecked or executed by this sync. No individual opportunity is inferred from the shared batch.

### Recurring meeting preparation

The October 29 archive preserves the recurring meeting-prep history from 31 Codex pages and four ChatGPT pages: 148 and 10 visible messages, with 17 runtime instruction messages excluded. Both streams exhausted available pagination. The October 28 and 29 preparation emails were read from Gmail with full returned text bodies and SENT labels. WPP, Ascent and Servus have linked dated excerpts; unassigned account research remains shared. Pipeline claims remain configuration reports, not successful extraction tests or recovered full cloud schemas.

The October 29 morning planner parent and checkpoint were also read from Slack, with five account excerpts and six newly visible conversation messages preserved. Ryan’s Servus mapping email supplies separate direct evidence; its attachment bytes remain uncollected. Source reports and historical hypotheses do not overwrite later verified facts.

### Gong historical transcript backfill

The custom MCP became available in this sync chat on October 28. The initial import of verified matches in its accessible archive now preserves **72 full available transcript texts across 31 account folders**, after reviewing all 1,647 exposed call records and 751 linked accounts. All 55 opportunity folders were checked; 24 had no verified match. All 72 responses passed source chunk-length and sequence checks. The prior Servus export remains preserved alongside its independently refetched source.

The remaining limitations are explicit: three unlinked uploads lack enough identity to assign; Dodge's upload is a partial recording; archive coverage is not proof that every historical meeting exists in Gong. Account indexes and dated source context are linked from account landing pages and CURRENT.md. Historical Gong summaries remain distinct from full transcripts and newer deal facts. See [Gong workflow](GONG-TRANSCRIPTS.md), [coverage](gong-sync-status.json), and [resolved legacy references](gong-reference-resolution.json).

Imports preserve provenance and may be stale or misfiled. A legacy Jane Street source folder contains Hexaware research. Resolve account identity and document dates before updating a current deal brief. Do not infer current opportunity facts from folder labels or an old conversation alone.

## Oversized migration turns

The first heartbeat captured newly completed histories and the Hexaware follow-up, preserving existing exports. Wiley (`01a11d2e-bc92-7165-8dcf-35dbb7df40ec`) and Elevance (`01a1643b-5637-7349-b413-3b2e91ec10df`) have migration turns too large for read_thread even with one turn requested. Their earlier recovery snapshots and final completion messages are retained; intervening migration commentary is not fully available. This does not invalidate the 27 verified file recoveries. Per-chat coverage and local checkpoints distinguish these partial histories from complete captures.
