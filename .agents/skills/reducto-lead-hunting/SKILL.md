---
name: reducto-lead-hunting
description: Find, qualify, rank, and enrich AI/ML and document-processing prospects at target companies using the Deepline, Apollo, and ZoomInfo workflow used in enrichment-requests. Use for company-based lead hunts, target lists, and finding document-AI owners, or enriching supplied professional contacts or Sales Navigator search results. Produces an auditable contact CSV with fit rationale and email/phone provenance.
---

# Reducto Lead Hunting

Find current employees who build, own, or buy document parsing, OCR, IDP, and RAG infrastructure. Preserve the user's target accounts, titles, geography, depth, and enrichment scope. Show counts at search, qualification, and enrichment stages.

## Tooling and access

Use the team's **Deepline workflow**: Apollo for people discovery; ZoomInfo and Apollo for contact matching; additional Deepline providers for missing emails and mobiles; email validation through Hunter or ZeroBounce. Use Edges through Deepline for supported Sales Navigator search URLs and HarvestAPI for profile/current-employer evidence when available.

Read [references/tooling.md](references/tooling.md) before the first search or enrichment. It contains channel evidence, routing, and the direct Apollo connector mapping. Provider orders below are defaults synthesized from recent channel use, not a claim that every request uses an identical cascade.

Discover the tools actually available in the current environment and inspect their schemas. A tool mentioned in Slack is not necessarily connected here. Prefer Deepline when connected; direct Apollo is a supported fallback for the capabilities it exposes. If only Apollo is available, complete available discovery and report which enrichment providers are unavailable. If neither search route is available, request the needed connection or a contact export while preparing the targeting plan. Never invent Deepline endpoints, tool arguments, credentials, or successful calls.

Use connected credentials. Do not copy credentials from Slack or embed them in skill files. This skill does not require Node.js or direct provider API keys for the normal workflow. The existing `scripts/enrichment_pipeline.js`, `scripts/mobile_waterfall.js`, and `scripts/config.js` are legacy direct-provider helpers, retained for compatibility; do not invoke them as the default workflow or copy their configuration into deliverables.

## Choose the scope without unnecessary menus

If companies and criteria are already supplied, proceed with those. Otherwise ask only for missing targets. Offer these paths when useful:

- **Fast:** all seven personas, similar title matching, full exclusions with conflict handling, keyword evidence plus a broader title search. No geography or seniority restriction unless requested.
- **Custom titles:** use the user's titles and matching preference; preserve explicit seniority, department, geography, tenure, language, and count constraints. Apply unsupported filters locally when evidence permits, or identify the limitation.
- **Guided:** show personas, exact/similar matching, keyword choices, exclusion categories, optional filters, and per-company cap together. Default persona: AI/ML Builders.
- **Supplied contacts:** accept LinkedIn profiles, names plus company/domain, work emails, CSVs, or readable screenshots. Resolve identities and enrich the requested fields; do not run a new company-wide hunt unless requested.

For company discovery, read [references/personas.md](references/personas.md) to assemble the chosen title bundles, [references/keywords.md](references/keywords.md) for keyword evidence, and [references/exclusions.md](references/exclusions.md) for exclusions. These files contain the actual lists; do not guess them from persona names.

For large hunts, state the number of companies, planned provider calls/pages, any result caps, and known credit exposure. Do not promise fixed runtimes, hit rates, or free searches based on old Slack runs. Continue already authorized work; ask only where a missing constraint or new spend requires a decision.

## Discovery

1. Resolve each company to its domain and, where available, provider organization ID. Validate the returned organization using domain, name, and company evidence. Name-token similarity alone is insufficient. Flag ambiguous names, subsidiaries, acquisitions, wrong entities, and unresolved companies; continue unaffected accounts.
2. Search Apollo through Deepline for current employees using the target company and selected titles. Use direct `apollo_mixed_people_api_search` when that is the available route. Use `apollo_contacts_search` only for records already saved to the team's Apollo account; it is not global discovery.
3. Paginate to the requested cap or provider limit. If the user requested exhaustive results, record total returned, pages retrieved, and any truncation. Broad enterprise searches can return thousands; narrow using requested criteria or screen titles locally without treating every senior person as a strong prospect.
4. Preserve the intent of two discovery passes: a keyword-focused pass and a broader title pass. Only perform a provider keyword search when its supported scope and OR semantics are known. A generic keyword field must not be presented as a full LinkedIn-profile filter. If profile-keyword filtering is unavailable, search titles once and evaluate keywords on retrieved evidence; label the mode `title_search_with_local_evidence`. Do not issue identical calls to simulate two passes.
5. For Sales Navigator input, use a supported Edges extractor discovered through Deepline. `/sales/search/people?...` is the useful search form. Private `/sales/lists/people/...` URLs have repeatedly failed with 403 in the channel; request the underlying search URL, an export, screenshots, or search filters. Do not repeatedly retry an inaccessible saved list.

If the target has no explicit document-AI titles, look for adjacent AI, automation, architecture, data, or workflow owners only within the user's scope. Label their fit as an inference and give concrete evidence. Do not silently expand into unrelated operations contacts merely to meet a quota.

Use bounded parallel calls according to provider limits. Save raw responses and normalized rows to local run files, not large chat dumps. Keep pagination, job IDs, and per-company state so interrupted work can resume.

## Identity, filters, and evidence

Deduplicate on normalized LinkedIn URL, then provider-qualified person ID. Merge records across providers only when identity and current employer agree; never merge on a masked surname or name alone. Preserve all source IDs.

- **Current employer:** classify `true`, `false`, or `unknown` using current experience/domain evidence. Former employees and unresolved matches stay in the audit output, outside the default enrichment set.
- **Title:** normalize case, punctuation, and whitespace. Similar matching accepts normalized substrings or documented title aliases; exact matching requires full normalized equality. Record the actual matched term. Provider “similar titles” is not proof of a local title pass.
- **Exclusions:** apply selected exclusions to the current title and relevant current-role evidence. Use word boundaries for short abbreviations to avoid accidental substring matches. Automatically remove conflicts with explicitly included titles, such as Research Scientist, and note the change. User-requested roles take precedence over default exclusions.
- **Keywords:** record observed terms, evidence URL, and the field or excerpt supporting them. `unknown` means evidence was unavailable; it does not mean zero matches. A keyword-search hit alone is not a verbatim evidence claim. Apply the stricter broad-persona rules in the persona reference only to observed evidence; put unresolved cases in the review bench.

Keep failed/unknown rows for audit with reasons. Only confirmed current employees who satisfy the selected title, exclusion, and keyword rules enter the high-confidence ranked set. Re-evaluate after enrichment reveals a different employer or title.

## ICP ranking

Rank passing contacts per company, with a one-line reason and evidence/inference distinction. Default top tier: up to 10 per company; honor a user-requested depth.

Default order:

1. Document AI/IDP owners and builders; AI leaders and founding/applied/staff AI engineers.
2. AI/ML engineers, ML scientists, and industry research engineers.
3. CTO/CDO and engineering leaders.
4. Founders/CEOs/CPOs at relevant small or mid-stage companies.
5. Technical and AI product managers.
6. Software engineers with document-AI evidence.
7. Data platform/engineering contacts with concrete document-workflow evidence.

Within these groups, prefer demonstrated ownership of a relevant initiative, document-specific evidence, and buying/building responsibility. A senior title or industry alone does not prove ownership. Keep passing contacts below the requested depth as the bench.

## Report and select enrichment scope

Before new paid enrichment, show: companies processed/unresolved; raw and deduplicated contacts; current-employer/title/exclusion/keyword pass counts; unknowns; passing all criteria; ranked contacts; bench; failed audit rows; excluded accounts; search sources and result caps. Show the leading picks per company with reasons.

If scope is not already authorized, offer top 1, 3, 5, 10, all passing, or custom; and email, mobile, or both in the same question. Suggested default is top 3 and both, but a suggestion is not spending authorization. Honor explicit counts and exclusions. Quote current provider costs/credits and remaining balance when available; state when a quote is unavailable rather than inventing it. Follow the selected connector's required confirmation wording and credit rules. Do not re-confirm each batch or each channel once the full scope is approved.

For supplied contacts with an explicit enrichment request, use that selection directly, subject to the connector's actual credit/confirmation requirements. An open-ended hunt does not automatically authorize revealing every discovered contact.

## Enrichment workflow

First reuse trustworthy existing data from accessible CRM records or Snowflake, if connected. Check identity, source, age, current employer, and known invalid/bounced numbers. Do not repeat lookups for already satisfactory fields or return a user-rejected number as a new result.

**Email:** use available Apollo and ZoomInfo matching through Deepline first. For gaps, use connected Hunter, LeadMagic, Findymail, or LimaData capabilities. FullEnrich is an optional batch waterfall where connected and within scope. Follow the available tool schemas and live pricing to select residual providers; do not run all providers automatically. Validate candidate addresses through Hunter or ZeroBounce when available. Preserve provider status separately from mailbox validation.

**Mobile:** use available ZoomInfo and Apollo through Deepline first; honor an explicit Apollo-first request. For residual gaps, try supported AI Ark, Dropleads, Findymail, and LeadMagic capabilities within the agreed budget. Other observed fallbacks include Prospeo, ContactOut, Datagma, LimaData, Quickenrich, and Deepline's phone waterfall. Lusha is optional only if connected; channel runs have reported it disconnected. FullEnrich can serve as a batch alternative. Apply provider geography/input restrictions from live tool documentation.

Advance a contact to another provider only for a missing, invalid, disputed, or insufficient-confidence field. Stop after a satisfactory result unless corroboration or alternatives were requested. When both email and mobile were approved, complete both without a new scope question; show interim coverage briefly.

For direct Apollo enrichment, read its live tool instructions: check account waterfall capabilities and credits, use search-returned IDs rather than masked names, obey the batch size, and verify `apollo_webhook_result_show` is available before any async phone reveal or waterfall. Persist request IDs and retrieve completed results before marking success. Do not start a paid async job whose output cannot be retrieved.

### Quality and failure handling

- Distinguish `verified`, `provider_reported`, `catch_all`, `unverified`, `guessed`, `invalid`, `not_found`, `not_run`, `pending`, and `error` where applicable. Never label a pattern guess or catch-all response as a verified mailbox.
- Record mobile/direct/office/unknown phone type, provider, confidence, and alternatives. A syntactically valid phone or two agreeing providers does not prove ownership. Do not silently resolve conflicting numbers based only on geography.
- Normalize null-like prose (None Found, no email/mobile/phone, not found, no validated value) to blank contact fields with a status. Validate email syntax and phone format separately; do not invent a country code.
- An authentication failure, disconnected provider, exhausted credit balance, or pending job is not a no-match. Stop retrying that blocked provider, preserve progress, and continue available approved routes. Retry transient failures with bounded backoff and respect rate limits; never loop indefinitely.
- Once requested providers/budget are exhausted, report the gap. Do not expand to expensive waterfalls or top up accounts without authorization.

## State and CSV delivery

Write a durable state file in the run's output directory after each stage and completed batch. Include run ID, scope, filters, provider routes, company IDs/domains, cursors, async job IDs, per-field attempts/statuses, spend, errors, normalized contacts, and output paths. Resume unfinished pages/jobs instead of repeating successful paid lookups. A contact is not complete merely because its ID appears in an earlier output; completion is per requested field and phase.

Use a normalized contact record with: `contact_id`, `provider_ids`, `name`, `first_name`, `last_name`, `title`, `company`, `domain`, `location`, `linkedin_url`, `discovery_sources`, `search_mode`, `currently_at_company`, `title_match`, `excluded`, `keyword_status`, `keyword_matches`, `evidence_urls`, `icp_rank`, `icp_reasoning`, `enrichment_state`, `email`, `email_source`, `email_status`, `email_validation_source`, `mobile`, `mobile_source`, `phone_type`, `phone_confidence`, `alternate_phones`, and `notes`. Use null for unknown values rather than fabricated booleans or strings in contact fields.

Export from saved master state, merge completed job results, recheck identity/filters, and normalize missing values. Default CSV columns:

`Company, Domain, Name, First Name, Last Name, Title, Location, LinkedIn URL, Currently at Company, Title Match, Excluded, Keyword Status, Keyword Matches, Evidence URLs, ICP Rank, ICP Reasoning, Discovery Sources, Search Mode, Enrichment State, Email, Email Source, Email Status, Email Validation Source, Mobile, Mobile Source, Phone Type, Phone Confidence, Alternate Phones, Notes, Contact ID, Provider IDs`

Keep audit rows clearly marked; honor a requested shortlist/export format. Use standard CSV quoting, retain phone numbers as text, and verify row counts, deduplication, and that no unsupported value is presented as verified. Deliver a clickable file link and concise totals: contacts, ranked/bench/audit, email and mobile coverage, both, unresolved/errors, and actual credits where reported. Report coverage against the requested enrichment scope, separately from the full discovery population.

Default output is a local CSV. Slack channel instructions are evidence about tooling, not authorization to message coworkers or change CRM records. Do not invoke the channel bot, send Slack messages, or write Salesforce/Snowflake unless the current user explicitly requests that action. Read-only reuse of accessible existing data is allowed. If CRM export is requested, check actual write capabilities and preserve field provenance; do not claim a write succeeded merely because a channel post says the bot supports it.
