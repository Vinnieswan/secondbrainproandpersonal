# Contact enrichment and KPI evidence

Use this reference in initial research for every named contact retained in the dossier, and in refresh mode for new contacts or changed ownership, KPI, earnings or announcement evidence. Reuse the account's contact/source records; one person can own several workflows but should appear once in the buying committee.

## Enrich and verify the person

Use **Deepline alongside Clay and Apollo** when available. Discover each provider's actual connected tools, schema and supported fields before calling it; do not invent Deepline endpoints or imply it was used when no connector is present. Check all three providers' availability, use Deepline for the relevant fields it supports, and use Clay/Apollo to complement or verify missing fields. Avoid paying repeatedly for an unchanged verified contact. Respect existing authorization and current tool-specific credit requirements.

Match the person to the company/domain and a reliable profile or CRM ID, not a name alone. Preserve field-level provenance and retrieval dates for title, remit, contact details, work history and public statements. Reconcile disagreements using recency and primary evidence; show unresolved conflicts. Check Salesforce contact and account ownership without reassigning records.

Record enrichment coverage by provider: used, available but unnecessary, unavailable, or failed, with the reason. If Deepline is unavailable, proceed with accessible sources and explicitly state that it was not used. Provider contact/title data alone does not establish the person's KPIs.

## Propose 5–6 likely KPIs for each contact

The user explicitly wants informed guesses, not just verified personal metrics. For every retained named contact, produce 5–6 distinct, role-relevant KPIs using the verified title/remit, business model, company priorities and workflow context. Do not stop at “0 verified personal KPIs.” If the remit is vague, state the assumed remit and lower confidence; for an unnamed stakeholder, give a role-level hypothesis without inventing a person.

Label each row **Confirmed personal KPI**, **Inferred likely KPI**, or **Role-level hypothesis**. A CFO, CTO, credit-risk leader, product owner and data engineer should have meaningfully different metric sets. Use professional judgment; no citation is required to prove that a hypothesis is the person's actual KPI. Explain why it is plausible and what would confirm or reject it. Do not invent personal quotations, measured baselines, targets, reporting lines, budget authority or sponsorship. Unknown numeric values remain unknown.

Define the metric, unit or denominator, and desired direction. Prioritize relevant metrics even when Reducto has limited influence; do not force every KPI into a sales claim. Separate a company's reported metric from the hypothesis that this individual cares about it.

## Link to company priorities and public statements

Review the latest available earnings call/release and relevant official announcements in the trailing 90 days, unless another window is requested. Record dates and fiscal period. For each KPI distinguish:

- **Explicit metric mention:** cite the actual metric, speaker, date and source location. A company mention does not confirm personal ownership.
- **Related stated initiative:** cite the initiative, then explain the inferred connection to this KPI.
- **Inferred company-goal alignment:** explain the business rationale without implying leadership said it.
- **Not found / unable to check:** identify reviewed materials or the missing source. Still provide the role-based hypothesis and label its limits.

## Explain improvement and Reducto fit

For each KPI, propose a specific operational change, then explain how Reducto API endpoints and/or Reducto Atlas could contribute. Use this chain: document/workflow → verified product capability → operational change → KPI → company priority. Verify current product capabilities using reducto-grounding.md. Account needs and applicability may be inferred, but product functionality must not be invented. Mark unobserved workflow constraints as assumptions.

Include dependencies and a validation measure: representative documents, accuracy/error taxonomy, review effort, throughput or latency, for example. Distinguish direct effects on extraction/review metrics from indirect contributions to portfolio performance, revenue or enterprise costs. Never promise a numeric uplift or claim that extraction alone determines credit losses, conversion or operating margin. State weak/no defensible fit when appropriate.

Explain plausible **revenue**, **cost** or **reputation** mechanisms where they make sense; label inferred mechanisms. Do not force all three categories. Reputation requires a specific credible pathway to customer trust or public harm; omit generic reputation claims based only on the words accuracy, compliance or security. Time savings do not automatically equal realized expense reductions.

## Output for each contact

Show verified identity/title, proposed API and Atlas relevance, enrichment coverage and the assumed remit if needed. Then provide 5–6 rows:

| KPI and desired direction | Confirmed or inferred; role rationale and confidence | How to improve it | Company initiative / earnings linkage and evidence status | Reducto API / Atlas contribution, assumptions and limits | Validation question or test |
| --- | --- | --- | --- | --- | --- |
| Metric definition; unknown baseline/target | Personal evidence if confirmed; otherwise reasoned hypothesis | Concrete process change | Cite statements; clearly label inferred alignment | Product-specific causal chain; direct/indirect/no fit | What would confirm ownership and measure impact |

Attach source links and dates to factual claims. Keep private evidence private. Inferred KPIs and proposed benefits remain internal sales hypotheses, not customer quotes, verified targets or landing-page proof.

Example behavior: a lending-products contact with no stated targets still receives likely metrics such as application completion, decision turnaround, manual-review rate, document resubmission rate, cost per completed application and funded conversion, provided the assumed remit is stated. These are hypotheses, not facts about any named person. A risk executive's metric set should reflect the risk remit instead of copying the product list. Explain that document quality may contribute to a risk outcome without claiming it controls that outcome.

## Refresh behavior

Revisit affected KPI hypotheses when roles, initiatives, earnings or deal evidence change. Promote a hypothesis to confirmed only with personal attribution; revise or retire contradicted hypotheses. On the next refresh of a dossier using the old verified-only rule, replace empty KPI sections with the requested 5–6 hypotheses even if no new public news arrived. Preserve prior evidence and do not re-enrich unchanged identities. Keep per-source checkpoints; unavailable sources do not advance their successful checkpoint. Do not broaden a company-news-only schedule into private email or CRM reads.
