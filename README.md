# Reducto sales workspace

This private repository is the shared home for opportunity work, evidence and deliverables.

## Start here

- **[ACCOUNTS.md](ACCOUNTS.md):** where every deal stands, one line each, with what needs attention at the top.
- **[commitments/open.md](commitments/open.md):** everything owed, either way.
- **[brain/index.md](brain/index.md):** what works across deals.
- **In a chat:** `/prep <account>` before a call, `/debrief <account>` after it, `/followup <account>` for the email, `/weekly` on Fridays, `/forecast` for the numbers.

Each opportunity below has an INDEX.md that links current work, source material and conversation history. The snapshot at the top of its CURRENT.md says where the deal stands. Keep new results in that same folder.

## Work from desktop or cloud

On this Mac, the canonical checkout is `/Users/vinniesfolder/Documents/Codex/reducto-sales-project`. Existing source-folder connections and backups are recorded in `migration/folder-links.json` when installed.

In Codex Cloud, select `vinnie-reducto/reducto-sales-project` and branch `main`, fetch the current repository, and work in the relevant opportunity folder. Existing cloud chats retain their own files until they explicitly fetch and publish updates. Chat history appearing on another device does not copy local files.

The root AGENTS.md instructs Codex to preserve deliverables, decisions, next steps, full available meeting transcripts, relevant email context and visible conversation history, then verify a GitHub commit. Skills in `.agents/skills/` travel with the repository. Connector access still depends on the environment.

The [shared skill library](.agents/skills/README.md) includes the user's custom skills and supporting resources. The 30-minute desktop check also imports new and changed personal skills from the configured local authoring folders, preserving originals and alternate versions. Save new shared skills directly in `.agents/skills/<name>/` when working in this repository.

Local synchronization runs with `python3 scripts/workspace_sync.py`. It preserves concurrent work and stops on conflicts. Recurring desktop checks require the Mac and Codex to be running; they cannot synchronize while the Mac is offline. Read `migration/STATUS.md` for current setup and recovery coverage.

## Opportunities

| Opportunity | Workspace | Conversations |
| --- | --- | --- |
| Daily planning | [Open](shared/daily-planning/INDEX.md) | 2 |
| **Atlas ABM** (Conduent, Elevance Health, H&R Block, Travelers, FM Global, Marsh, DHL) | [Open](opportunities/atlas-abm/README.md) | Program index |
| AECOM | [Open](opportunities/aecom/INDEX.md) | 1 |
| ALLDATA | [Open](opportunities/alldata/INDEX.md) | 1 session record |
| AutoZone parent research | [Open](opportunities/autozone/INDEX.md) | Linked to ALLDATA |
| Amerihealth | [Open](opportunities/amerihealth/INDEX.md) | 1 |
| Amtrust | [Open](opportunities/amtrust/INDEX.md) | 1 |
| ARAG | [Open](opportunities/arag/INDEX.md) | 5 |
| Ascent Funding | [Open](opportunities/ascent-funding/INDEX.md) | 8 |
| Baylor University | [Open](opportunities/baylor-university/INDEX.md) | 0 |
| Benchmark International | [Open](opportunities/benchmark-international/INDEX.md) | 1 |
| Call Coaching and Feedback | [Open](shared/call-coaching-and-feedback/INDEX.md) | 4 |
| careabout.com | [Open](opportunities/careabout/INDEX.md) | 1 |
| Cast and Crew | [Open](opportunities/cast-and-crew/INDEX.md) | 1 |
| Cerberus Capital Management (2026-08-10) | [Open](opportunities/cerberus-capital-management/INDEX.md) | 0 |
| Commenda.io | [Open](opportunities/commenda/INDEX.md) | 0 |
| Conduent | [Open](opportunities/conduent/INDEX.md) | 0 |
| Conservice | [Open](opportunities/conservice/INDEX.md) | 0 |
| crunchafi | [Open](opportunities/crunchafi/INDEX.md) | 1 |
| D.E. Shaw (2026-07-07) | [Open](opportunities/d-e-shaw/INDEX.md) | 0 |
| DHL | [Open](opportunities/dhl/INDEX.md) | 21 |
| Dodge Construction | [Open](opportunities/dodge-construction/INDEX.md) | 5 |
| Elevance Health | [Open](opportunities/elevance-health/INDEX.md) | 1 |
| EQ Collaborative | [Open](opportunities/eq-collaborative/INDEX.md) | 5 |
| Equifax (2026-07-01) | [Open](opportunities/equifax/INDEX.md) | 0 |
| Finastra | [Open](opportunities/finstra/INDEX.md) | 1 |
| FM Global | [Open](opportunities/fm-global/INDEX.md) | 1 |
| Guggenheim Partners (2026-07-07) | [Open](opportunities/guggenheim-partners/INDEX.md) | 0 |
| H&R Block | [Open](opportunities/h-r-block/INDEX.md) | 19 |
| Hackensack Meridian Health | [Open](opportunities/hackensack-meridian-health/INDEX.md) | 6 |
| Healthfirst (NYC) — prospect research | [Open](opportunities/healthfirst-nyc/INDEX.md) | 1 conversation, 2 export views |
| Hexaware | [Open](opportunities/hexaware/INDEX.md) | 25 |
| Instead | [Open](opportunities/instead/INDEX.md) | 4 |
| Intriq AI | [Open](opportunities/intriq-ai/INDEX.md) | 4 |
| Jane Street | [Open](opportunities/jane-street/INDEX.md) | 5 |
| Jeppesen ForeFlight (2026-07-01) | [Open](opportunities/jeppesen-foreflight/INDEX.md) | 0 |
| Justworks | [Open](opportunities/justworks/INDEX.md) | 1 |
| Kroll (2026-07-07) | [Open](opportunities/kroll/INDEX.md) | 0 |
| LevyLaw Firms | [Open](opportunities/levy-law-firms/INDEX.md) | 5 |
| Majesco (2026-06-23) | [Open](opportunities/majesco/INDEX.md) | 0 |
| Marsh | [Open](opportunities/marsh/INDEX.md) | 2 |
| Morningstar (2026-06-11) | [Open](opportunities/morningstar/INDEX.md) | 0 |
| NextEra Energy | [Open](opportunities/nextera-energy/INDEX.md) | 4 |
| Oetker Group (2026-06-15) | [Open](opportunities/oetker-group/INDEX.md) | 0 |
| Otto Group (2026-06-15) | [Open](opportunities/otto-group/INDEX.md) | 0 |
| Questrade | [Open](opportunities/questrade/INDEX.md) | 0 |
| Rakuten and Chime (2026-07-06) | [Open](opportunities/rakuten-and-chime/INDEX.md) | 0 |
| Regional Management | [Open](opportunities/regional-management/INDEX.md) | Initial dossier and session record |
| Revantage | [Open](opportunities/revantage/INDEX.md) | 9 |
| Meeting preparation | [Open](shared/meeting-preparation/INDEX.md) | 2 |
| Sales prospecting | [Open](shared/sales-prospecting/INDEX.md) | 4 |
| Salesforce Updates | [Open](shared/salesforce-updates/INDEX.md) | 1 |
| Sensiba | [Open](opportunities/sensiba/INDEX.md) | 1 |
| Servus Credit Union | [Open](opportunities/servus-credit-union/INDEX.md) | 12 |
| Snapsheet (2026-06-23) | [Open](opportunities/snapsheet/INDEX.md) | 0 |
| SpinSci | [Open](opportunities/spincsci/INDEX.md) | 0 |
| Stewart Title (2026-07-10) | [Open](opportunities/stewart-title/INDEX.md) | 0 |
| Sycomp | [Open](opportunities/sycomp/INDEX.md) | 0 |
| TN Kidney | [Open](opportunities/tn-kidney/INDEX.md) | 0 |
| TPG | [Open](opportunities/tpg/INDEX.md) | 2 |
| Travelers | [Open](opportunities/travelers/INDEX.md) | 0 |
| truemedlis | [Open](opportunities/truemedlis/INDEX.md) | 0 |
| Wiley | [Open](opportunities/wiley/INDEX.md) | 4 |
| WPP | [Open](opportunities/wpp/INDEX.md) | 9 |
| ZeOmega | [Open](opportunities/zeomega/INDEX.md) | 3 |

## Recovery records

- [Cloud recovery progress and inventories](migration/CLOUD-RECOVERY.md)
- [Migration status](migration/STATUS.md)
- [File manifest](migration/file-manifest.json)
- [Conversation coverage](migration/conversation-coverage.json)
- [Source-folder mapping](migration/source-mappings.json)

Source imports retain their original provenance. A legacy Jane Street folder contains Hexaware research; do not infer account facts solely from its folder name. Original files remain backed up locally.

[All projects and customer mappings](migration/PROJECTS.md)
