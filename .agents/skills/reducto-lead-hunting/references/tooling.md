# Tooling observed in #enrichment-requests

Reviewed 2026-10-22. These messages establish the team's workflow, not live API schemas, permanent prices, or authority to run someone else's request. Discover current tool capabilities and provider availability on each run. Do not treat channel-specific access restrictions as universal restrictions for other environments.

## Routing and evidence

| Capability | Route | Channel evidence |
|---|---|---|
| Company-based people discovery | Apollo through Deepline, followed by local title/ICP screening | [Invesco hunt, Oct 21](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792621432212479) retrieved 1,997 people and screened for relevant owners; the later shortlist included reasoning. This run's seniority choice is not a default for all hunts. |
| Sales Navigator extraction | Edges through Deepline for supported search URLs | [Team guidance, Oct 7](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1791398879851599); [actual saved-list failure](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1791399570830949) identifies `edges_salesnavigator_extract_leads_list` and the search-URL/export alternatives. Inspect the live extractor schema before choosing a tool. |
| Profile/employer investigation | HarvestAPI LinkedIn people search when available | [Example, Oct 15](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792072434709789) rejected same-name profiles at the wrong company. |
| First-pass email/phone | ZoomInfo and Apollo through Deepline | [Oct 22 result](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792684566368829) reports both providers and conflicting phones. [Apollo-first request](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1791484827482839) shows that order may be user-selected. |
| Email gap filling | Hunter, LeadMagic, Findymail, LimaData through Deepline | [Oct 22 email results](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792701430998809) distinguish verified, single-source, guessed, and absent emails. |
| Mailbox validation | Hunter and ZeroBounce | [Oct 14 batch](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792011227181849); [Oct 22 invalid-mailbox correction](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792690445020069). A provider identity match does not verify deliverability. |
| Mobile gaps | Deepline phone providers, selected by input/geography and budget | [Provider inventory, Sept 14](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1789406948030449); [Oct 14 expanded attempt](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792033006929329); [Oct 20 blocked providers](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792514439419199). Do not preserve September's Lusha-first order or assume the October credit outage still applies. |
| Batch enrichment alternative | FullEnrich | [Oct 14 batch](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792000992729459) used Apollo for identity/LinkedIn matching, then FullEnrich for email and phone. |
| Existing data and write destinations | Read accessible existing records first; writing requires current task authorization and capability | [Oct 21 workflow discussion](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792594350194839) retains Snowflake reads but stops new Snowflake writes. [Oct 22 report](https://reductoai.slack.com/archives/C0BU4KV1FUP/p1792701430998809) says Salesforce access is read-only. Do not assume write support from the earlier discussion. |

## Direct Apollo connector fallback

Use these only if the tool is actually available; names may carry a connector prefix. These mappings were checked against the connected tool schemas during this revision.

| Need | Tool and constraints |
|---|---|
| Global discovery | `apollo_mixed_people_api_search`: `q_organization_domains_list` or resolved `organization_ids`, `person_titles`, `include_similar_titles`, optional requested `person_locations` / `person_seniorities`, `page`, `per_page`. Current page maximum is 100; overall accessible results are capped at 50,000. Recheck live limits. |
| Local keyword evidence | The generic `q_keywords` field has no documented full-profile OR equivalence in the connected schema. Do not pass the entire keyword list and claim profile-wide matching. Use accessible profile evidence or a documented Deepline capability instead. |
| Saved contacts | `apollo_contacts_search` searches the team's saved account contacts, not the global people index. |
| Person enrichment | `apollo_people_match` or `apollo_people_bulk_match`; bulk supports up to 10 people. Search output may mask names and excludes email/phone; enrich with the returned person ID rather than guessing names. |
| Capability/credit checks | `apollo_users_api_profile` with the flags required by the live enrichment tools. Read waterfall capability before proposing the direct connector's reveal path. Use its mandatory confirmation language and full-scope credit disclosure. |
| Async completion | `apollo_webhook_result_show` must be present before starting phone reveal or waterfall. Save and poll the top-level request ID, following tool backoff and completion rules. |

The Deepline cascade and Apollo's own built-in waterfall are separate routes with separate access and billing. Do not layer both automatically or assume a fee reported for one applies to the other.
