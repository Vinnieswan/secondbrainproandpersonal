# Call coaching data feed for the internal dashboard

This is the contract between this private repo and the internal coaching dashboard being built with Devin. The repo produces the data and the dashboard only reads it.

## The file
`shared/call-coaching-and-feedback/data/dashboard-calls.json` on `main`. It is rebuilt by `python3 scripts/build_coaching_dashboard.py`.

Shape: `{ "rows": [...], "meta": [...] }`, with one row per scored call, newest first.

| field | type | meaning |
|---|---|---|
| call_id | string | Gong call ID (stable key) |
| date / month | `YYYY-MM-DD` / `YYYY-MM` | call date |
| rep | string | `vinnie`, `P01`–`P11` (AEs) or `L01`–`L03` (sales leaders). **Codes only.** |
| group | `vinnie` \| `peers` \| `leader` | |
| sample | `discovery` \| `active` | first business conversation, or a later stage |
| call_type | string | discovery, evaluation, technical, commercial or expansion |
| rep_role | `lead` \| `shared` | support seats and excluded calls are already filtered out |
| account | string | customer account |
| with_ceo | bool | whether the CEO was on the call |
| overall | number 1–5 | weighted rubric score; the weights depend on call type |
| command … advance | number 1–5 or null | the ten rubric dimensions |
| gong_url | string | link to the call |
| tag_* | 0/1 | habit flags, e.g. `tag_dated_next_step`, `tag_long_monologue`, `tag_invite_sent_live` |

Scorecards for CEO calls, support seats and excluded calls never appear in this file.

## Names
Names live only in `roster.json`, the repo's one code-to-name map. The dashboard must show codes. To see who a code is, run `python3 scripts/coaching_leaderboard.py --names` locally. Don't copy `roster.json` into the dashboard.

## How updates reach the dashboard
1. The scoring job (see SKILL.md) scores new Gong calls and writes scorecards.
2. It rebuilds this file, then commits and pushes to `main` with `scripts/workspace_sync.py`.
3. The dashboard picks up the change in one of two ways:
   - **Pull (simplest).** The dashboard backend fetches the file through the GitHub contents API on a timer, e.g. every 15 minutes: `GET /repos/vinnie-reducto/reducto-sales-project/contents/shared/call-coaching-and-feedback/data/dashboard-calls.json?ref=main` with `Accept: application/vnd.github.raw`. Authenticate with a fine-grained, read-only token scoped to this repo, stored as a server secret. Use the ETag to skip unchanged files.
   - **Push.** Add a GitHub Actions workflow on `push` to `main`, filtered to `paths: shared/call-coaching-and-feedback/data/dashboard-calls.json`, that POSTs the file to the dashboard's ingest endpoint. Store the URL and a shared secret as repo Actions secrets.
4. Never expose the token or the file in the browser. The repo also holds customer and deal data, so the token must be read-only and server-side.
