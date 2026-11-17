# MTM — exact-label validation follow-through
Retrieved November 17, 2026. One-time review; no customer communication or pipeline change.

## Status and customer commitment
Amanda McAtee supplied three organization-specific MD question lists October 23. Her stated blocker is that MD destination question titles must match exactly despite differing source-form titles. Vinnie promised a response by Monday/Tuesday, Amanda checked in November 2 and November 13, and Vinnie apologized and promised immediate work November 13. The checked Gmail thread ends there; a domain search after November 13 returned only that day's check-in and acknowledgment, with no further pages. Public Slack search after November 13 found no validation/delivery resolution. Teams content was not accessible through the available tools.

## Verified implementation versus exact destination list
Read the 180-row mapping CSV and live Studio pipeline `k97a06fbw3wncc7pem4d1325vh8j4kkz`. Pipeline name: MTM Applications - Org-Routed MD Labels (Access / RIPTA / MTS); v3; not deployed; last updated November 13, 2026. Its live schema confirms the mapping labels below. Organization correspondence is the builder's Access/RIPTA/MTS interpretation of Org 1/2/3, not independently customer-confirmed.

| Customer destination | Implemented mapping | Issue |
|---|---|---|
| Org 1: Email Address | Email | Exact label mismatch |
| Org 1: Home Phone Extension: | Home Phone Extension | Trailing punctuation omitted |
| Org 1: Preferred Spoken Language: | Preferred Spoken Language | Trailing punctuation omitted |
| Org 1: Address 1 / Address 2 | Home Address - Street / Home Address - Apt Number | Renamed destinations require explicit mapping |
| Org 2: First Name / Last Name | Name, one applicant_name field | Required split destinations not directly represented |
| Org 2: Is this a recertification? | Recertification | Exact label mismatch |
| Org 2: If Recertification: ID Number | RIde ID # | Exact label mismatch |
| Org 2: Email Address | Email | Exact label mismatch |
| Org 3: If Recertification: Expiration Date | Recertification Exp. Date | Exact label mismatch |
| Org 3: 5. Do you have a 20 digit PRONTO card number? | I do not have a PRONTO Card, Checked/Not checked | Different polarity and response encoding; needs explicit conversion and testing |
| Org 3: Pronto Card | 5. 20-digit PRONTO Card Number | Exact label mismatch |

These examples are a targeted audit, not an exhaustive field reconciliation. Do not claim the mapping meets Amanda's exact-label requirement. Label descriptions in a schema are not proof that downstream MD integration renames or splits fields correctly.

## What completion does and does not establish
Devin reported all nine jobs completed and routed to only their respective organization section, but only Tests 1, 6 and 8 were spot-checked against scans. Devin explicitly said Amanda's exact lists were absent from the build prompt and labels were inferred. Job completion is not proof of extraction or MD mapping acceptance.
The available get_pipeline tool returns configurations, not prior job outputs. No patient records or extracted identifier/health values were fetched, copied, or published. Full nine-output/scanned-document validation remains unperformed in this review.

## Actionable next step
Use Amanda's actual October 23 lists as the authoritative destination contract. Produce a reconciliation row for every answer field with organization, section, exact destination label (including punctuation), schema key, type, any split/conversion, and ambiguity. Distinguish headings/options/boilerplate from answers. Specifically resolve RIPTA first/last-name splitting and the reversed PRONTO possession question. Preserve source evidence and the distinction between blank, unreadable and explicit No. Validate every one of the nine outputs against original documents inside the authorized environment before stating completion.
Do not send the existing share link until access scope, sensitive-data handling and expiration are verified. Devin described it as one week from November 13; exact expiration and live access were not checked. Do not renew or expand access automatically.

## Routing gap
No MTM match in current migration/accounts.json, migration/project-registry.json, root README, GitHub MTM search, or native Project/Library MTM search. This evidence is temporarily in the established shared prospecting archive, not filed under another customer. Route to a verified MTM project once identified; do not conflate MTM with MTN.

## Sources
- [Amanda's exact lists, October 23](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a16a26149d4d2ce)
- [Latest Vinnie acknowledgment, November 13](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1d6684cc913bb1); actual conversation ID 1a01762e18312e2e.
- [Builder completion and caveats](https://reductoai.slack.com/archives/C08U6KF4AGM/p1794599698320209?thread_ts=1791213359.421729&cid=C08U6KF4AGM); full thread read, no further pages.
- Mapping attachment: mtm_md_field_mapping.csv, Slack file F0CH5TDGEBZ, created November 13 14:54 ET, directly read.
- Live Studio pipeline config retrieved through Reducto MCP; no changes made.
