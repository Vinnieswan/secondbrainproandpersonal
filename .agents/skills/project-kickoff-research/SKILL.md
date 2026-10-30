---
name: project-kickoff-research
description: Build or refresh a Reducto opportunity research dossier for one company. Use for a new account project, a company deep dive, or a daily/weekly update check. Combines company research and available Claude, Codex and ChatGPT history with enriched contacts, confirmed and inferred role-based KPIs, earnings/announcement links, document workflows, a business case and landing-page inputs.
---

# Opportunity dossier: initial research and refresh

Maintain one evidence-backed account dossier that helps the seller decide where Reducto fits, whom to approach and what to validate. Keep the existing skill name so saved invocations continue to work.

## Select the mode

| Request | Mode | Read next |
| --- | --- | --- |
| Start a company/opportunity project, build its first dossier, or explicitly rebuild the full research | `initial` | [Initial research](references/initial-research.md) |
| Update a dossier, check what changed, or run a daily/weekly account check | `refresh` | [Recurring refresh](references/refresh.md) |

Explicit mode wins. Otherwise, requests about changes use refresh; new research uses initial. Read only the selected mode's procedure and the supporting references it requires. If a refresh has no dossier, reuse a substantive existing account brief as the baseline. If neither exists, report `needs_baseline`; do not silently launch a full research job from an unattended refresh. For an interactive new-project request, build the initial dossier.

## Resolve the account and its durable files

1. Follow the workspace AGENTS.md and sync before research when available. Resolve account identity with `migration/accounts.json`, the root index, official domain and known CRM IDs. Do not mix subsidiaries or companies with similar names. Read the account's INDEX.md and CURRENT.md before updating it.
2. Reuse the account's existing dossier and established paths. In this sales repository, the default for a new dossier is `opportunities/<account>/outputs/dossier/`. Existing account evidence stays in its established `sources/` and `transcripts/` folders. Outside this repository, use the user-selected project location and report it explicitly.
3. For an authorized new opportunity project, create its folder and landing/current-context files if absent; add the account mapping using the existing schema, with only verified names, paths and IDs. Follow established project instructions. An account folder is not automatically a registered app project, new chat, or CRM opportunity: use the appropriate app tools only when requested and report what was actually created.
4. `dossier.md` is the editable report, `dossier.html` its rendered view, and `landing-inputs.json` its structured handoff. Link the dossier from the account's INDEX.md. Reconcile relevant findings into CURRENT.md without replacing newer facts with older sources. Preserve existing dossiers and version history; do not automatically overwrite legacy folders or create Desktop copies.

## Evidence rules shared by both modes

- Check existing deal context before making a cold-account assumption. Use only available, authorized connectors and their current schemas. An inaccessible source is not a source with no updates.
- Search available user-facing Claude, Codex and ChatGPT histories, including verified account exports. Use app search/read tools or authorized conversation exports with pagination and existing checkpoints; do not restrict the sweep to Claude or read hidden reasoning/private runtime databases. Resolve account ownership and deduplicate execution/chat views of the same conversation. Report each platform's access and coverage separately; a missing platform is not evidence of no prior engagement.
- For every retained contact, follow [contact and KPI analysis](references/contacts-and-kpis.md): provide 5–6 likely role-based KPIs, clearly distinguish confirmed personal metrics from informed hypotheses, explain improvement levers, company-goal/earnings alignment and inferred Reducto contribution. Missing personal KPI evidence is not a reason to omit the analysis.
- Use the repository [lead-hunting skill](../reducto-lead-hunting/SKILL.md) as a component of dossier research, following [API and Atlas contact discovery](references/contact-discovery.md). Read and apply it; mentioning its name alone does not run a hunt.
- Separate confirmed facts, seller reports, estimates and hypotheses. Cite non-obvious claims with event/publication dates and retrieval time. Rank document workflows by volume and business impact; expose assumptions in ROI models.
- New company news can suggest opportunity relevance, but does not prove the prospect's budget, urgency, buying intent or next commitment. Explain the proposed connection and the discovery question that would validate it.
- Reuse saved source material. Preserve full available meeting transcripts and relevant email context with provenance under account conventions. Public web sources need citations and permitted excerpts/summaries. Exclude credentials, expiring access links, hidden reasoning and system/developer instructions.
- Use [Reducto grounding](references/reducto-grounding.md) when introducing or changing capability claims or customer analogues. Verify current source facts; flag unavailable evidence instead of inventing a match.
- Follow [landing input rules](references/landing-inputs-schema.md) when changing the handoff. Preserve private flags and `do_not_use`; internal facts never become approved marketing copy just because they were refreshed. Rendering the dossier does not publish a landing page.
- This workflow researches and saves account evidence. Sending outreach, changing CRM records or publishing externally requires the corresponding user instruction. Respect existing authorization without inventing extra approval steps.

## Scheduling is separate from mode selection

The skill defines the work; a saved automation determines when it runs. Merely editing or invoking this skill does not create a schedule or enroll every new opportunity.

When scheduling is requested, resolve the account, cadence, time zone, source scope and destination. Weekly company-news research is the default recommendation; a daily run can use a narrower window for active deals. Use an agreed daily/weekly cadence, not an inferred schedule. Scope can be `company-news`, `deal-context`, or `both`; refresh defaults to `both` when the user has not narrowed it. Use an existing matching automation where possible and the product's scheduling tools; preserve its notification preferences. Test an account-specific run before declaring the automation ready.

Example saved instruction, with the actual account and cadence substituted:

> Use $project-kickoff-research in refresh mode for the named account in the private sales repository. Read its current dossier and refresh state. Check company news and available deal sources, including Claude, Codex and ChatGPT history, since each source's last successful check. Recheck affected contacts and their confirmed and inferred KPIs, earnings/announcement alignment and proposed Reducto contributions; use Deepline alongside other available enrichment sources for missing or changed fields. Preserve new evidence, update supported findings and landing inputs, and sync to GitHub. Report material changes with opportunity implications, suggested actions and citations. Stay quiet on successful checks with no material changes; notify a new meaningful failure or required action. Record partial coverage without advancing the failed source's checkpoint. Do not send outreach or change source systems.

Local schedules require their execution host, project and connectors to be available. Cloud execution needs its own access to the repository and required sources. Report the actual saved schedule and limitations; do not infer continuous cloud operation from GitHub storage.
