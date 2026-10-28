# Workspace migration status

Updated October 28, 2026. The user selected GitHub / Codex Cloud and approved private storage of opportunity deliverables, meeting transcripts, relevant email context and conversation history.

## Recovered locally

- 1,254 source files across 56 opportunity and shared-work folders.
- 157 conversation coverage records, including 154 with recovered user-facing messages. Three histories returned no readable messages; see conversation-coverage.json.
- Retrieved email/meeting/source context from 18 locally recorded chats, plus original evidence already saved in project folders.
- Three custom sales skills and the opportunity-persistence skill under `.agents/skills/`.
- All 192 members of the excluded 491 MB archive verified against preserved expanded files. No archive member is missing.

The exported conversation tool has a 20,000-character per-message limit. Meeting notes are not relabeled as full meeting transcripts. Attachments and inaccessible source records remain explicit coverage gaps until recovered.

## Connection status

All 27 cloud recovery folders have been uploaded and verified, containing 632 files. Each recovery preserves available work and explicitly identifies unavailable originals, partial records and missing full transcripts. The desktop checkout has pulled these recoveries.

The initial 1,881-file workspace commit `62e508d1ee7c16ceb3f52399f95a4535ad81b2a7` was pushed and its remote head verified on October 28, 2026. The repository is private. GitHub CLI authentication is configured only for this checkout.

72 local opportunity/source folder paths now point to the canonical checkout, with originals retained under `/Users/vinniesfolder/Documents/Codex/migration-backups/2026-10-28`. The 71 original folders were backed up; the missing Servus project path was repaired. Each link and existing backup was verified; see folder-links.json. Managed ChatGPT project mirrors were not redirected.

The active `Sync Reducto opportunity workspace` heartbeat checks every 30 minutes while this Mac and Codex are available. Root instructions request an immediate sync after substantive account work. The sync script passed isolated tests covering initial upload, preservation of independent concurrent edits, safe conflict handling and blocking public destinations.

Recovery requests were accepted by 27 existing cloud opportunity chats. Their results are being collected in per-chat subfolders under each opportunity's `sources/cloud-recovery/`. An accepted request is not proof of recovered files; see [cloud recovery progress](CLOUD-RECOVERY.md) and cloud-recovery-status.json as results arrive. Recovered briefs and deliverables are linked from each account's INDEX.md and RECOVERED-WORK.md.

Original folders are retained in backups when linked to the new workspace. Source and saved file hashes are recorded in file-manifest.json. Credential-like tokens were redacted from exported text while originals remained unchanged.

## Evidence handling

Imports preserve provenance and may be stale or misfiled. A legacy Jane Street source folder contains Hexaware research. Resolve account identity and document dates before updating a current deal brief. Do not infer current opportunity facts from folder labels or an old conversation alone.
