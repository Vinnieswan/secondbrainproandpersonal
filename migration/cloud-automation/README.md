# Cloud automation migration

Requested by Vinnie October 29, 2026. This migration is in preflight; existing desktop schedules remain authoritative until cloud validation and cutover are verified. Do not report migration complete merely because a schedule exists.

Target: Gong/context collection every 30 minutes; daily company research and dossier refresh at 9 AM America/New_York; preserve Hexaware daily 9 AM and Hackensack weekdays 9 AM/4 PM. Intriq remains paused. Existing cloud planning, meeting-prep and Wiley schedules remain unchanged.

Each hosted job reads state.json before work. While its enabled flag is false, perform only a capability preflight: verify repository privacy and read account mapping, verify the actual source tools required by its workflow, and persist a source-coverage receipt under validation/<job>.json using a non-forced, concurrency-safe GitHub commit. Mark missing capabilities explicitly. Never use local computer access to claim cloud independence. Never export credentials. Do not run full backfills or account refreshes during preflight. A GitHub commit receipt must be verified remotely.

When enabled, use the workflow in the task prompt and repository skills. Preserve full source evidence and provenance, incremental per-source checkpoints, deduplication and newer facts. Missing sources must remain gaps. Never claim an empty result for an unavailable source. Never send emails/Slack, change calendar events or CRM except the previously authorized scoped Hexaware material-evidence note. No customer workflow execution or commercial commitments.

Canonical source is private vinnie-reducto/reducto-sales-project main. Read latest files and preserve the complete tree, commit only intended files and update main without force. Reconcile concurrent writers. Stop on privacy, authentication, conflict or file-size errors. GitHub connector read access alone does not prove write access. Cloud jobs must not depend on the Mac-specific workspace_sync.py or local GitHub credentials.

The portable Gong checkpoint is gong-checkpoint.json. It was copied from the verified desktop checkpoint for migration. Account/source histories and skills are already in the repository. Mac-only source edits and conversations remain a separate upload dependency until stored online; no cloud job can recover offline-only inputs.

Google Drive large-file routing has not yet been configured or verified. Do not invent Drive links or remove originals.
