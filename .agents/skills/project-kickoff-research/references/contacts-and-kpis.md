# Contact enrichment and KPI evidence

Use this reference in initial research for every named contact retained in the dossier, and in refresh mode for new contacts or changed ownership, KPI, earnings or announcement evidence. Reuse the account's contact/source records; one person can own several workflows but should appear once in the buying committee.

## Enrich and verify the person

Use **Deepline alongside Clay and Apollo** when available. Discover each provider's actual connected tools, schema and supported fields before calling it; do not invent Deepline endpoints or imply it was used when no connector is present. Check all three providers' availability, use Deepline for the relevant fields it supports, and use Clay/Apollo to complement or verify missing fields. Avoid paying repeatedly for an unchanged verified contact. Respect existing authorization and current tool-specific credit requirements.

Match the person to the company/domain and a reliable profile or CRM ID, not a name alone. Preserve field-level provenance and retrieval dates for title, remit, contact details, work history and public statements. Reconcile disagreements using recency and primary evidence; show unresolved conflicts. Check Salesforce contact and account ownership without reassigning records.

Record enrichment coverage by provider: used, available but unnecessary, unavailable, or failed, with the reason. If Deepline is unavailable, proceed with accessible sources and explicitly state that it was not used. Provider contact/title data alone does not establish the person's KPIs.

## Establish which KPIs this person actually cares about

**Target 5–6 evidenced KPIs per contact. Never invent or infer KPIs to reach the count.** If only two are supported, show two and state the gap. If none are supported, say "No person-specific KPI evidence found in the reviewed sources" and give a precise discovery question. Do not fill the table with generic metrics for the person's job title.

Accept evidence such as:

- The person's own statements in accessible calls, email, interviews, posts, presentations or earnings discussions.
- A company document that explicitly assigns that person a measurable objective or responsibility for the named metric.
- A sourced internal account record documenting that person's stated success criteria; retain its attribution and validate against the original when available.

A title, presumed departmental responsibility, job description for a different employee or company-wide earnings metric does **not** establish individual ownership or concern. Company/business-unit metrics can be listed separately as unassigned context; do not silently turn them into the person's KPIs. A quote describing a broad goal is not a KPI until its measurement is identified in evidence.

For each supported KPI capture its exact definition, unit, denominator, reporting period and desired direction when known. Preserve distinctions such as gross versus net revenue, cost per document versus cost per page, and processing time versus end-to-end turnaround. Baselines and targets need sources; unknown values remain unknown. Do not promote a directional account ROI scenario into an individual performance target.

## Check recent earnings calls and announcements

Review the latest available earnings call/transcript and release plus relevant official announcements in the trailing 90 days, unless the user specified a different window. If the latest call is older, show its actual date and fiscal period. For a private company without public earnings calls, say so and use accessible official announcements; do not fabricate an earnings source.

For every KPI, record one of:

- **Explicitly mentioned:** the same metric is named or defined. Cite the exact call/announcement, date, speaker where available, and page/section/timestamp or a short permitted excerpt. Include the reported value/target only if actually stated.
- **Related objective only:** the source discusses a relevant initiative but does not state this KPI. Do not label it an earnings-call KPI.
- **Not found in reviewed materials:** list the specific calls/releases and dates checked. This is a scoped search result, not a claim that the company has never discussed it.
- **Unable to check:** identify the missing source or access limitation.

An earnings mention verifies the company's statement; it does not establish the contact's personal responsibility. Both links require their own evidence.

## Explain how the KPI could improve

Tie each supported KPI to a concrete, evidenced workflow constraint and an operational lever. Explain what would change in that workflow, what metric would measure the change and how to validate it. Separate the customer's stated improvement plan from an evidence-grounded recommendation.

A recommended Reducto lever needs both an evidenced account problem and a verified capability that addresses it. Do not assert that the customer has an unobserved problem, promise an untested uplift, or invent a baseline, owner, process or numerical target. If the causal mechanism cannot be supported, state "Improvement lever not established" and specify the missing evidence/discovery question. No generic "AI improves efficiency" filler.

## Connect it to a business outcome only when supported

When a KPI was not explicitly mentioned in recent earnings/announcements, explain any supported connection to **making money, saving money or protecting reputation**. These are optional categories, not three boxes to fill. The same evidence discipline applies when the KPI was mentioned publicly.

- **Making money:** identify the documented mechanism and affected revenue line, such as an evidenced link between a measured bottleneck and billable throughput, conversion or retained revenue. Do not equate faster processing with new revenue without support.
- **Saving money:** identify the actual cost driver, such as paid review time, rework, vendor spend or loss cost, and show sourced units/calculation where available. Theoretical time saved is not automatically realized cost reduction.
- **Protecting reputation:** include only a documented connection to trust or reputation, such as cited customer complaints, public quality incidents, confidence measures or an explicit company statement. Generic accuracy, compliance or security relevance alone is insufficient evidence of reputation impact.

Cite the mechanism as well as the KPI. Omit unsupported categories entirely. If no category has a defensible link, say "Business-outcome link not established from reviewed evidence" instead of adding a speculative story. Proposed validation questions are useful; unsupported causal claims are not.

## Output for each contact

Use a short subsection under Buying Committee & Workflow Owners with the person's verified title, relevant remit and enrichment coverage. Include the table below, then list evidence gaps and the next discovery question. Aim for 5–6 rows; show the supported count when fewer.

| KPI, definition and known baseline/target | Evidence this person owns or values it | Concrete improvement lever and validation | Earnings/announcement mention | Supported business outcome | Sources and dates |
| --- | --- | --- | --- | --- | --- |
| Actual supported metric; unknown values labeled | Direct attribution or explicit responsibility | Customer plan or supported recommendation; no invented uplift | Explicit / related objective only / not found / unable to check | Only evidenced revenue, cost or reputation mechanisms | Person evidence + KPI + public mention + causal link |

Use direct links or stable internal source IDs, and retain source privacy labels. Keep private email/call statements out of publishable landing-page inputs unless the seller has authorized that use. No new marketing permission is implied by adding a KPI.

## Refresh behavior

On a new relevant earnings release, announcement, person statement or role change, recheck the affected contacts and metrics. Preserve prior dates and evidence, document actual revisions and distinguish changed reported performance from changed ownership. Flag stale contact information; do not transfer a departed person's KPIs to a successor without evidence. Fetch only missing or changed enrichment and report material deltas rather than repeating every contact table.

Keep source coverage and checkpoints separate for earnings/announcements, Deepline, Clay, Apollo and relevant session/email/meeting sources when those are in scope. An unavailable provider does not advance its successful checkpoint. Do not broaden a company-news-only schedule into private email or CRM reads.
