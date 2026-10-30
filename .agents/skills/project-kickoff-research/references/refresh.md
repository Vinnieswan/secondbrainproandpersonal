# Recurring refresh mode

Use this procedure for an interactive update or a saved daily/weekly check of one account. Read the shared rules in `../SKILL.md`. Produce the changes relevant to the opportunity and preserve the evidence behind them.

## 1. Establish the baseline and run scope

- Resolve the exact account and canonical dossier path. Read its current context, dossier, relevant existing sources, prior update reports and `sources/dossier-refresh-state.json` when present.
- Respect the requested scope: `company-news`, `deal-context`, or `both`. Daily and weekly are frequencies, not permission to access new systems or change the scope. Do not automatically monitor all other account folders.
- If a substantive account brief exists without a dossier, use it as the baseline and add only supported updates. If neither exists, record `needs_baseline` and identify the initial-research work needed. Do not turn a refresh into an unattended full rebuild.
- If no refresh state exists, use dated source coverage from the existing dossier. If that cannot establish a boundary, start with the user's requested lookback or a disclosed seven-day window; record that older history was not checked. A new source or broader query scope needs its own initial window.
- Record the run start in UTC and use the user's time zone for display dates. Establish each source's query window from its last successful coverage boundary, with a conservative overlap (48 hours by default) for indexing delays. Prefer a provider's update timestamp or continuation cursor where available. Deduplicate overlap; do not treat every reappearing result as new.
- A cursor only supports the documented query scope. Search indexing, inaccessible records and archive date limits must stay explicit. Overlap reduces missed late arrivals but does not prove exhaustive discovery.
- If publication of previously saved research is pending, attempt the existing safe sync before advancing to new work. Preserve unresolved conflicts and stop dependent writes rather than replacing either version.

## 2. Check the sources in scope

### Company news

Check available first-party newsroom, investor-relations and filing pages, product and engineering blogs, and relevant leadership/hiring announcements. Extend to reputable reporting to fill a material gap. Focus on changes that could affect a prioritized document workflow, AI program, operational cost, buying committee, evaluation requirement or timing.

Use the verified company/domain and specific research questions from the dossier. Compare event dates, publication dates and prior source IDs/content. A newly indexed old article is historical evidence, not a newly announced event. Preserve an older source only when it adds useful evidence, with its original date.

### Deal context

Check available relevant CRM records, account email threads, Slack discussions, meeting sources and user-facing Claude, Codex and ChatGPT session history for new or changed evidence. Search each accessible platform through its app tools or authorized exports; use pagination/checkpoints, preserve separate source coverage and deduplicate overlapping execution/chat views. Never substitute hidden reasoning or runtime instructions for conversation history. Use the account's existing source indexes and transcript checkpoints before fetching. Prefer already preserved complete transcripts; retrieve missing full available text with the actual connector schemas and account-matching evidence.

For this repository, follow `migration/GONG-TRANSCRIPTS.md` and the existing Gong collection workflow. Do not duplicate the global backfill, take over its checkpoint, or label a generated Gong answer as a transcript. Keep dossier refresh checkpoints separate from the transcript importer.

Capture customer asks, delivered versus outstanding work, stakeholder changes, objections, confirmed or proposed meetings, next-step changes and new evaluation results. Public news alone must not change a recorded CRM stage, budget or commitment. Drafted or recommended actions are not completed actions.

### Contacts, KPIs and earnings evidence

For new contacts or changes in ownership, statements, earnings or announcements, read [contacts-and-kpis.md](contacts-and-kpis.md) and [contact-discovery.md](contact-discovery.md). Maintain 5–6 confirmed or inferred role-based KPIs per contact, improvement levers, company-priority alignment and Reducto API/Atlas contribution hypotheses. Replace legacy empty verified-only KPI sections on the next refresh. Distinguish personal attribution, company statements and inferred alignment. Rerun targeted lead discovery for new accounts or meaningful gaps/role changes; reuse unchanged verified identities.

Use Deepline alongside Clay and Apollo for missing or changed contact fields when their tools are available, with provider-specific provenance. Do not re-enrich unchanged contacts or broaden the authorized source scope. Failed enrichment or unavailable session history stays an explicit gap, not a completed check.

### Unavailable or partial sources

Record each source as checked, partial, unavailable or not requested. Follow pagination when supported; a failed page or truncated response leaves a coverage gap. If necessary, retain a resumable cursor without advancing the source's successful-through boundary. Continue independent sources that can produce useful work. Keep failures source-specific; do not say "nothing changed" across sources that were not checked.

## 3. Decide what matters

For each candidate, compare it with the baseline before updating anything. Save a finding when it changes the opportunity thesis, evidence for a priority workflow, stakeholder map, confirmed or inferred KPI analysis or earnings linkage, business-case input, competitive context, timing, risk or next discovery action. A new source that only repeats a known fact generally needs no seller alert.

A useful finding contains:

| Field | Content |
| --- | --- |
| What changed | Specific new fact, correction or historical evidence; event and publication dates |
| Evidence | Source ID/link, retrieved time, exact coverage, confirmed versus inferred |
| Opportunity implication | How it relates to an existing workflow or open deal question; qualify hypotheses |
| Suggested action | A concrete next step or discovery question, with owner if actually established |
| Dossier impact | Sections or current-context entries affected |

When new evidence contradicts a prior conclusion, weigh source authority, directness and event date. Correct a claim only when supported; preserve the old claim in version history or the change report and cite the correction. If unresolved, record both claims and the validation question. Keep manually maintained facts and newer customer evidence intact.

## 4. Save a focused update

For material changes:

1. Preserve source evidence under the account's existing conventions, with identity, dates and coverage. Reuse IDs and hashes to avoid duplicate transcripts, email bodies or public-source entries.
2. Save an append-only report under `updates/dossier/<UTC-run-id>.md`, for example `2026-10-30T090000Z.md`. Use a unique ID for a genuinely new run; retrying the same run reuses its ID and preserves previously saved findings. Include the comparison window, findings table, changed dossier sections, source gaps and proposed actions.
3. Update factual findings and explicitly labeled hypotheses in the dossier and CURRENT.md. Preserve the dossier's original generation date and add an updated date. Record any correction or superseded conclusion with its source; retain prior versions through Git history or a dated copy if version control is unavailable.
4. Re-render `dossier.html` using the bundled `scripts/render_dossier.py` when its Markdown changed. A changed research finding must not leave an out-of-date HTML view.
5. Update `landing-inputs.json` only where supported facts changed. Preserve sources, private flags, excluded facts and candid benchmark limitations. Never drop privacy restrictions, insert unverified proof, or regenerate/publish a landing page automatically. If the handoff does not exist, create it only when the available evidence supports the required structure; record gaps.
6. Link the report and dossier from the account landing page and persist the refresh state. Validate JSON, relative links and source dates; inspect relevant diff sections for accidental removal of newer context.
7. Use the repository's safe sync procedure and verify the remote result. A saved checkpoint is not proof of publication. If sync fails, keep local results and report the actual blocker. Retry publication before running the next research window.

For a successful check with no material changes, preserve the dossier and its generation/update dates. Record the check's windows and coverage in refresh state; do not create repetitive "no news" reports or rewrite account facts. Scheduled runs stay quiet unless the user requested routine reports. An interactive request receives a concise result with its coverage limits.

On a partial run, save useful verified findings and mark the run partial. Successful sources can advance their own checkpoints after their results are preserved; failed sources retain their prior successful boundary. Notify a newly meaningful failure or required action once. Keep a stable failure fingerprint so an unchanged outage does not generate repeated alerts.

## Refresh state

Store `sources/dossier-refresh-state.json` inside the account so the baseline and checkpoints travel with the GitHub project. Keep credentials and tool internals out. This is an agent-maintained record, not a scheduler configuration.

The fields below are the minimum contract. Initial research seeds the same structure using its actual source coverage. Example values are illustrative; write real account identities, timestamps, paths and source statuses in a run.

```json
{
  "schema_version": 1,
  "account_slug": "example-company",
  "company_domain": "example.com",
  "dossier_path": "outputs/dossier/dossier.md",
  "baseline_created_at": "2026-10-30T09:00:00Z",
  "last_attempt_at": "2026-11-06T09:00:00Z",
  "last_complete_check_at": "2026-10-30T09:00:00Z",
  "scope": "both",
  "sources": {
    "company-news": {
      "query_scope": "Verified domain newsroom, filings and product announcements",
      "last_attempt_at": "2026-11-06T09:00:00Z",
      "last_successful_through": "2026-11-06T09:00:00Z",
      "status": "checked",
      "window_start": "2026-10-28T09:00:00Z",
      "window_end": "2026-11-06T09:00:00Z",
      "resume_cursor": null,
      "coverage": "Relevant accessible sources reviewed; search discovery is not exhaustive.",
      "failure_fingerprint": null
    },
    "gmail": {
      "query_scope": "Existing account participants and linked threads",
      "last_attempt_at": "2026-11-06T09:00:00Z",
      "last_successful_through": "2026-10-30T09:00:00Z",
      "status": "unavailable",
      "window_start": "2026-10-28T09:00:00Z",
      "window_end": "2026-11-06T09:00:00Z",
      "resume_cursor": null,
      "coverage": "Connector unavailable; this window is still pending.",
      "failure_fingerprint": "gmail-connector-unavailable"
    }
  },
  "seen_evidence": [
    {
      "provider": "web",
      "id_or_url": "https://example.com/news/announcement",
      "content_hash": null,
      "event_date": "2026-11-04",
      "first_seen_at": "2026-11-06T09:00:00Z",
      "evidence_path": "sources/company-news/announcement.md"
    }
  ],
  "last_run": {
    "run_id": "2026-11-06T090000Z",
    "mode": "refresh",
    "status": "partial",
    "material_change_count": 1,
    "report_path": "updates/dossier/2026-11-06T090000Z.md",
    "notification_fingerprint": null
  }
}
```

- Run statuses: `initial_complete`, `updated`, `no_material_change`, `partial`, `needs_baseline`, `blocked`. Source statuses: `checked`, `partial`, `unavailable`, `not_requested`.
- Use null for an unknown baseline or successful boundary. Advance `last_complete_check_at` only when every requested source has completed its stated scope. Preserve per-source boundaries when scope narrows and reopen coverage when scope broadens.
- Advance a source's successful boundary only through a successfully completed and preserved query window. If a provider lacks bounded queries, describe the actual snapshot and limitations rather than claiming a window it did not cover.
- Keep `seen_evidence` small by pointing to existing source registries where available; provider ID plus content version/hash distinguishes changed source records. Reprocessing an existing run must not duplicate findings or alerts.
- A failure fingerprint identifies the same outage; notification metadata records only notifications actually sent. Scheduler notification policy still governs delivery.
- On privacy, authentication, merge-conflict or size failures, follow AGENTS.md and preserve work. Do not force-push, reset or treat an incomplete sync as successful.

## Return to the seller

For material changes, lead with what changed, why it matters and the proposed action. Link the report and affected dossier, and identify coverage gaps or unverified publication. For scheduled runs, suppress unchanged success and unchanged previously reported failures. Never imply that suggested outreach was sent, that a meeting was booked, or that a source was checked when it was unavailable.
