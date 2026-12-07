# Shared custom skills

These skills and supporting files travel with the private sales repository.

| Skill | Purpose |
| --- | --- |
| [prep](prep/SKILL.md) | `/prep <account>`: one-page call prep with the next step to ask for |
| [debrief](debrief/SKILL.md) | `/debrief <account>`: after a call, save transcript, commitments, snapshot, brain, coaching |
| [salesforce-update](salesforce-update/SKILL.md) | Automatic Salesforce Next Step and MEDDPICC updates after customer contact, read back and logged; stage, close date and amount proposed for confirmation |
| [followup](followup/SKILL.md) | `/followup <account>`: shortcut to the follow-up email skill |
| [weekly](weekly/SKILL.md) | `/weekly`: Friday reset of commitments, snapshots, ACCOUNTS.md and the brain |
| [forecast](forecast/SKILL.md) | `/forecast`: shortcut to the forecast skill, starting from the snapshots |
| [account-snapshot](account-snapshot/SKILL.md) | Format and rules for the deal snapshot at the top of each CURRENT.md |
| [reducto-account-pov](reducto-account-pov/SKILL.md) | Account research and supported sales points of view |
| [cold-call-scripts](cold-call-scripts/SKILL.md) | Account-specific cold-call scripts and objections |
| [reducto-lead-hunting](reducto-lead-hunting/SKILL.md) | Prospect and contact research |
| [project-kickoff-research](project-kickoff-research/SKILL.md) | Initial opportunity dossiers and daily/weekly refreshes with contact KPI evidence, enrichment and source checkpoints |
| [opportunity-persistence](opportunity-persistence/SKILL.md) | Preserve account results, sources, and conversation context |
| [reducto-sales-forecast](reducto-sales-forecast/SKILL.md) | Quarterly and weekly forecasts using cumulative totals that include Closed Won |

## New skills and updates

Create shared skills in `.agents/skills/<skill-name>/`, then sync the repository. The desktop heartbeat also checks the personal folders listed in [custom-skill-sources.json](../../migration/custom-skill-sources.json). Its importer copies new and changed skill files, including references, scripts, and assets, without changing the originals. It runs before the final GitHub sync every 30 minutes while this Mac and Codex are available.

The first source for a skill name is the active repository copy. Other same-name copies are retained under [skill-variants](../../migration/skill-variants/) so alternate instructions do not replace the active skill. Source and saved hashes are recorded in [custom-skill-manifest.json](../../migration/custom-skill-manifest.json). Source deletions are not propagated automatically. Conflicting local and cloud edits require reconciliation and never overwrite each other automatically.

Bundled system skills and installed plugin caches remain managed by their providers; they are not copied into this library. Credential files are excluded and recognized embedded secrets are redacted. Provider credentials and source connectors must be configured in the environment where a skill runs. The lead-hunting configuration contains redacted placeholders, not working API credentials.
