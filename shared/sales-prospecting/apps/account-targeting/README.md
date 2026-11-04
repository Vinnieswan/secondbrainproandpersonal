# Reducto account targeting

A small internal app for ranking accounts and coordinating targeting between Vinnie and James. Python 3.12+ standard library, SQLite, and plain HTML/CSS/JavaScript. No package installation, frontend build, external fonts, AI key, or Salesforce credential is required at runtime.

## Run locally

```sh
python3 app.py
```

Open http://127.0.0.1:8080. First launch seeds all 54 accounts from `accounts.csv`. The default database is `data/accounts.sqlite3`; restarting does not reseed or reset targeting choices.

## Deploy

See [DEVIN_HANDOFF.md](DEVIN_HANDOFF.md). Deploy one Python process/container behind the platform's existing internal SSO gateway, with a persistent writable data volume. The app does not implement authentication; the targeting dropdown is coordination metadata, not the signed-in identity. All users granted access can change assignments and import accounts.

| Variable | Default | Meaning |
| --- | --- | --- |
| `HOST` | `127.0.0.1` | Bind address; Docker sets `0.0.0.0` |
| `PORT` | `8080` | HTTP port |
| `DATA_DIR` | `./data` | Persistent directory for SQLite, WAL and SHM files |
| `PUBLIC_ORIGIN` | same-origin host | Set to the exact HTTPS origin used by the SSO reverse proxy, without a trailing slash |

SQLite is intended for this small shared board on one instance. Do not run multiple replicas with independent disks. Take database backups with SQLite's backup API or a consistent volume snapshot; copying only the main SQLite file while running may omit WAL changes. A stateless-only hosting service will need a persistent database adapter rather than an ephemeral filesystem.

## Behavior

- Overall rank = descending `max(api_fit, atlas_fit)`; ties preserve `original_rank` from the reviewed list, then name/id for deterministic ordering.
- API and Atlas views sort by that product's score, retaining the same reviewed tie order.
- Tiers use the higher score: 8–10 great, 7 good, 5–6 qualify, 0–4 low priority. Tier counts always describe overall fit, even in a product-specific view.
- Targeting is `Unassigned`, `Vinnie`, or `James`. Choices are shared in SQLite, refresh across open clients every 15 seconds, and survive restart. Stale edits return HTTP 409 rather than overwriting another user's choice.
- Search accounts/use cases/buyers; filter by targeter or prospecting recommendation. Click an account for its hypothesis, suggested buyer function, recommendation rationale and source links.
- Export includes all accounts, fit scores, targeting choices and recommendations, in the selected ranking order. Filters do not limit the export. Spreadsheet formula-like strings are escaped.
- Recommendations are advisory. Nothing updates Salesforce, changes record ownership, deletes an account or sends outreach.

## CSV imports

Required columns: `name,api_fit,atlas_fit`, with whole-number scores 0–10. Optional columns: `id,original_rank,lead_product,hypothesis,buyer,salesforce_url,source_url,recommendation,decision_reason`. HTTPS source links only. `recommendation` may be `Target`, `Drop`, `Partner only`, or `Verify first`.

The original ranked CSV from this chat is also accepted using its existing column headers. See [public/template.csv](public/template.csv).

Preview validates the whole file without writing. Import then merges by stable id or case-insensitive account name and rejects conflicting identities. Existing assignments are always preserved; imported `targeting_owner` values are intentionally ignored and new accounts start unassigned. Blank optional values preserve existing notes. Imports never remove omitted accounts. Invalid files are rejected as a whole. UI uploads are limited to 1 MB; API JSON requests to 2 MB and 10,000 rows.

New account names need researched fit scores before import. This app reproduces and sorts the research; it does not invent fit scores or conduct automatic research.

## Evidence and pruning

The initial fit scores, original ordering, hypotheses and suggested buyer functions come from the November 3, 2026 Salesforce review in this chat. The original export is preserved under `sources/`. Use cases are inferred, not customer-confirmed needs or intent. Blank Last Activity Date means no recorded activity, not proof that outreach never occurred. `DECISIONS.md` records the separate pruning recommendation and evidence limits.

The UI follows the current neutral-first Reducto design guidance. Local official wordmark/serif assets came from the shared Reducto design skill. The wordmark is rendered in neutral ink with CSS; its geometry is unchanged. Geist 1.9.0 is self-hosted; its license is included in `public/assets/`.

## Check

```sh
python3 -m unittest -v test_app.py
node --check public/app.js
```

The tests use temporary databases. Node is needed only for the optional JavaScript syntax check. See `VALIDATION.md` for the browser checks completed for this package.
