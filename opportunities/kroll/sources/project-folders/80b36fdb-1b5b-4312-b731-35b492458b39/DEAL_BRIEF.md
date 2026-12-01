# Kroll opportunity brief

## December 1, 2026 — completed evaluation-scoping call

Veeral met Vinnie and Ryan for a 30-minute discovery/evaluation-scoping discussion. He wants to partner for data capture into valuation workflows, retains human review, and prioritizes recall, source transparency and broader document coverage. He reported approved funding for the AI transformation initiative and constrained implementation staffing; this does not establish a Reducto-specific budget, amount or purchase approval. [Original call](https://us02-20917.app.gong.io/call?id=6993639069471713893).

Next: Veeral to organize and introduce technical stakeholders; Vinnie/Ryan to provide evaluation best practices and deployment guidance; Vinnie to verify MNDA and implementation-support options. User says Ryan will provide the materials; delivery remains pending. Vinnie's two-to-three-week evaluation was a proposal. No named owner, accepted corpus, numerical thresholds, kickoff/readout date, procurement approval or completed evaluation was established. Preserve private-credit facility/tranche review requirements and the separate firmwide Databricks work-product intelligence opportunity with provenance. No CRM change; November 30 Pipeline classification remains dated CRM evidence.

[Call evaluation](deliverables/2026-12-01-call-evaluation.md) · [Follow-up draft](deliverables/2026-12-01-followup-email.txt) · [Full available transcript](sources/2026-12-01-gong-transcript.md). The existing Gmail draft was read as context; no email or external draft was changed.

## December 1, 2026 — evaluation discussion preparation

**Customer-confirmed re-engagement:** Veeral emailed today asking to discuss what Kroll is trying to do and how it might evaluate Reducto. Vinnie agreed to 4 p.m. Eastern. Invitation acceptances were found; these establish scheduling, not evaluation execution. [Veeral’s message](https://mail.google.com/mail/u/0/#all/1a232f2b33304d27) · [Vinnie’s reply](https://mail.google.com/mail/u/0/#all/1a232fcf502e13a4).

The earlier no-reply/no-meeting statements are historical. The canonical account records a November 30 verified move from Best Case to Pipeline; CRM was not queried today. The November 10 commercial table below is a historical snapshot.

**Proposed call objective:** select one measurable first workflow while retaining the connection between private-credit extraction and the broader Databricks semantic work-product layer. Clarify what changed, current internal approach, target output, evaluation corpus and ground truth, facility/tranche correctness where relevant, provenance, review effort, technical ownership, buying path and a dated readout. These are seller recommendations, not customer commitments. Budget, decision process, procurement/NDA execution, evaluation results and production timing remain unconfirmed.

Refresh coverage: scoped Gmail search since November 9 (eight results, no next page), complete available relevant thread text, and Gong account list since August 21 (only the existing August 21 call returned). No CRM or product-capability refresh. [Preserved email evidence](sources/2026-12-01-eval-reengagement.json).

As of November 10, 2026, Kroll is an open scoping opportunity with two related paths: private-credit document extraction and a broader Databricks semantic work-product layer across advisory service lines. The broadest statement of intent comes directly from Veeral’s September 13 email. Engagement has not yet translated into a documented evaluation plan, budget approval or purchase commitment.

## Current commercial state

| Field | Verified value |
|---|---|
| Opportunity | Kroll + Land |
| Account | Kroll, kroll.com; distinct from KBRA and Bankroll |
| Owner | Vinnie Vaswani |
| Stage | 2. Scope |
| Amount / net new ARR | $50,000 / $50,000 |
| Forecast | Best Case |
| Close date | January 16, 2027; forecast date, not a customer-agreed deadline |
| Latest logged activity | November 10: Called no answer |
| Latest sent email found in Veeral exchange | September 23: request to meet October 12–14 |
| Latest substantive customer reply found | September 13: firmwide semantic work-product vision |
| Latest draft | October 19: incomplete re-engagement note; not sent |
| Next step / next-step date / POC stage | Blank in Salesforce |
| Use case / annual page volume | Blank in Salesforce |

Salesforce and Attio agree on stage, amount, forecast and close date. Salesforce opportunity ID: `006an00000xHFhmAAG`; account ID: `001fn00000ee5iIAAQ`. Attio opportunity ID: `dff10dce-6836-4953-89a3-bf1c3a27f2a1`. See [CRM snapshot](sources/context-snapshot.json).

Salesforce shows one user, zero recorded pages and account type Signed up, with no populated contract terms. These fields do not establish paid deployment or a successful trial. Attio records an annual term and non-PAYG opportunity, which are sales-record attributes rather than an executed contract.

## What Kroll wants to build

**Private capital markets.** Veeral described an existing private-credit valuation platform and work toward private equity. The platform is both client-facing and an internal workhorse for portfolio valuation. Extraction and normalization need source transparency. Lea and Jiawei need facts associated with the correct deal, facility and tranche. A maturity date or SOFR term taken from the wrong facility can look plausible while being unusable for valuation. [August 21 call, 03:00–11:59 and 20:58–26:20](https://us02-20917.app.gong.io/call?id=6873849631352340561)

**Firmwide work-product intelligence.** On September 13, Veeral described a semantic work-product layer in Databricks that structures historical files into facts, assumptions, judgments, calculations and outputs, preserving provenance. Formats include PDF, Excel, PowerPoint and other advisory work product. His intended progression is better agents and professional judgment across engagements, then benchmarks and market intelligence, potentially leading to standalone data products. He explicitly differentiated this from chunk-only RAG. [Veeral’s email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a09c12c8cbbaf4a)

**Atlas opportunity.** Vinnie introduced Atlas in the August 21 follow-up as a workflow layer spanning separation, classification, extraction, calculations and delivery. This is a seller proposal, not a customer selection. Veeral’s later vision creates a reason to explore orchestration, but the correct division between Reducto APIs, Atlas and Kroll-owned Databricks logic remains to be scoped. [Follow-up thread](emails/1a02638d1dc29365.md)

## Current approach and pain

At the August 21 discovery, Kroll was experimenting with an Azure OpenAI endpoint, preprocessing and target schemas per asset class. Extraction was at POC stage. Lea described human-in-the-loop, double-keyed entry augmented by AI, with ongoing monitoring. Kroll had not run large-scale accuracy testing. Straightforward cases were anecdotally reliable, and the team could redirect extraction toward the relevant document section.

The difficult cases require first understanding deal structure, then extracting repeated fields within that structure. Lea described a two-pass workaround. Jiawei gave the example of three facilities in one agreement where only one should be valued. The full deal can require multiple documents, even though the multi-tranche example was contained in a single credit agreement. Kroll values analyst efficiency and reviewability; Lea explicitly did not want to remove people from the process. [Call transcript](sources/gong-transcript.txt)

**Positioning implication:** lead with facility association, traceability and less analyst correction. A generic claim that GPT is inaccurate will miss Lea’s stated concern about handling structures gracefully.

## Stakeholders and relationships

| Person | Established role / involvement | Relationship interpretation |
|---|---|---|
| Veeral Shah — veeral.shah@kroll.com | Leads AI value creation across service lines; Attio title Managing Director, Private Capital Markets; convened customer team; engaged with Adit at dinner | Principal sponsor candidate and strategic contact; budget authority and champion effectiveness unconfirmed |
| Lea Carty — lea.carty@kroll.com | Private-credit platform, data in/out; articulated multi-tranche and review requirements | Key domain evaluator; not confirmed as final approver |
| Jiawei Gu — jiawei.gu@kroll.com | Director, portfolio valuation; represents analyst users; also working on agents | End-user and workflow evaluator |
| Aleks Cianciara | Private-capital-markets software and AI value creation; identified in meeting notes | Technical evaluator; email and decision authority not verified |
| Palak Patel — palak.patel@kroll.com | Listed in August 21 attendance | Role and buying-process involvement unconfirmed |
| Abhishek and Suveka | Veeral referenced them as people who could explain the extraction implementation | Potential technical stakeholders; spelling/full identity and involvement need confirmation |
| Vinnie Vaswani | Account owner and customer follow-up | Commercial coordination |
| Nikhil Kumar | Solutions engineer; technical answers and SE-281 completion | Technical evaluation support |
| Joseph Hartono | Internal preparation and demo pipeline work | Technical preparation support |
| Annabeth Lin | Early qualification, scheduling and introduction | Originating SDR involvement |
| Adit Abraham | Executive relationship after September dinner | Executive sponsor on Reducto side |

Roles are grounded in the [August 21 call](https://us02-20917.app.gong.io/call?id=6873849631352340561), [Granola notes](https://notes.granola.ai/d/8b7e2972-6090-4c78-8d24-0050193f2436), email archive and Attio contact. The September 11 Slack recap says Veeral sat near Adit and Daniel and enjoyed their conversations. [Dinner recap](https://reductoai.slack.com/archives/C061322NXUJ/p1789140566762529)

## Qualification and evidence gaps

| Dimension | What is established | What remains open |
|---|---|---|
| Business problem | Manual document workflows; structure-aware extraction; reuse of advisory knowledge | Quantified analyst effort, error cost and economic return |
| Scale | August 6 intake reported 300k–1M pages; August 19 prep interprets it as annual | Period, service-line allocation, current volume and expansion volume |
| Buyer | Veeral leads broad AI value creation | Budget owner, signer and funding source |
| Decision criteria | Correct facility association, provenance, reviewability | Written acceptance thresholds and representative labeled test set |
| Decision process | Demo completed; edge-case evaluation proposed | Evaluation owner, schedule, selection process and decision meeting |
| Paper process | Adit offered either side’s NDA September 11 | Executed NDA, procurement, security review, DPA and contracting sequence |
| Timing | Lea said no hard deadline August 21 | Business event supporting January 16 forecast |
| Competition | Azure OpenAI plus internal development | Other vendors under evaluation; Rogo/Hebbia/Harvey/Legora were credibility references, not established competitors |
| Champion | Positive sponsor interest and executive access | Evidence of internal selling, access to authority and mobilizing the team |

## Risks and recommended direction

1. **Re-engagement is the immediate gate.** Latest customer reply found is September 13; today’s call was unanswered. A CRM activity date should not be mistaken for a live customer conversation.
2. **Scope needs two workstreams.** Keep a measurable private-credit evaluation alongside an architecture conversation about the broader work-product layer. The firmwide vision is meaningful upside, not a quantified expansion deal.
3. **Evaluation completion is unverified.** Public demo pipelines and a completed SE call ticket do not prove Kroll provided sample documents, accepted results or began production use.
4. **Commercial confidence is limited.** $50,000 and January 16 are forecast fields; no customer-approved price, budget or buying timetable was found.
5. **Historical assumptions need correction.** Parse-only semantic-search prep predates the structured-extraction discovery and explicit September vision. Do not reuse it as the current scope.

Recommended next move: reconnect through Veeral and Adit around his stated work-product vision, confirm whether private credit is still the first implementation, and secure a working session with the domain and technical owners. Use [the action tracker](DEAL_TRACKER.md) to turn that conversation into a dated evaluation.
