# Dodge Construction Opportunity Brief and Deal Tracker

Dodge Construction Network is evaluating Reducto as an alternative to LandingAI for parsing construction PDFs and extracting attributes. The strongest opportunity is to improve confidence for individual extracted values so Dodge can reduce human review while controlling errors and total operating cost. Two production systems already depend on LandingAI, so a switch needs credible technical and financial evidence. [October 14 discovery](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

Vinnie’s immediate objective is to leave the October 20 kickoff with a configured, measurable evaluation using Dodge’s own documents and existing test infrastructure. This project is dedicated exclusively to the Dodge Construction opportunity. Context current as of October 14, 2026, Eastern Time.

# Opportunity snapshot

| Field | Current position |
| --- | --- |
| Account | [Dodge Construction Network](https://app.attio.com/reducto/custom/accounts/record/d62ba55f-3759-433c-8414-8ae52ff57594), construction.com |
| Opportunity | [Dodge Construction](https://app.attio.com/reducto/custom/opportunities/record/617bfcab-3780-4dc0-bb5b-c5d2ca5c66ac) |
| Deal owner | Vinnie Vaswani |
| Account owner and SDR | James Gashi |
| CRM stage | 0. Meeting Set |
| Working assessment | Discovery completed October 14; technical evaluation kickoff scheduled. Evaluation results are still pending. |
| CRM forecast category | Pipeline |
| Opportunity origin | Outbound, SDR Outreach through LinkedIn; opportunity created October 7, 2026 |
| Primary contact | Sujit Kumar |
| Next meeting | Tuesday, October 20, 2026, 9:00–9:45 a.m. Eastern / 6:30–7:15 p.m. India |
| Processing volume | Approximately 500,000 pages/month, reported by Sujit; approximately 6 million/year if sustained |
| Commercial status | Pricing discussion and volume discount pending; budget, buying date and purchase commitment remain open |
| CRM amount fields | Incremental and baseline ARR show $0 placeholders; these do not establish deal value |
| Contract term field | Annual in CRM; customer commitment to this term is unconfirmed |

The CRM stage and observed progress differ. Preserve the official stage until a CRM update is authorized, while tracking the completed discovery and planned evaluation here. [Opportunity record](https://app.attio.com/reducto/custom/opportunities/record/617bfcab-3780-4dc0-bb5b-c5d2ca5c66ac), [account record](https://app.attio.com/reducto/custom/accounts/record/d62ba55f-3759-433c-8414-8ae52ff57594), [call at 21:09 and 32:30](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd), [kickoff invitation and Ryan acceptance]([query-bearing URL omitted]

# Customer workflow and business problem

Dodge processes project-related PDFs, including searchable files and scans. LandingAI parses the pages into Markdown, then Dodge extracts attributes. Relevant content includes hierarchical tables, room and building layouts, handwriting and signatures. Sujit said two systems using LandingAI are deployed in production. [Call at 6:00, 9:39 and 32:24](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

Sujit estimates extraction accuracy at 80–85%, varying with the sample. He identified prompt deviations and difficulty preserving parent, child and subchild relationships when hierarchical tables are parsed incorrectly. This is a customer estimate with an undefined scoring method, rather than a measured baseline for the Reducto evaluation. [Call at 6:31 and 11:37](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

Dodge already has a custom confidence model and a human review routing workflow. Its missing input is reliable confidence for the exact extracted value or phrase, rather than confidence attached only to the parsed region or bounding box. Satyavrat’s example was confidence in the extracted page-title phrase. The evaluation must establish whether those scores help distinguish correct values from incorrect values before sending work to reviewers. [Call at 22:54–27:00](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

The business case combines processing cost, review effort and error control. Dodge would consider slightly higher processing spend for better results; Satyavrat said lower API costs would not help if the change required five additional people. This was an example of the tradeoff, not a staffing plan. Sujit described improvement as somewhat urgent, but did not agree to a year-end purchase deadline. [Call at 22:54–25:03 and 32:21–33:29](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

# Account context

Dodge sells commercial construction project data, market intelligence and analytics to contractors, building product manufacturers, suppliers, architects and other industry participants. Its portfolio includes Dodge One, The Blue Book, Sweets, IMS and Principia. This makes document-derived information relevant to its core products, beyond an internal administrative workflow. [Company overview](https://www.construction.com/about/)

Dodge’s website reports more than 700,000 projects tracked annually, over 10 million archived plans and specifications, and more than 400 content acquisition specialists. These are company-wide figures; they do not define the volume or team size in this opportunity. [Company website](https://www.construction.com/)

**Sales hypothesis:** more dependable extraction and review decisions could improve the economics and freshness of Dodge’s information products. Validate which product and operational teams the two production systems support, what happens when an extracted attribute is wrong, and which customer outcomes improve when review effort falls.

# Stakeholders and decision path

| Person or group | Observed role | What to establish next |
| --- | --- | --- |
| Sujit Kumar, sujit.kumar@construction.com | CRM primary contact and technical evaluator; will run comparisons and take results to his CTO and other stakeholders | Formal title, influence, success criteria, and willingness to sponsor the internal recommendation |
| Satyavrat Bondre, satyavrat.bondre@construction.com | Technical evaluator who articulated confidence, review economics, pricing stability and model continuity requirements | Formal title, ownership of the confidence workflow and access to review-cost data |
| CTO and other senior stakeholders | Sujit identified them as the next audience for evaluation results | Names, decision authority, budget ownership and required evidence |
| Human content reviewers and operations lead | Users of the review workflow described on the call | Review rate, time per review, exception process and acceptable error risk |
| Security and procurement | Security constraints affect external collaboration; procurement process remains to be mapped | Approved document-sharing channel, vendor review, contract steps and incumbent commitments |
| Vinnie Vaswani | CRM deal owner | Own evaluation agreement, business case, commercial follow-up and executive access |
| James Gashi | Account owner and SDR; sourced the meeting | Preserve source history and help with stakeholder coordination |
| Ryan Clymer | Invited to the October 20 evaluation kickoff and accepted | Confirm technical responsibilities and readiness for the session |

Sujit is a potential champion, with internal advocacy and influence still to be demonstrated. Formal customer titles were absent from the call and retrieved CRM contacts. [Discovery](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd), [CRM opportunity](https://app.attio.com/reducto/custom/opportunities/record/617bfcab-3780-4dc0-bb5b-c5d2ca5c66ac), [kickoff invitation]([query-bearing URL omitted]

Dodge’s public leadership page lists **Srini Varadarajan as CTO** and **Dean Van Hollebeke as SVP Content Operations**. They are potential people to map; their participation in this purchase has not been established. [Leadership listing](https://www.construction.com/about/)

The decision path described so far is technical comparison → Sujit presents results to CTO and stakeholders → further business and pricing discussion. Budget authority, procurement sequence, contractual obligations to LandingAI and the final approver need confirmation. [Call at 32:30–33:36](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

# Evaluation plan

The October 20 session should configure and validate Reducto schemas with technical support before issuing scoped trial credits. Dodge can then run the comparison through its existing evaluation pipeline. Preserve the guided setup requirement and explain its purpose: a trustworthy comparison of extraction performance on their documents. [Call at 29:46–32:21](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

## Proposed kickoff outcomes

1. Receive representative Dodge documents and the hardest known failures, including hierarchical tables and scanned pages.

2. Confirm the exact attributes, expected outputs and scoring method against labeled ground truth.

3. Show an actual API response for confidence attached to extracted values and for word-level bounding boxes. Confirm whether token, word and character granularity differ and which Dodge requires.

4. Configure the schemas together; agree the model version, page count, test window, credit amount and support owner.

5. Set a results review date and identify the evidence Sujit needs for the CTO discussion.

These are proposed evaluation terms for agreement at kickoff.

## Proposed scorecard

| Dimension | Measurement | Current baseline or open decision |
| --- | --- | --- |
| Extraction correctness | Score important attributes against the same ground truth; report results by document type | Customer estimate of 80–85%; define metric and weighting |
| Hierarchical tables | Check whether each extracted item retains its correct parent and child relationships | Known incumbent failure mode; collect examples |
| Confidence usefulness | At agreed thresholds, measure incorrect values among automatically accepted values and the share routed for review | Dodge has its own confidence model; baseline and thresholds needed |
| Review effort | Measure reviewer minutes and review share using clearly defined page or field denominators | Current review workload and labor cost needed |
| Bounding boxes | Inspect source coordinates for exact requested values and words | Seller assurance given; requested output still needs demonstration |
| Latency | Compare median and tail latency at matched document types and load | Satyavrat reports Reducto feels faster; no measured comparison yet |
| Total operating cost | Compare API, review, retry and migration costs over the same volume | Incumbent dollar cost and discounted Reducto proposal needed |

Agree numerical pass criteria with Dodge before the scored run. General benchmark performance and demo confidence scores do not establish accuracy or confidence calibration on Dodge’s data.

# Commercial context and business case

Sujit’s cost baseline is three LandingAI credits to parse plus one credit to extract per page under a negotiated enterprise plan. Neither customer participant supplied the dollar cost per credit. A separate recollection of approximately 500,000 credits per quarter was tentative and should be reconciled with the reported 500,000 pages per month before comparing vendors. [Call at 21:39–22:26](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

Vinnie stated that extraction starts at **$0.02 per page** and that volume pricing needs finance review. At 500,000 pages/month, that stated starting rate implies **$10,000/month or $120,000/year** for the priced extraction component, before discounts or any additional charges. This is a planning calculation, not a quote, forecast ARR, approved budget or confirmed total workflow price. Confirm whether parsing and every required feature are included in the final proposal. [Call at 20:40–21:39](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

Compare vendors using the same scope: monthly API cost + reviewer hours × loaded hourly cost + retry and reprocessing costs + migration costs allocated over an agreed period. Each $0.001/page difference equals about $500/month at the reported volume. Review savings should be calculated from observed changes, rather than inferred from the headline accuracy percentage.

Satyavrat requested predictable future pricing and assurance that the model will remain available. Three years was an illustrative duration, not a term commitment. Vinnie discussed historical price reductions and offered a roadmap conversation; a pricing guarantee or model-support commitment was not agreed. Obtain written commercial terms, versioning and deprecation guidance before treating these concerns as resolved. [Call at 27:12–29:45](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

# Actions and next meeting

The kickoff is scheduled for **October 20, 2026, 9:00–9:45 a.m. Eastern**, with Sujit, Satyavrat, Vinnie and Ryan on the invitation. Ryan’s acceptance is recorded. External attendance acceptance is not established by that message. [Kickoff invitation]([query-bearing URL omitted]

| Action | Owner | Status and timing |
| --- | --- | --- |
| Send kickoff invitation | Vinnie | Done; invitation and Ryan’s acceptance verified |
| Send examples of the hardest documents | Sujit | Open; requested on October 14; target before kickoff |
| Check volume pricing with finance | Vinnie | Open call commitment; target before commercial proposal |
| Send the extraction benchmark shown on the call | Vinnie | Open call commitment; delivery not verified |
| Prepare schema setup and demonstrate exact confidence and bounding-box output | Vinnie with technical support | Proposed preparation before October 20; confirm Ryan’s ownership |
| Agree test scope, credits, metrics, thresholds and results review date | Vinnie, Sujit, Satyavrat and technical support | To agree at kickoff |
| Collect current review effort, incumbent dollar cost and migration constraints | Vinnie with Dodge evaluators | Proposed discovery during evaluation |
| Map CTO review and procurement requirements | Vinnie with Sujit | Proposed before final evaluation readout |

Use email and an approved document-sharing method. Sujit said external shared Slack and Teams channels had been blocked for security reasons; WhatsApp was merely suggested by the seller and was not approved. [Call at 34:49–35:46](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

A focused kickoff agenda is: confirm the workflow and business goal, validate required API outputs, configure representative schemas, then agree the scored test and decision process.

# Risks and qualification gaps

| Risk or gap | Implication | Next step |
| --- | --- | --- |
| Required confidence granularity remains unproven | A strong parser may still fail Dodge’s main review requirement | Demonstrate exact field and phrase output; test whether scores identify errors |
| Undefined baseline and success criteria | Headline accuracy comparisons can be misleading | Agree ground truth, critical attributes and review/error thresholds |
| Business case lacks review-cost and incumbent-price inputs | API price alone cannot justify switching | Quantify total workflow cost with operations |
| Two existing production integrations | Migration and operational risk can favor staying with LandingAI | Map interfaces, output compatibility, rollout and rollback needs |
| Buyer access is limited to technical evaluators | Positive tests may not lead to budget approval | Secure a sponsor and a defined CTO and business review |
| Pricing stability and model continuity are open | Procurement may stall despite technical success | Obtain supportable contract and product commitments |
| CRM remains at Meeting Set | Pipeline reporting lags observed activity | Review stage after evaluation entry criteria and next steps are agreed |
| Urgency lacks a dated business consequence | “Somewhat urgent” is insufficient for a reliable close date | Ask what changes if no switch happens, and by when |

The incumbent is working well enough to remain in production. Dodge is exploring improvement, so the comparison must justify the effort and risk of a change. [Discovery](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd)

# Activity history and supporting resources

| Date | Event | Deal significance |
| --- | --- | --- |
| October 7, 2026 | Opportunity created; October 14 meeting invited | Outbound LinkedIn source recorded in CRM |
| October 9, 2026 | James’s weekly readout described the Dodge outreach | A tip about a LandingAI price increase prompted the pitch; this is internal sourcing context, not a customer-confirmed price change |
| October 13, 2026 | Six draft demo pipelines reported complete in internal Slack | Reusable public-document examples; not Dodge evaluation results |
| October 14, 2026 | Discovery and demo with Sujit and Satyavrat | Confirmed workflow, incumbent, reported volume, confidence requirement and next step |
| October 14, 2026 | Evaluation kickoff invitation and Ryan acceptance | October 20 session scheduled |

[CRM opportunity](https://app.attio.com/reducto/custom/opportunities/record/617bfcab-3780-4dc0-bb5b-c5d2ca5c66ac), [James’s readout]([query-bearing URL omitted] [demo preparation thread](https://reductoai.slack.com/archives/C08U6KF4AGM/p1791928149003189), [discovery](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd), [kickoff invitation]([query-bearing URL omitted]

## Prepared demo pipelines

Internal Slack reports that these six drafts ran on public documents with bounding boxes enabled. Their output has not been independently revalidated here. The posted share links were described as lasting one week from October 13, so refresh them if needed for the October 20 session. Use these examples to support the conversation; score the opportunity on Dodge’s own documents.

| Pipeline | Demo purpose | Reported Studio result |
| --- | --- | --- |
| Drawing Schedule Intelligence | Equipment and product schedule attributes | [Drawing schedules](https://studio.reducto.ai/share/md7f0ytggsdhpmavt8kv5daf6d8g72n1) |
| Specification Book Intelligence | Specified products, manufacturers and alternatives | [Specification book](https://studio.reducto.ai/share/md7d1avk73e4wwrnsmy4n37cwx8g7ksy) |
| Addenda and Revision Intelligence | Explicit revisions and changed requirements | [Addenda](https://studio.reducto.ai/share/md7erdsa82qvn046d6cyjdgmhh8g60n5) |
| Capital Planning Intelligence | Proposed projects, budgets and fiscal allocations | [Capital planning](https://studio.reducto.ai/share/md7c9hgt83tjm15rxq6vfrvm6h8g6071) |
| Procurement Opportunity Intelligence | Solicitation requirements, contacts and deadlines | [Procurement](https://studio.reducto.ai/share/md7a39ragxng4xcp642zk0sep98g6a2s) |
| Bid and Award Intelligence | Bidders, corrected amounts and explicit awards | [Bids and awards](https://studio.reducto.ai/share/md70vbm79zthf40rexhp4ze3v58g7qv2) |

[Internal completion report](https://reductoai.slack.com/archives/C08U6KF4AGM/p1791928149003189)

# Sources and update practice

**Primary deal evidence:** the [October 14 Circleback transcript](https://circleback.ai/meetings/E42HhPSmXnYy2kS0ydspd), [Attio opportunity](https://app.attio.com/reducto/custom/opportunities/record/617bfcab-3780-4dc0-bb5b-c5d2ca5c66ac), [Attio account](https://app.attio.com/reducto/custom/accounts/record/d62ba55f-3759-433c-8414-8ae52ff57594), [kickoff correspondence]([query-bearing URL omitted] and [outbound sourcing email]([query-bearing URL omitted] Supporting Granola notes [[2]](https://notes.granola.ai/d/537313d0-ec14-4bcd-88f7-7fb6f56b01ab) cover the same call and are not a second customer conversation. Where the note summary differs, use the direct transcript; Sujit explicitly reported 500,000 pages/month at 21:09.

**Gong access:** after the user reconnected Gong on October 14, 2026, both entity search and the account-insight query failed with “Unknown tool” at the connector layer. No Dodge recordings or insights were retrieved in the retry. Earlier attempts returned feature-not-enabled for entity search, no activity under both account names, and account-not-found for the Attio ID. The latest retry did not search account activity, so it cannot establish whether Dodge recordings are available.

Keep this brief as the opportunity context for this Dodge-only project. As new calls, correspondence and evaluation results arrive, update the snapshot, actions, stakeholders, metrics, risks and activity history with dated source links. Preserve the distinction between customer statements, seller claims, measured results and proposed terms. Refresh stale source states before relying on them for a decision.
