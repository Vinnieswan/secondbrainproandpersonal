# Hexaware opportunity memory

Last refreshed: **2026-12-01 (America/New_York)**
Last substantive review: **2026-12-01** — full November 30 transcript and November 23 SENT roadmap/support reply verified for executive preparation.
Last source check: **2026-12-01 Eastern / December 2 UTC** — targeted Gmail/Slack refresh and complete November 30 Granola transcript; see dated evidence for coverage and limits.
Opportunity owner: **Vinnie Vaswani**  
Purpose: durable operating context for the Reducto × Hexaware opportunity.

## December 1, 2026 — CEO brief audience, roles and internal-platform scope corrected

Vinnie corrected the prior executive brief: Adit needs stakeholder context; peripheral participants should be omitted; DocAI is Hexaware’s internal platform. Rewrote the [brief](outputs/2026-12-02-adit-jith-brief.md) with Jith’s verified CTO title and commercial role, Santhosh’s deal role as technical evaluation lead, and Harshit’s role as hands-on evaluator/integration developer. These deal-role descriptions do not claim independently verified corporate job titles for Santhosh or Harshit. Removed Deepika from the executive brief as requested.

Moved **Desired outcome** directly below **Objective**, at Vinnie’s explicit request. The initial agreement discussion now focuses on internal DocAI and no longer treats client deployments as an established scope or asks the CEO to select a customer-deployment model.

Primary evidence rechecked in the full November 30 transcript: 10:36:14 describes DocAI as the platform for business services/internal applications; 10:39:10–10:39:31 describes the locally hosted loan-specific prototype and future integration with the actual platform. Separately, 10:45:09 identifies the banking email-to-ticket ask as coming from a customer; 10:58:59 discusses SaaS capacity when proposing solutions to customers; 11:07:16 discusses connectors for future customer work. These establish customer-use discussions, **not a confirmed plan to deploy DocAI in external customer environments**. Previous “deploy across customer environments” phrasing was an unsupported inference and is withdrawn. No external messages or source-system changes.


## December 1, 2026 — Latest executive and commercial context

Prepared a revised [executive brief](outputs/2026-12-02-adit-jith-brief.md) for December 2, 3:30–4:15 p.m. Las Vegas at the Palazzo. Focus: strengthen executive partnership, explain product direction through Hexaware’s DocAI priorities, and seek Jith’s sponsorship plus named commercial/procurement owners and a dated decision plan. User explicitly says Jith already has team accomplishments and pipelines are unnecessary for this meeting.

**New primary-source reconciliation:** Full November 30 transcript verifies customer-reported ~90% extraction, ~85% on 91 rules and ~80% on expanded ~300 rules; 81.3% was a displayed test example. Santhosh says current Hexaware requirements are met and Jith owns the commercial decision before finance/procurement engage. This supersedes the earlier brief’s “no scored pass” / another initial scorecard framing, without establishing Jith approval, independent benchmark acceptance or production readiness. Monthly/peak page volumes, commercial terms and signature remain open. December 23 is seller-proposed and difficult per Santhosh; potential mid-January slip is explicit.

**Sent status corrected:** Live Gmail verifies Vinnie’s November 23 reply (1a209b855dce5a11) was SENT, including mid-January 2027 GA, maintained Python SDK and broader-region/Europe targets plus support/SLA statements. This supersedes earlier draft-only/no-send-verified status for that reply. These are seller representations, not independently approved release/deployment/contract entitlements. December 1 engineering report says v2 is available for beta testing, with v2 Python SDK support still next; do not conflate existing Python access with v2 parity.

Preserved [complete available November 30 meeting transcript](transcripts/meetings/granola/2026-11-30-testing-review-full.md), [source reconciliation and preparation notes](sources/2026-12-01-executive-brief-evidence.md), [relevant email bodies](sources/email/2026-12-01-executive-brief-primary-messages.json), [internal product reports](sources/slack/2026-12-01-executive-brief-product-context.json) and the supplied working-style guide. No external messages, document edits, CRM, calendar or billing changes. Brief and questions are proposed executive guidance, not customer commitments.


## Executive snapshot

**October 30 update:** Harshit requested hands-on end-to-end and results-navigation guidance after attempted testing. The November 2, 10:00–10:45 a.m. Eastern calendar hold is verified; customer RSVP is unknown. An unsent reply with API/Python, validation and production-gap agenda is saved. Technical acceptance and production readiness remain unverified. [Source](sources/email/2026-10-30-harshit-walkthrough-request.md).

**October 21 completed-call assessment:** Hexaware tested five packages in a duplicate workflow. Harshit says extraction meets their standards and is slightly better than their prior approach, but rule outcomes fall short of ground truth and identical inputs produce inconsistent results across runs. CSV export does not give the usable rule-status report they need. Santhosh explicitly expected engineering guidance, indicating an agenda mismatch. Ryan is the new SE point of contact; Josh remains available. Abhi's later internal transcript confirms he missed the morning call. These are qualitative customer observations, not a scored accuracy pass. Source: [customer call, 2026-10-21 09:05 Eastern](https://notes.granola.ai/d/d2bcfc10-2503-49bf-a8b8-b7aa774f1817).

**Technical follow-through:** Reducto will inspect the five packages already in Hexaware's Atlas instance; emailing customer files is blocked. Santhosh/Harshit will attempt to share expected per-rule outcomes through an approved channel; receipt remains unverified. Ground truth covers these five, not the broader 50–60-package set. In the October 21, 15:00 Eastern internal sync, Abhi plans to review the rules and rebuild via the API; Ryan will obtain instance documents; Vinnie forwards rules during the call. Missing rule-reference files after cross-org sharing is a concrete diagnostic lead. Abhi explains files are intentionally excluded to protect org data. Excessive agent context and workflow design are additional hypotheses, not proven causes. The October 27 email now reports the API rebuild and shares definitions (below); no completed rule-quality fix or repeated-run validation is established. Source: [internal sync](https://notes.granola.ai/d/a2975463-b7fe-4a02-8a24-64149041a551).

**API status, updated October 28:** Abhi’s October 27, 22:39 Eastern email (`1a18061127d8caff`) says a Python SDK has been added, sends setup instructions and a secure installation handoff, and shares a ZIP link to the demonstrated Mortgage Loan Lending workflow rebuilt via the Atlas API in both Python and TypeScript. This supersedes his October 26 no-Python-SDK statement and pending tailored-code delivery. Code contents and customer download/installation are unverified. Abhi reports analytics showing workflow attempts earlier October 27; this is internally reported telemetry, not inspected logs or customer-confirmed success. Harshit’s October 26 upload-host/Bun restrictions (`1a177a7363742643`) remain unresolved in customer evidence. Abhi’s direct-document-URL and Node.js 22+/npm/pnpm/Yarn alternatives (`1a1783286bc27470`) still require customer validation. No measured rule-accuracy/repeatability pass, reporting fix, formal evaluation start, GA/EU availability or production readiness established. Credential material remains only in the original email.

**Commercial progress and limits:** Santhosh proposes roughly three weeks for evaluation and says Jith/procurement discussions can be initiated, explicitly declining to assure a December contract. A successful live demonstration to Jith remains necessary before financial interest. No agreed evaluation dates, procurement start, budget or paid commitment is established. Q4 revenue remains unqualified; internal-use versus COE/white-label scope remains unresolved.

**Earlier context (superseded where October 21 evidence applies):**

**October 13 completed-call assessment:** Hexaware is progressing toward a broader Atlas/DocAI white-label relationship, while a near-term paid purchase remains unqualified. The customer confirms workflow access and hands-on attempts, proposes a four-week evaluation against five packets and 91 active rules with a 90% target, and wants SDK/API integration plus training to create reusable workflows for client engagements. Formal evaluation has not been shown to start, and no measured pass, budget, committed usage, commercial terms or signature date is established. Source: [October 13 customer call](https://notes.granola.ai/d/5d0b0df4-1e9b-4731-8d49-94a1d3deab42).

The central commercial ambiguity is **what “internal use” means**. Santhosh agrees that mortgage validation and workflow-building are separate tracks and affirms Vinnie's reference to **100,000 documents/month for internal use**. He then explains COE customization/demos for customer visits and defers pricing to JIT after the POC. This is stronger evidence than no internal-use discussion, but does not establish a funded recurring production workload or a purchase commitment. Preserve the earlier 10,000-document/month customer scenario and 2,000-document internal estimate separately; the units, cadence and mapping are unresolved.

In the **October 13, 12:00 Eastern internal debrief**, Vinnie and Josh agree that the existing engagement should come out of the Q4 revenue forecast and be flagged to Melanie/Elliot as a potential partnership. They view a funded internal-use agreement as a possible Q4 route if qualified in parallel. This is an internal assessment and proposed action, not a completed forecast/CRM change or customer rejection. Vinnie proposes Melanie join the next customer call to establish commitments and resource boundaries. Source: [Vinnie/Josh debrief](https://notes.granola.ai/d/21bd45ab-03d8-4f4c-a85f-51b2fe0be25c).

The follow-up is now **scheduled for Wednesday, 2026-10-21 at 09:05–09:50 Eastern / 06:05–06:50 Pacific / 18:35–19:20 India**, per Attio meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2` retrieved October 19. Santhosh requested Wednesday in his **October 19, 01:46 Eastern email**, confirming that missing Workflow SDK documentation has prevented testing in their application. He also requests the previous meeting's minutes and confirmation of Atlas GA for Europe. This supersedes the October 19 hold and the prior absence-of-delivery-email uncertainty. Revised-date acceptances are verified for Ryan, Abhi and Josh; customer/Melanie availability remains unverified. Vinnie sent the SDK/API delay explanation, commercial clarification questions and October 13 minutes on October 19 at 15:25 Eastern directly to Santhosh and at 16:13 Eastern in the customer thread. No SDK/MCP documentation delivery, confirmed EU GA date or customer reply is established by the October 20 check.

The mutual NDA is executed. DocuSign's **2026-10-08, 18:45 Eastern** completion notice confirms all-party execution of the **trial agreement**, not a paid production agreement. Final terms, trial dates, credits/seats and the relationship to the older voided envelope remain uninspected. The older **2026-09-11** POC and **2026-09-24** signature targets elapsed.

The technical anchor remains mixed 300–600-page mortgage/loan bundles: classification/splitting, extraction, citations/confidence, cross-document business rules and human review. Hexaware's incumbent approach combines custom classification, Azure Document Intelligence, Azure OpenAI and AWS Lambda/queues. Atlas SDK/API execution, report usability, enterprise controls and deployment readiness now need explicit validation alongside accuracy.

## Current state

### October 29 evening — proposed re-engagement text

The [unsent text draft](outputs/2026-10-29-santhosh-reengagement-text.md) proposes a 20-minute November 3 review with Santhosh, Harshit and Abhi, without requiring testing to be finished first. No text was sent and no appointment is established. The [source email recheck](sources/email/2026-10-29-atlas-thread-recheck.md) returns the same seven messages through October 28, now preserved with all 14 available plain-text/HTML bodies and access/download links redacted. Abhi reports the rebuild and Python SDK handoff; installation, successful execution, rule correctness, repeatability and customer acceptance remain unverified. No later reply appears in this returned thread; this is not an account-wide activity search. The earlier plain-text archive remains unchanged.

### Current state as of 2026-10-28

- **Python SDK and rebuilt workflow shared, October 27 at 22:39 Eastern:** Abhi sends Python SDK setup instructions and secure installation handoff, and a ZIP link with Mortgage Loan Lending workflow definitions in Python and TypeScript, saying he rebuilt the demo via the Atlas API (Gmail `1a18061127d8caff`). Supersedes October 26 no-Python-SDK/pending-code status. Contents, customer receipt/download and successful installation/execution remain unverified; no credential or download links retained.
- **Workflow attempts internally reported, October 27:** In the same email, Abhi reports seeing workflow attempts in analytics earlier that day. Logs were not inspected and the customer has not confirmed success. This does not resolve upload/installation blockers, rule correctness, repeatability or report usability, or establish formal evaluation activation.
- **Follow-up sent October 28, verified October 29:** Vinnie’s revised follow-up `1a1831bdd90a71c3` was sent October 28 at 11:23 Eastern, asking Hexaware to test the Python workflow against expected rule outcomes and reconnect Friday October 30 or Tuesday November 3. This supersedes draft-only status for the follow-up; no disposition inferred for the older draft itself. Seller confidence in reliable approve/decline outcomes is unverified and does not establish measured rule accuracy or autonomous credit-decision scope. No customer reply or meeting found before November 12 00:00 UTC. Full email context is preserved in [October 22–28 thread](sources/email/2026-10-28-atlas-feedback-thread.md).

- **Customer-confirmed setup restrictions, October 26:** Harshit reports Hexaware network blocks Atlas upload host `*.r2.cloudflarestorage.com` and Bun installation; network-team allowlist review underway. He requests supported upload alternatives and Python workflow creation (Gmail `1a177a7363742643`, 05:59 Eastern). This confirms setup engagement, not completed installation, a successful run or formal evaluation activation.
- **Engineering reply, October 26 (Python/code status superseded October 27):** Abhi offers direct document URLs from storage instead of the Atlas upload step, with direct-download access lasting throughout processing; customer-approved storage/privacy path must be confirmed. Bun is optional; Node.js 22+ with npm/pnpm/Yarn is supported using existing documented configuration. At that time he says authoring requires TypeScript, no Python SDK exists, and Python can invoke published workflows through HTTP; he promises Python-authoring follow-up and tailored code (`1a1783286bc27470`, 08:32 Eastern). The October 27 email supplies the newer SDK/code status; customer-confirmed workaround success remains open.
- **October 25 testing follow-up now SENT:** Gmail `1a175ededb17d8dc`, 21:58 Eastern, to Abhi with Santhosh/Harshit/Deepika/Ryan copied. Vinnie reports encouraging Abhi testing, promises results/code and proposes a hands-on session after their review, later in the following week (October 26–November 1; exact date unagreed). Supersedes prior copy-review-only status. Internal testing claim remains unverified by scores/artifacts; no repeatability pass or customer validation. No future customer hold found through November 9.

- **Follow-up sent October 22, 00:00 Eastern:** Gmail `1a161c455d302167`, thread `1a161c2f5b11ff2a`, SENT verified. To Santhosh/Harshit/Deepika, CC Abhi/Ryan. Supersedes October 21 draft `r6477890736056062203` / message `1a161c2f5b11ff2a` as delivery evidence. Vinnie says he met Abhi, describes completed headless workflow creation, promises API handoff and commits to five-package investigation, expected-outcome comparison, repeat runs and hands-on guidance. No customer receipt/acceptance inferred.
- **API beta onboarding sent October 22, 02:59 Eastern:** Abhi reply `1a16268a7b74c1d0` provides documentation/setup, TypeScript SDK/private NPM, examples, results browser and authentication instructions. Existing Reducto login with Hexaware organization is instructed; customer access success is unverified. Time-limited credential handoff remains in the original email; no credential links/tokens stored here. No Python SDK support, EU GA, production readiness or resolved reporting defect inferred.
- **October 22 verification:** No customer reply or expected rule-outcome delivery found. Attio October 21 recording `da1b5069-65ae-4dca-9c4a-85a1215cc3c1` failed transcription; full Granola transcript `d2bcfc10-2503-49bf-a8b8-b7aa774f1817` supplies primary call coverage, deduplicated as the same event. No future customer meeting found through November 5.

The October 21 customer assessment, October 26 setup restrictions and October 27 engineering delivery above are the current state. Python SDK/code delivery supersedes earlier capability and pending-delivery statements; successful execution and measured validation remain unverified.

### Prior confirmed state as of 2026-10-20

- **Customer-thread follow-up verified October 20:** Vinnie sent the same SDK/API explanation, purchase-path questions and October 13 minutes in the customer thread on October 19 at **16:13 Eastern**, to Santhosh with Deepika, Harshit, Josh and Abhi copied (Gmail `1a155cbe8573af9c`, thread `1a152b2c835dbace`). The separate direct email `1a155a09fdb8dda0` was sent at **15:25 Eastern**. Both SENT messages read; treat as one substantive update, not two customer developments. Minutes-sharing action is complete; customer receipt/acceptance and SDK/MCP documentation delivery remain unverified. No new customer reply found through October 20, 09:01 Eastern.
- **Customer email sent October 19:** At Vinnie's explicit request, sent “Atlas SDK update and alignment on evaluation tracks” to `santhoshv@hexaware.com`, with October 13 meeting minutes at the bottom. Explains SDK development alongside API-driven Atlas without promising availability/date; reconfirms both tracks, asks whether internal mortgage use is operational deployment or validation for future clients, asks about a paid agreement by December 31 and involving Jith during evaluation. European GA remains pending engineering. Gmail message/thread `1a155a09fdb8dda0`, SENT verified by send response. No SDK/docs attached or delivered; no customer confirmation, testing start or purchase commitment inferred. Supersedes absence-of-sent-answer status for this response only; earlier incomplete drafts were not modified.
- **October 19 opportunity re-evaluation:** October 13 Circleback full transcript (`jO6eLOF1TcUPmGhBWyhuv`) corroborates the two separate evaluation tracks. Customer agreement to an internal mortgage-validation track remains distinct from a funded operational deployment; the COE/client-delivery discussion leaves production ownership unresolved. User requests an email explaining SDK/API work and reconfirming both tracks, plus a fresh Q4 assessment. Drafting does not establish customer confirmation or delivery.
- **SDK readiness, engineering evidence reviewed October 19:** October 14–15 Atlas GTM thread confirms SDK work is coupled to headless/API Atlas and is not customer-ready. Abhi says any early access would need a clear design partnership, staging testing and no production use; he subsequently says scope/timing still needs discussion. In the October 15 internal group DM, Alex describes a substantial Atlas rework with API as a first-class capability, an estimated internal prototype around October 23 and a potentially demoable version the following week. These are internal estimates, not approved delivery dates. October 16 Abhi says priorities/timing are still being placed. Sources: [Atlas GTM thread](https://reductoai.slack.com/archives/C0B4UNJ96KG/p1791996424934459), internal group `C0C7PULTACQ`. Do not describe this as merely finished documentation awaiting delivery.
- **White-label scope risk, October 15:** Josh/Ryan flag that provisioning Atlas organizations for Hexaware customers could require significant engineering beyond API/SDK, with roadmap coverage unestablished. Abhi says identity/IAM might be enforced through Hexaware's system but further discovery/escalation is needed. These are internal technical assessments, not verified requirements or a categorical inability to support the use case. Source: [Josh's message](https://reductoai.slack.com/archives/C0C7PULTACQ/p1792095930890379).
- **October 21 staffing update, verified October 19:** New invitation acceptances explicitly reference Wednesday October 21, 09:05–09:50 Eastern: Ryan (`1a1548afc7c6e64e`), Abhi (`1a1553c358c4fc39`) and Josh (`1a1557915bd9fcd8`). This supersedes revised-date availability uncertainty for these three only. Customer/Melanie attendance and actual attendance remain unverified.
- **Customer-confirmed SDK testing blocker, October 19:** Santhosh says Workflow SDK documentation has not been received, preventing testing in Hexaware's application. He asks to move the call to Wednesday to try the SDK in code, asks for the previous meeting's minutes, and requests Atlas European GA confirmation. Source: Gmail `1a152b2c835dbace`, October 19 at 01:46 Eastern. This confirms a documentation/onboarding blocker for SDK testing, not loss of UI access or a measured SDK defect. Earlier small-workflow attempts remain valid evidence. European GA timing remains unconfirmed pending engineering; the October 13 estimate is not a commitment.
- **October 19 staffing update, verified October 17:** Abhi Arya accepted on **October 16 at 20:20 Eastern** (Gmail `1a1473aefbb4b77b`), superseding his October 15 11:49 Eastern Maybe (`1a1404181cb7e66b`). Ryan Clymer (`ryan.clymer@reducto.ai`) accepted October 15 at 14:43 Eastern (`1a140e0567b33681`). The specific FDE assignment/roles are not established by these RSVPs; actual attendance is unverified. Earlier Harshit/Josh acceptances and Deepika decline remain unchanged.
- **Latest completed customer call:** “Hexaware<>Reducto Atlas Workflow Testing and Next Steps,” **2026-10-13, 09:05 Eastern**, Granola meeting `5d0b0df4-1e9b-4731-8d49-94a1d3deab42`. Full transcript supersedes the user-pasted partial transcript. Corroborated on October 14 by the full Attio transcript: meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9`, recording `18815460-4b18-479d-8abd-376a061fb56e`, recorded October 13 from 09:04:36 to 10:07:32 Eastern. These are two sources for the same customer event, not separate calls. Vinnie, Josh, Santhosh, Harshit and Deepika participate in the conversation; Santhosh says Harshit/Deepika are beside him. Abhi appears in participant metadata and is mentioned for future help; his spoken participation/FDE assignment is not established.
- **Evaluation scope:** Five packets, approximately “400+ pages,” and 91 active rules after nine deactivations. Whether page count applies per packet or to the set is unclear. A separate training file is 600 pages. “100 rules minus nine” differs from the original 101-row audit (nine deactivated plus one active duplicate yields 91 unique active rules); mapping remains open.
- **Ground truth and scoring:** Customer shows/describes five Excel files with required/not-applicable fields and Pass/Fail/NA outcomes for the 91 rules. Coverage is customer-reported, not independently audited or confirmed delivered. The target is 90% against ground truth; the field/document/packet denominator, aggregation, separate rule threshold and unacceptable error types remain undefined. SME review will resolve cases where ground truth captures one valid scenario but the output reflects another. Errors must be attributable to extraction versus rule logic, with citations per extracted value.
- **Evaluation has not formally begun:** Santhosh distinguishes current workflow-learning from evaluation and proposes four weeks for the evaluation. Start/end dates and compatibility with trial terms are not agreed. October 16 first testing was earlier internal planning, not an agreed customer deadline.
- **Access/customer attempts confirmed:** Santhosh and Harshit explicitly confirm workflow access. Santhosh creates/runs small workflows to learn configuration and stepwise output. Representative end-to-end mortgage validation and a measured technical pass remain unestablished.
- **Two evaluation tracks:** (1) Ability to independently create workflows for different client requirements; (2) mortgage/loan validation. Santhosh agrees they are separate but emphasizes usability in both. During evaluation, Santhosh/Harshit/a tester work with an SME; later customer business SMEs should configure workflows after training. Full autonomous underwriting/credit decisions are not a confirmed scope.
- **Output/UX:** Customer finds mixed/nested extraction/rule output difficult to inspect and requests fields, values, confidence, citations and column-wise Pass/Fail/NA export. A 91-item collection reportedly does nothing when clicked. Reducto points to the CSV download control, but report readability/usability is not validated. These are reported observations, not independently reproduced defects.
- **Run/classification questions:** Customer reports a roughly two-minute run consuming ~2,200 credits and a downstream step not starting. Reducto sees unknown/other classification and suggests a sparse split schema as a possible cause; no verified root cause or fix is established. Credit calculation, queue/concurrency limits and cost benchmarks remain open.
- **Programmatic integration is central:** Hexaware prefers SDK/API execution through its Python/DocAI pipeline, wants progress/logging and human-in-the-loop approval via its own UI, and will also try MCP for workflow creation. In the October 13 call, the team says its SDK attempt did not go well and it could find endpoint/job functionality but no workflow-specific guidance. It asks whether SDK-triggered runs/events can be inspected in the Atlas UI; no confirmed answer is established. Josh says Studio/Atlas use the same keys, commits to send MCP details and check Atlas-specific SDK/API documentation, programmatic capabilities and concurrency with engineering. MCP documentation is a definite commitment; Atlas SDK/API material depends on engineering confirmation. On October 19, Santhosh explicitly confirms Workflow SDK documentation has not arrived and application testing is blocked (Gmail `1a152b2c835dbace`). Supported end-to-end execution remains unverified.
- **Enterprise controls/product timing:** In the call, Reducto says key expiration exists but per-key budget/call caps are not believed available; engineering confirmation remains needed. Reducto describes Atlas as prerelease and believes deployment is currently US-only; GA/EU availability is estimated for Q4 2026 or early 2027 and explicitly needs internal checking. Treat these as tentative seller statements, not a guaranteed roadmap or compliance conclusion. Banking VPC/on-prem/dedicated requirements remain unresolved.
- **Customer go-to-market:** Santhosh describes white-labeling Atlas into Hexaware's DocAI brand, prebuilt solution packages, client demos, customization and training of customer business SMEs. A successful POC can support proposals/MVPs and later deployments. No named first customer, funded SOW, business benefit quantified, or rollout date is established.
- **Internal use/volume ambiguity:** Santhosh affirms a prompted 100,000-documents/month internal-use reference, then discusses COE demos/customization. This does not establish actual steady-state usage, budget or a dedicated internal production deployment. Keep earlier 10K/month customer and 2K internal scenarios separate until mapped.
- **Commercial decision:** Santhosh says JIT will decide commercial structure and proposes a pricing/next-steps call **after** the POC. He tentatively mentions a per-page/per-document agreement. No minimum spend, subscription, reseller/white-label terms, pricing acceptance or signed paid agreement follows from this discussion.
- **Next call / delivery verification:** October 21, 09:05–09:50 Eastern remains confirmed in Attio on October 20 (meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2`). Ryan, Abhi and Josh accepted the revised date; customer/Melanie availability and specific FDE roles remain unverified. Deepika's October 19 decline `1a15261636381971` has no established reason or revised-date applicability. SDK/API explanation and minutes are now sent in two messages (above), superseding the October 19 morning draft-only/no-answer finding. One incomplete DRAFT `1a1542960732e843` remains in current search; no status inferred for the other former draft. No SDK/MCP delivery, customer response, evaluation start or completed testing inferred.
- **NDA/trial:** NDA execution confirmed 2026-08-25. All-party trial completion confirmed by DocuSign 2026-10-08 (Gmail `1a11db1a7b67e1ea`). Final terms, credits/seats, effective dates and mapping to voided envelope `5d8d4217-3d5d-8c15-8351-9174ce9e879d` remain uninspected. Trial signature is distinct from revenue.
- **Executive outreach:** Adit's **2026-10-09, 11:30 Eastern** email to `satyajithm@hexaware.com`, greeting “Jith,” is sent (Gmail `1a121491e8288007`). No reply/meeting was found by the October 10 check; October 13 debrief still describes reaching the commercial executive as a needed step. Exact title, purchase authority and equivalence of all Jit/Jeet/Jith references remain unverified.
- **Existing technical evidence:** Seller-run V1 demonstrations received favorable first-look feedback on August 31 and October 5. They do not establish customer-measured accuracy, latency, cost or production readiness. Customer materials received August 26 contain a 101-row workbook and a small representative sample; full bundles cannot be shared externally. Private sample identities/raw values are excluded from memory.
- **Current baseline:** Azure DI/Azure OpenAI unit cost, accuracy, manual-review burden and latency benchmarks remain outstanding. Customer now asks to compare small/large packets and manual/incumbent processing, and to expose processing progress plus per-document cost.
- **Relationship/source caveats:** Carlyle satisfaction/internal usage and Hexaware Unstructured-spend claims remain internally reported working assumptions. Contact title/surname differences remain unresolved; use canonical emails and direct customer evidence.

### Commercial/forecast state

- **Newer forecast evidence, reviewed October 19:** Vinnie's October 16 self-email, “Weekly forecast — Friday 10/16 (Q4)” (`1a1467beb8ca8823`), reports an owner-filtered Attio Opportunities snapshot listing **Hexaware Land, $100K, Most Likely, 2. Scope, October 17 close**. This supersedes the older $0/Freemium deal record as the newest available forecast report, but is not a fresh direct CRM inspection and may concern a different object/record. Preserve both records. The elapsed close date and Most Likely classification conflict with the October 13 internal recommendation and absent customer-backed paid decision; forecast correction is recommended, not performed.
- **Melanie follow-up actually sent:** Vinnie's October 14 at 10:03 Eastern DM asks whether POC success leads to paid agreement or future client positioning and whether signature by December 31 is credible. Melanie replies October 14 at 21:28 Eastern with a suggested direct question: whether successful evaluation would put Hexaware in a position to contract by calendar year-end. This supersedes earlier draft-only status for Vinnie's October 14 reply. Source: DM `D0BLAT9SMGV`, [sent reply](https://reductoai.slack.com/archives/D0BLAT9SMGV/p1791986595330399). No customer answer or confirmed Melanie attendance follows.
- **October 13 internal recommendation:** Vinnie/Josh agree to remove the existing engagement from the Q4 revenue forecast and escalate the partnership interpretation to Melanie/Elliot. No CRM or forecast change was performed in this analysis.
- **Sales-leader assessment, October 13:** Keep the opportunity active for technical/business qualification and partnership development; Q4 revenue is currently unqualified. Re-enter a Q4 forecast only with a buyer-backed internal-use purchase or named funded customer engagement, defined value/scope, spend and volume assumptions, acceptance criteria, procurement path and dated signature plan. This is a recommendation, not customer agreement.
- **Historical forecast:** August 21 internal forecast was **$100K, Best Case**. This amount remains an old internal assumption, not customer-backed pricing or committed revenue. September 24 Q3 signature target elapsed.
- **Attio last field verification, October 5:** Deal `686ad174-1bac-4dd6-b9ea-8cc8d0c0c30d` showed **$0, Freemium, Pipeline, trial_status=false**. A Technical & Business Validation stage recommendation did not write because of object permissions. Prior call-update note `8ccc4970-4829-4c87-85d3-384a3131f0d6` exists. Fields were not refreshed or changed in this review.
- **Buyer/commercial structure:** JIT is repeatedly identified as the pricing/next-step decision contact, but budget authority/final signature authority is not independently established. Pricing discussion is still deferred until after POC; white-label, reseller, managed usage and internal license variants remain uncontracted.
- **Resource boundary, internal proposal:** In the October 13 debrief Vinnie proposes honoring one FDE call, then reducing to email/passive support absent a concrete commercial arrangement/internal use case. Josh agrees leadership should help qualify the path. This is not yet a communicated customer policy.
- **Leadership DM verified October 14:** Vinnie sent Melanie the commercial-risk summary and October 19 join request on **2026-10-13 at 13:59 Eastern**, explicitly treating Q4 as unqualified and proposing lighter support after the planned FDE session absent a concrete commercial path. On **2026-10-14 at 01:18 Eastern**, Melanie asks whether the team would do a four-week POC without being able to explain what follows success until it ends. This is an internal qualification question, not customer evidence or an approval of the proposed support boundary. Her attendance remains unconfirmed. Sources: [Vinnie's message](https://reductoai.slack.com/archives/D0BLAT9SMGV/p1791914375139979), [Melanie's reply](https://reductoai.slack.com/archives/D0BLAT9SMGV/p1791955104263319).
- **User's current request, October 14:** Review Melanie's DM and assess/refine a reply clarifying whether a successful POC leads to a paid contract or only future client engagements, with a specific concern about a commercial outcome by **2026-12-31**. No reply sending is authorized by this review request.

## Account and relationship map

### Hexaware

- **Satyajith M. / Mundakkal Satyajith** (`satyajithm@hexaware.com`) — senior sponsor who originated the conversation after the AI Engineer Conference. Internal notes variously call him SVP, CTO, or CTO-level. He missed the first customer call. Treat exact title as unverified.
- **Santhosh V.** (`santhoshv@hexaware.com`) — primary technical contact and COE/product-evaluation lead; drove both customer calls. Source systems disagree on the surname (Viswanathan, Vijayabaskar, and Vaidhyanadhan). Use email as the canonical identity until confirmed.
- **Harshit Maurya** (`harshitm3@hexaware.com`) — hands-on technical contributor who demonstrated the Azure DI loan-processing MVP and described the remaining requirements. Trial signup on 2026-08-20.
- **Prasanna S.** — joined the 2026-07-16 discovery/demo.
- **Deepika Dey** (`deepikad1@hexaware.com`) — coordinates legal/procurement and evaluation logistics; attended 2026-10-05, requested written questions, and will coordinate answers with Santhosh.
- **Kaushal Doshi** (`kaushald@hexaware.com`) — Hexaware Legal; accepted proposed agreement changes for signature on 2026-09-24 and sought DocuSign sender details on 2026-10-05.
- **Rajeshkumar Azhaguvel** (`rajeshkumara3@hexaware.com`) — Global Procurement; handled NDA drafts, countersignature, and final execution confirmation.
- **“Jeet” / “Jit”** — described on the 2026-08-25 call as the person whose approval/recommendation could take the solution to sales teams across geographies and who can clarify live customer opportunities. This may be Satyajith, but the transcript is ambiguous. Confirm identity and role.
- **“Jith”** — Adit's **2026-10-09** sent email addresses `satyajithm@hexaware.com` as “Jith,” linking this outreach recipient to Satyajith's email (Gmail `1a121491e8288007`). Vinnie identified him as Hexaware's CTO on October 7; that title, economic authority and equivalence to earlier transcript mentions of “Jit” remain unverified. No reply or executive meeting established.
- Additional CRM contacts not yet active in the deal: **Ajay Jain** (Associate VP, Sales), **Balaji Senthiappan** (VP), and **Mohandeep Singh** (Head West Coast).

### Reducto

- **Vinnie Vaswani** — AE and opportunity owner; owns workflow mock-up, POC orchestration, commercial discovery, and executive mapping.
- **Elliot Goldwater** — sales leadership; owns/coordinates trial access and credits and should help define the channel/SI model.
- **Melanie Goelz** — management stakeholder; wants early visibility and clarity on whether this is worth direct-sales investment versus a channel motion.
- **Annabeth Lin** — sourced the warm introduction and supported early outreach.
- **Sid Pagariya** — attended the first customer demo.

## Why Hexaware cares

Hexaware is a global IT services and systems-integration firm with a COE that evaluates technologies, builds reference implementations, and hands validated solutions to vertical and sales teams for RFP/RFX responses and customer delivery. Reducto is attractive because it may replace a fragmented set of parsing/extraction tools with one end-to-end workflow layer and reduce the custom glue Hexaware builds for each customer.

Go-to-market mechanics described by Hexaware:

1. COE evaluates a tool against real use cases.
2. A validated solution is handed to the BFS vertical.
3. Hexaware includes the tool in proposals, demos it to customers, and converts accepted proposals into SOWs.
4. Some end customers do not want a third-party product visible; in those cases Hexaware may request a white-label option.

The current customer requirement behind the loan-processing MVP remains open. Hexaware said an earlier version did not advance because of the additional gaps Harshit described.

## Anchor use case: mortgage/loan packages

### Input and scale

- One uploaded PDF may contain **20–30 documents across 300–600 pages**.
- Examples: W-2, 4506-T, lease/rental agreement, pay stub, salary invoice, bank/supporting documents, and other standard or non-standard forms.
- Overnight batch target in the current discussion: at least **10,000 documents** before next-day human review.
- Maximum scale anecdote/benchmark: a US mortgage-servicing customer required up to **1 million documents overnight**. This is not yet a verified steady-state POC volume.

### Required capabilities

- Identify document boundaries inside a continuous bundle.
- Classify both known and previously unseen/non-standard document types.
- Split the bundle before extraction so irrelevant pages are not processed unnecessarily.
- Extract structured fields with field-level confidence and source citations.
- Handle poor scans, watermarks, blank pages, phone-captured images, handwriting, narrow form fields, and page breaks.
- Detect checkboxes and radio buttons.
- Detect missing signatures and verify signature/name/date consistency across required locations.
- Preserve multi-page tables and semantic context.
- Run **200–400 business rules** depending on loan/application type.
- Validate address/postcode, applicant name, loan type, and other values across supporting documents.
- Deduplicate/reconcile inconsistent values and route exceptions to human review.
- Support parallel/high-throughput overnight processing.

### Customer-provided rule inventory (2026-08-26)

- 101 rows total: 92 active-category rows and 9 labeled `Deactivated`; one exact duplicate among active appraisal rules.
- Active-category counts: Appraisal 19, Closing Disclosure 12, Underwriting 12, Application 10, ClosingDocuments 10, CreditReportMtgHistoryLedger 7, DepositVerification 5, EmploymentVerification 4, PurchaseContract 4, RegulatoryCompliance 4, Flood 3, and QM Requirements 2.
- Rule patterns include document presence/completeness, required signatures/dates, cross-document identity/property/loan-term matching, date-window checks, conditional applicability by loan/program/property type, threshold/calculation checks, and evidence that exceptions/red flags were addressed.
- The supplied rules require document types beyond the eight-page sample, including applications/1003s, appraisals, AUS/loan approval, closing disclosures, notes/security instruments, insurance/title/tax documents, credit reports and authorizations, asset/deposit/gift documentation, flood documents, purchase contracts/addenda, mortgage insurance, and retained-property expense evidence.
- Open interpretation: direct calls described 200–400 rules depending on loan type, while the workbook supplies 101 rows. Confirm whether this workbook is the complete POC set, a subset for one loan/product, or an illustrative sample.

### Current Hexaware implementation

- Custom classification engine/code.
- Azure Document Intelligence models for extraction and confidence.
- Azure OpenAI for key/value mapping on extracted text.
- Business rules documented in Excel, converted into individual AWS Lambda functions, and run through AWS queueing. The transcript mentions both SNS and SQS; confirm exact architecture.
- Current cost drivers: Azure DI per-page charges plus Azure OpenAI token usage. Hexaware did not have a per-1,000-page number available on 2026-08-25 and promised to bring it later.

### Why Reducto/Atlas fits

- Native classify/split/extract pipeline rather than custom boundary/classification code.
- Zero-shot handling of heterogeneous variants.
- Citations, confidence scoring, and human-in-the-loop routing.
- Signature, checkbox/radio, low-quality image, multi-page table, and page-break handling.
- Atlas business-logic funnel for cross-document validation and exception routing.
- One workflow can replace separate parsing, classification, orchestration, and rule-processing components.

## Secondary use cases

- **Field-service manuals:** connect image regions with surrounding instructions so an engineer can query by device/job and receive the correct step plus referenced figure.
- **Invoices/multi-page tables:** preserve and aggregate tables across page breaks.
- **General IDP delivery:** claims, KYC, loan, and other complex-document pipelines across Hexaware’s customer base. Public/derived research supports these markets but should not be confused with the directly scoped POC.

## POC plan

### Working sequence

1. **Completed:** Documents/rules received 2026-08-26, seller-run workflow demonstrations August 31/October 5, trial completion October 8 and customer access/early attempts confirmed October 13.
2. **Reducto prerequisite:** Josh checks/sends Atlas MCP and SDK/API details, verifies programmatic execution/progress/HITL support and concurrency. Promised October 13; delivery unverified.
3. **Customer preparation:** Hexaware experiments for a few days using the mortgage workflow and SDK/API, then brings specific questions. No exact packet-level completion commitment was obtained.
4. **Next review:** **2026-10-21, 09:05–09:50 Eastern**, rescheduled from the October 19 verbal agreement/hold. Ryan/Abhi/Josh have accepted the revised date; clarify customer availability and FDE responsibilities. Vinnie proposes Melanie join to qualify purchase/use case/buyer and support boundaries; her attendance is unconfirmed.
5. Define two finite evaluation scopes: mortgage field/rule results against ground truth, and independently configuring one representative workflow through the required SDK/API mode. Sign off scoring, tolerances, SME adjudication, outputs, owners and four-week start/end/decision dates.
6. Run feedback/revision/retest against that agreed scope. No measured pass or fixed number of revisions is promised.
7. **Commercial work in parallel, recommended:** Obtain a JIT/buyer conversation, clarify funded internal use versus COE demo work versus a named customer, spend/volume and procurement/deployment requirements. Customer currently proposes pricing after POC; changing that sequence requires explicit alignment.
8. **Proposed calendar for requalification, not customer agreed:** Qualify buyer/use case/decision path during October 19–23; the earlier hypothetical October 19–November 16 evaluation window has no confirmed start and must be reset once prerequisites and customer dates are agreed. Establish December signature milestones with procurement while testing, rather than inferring Q4 from these dates.

### Success criteria still to formalize

The existing Drive POC draft proposes accuracy/parsing versus Unstructured, latency, ease of use, and cost. Direct meetings have added classification/splitting quality, citation reliability, confidence/HITL behavior, signature/checkbox handling, business-rule validation, and scale. On 2026-10-13 Santhosh specifies a 90% target against ground truth for five packets/91 active rules, with citation and extraction-versus-rule error attribution, plus visibility into processing time/progress. Ground-truth files were described/shown but not audited; aggregation, separate rule threshold and latency target remain undefined. Workflow-building usability, SDK/API integration and SME adjudication are additional acceptance dimensions. These are not yet a signed-off scorecard.

Recommended minimum scorecard:

- Boundary and document-type classification accuracy on mixed bundles.
- Field extraction accuracy by document type, including non-standard documents.
- Citation correctness on clean and degraded scans.
- Signature/checkbox/radio detection and missing-signature recall.
- Cross-document rule accuracy and exception-routing behavior.
- Pages/documents per hour and time to complete an overnight batch.
- Effective cost per processed bundle and per relevant extracted document.
- Configuration effort for a new document type and a new business rule.

## Commercial and strategic considerations

- Direct sale versus channel motion is unresolved. Hexaware described Reducto as a tool it could pitch through customer engagements, including possible white-label use.
- Reducto internally considers this its first meaningful SI/channel opportunity; leadership wants the engagement model settled before heavy investment.
- Internal notes claim Hexaware spends roughly **$100K every few weeks / two weeks on Unstructured**. This is a working discovery claim, not verified by the customer in the captured calls. Validate before using commercially.
- Carlyle is internally reported to be a Reducto customer. On **2026-10-07**, Vinnie said Carlyle uses Reducto's document-processing platform for internal use cases and has been happy with it, and requested this reference in Adit's email to Jith. These customer-experience claims remain internally reported working assumptions. [Carlyle's public portfolio](https://www.carlyle.com/portfolio) lists Hexaware as a current investment (checked 2026-10-07). This is useful relationship context; no Carlyle endorsement of the Hexaware evaluation or sponsor-level introduction is established.
- The best value story is not parse accuracy alone. Position Reducto as the engine that lets Hexaware deliver more customer workflows with less custom glue, lower exception-handling labor, and better economics on hard documents.
- Avoid turning the evaluation into a clean-document, parse-only bake-off. The differentiating scope is bundle classification + split + extraction + citations/confidence + business rules.

## Risks and gaps

- **Purchase/use case — critical:** Technical interest is clear, but “internal use” overlaps with COE demo-building. Santhosh affirms an internal volume reference without establishing funded production usage. No first customer/SOW, minimum spend, business owner or compelling purchase event is established. A successful POC can therefore lead to more enablement or proposals rather than a contract.
- **Buyer/decision process — critical:** JIT is deferred until after the POC. Santhosh is an engaged technical evaluator, not a confirmed economic buyer. Executive outreach is sent, but no substantive commercial-buyer meeting, approved budget or final signer is established.
- **Timeline — high:** Four-week evaluation is proposed and not shown to start; training/docs come first. POC pass, business approval, pricing, deployment/security and procurement could run sequentially. September targets elapsed. Trial agreement routing from September 2 to all-party completion October 8 illustrates approval friction, not a guaranteed future cycle length.
- **Scope/resource mismatch — high:** Reducto prepared a mortgage solution; Hexaware also wants reusable workflow authoring, SDK/API/HITL, nontechnical customer enablement and potential joint workshops. Each is commercially relevant but expands work beyond the benchmark. Continued FDE effort needs an agreed finite scope, owner, decision and resource model.
- **Technical/deployment readiness — high, conditional:** Report usability, split/classification behavior, SDK/API documentation/execution, progress/HITL, concurrency and key budgets need validation. Atlas GA/EU timing is tentative seller guidance, possibly early 2027. EU, private-cloud/on-prem or other mandatory capabilities could change timing; do not assume every requirement blocks the first US/internal use.
- **Proof/scorecard — high:** 90% is a target, not a result; exact aggregation, rule threshold and SME correction method remain undefined. Claimed ground-truth coverage is unaudited. Sparse-schema diagnosis and UI problems are observations/hypotheses, not verified fixes/defects.
- **Commercial economics — high:** No customer-backed value, unit-cost baseline, committed volume, price, minimum, reseller margin or white-label terms. Keep 100K/month internal reference, earlier 10K/month customer scenario and old $100K forecast distinct.
- **CRM/source quality — medium:** Last verified Attio $0/Freemium record conflicts with old internal $100K forecast. Contact names/titles and Jit identity remain inconsistent. Internal partnership optimism and removal-from-forecast discussion are assessments, not customer commitments or completed changes.

## Open questions for the next call

1. Can Harshit install the new Python SDK and run the supplied mortgage workflow definitions via an approved direct document URL or allowlisted Atlas upload host? Confirm allowlist outcome, permitted runtime/package setup and one end-to-end run. Python SDK setup is now shared; practical authoring/integration success remains unverified.
2. Have expected per-rule outcomes for the five packages arrived through an approved channel? Include intended answers and intermediate extraction/classification/reasoning states, not only right/wrong flags. Confirm receipt.
3. Are missing rule-reference files restored, and do repeated runs of identical packages yield correct, stable Pass/Fail/NA results? Separate extraction from rule logic and workflow/prompt design; no complete root cause or fix is proven.
4. Can API/results-browser output satisfy the specific rule-status, citation and export requirements? API delivery does not itself resolve CSV usability.
5. What finite scoring criteria apply to five packages and 91 rules, including critical errors, SME adjudication and repeatability? The extraction endorsement is qualitative; the earlier 90% target is not a measured pass.
6. When do the proposed three weeks start/end and what decision review follows? Reconcile the October 21 proposal with earlier four weeks and trial allowances. The broader 50–60-package set lacks ground truth and must not silently expand the POC.
7. Has Hexaware reviewed the Python/TypeScript mortgage definitions and compared outputs with expected outcomes? When can Abhi/Ryan review scored results and provide hands-on workflow/prompt/tracing guidance? The October 30 calendar check now confirms a November 2, 10:00–10:45 a.m. Eastern hold, superseding the earlier proposed dates; customer RSVP is unverified.
8. What must the live Jith demonstration establish, and can buyer/procurement discussion begin in parallel? Santhosh declined to assure a December contract; budget, signer, procurement start and dates remain unconfirmed.
9. Is this funded Hexaware operational use, COE demos or a named client/SOW? Confirm owner, business impact, actual volume, spend, commercial model and white-label scope.
10. Which first-use deployment requirements are mandatory? EU GA/private deployment remain unresolved; beta onboarding does not resolve them.

## Immediate actions

### Reducto

- **Abhi/Ryan:** Verify Harshit can install the new Python SDK, review the shared Python/TypeScript mortgage definitions and complete one run using an approved ingestion path. Resolve any remaining allowlist/runtime restrictions. Provide scored results, inspect missing rule context and expected outcomes, and trace repeated runs; reported analytics attempts and rebuilt code do not establish a validated fix.
- **Vinnie:** Confirm expected-outcome receipt and coordinate the proposed hands-on session after results/code review. October 28 follow-up is sent, proposing October 30 or November 3; no time agreed or future customer hold found before November 12 00:00 UTC. Keep credentials in the original secure handoff; do not infer use from delivery.
- **Vinnie/Ryan/Abhi:** Define finite scope, scoring, repeatability, usable output, owners and exact evaluation dates; reconcile the three-week proposal with trial terms. Confirm API outputs actually meet reporting needs.
- **Vinnie/Melanie/Elliot:** Qualify buyer-backed purchase path and resource boundaries. Arrange the Jith demonstration and clarify funded operational versus client/COE use. October 21 discussion allows initiating procurement talks but does not guarantee December revenue.
- **Engineering:** Confirm EU/GA, concurrency, key controls and mandatory deployment capabilities. No committed release or production-readiness date follows from beta delivery.
- **Deal desk:** Inspect executed trial terms, dates/credits/seats and envelope mapping; trial signature is not a paid production agreement.
- **CRM:** October 5 field permissions remain denied; do not retry. Preserve October 16 forecast-report contradiction ($100K/Most Likely/elapsed October 17 close versus older $0/Freemium record). Forecast correction and Technical & Business Validation stage remain recommendations for an authorized editor; no field mutation verified.

### Hexaware

- Santhosh/Harshit: Confirm allowlist review outcome, approved upload path and successful Python SDK installation; review the shared definitions and verify end-to-end execution. Share expected outcomes for the five packages through an approved channel and verify receipt.
- Santhosh/SME: Agree scoring, intermediate-state ground truth, unacceptable errors, repeatability and exact evaluation dates.
- Santhosh/Jith/Deepika: Define demonstration, purchase purpose, buyer/budget/procurement path and mandatory deployment. No December commitment assumed.

## Chronology

- **2026-10-25, proposed thread follow-up:** Vinnie supplies draft asking about API progress, reporting positive Abhi testing results and planned sharing of workflow-creation code/results, and proposing a hands-on session. Reviewed wording to ask specifically about setup/integration blockers and avoid guaranteeing consistent results before validation. Source: user message in this chat; no quantitative test artifacts inspected, email saved/sent or session booked in this review.

- **2026-10-21, 23:58 Eastern, follow-up draft saved:** User authorizes Gmail drafting to Santhosh, Harshit and Deepika, CC Abhi and Ryan Clymer. Verified email addresses against sent message `1a155cbe8573af9c` and Ryan RSVP `1a1548afc7c6e64e`. Created draft `r6477890736056062203` / message `1a161c2f5b11ff2a`, subject “Atlas feedback and next steps”; read-back confirms DRAFT, exact recipients and proposed follow-up body. Supersedes chat-only drafting status for this follow-up. No send, API provisioning or customer response.

- **2026-10-21, call evaluation and follow-up:** Reviewed primary customer transcript `d2bcfc10-2503-49bf-a8b8-b7aa774f1817` (09:05 Eastern) and internal engineering transcript `a2975463-b7fe-4a02-8a24-64149041a551` (15:00 Eastern). Customer confirms five-package testing, qualitative extraction success, inaccurate/inconsistent rules, cumbersome export and unmet engineering walkthrough expectation. Expected outcomes promised; receipt unverified. Roughly three weeks proposed; December contract unassured. Internal team plans API rebuild and missing-context investigation. User subsequently reports headless workflow creation completed and planned Abhi meeting/access shortly. Follow-up drafted in chat only; no sending, provisioning, scheduling or CRM/forecast mutation.

- **2026-10-19, customer email delivery:** User requests sending the proposed email with meeting minutes appended. Gmail confirms SENT message/thread `1a155a09fdb8dda0`, recipient `santhoshv@hexaware.com`, subject “Atlas SDK update and alignment on evaluation tracks.” Includes SDK/API delay explanation, two-track clarification, internal deployment question, conditional December 31 paid-contract question, Jith involvement request, pending Europe guidance and October 13 minutes. [Sent email](https://mail.google.com/mail/#sent/1a155a09fdb8dda0). No CC, attachments, CRM/forecast edit or calendar mutation.
- **2026-10-19, opportunity re-evaluation for customer email:** Re-read primary October 13 Circleback transcript, searched Gmail from October 1 (pagination exhausted), read October 19 blocker email and October 16 forecast, read Atlas GTM SDK thread, internal engineering group and Melanie DM. Engineering evidence establishes SDK/API work is still scoped with potential staging/design-partner access and no committed delivery date; white-label customer isolation may exceed SDK scope. October 14 commercial clarification reply to Melanie was sent and she recommended a direct year-end contracting question. October 16 forecast reports $100K Most Likely/Scope with elapsed October 17 close, conflicting with the unqualified customer purchase path. October 21 acceptances now verified for Ryan/Abhi/Josh. Gong entity discovery returned “This feature is not enabled for your account”; no Gong activity analysis/transcript access was available. Circleback supplied the October 13 primary call instead. No customer email sent, CRM/forecast edited or calendar changed in this review.
- **2026-07-01:** Annabeth reports booking a warm meeting through Hexaware’s senior sponsor; internal notes say Hexaware uses Unstructured and wants POC mapping.
- **2026-07-07 to 07-09:** Reducto prepares outreach, NDA, agenda, and POC framing. Early internal claim: ~$100K spent on Unstructured in recurring batches.
- **2026-07-16:** first customer demo with Santhosh and Prasanna. Reducto demonstrates complex parsing and Workflows. Hexaware says the workflow pattern is what it wants. NDA → POC agreed.
- **2026-07-17 to 08-14:** NDA moves through Deepika, Rajeshkumar, Reducto legal, and multiple drafts. Original unilateral form is replaced with a mutual NDA; non-compete is narrowed to introduced clients/specific services with an independent-customer carve-out.
- **2026-08-14:** fully signed Reducto PDF appears in Drive; later email traffic still seeks final execution confirmation.
- **2026-08-20:** Harshit creates a Reducto account; current Attio deal record is created as $0/Freemium.
- **2026-08-21:** internal forecast lists Hexaware at $100K Best Case; NDA described as cleared.
- **2026-08-24:** usage check shows Harshit at 0 credits and no endpoints used. Vinnie sends leadership a pre-call recap asking whether this is a direct-sales opportunity or channel play.
- **2026-08-25:** procurement confirms NDA fully executed. Reconnect/POC-scoping call runs; three-week POC, sample/rule exchange, trial credits, mock workflow, 2026-08-31 follow-up, and 2026-09-11 target are established.
- **2026-08-26:** full transcript audit completed across Granola and Circleback: two direct Hexaware calls were present in both systems, and Granola also contained two internal Reducto meetings with Hexaware discussion. The audit confirmed that the customer-stated scope is mortgage/loan-package intake, selective extraction, cross-document validation, confidence/citation output, and human-review routing—not a fully specified credit-underwriting decision engine.
- **2026-08-26:** Harshit emails `Business Rules.xlsx` plus an eight-page representative loan-package sample. He says the Azure DI/Azure OpenAI cost baseline is still being assembled. Workbook verification finds 101 rule rows, including 9 labeled `Deactivated` and one duplicated active appraisal rule; the supplied Reducto parse matches the original workbook row-for-row after normalization.
- **2026-08-31:** Reducto demonstrates a customized Atlas workflow to Santhosh and Harshit, with Vinnie and Josh presenting. Santhosh says most past customer experiments are covered, asks to import the workflow into Hexaware's trial for additional testing, and plans to review it with Jit. He clarifies that Jit handles pricing/purchase, describes white-label/reseller/direct-referral variants, asks about VPC/on-prem/dedicated deployment and tenant/key budget controls, and agrees to reconvene on 2026-09-08. No measured accuracy or commercial commitment is reached.
- **2026-09-01:** Harshit reports by email that Hexaware cannot access the shared Atlas workflow using its trial account. Vinnie replies that Reducto is investigating and checking whether the executed NDA can satisfy the privacy requirement.
- **2026-09-02:** Reducto leadership directs that Hexaware must sign a separate trial agreement before testing can proceed due to privacy requirements. Vinnie prepares an unsent reply-all draft to Harshit and Santhosh with a lightweight trial agreement attached, apologizing for the added step and explaining that testing can resume once it is signed.

- **2026-09-02, 23:57 Eastern:** Vinnie sends the previously prepared trial-agreement follow-up to Harshit/Santhosh (Gmail `1a0656a96112e9e9`), superseding the earlier unsent-draft status.
- **2026-09-24:** Kaushal accepts proposed agreement changes and authorizes routing for signatures, while requesting signing-entity/contact details (Gmail `1a0d22e118546914`).
- **2026-09-25:** Vinnie reports permission to continue discussions/share the workflow based on email agreement while signatures proceed (Gmail `1a0d83ff95caa430`). The available call transcript contains audio checks only.
- **2026-09-28:** Vinnie emails that the agreement is signed, promises access within 1–2 days, and moves the review to 2026-10-05 (Gmail `1a0e662a95a98f7c`). Later signature traffic contradicts completed execution.
- **2026-10-04/05:** Vinnie requests signature on 2026-10-04 Eastern (message `1a109a4a9f79f2f7`; source header uses Central time), then on 2026-10-05 identifies Mark Terwilliger as DocuSign sender in response to Kaushal's request (message `1a10c1f0e8c7afbc`). Countersignature remains unverified.
- **2026-10-05:** Latest customer call confirms positive first-look fit but no independent testing. Harshit confirms customer provenance of the discussed 91 rules and the need for both extraction and business-rule accuracy. Ground truth must cover intermediate steps as well as final outputs. Deepika requests written questions, defers business impact to Santhosh, and agrees to a 2026-10-13 review. Reducto commits to share access and a calendar hold. Source: Attio meeting `88fc608a-4658-47bb-a062-33f7b629e7b0`, recording `fb2868b7-98c3-47e1-a6ed-e6f92b1e8584`.
- **2026-10-05:** Project current state, questions and actions refreshed from direct call/email evidence. Attio opportunity update note `8ccc4970-4829-4c87-85d3-384a3131f0d6` created; deal-field update denied by object permissions, leaving Freemium/$0/Pipeline/trial_status=false unchanged. Recommended stage is Technical & Business Validation.

- **2026-10-05, 17:02 Eastern (verified 2026-10-06):** Vinnie sends workflow link and preparation questions to Harshit/Deepika, cc Santhosh/Josh; the message is in Gmail SENT (`1a10de06e96d55f8`, thread `1a09ea7aa3b9dcf7`). Supersedes the earlier draft status. The message also says an October 13 invite was sent with Santhosh.
- **2026-10-06, 03:13 Eastern:** Kaushal says he cannot see Mark's DocuSign request, asks which email address was used, and requests re-initiation to `legal_advisory@hexaware.com` (Gmail `1a1100f8fbb35cbb`, thread `1a0c220b3ce39246`). Execution remains unverified; new action for Vinnie/Mark.
- **2026-10-06 daily refresh:** Attio verifies the next review exists on **2026-10-13, 09:00–09:45 Eastern**, meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9`; RSVP is not exposed. No new substantive recording beyond the previously reviewed 2026-10-05 call. Added opportunity note `dc258c9d-5c46-4f5a-87ef-a7de4b3c730e` after checking prior notes for duplicates. No deal-field writes, customer messages, envelope actions or meeting changes performed.

- **2026-10-07:** Vinnie requests a relationship-building email draft from Reducto CEO Adit to “Jith,” identified by Vinnie as Hexaware's CTO. The note should give project context and end with an invitation to discuss ideas or how Adit can support Jith throughout the project. Source: Vinnie's request in this Hexaware chat. No external message sent; exact recipient title/identity remains an internal working assumption.

- **2026-10-07:** Vinnie requests adding Carlyle to Adit's executive email draft and reports that Carlyle is a happy Reducto customer using the platform internally. Source: this Hexaware chat; customer-experience claims are internally reported working assumptions. Public verification on 2026-10-07: [Carlyle's portfolio](https://www.carlyle.com/portfolio) lists Hexaware as a current investment. No external message sent.

- **2026-10-07, 15:26 Eastern:** Vinnie tells Kaushal he requested the DocuSign resend to the provided email address (Gmail `1a117d4aa429c940`).
- **2026-10-07, 15:37 Eastern:** DocuSign sends a copy notification (`1a117de86541098e`) and a separate void notice (`1a117df297a6238e`); the void notice identifies envelope `5d8d4217-3d5d-8c15-8351-9174ce9e879d` and says the agreement needs updating/resending. No all-party completion certificate was retrieved.
- **2026-10-08, 03:19 Eastern:** Kaushal confirms the document is executed from Hexaware's end (Gmail `1a11a624c0297d9f`). This supersedes customer non-receipt, but does not identify the envelope/version or confirm all-party execution. Preserve the preceding void notice and verify the final version with Mark/deal desk.
- **2026-10-08 daily refresh:** October 13 review remains 09:00–09:45 Eastern; Josh's acceptance dated 2026-10-07 was verified (Gmail `1a1175e4052db712`), customer RSVPs remain unknown. No new calls or technical-validation results. Added Attio opportunity note `face31f9-f3a4-41da-a2a3-40a980f28e77` after checking prior notes. No field edits, messages, envelope actions or calendar changes performed.

- **2026-10-08, screenshot supplied in this chat:** Santhosh's direct WhatsApp reply displayed at 11:52 AM states a **90% accuracy target for extracted results on supplied documents**, confirms ground truth for limited datasets, and promises details on **2026-10-12** (Monday). Metric definition, business-rule threshold and ground-truth delivery remain unconfirmed; business impact was not answered. Santhosh also says he is in New Jersey and leaves **2026-10-09**, inferred from “tomorrow” in the screenshot's Today section. Vinnie reports living nearby and requests help inviting him to meet in person. No invitation sent or meeting confirmed by this task. Source: user-supplied WhatsApp screenshot dated 2026-10-08; no durable link or source-system record ID available. Customer street address omitted.

- **2026-10-08, 18:45 Eastern (verified 2026-10-09):** DocuSign explicitly states all parties completed the Reducto–Hexaware Trial Agreement (Gmail `1a11db1a7b67e1ea`). This resolves prior current-status uncertainty about all-party completion; the October 7 voided envelope remains a distinct historical record. Completion email includes the agreement attachment, which was not inspected for terms, dates or allowances.
- **2026-10-09, 05:35 Eastern:** Deepika asks Vinnie which Reducto environment Harshit should access following agreement execution, with Harshit included (Gmail `1a1200427b0414aa`, thread `1a0c220b3ce39246`). New action: clarify account/environment and verify usable workflow access. No successful run, activation or technical failure is established by the question.
- **2026-10-09 daily refresh:** no new calls; October 13 review unchanged. Prior Attio notes checked and material update note `1209b3fe-3328-45ac-91d5-5c519b096aa7` added. Existing WhatsApp-derived 90% target and October 12 details commitment preserved. No deal-field writes, customer messages, access changes or calendar actions performed.

- **2026-10-09, 11:30 Eastern (verified 2026-10-10):** Adit sends “Hexaware × Reducto PoC” to `satyajithm@hexaware.com`, greeting “Jith,” with Vinnie BCC'd. Offers to discuss questions/feedback on the mortgage/loan-document evaluation. Supersedes October 7 draft-only status; no customer response or meeting found. Sent copy omits the proposed Carlyle reference. Source: Gmail message/thread `1a121491e8288007`; title/authority and historical “Jit” identity remain unverified.
- **2026-10-10 daily refresh:** Gmail overlap deduplicated; no new customer email or Attio call recordings, October 13 review unchanged. Added sourced executive-outreach note `974377f0-3902-4651-a50b-8fb3fd778ba0` after checking prior opportunity notes. No deal-field writes, customer messages, access changes or calendar actions performed.

- **2026-10-12 at 09:40 Eastern (verified 16:31 Eastern):** Vinnie replies to Deepika's environment question in the trial-execution thread with the Hexaware workflow link, asks for trouble opening/running it or missing steps, and references meeting the next day. Reply action is complete. Intended account/environment, permissions, customer execution and trial activation remain unverified. Source: Gmail message `1a130577bd0d3d59`, thread `1a0c220b3ce39246`.
- **2026-10-12 at 11:34 Eastern (verified 16:31 Eastern):** Josh invites Vinnie to an internal Hexaware preparation sync on **2026-10-12, 17:00–17:15 Eastern**. No acceptance or attendance established. Source: Gmail message/thread `1a130c08265482b2`.
- **2026-10-12, kickoff preparation in this chat:** Vinnie says he is meeting the Hexaware team on **2026-10-13** to kick off evaluation and requests the essential discovery agenda plus a slide structure for Claude Design. The prepared agenda, scorecard method, owner assignments and milestones are proposals, not customer agreements. Source: Vinnie's request in this Hexaware chat.
- **2026-10-12, 16:52 Eastern internal call (reviewed that evening):** Vinnie and Josh discuss the kickoff's short-deck structure, business outcomes distinct from success criteria, extraction and final-rule accuracy, downstream writes/UI/users/approval stakeholders, and a focused testing/feedback/revision/retest sequence. Vinnie proposes first testing by **2026-10-16** and reports access provided; usable customer execution remains unverified. Josh intends to recruit an FDE for kickoff or the next call. Demonstration quality and inconsistent sample-document claims are internal observations, not independently measured validation. Source: [Granola](https://notes.granola.ai/d/f3d22dcf-719a-455d-88dc-c535c90d5b02), meeting `f3d22dcf-719a-455d-88dc-c535c90d5b02`.
- **2026-10-12, brief revision requested in this chat:** Vinnie asks to incorporate the specific points he raised in the Josh preparation call and clarifies the slides should only kick off discussion, rather than occupy the 45-minute meeting. Revised prompt uses five slides with approximately 5–7 minutes of framing as the assistant's proposed pacing. Source: this Hexaware chat. No customer commitment or external communication created.
- **2026-10-12, design correction in this chat:** Vinnie rejects the sparse prompt/output and asks for a more descriptive prompt that explicitly uses the Reducto Design System. Revised the same Claude brief with finished slide copy, a clearer business/workflow narrative and per-slide layout instructions. [October 2 Slack thread](https://reductoai.slack.com/archives/C08U6KF4AGM/p1790953106426999) identifies a design-system README/CSS export and its repository location. GitHub fetch returned 404; no exact design tokens verified. Drive metadata confirms [Reducto Brand Assets](https://drive.google.com/drive/folders/1rBkVrSxkt1Bl1lLXg8It-LFfT8QZpASz), including typeface and original logo asset folders. No customer-state change or external send.

- **2026-10-12, 20:30 then 21:03 Eastern (verified October 13):** Abhi accepts the October 13 review, then changes to Maybe. Latest RSVP tentative; no FDE role or attendance inferred. Gmail `1a132ab412256bee`, `1a132c9b3d4c028b`.
- **2026-10-13, 08:32 Eastern:** Deepika and Santhosh accept the review (Gmail `1a1353febefb2b1c`, `1a135403aca37ea3`); actual attendance remains unverified.
- **2026-10-13, 09:02 Eastern daily refresh:** Attio meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9` now shows 09:05–09:50 Eastern, versus earlier 09:00–09:45 invitation emails. No new call recording available before this updated start. No new customer ground-truth details or access/test confirmation found in Gmail; confirm other-channel receipt or revise October 12 details commitment. Added Attio note `7af54ac6-6543-4ba0-9284-2f5fa84dc530` after duplicate check. No field changes, messages or meetings created.

- **2026-10-13, completed customer call at 09:05 Eastern (reviewed afternoon):** Granola full transcript confirms access/attempts, five-packet/91-rule ground truth and 90% target, proposed four-week evaluation, separate workflow-building and mortgage-validation tracks, SDK/API/HITL preference and DocAI white-label delivery to clients. Santhosh affirms a prompted 100K-documents/month internal-use reference, then describes COE demos/customization and defers commercial decision to JIT after POC; funded production use and volume mapping remain unresolved. Reducto promises documentation checks and proposes FDE help; next call verbally agreed October 19 at 09:00 Eastern. Tentative prerelease/US/EU/GA statements require engineering verification. No measured pass or paid purchase commitment. Source: [customer call](https://notes.granola.ai/d/5d0b0df4-1e9b-4731-8d49-94a1d3deab42), meeting `5d0b0df4-1e9b-4731-8d49-94a1d3deab42`.
- **2026-10-13, internal debrief at 12:00 Eastern (reviewed afternoon):** Vinnie/Josh agree the present engagement lacks a defensible Q4 revenue path, recommend forecast removal and partnership escalation to Melanie/Elliot, and identify funded internal use as a possible parallel Q4 route. Vinnie proposes Melanie join next call and one FDE session followed by more passive support absent commercial commitments. These are internal proposals/assessments, not completed forecast changes or customer policy. Source: [Vinnie/Josh debrief](https://notes.granola.ai/d/21bd45ab-03d8-4f4c-a85f-51b2fe0be25c), meeting `21bd45ab-03d8-4f4c-a85f-51b2fe0be25c`.
- **2026-10-13, current user request:** User asks for call recap, sales-leader risk/Q4 analysis and a short update asking head of sales **Melanie** (corrected from Melody) to join next week's call and establish an internal-use purchase path or at least a concrete customer engagement. Workspace memory refreshed from full primary transcripts; draft supplied in chat. No external message, invite, CRM or forecast change performed.

- **2026-10-14, 08:56 Eastern daily refresh:** Read full Attio recording `18815460-4b18-479d-8abd-376a061fb56e`, meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9`; corroborates the October 13 Granola customer call, deduplicated as the same event. At 61:06 Vinnie offered documentation/details later October 13. Gmail through this check contains only already-known correspondence and new meeting/recording notifications, with no substantive customer reply, document delivery or results. Attio returns no future customer meeting through October 28, leaving October 19 verbally agreed only. Added completed-call note `e1d5a4c1-09a8-451f-8aae-8b0b399125df` after checking existing notes. No field edits, messages or calendar actions.

- **2026-10-13 at 13:59 Eastern / 2026-10-14 at 01:18 Eastern (verified October 14):** Slack DM history confirms Vinnie sent the leadership summary, requested Melanie join October 19, and described Q4 as unqualified. Melanie asks whether the proposed four-week POC would proceed without knowing what follows success until it ends. This supersedes draft-only status for the October 13 leadership message; no attendance acceptance, customer commitment or approved support policy follows. Vinnie's October 14 proposed reply focuses on a paid contract versus future client work and timing by December 31, 2026; it remains a draft in this chat. Sources: Slack channel `D0BLAT9SMGV`, messages `1791914375.139979`, `1791914384.108189`, `1791955104.263319`; [Melanie's DM](https://reductoai.slack.com/archives/D0BLAT9SMGV/p1791955104263319).

- **2026-10-14, SDK/action-item review:** Re-read the October 13 customer transcript for SDK requirements and owner commitments. Clarified the reported unsuccessful SDK attempt, missing workflow-specific guidance, and unanswered SDK-run visibility in the UI. Josh commits to MCP documentation plus engineering checks for SDK/API capabilities and concurrency; Vinnie offers details later October 13 and commits to the October 19, 09:00 Eastern follow-up with an FDE. Completion was not checked in this review. Source: [October 13 customer call](https://notes.granola.ai/d/5d0b0df4-1e9b-4731-8d49-94a1d3deab42), Granola meeting `5d0b0df4-1e9b-4731-8d49-94a1d3deab42`.

- **2026-10-15 daily refresh, 08:56 Eastern:** Attio confirms October 19 feedback meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2`, 09:05–09:50 Eastern, superseding the verbal 09:00 time and prior no-hold-found status. Josh accepted October 14 at 11:34 Eastern (`1a13b0d2e4fd9b41`); Harshit accepted October 15 at 04:10 (`1a13e9ce4acfedca`); Deepika declined October 15 at 02:18 (`1a13e36552f9ecca`) without a reason in message text. No new documentation-delivery email or substantive customer results found. Prior call deduplicated. Added Attio note `9c5af6cd-7afe-49fd-adf1-a31b4049243c`; no field edits, messages or calendar actions.

- **2026-10-16, 08:56 Eastern daily refresh:** Ryan accepted October 19 on October 15 at 14:43 Eastern (`1a140e0567b33681`); Abhi replied Maybe at 11:49 Eastern (`1a1404181cb7e66b`). Attio hold unchanged at 09:05–09:50 Eastern. RSVP does not verify Ryan's role/FDE assignment. No new customer results, documentation-delivery email or call recording found. Added Attio note `b7fae631-6ed0-4884-981c-701ffe97efe9` after checking existing notes. No field edits, messages or calendar actions.

- **2026-10-16, 20:20 Eastern (verified October 17):** Abhi accepts the October 19 review (Gmail `1a1473aefbb4b77b`), superseding his tentative response. No actual attendance or specific FDE role inferred.
- **2026-10-17, 09:11 Eastern daily refresh:** October 19 hold remains 09:05–09:50 Eastern. One new RSVP read, prior IDs deduplicated, no new customer results, documentation-delivery email or call recording found. Added Attio note `49a557ad-9e8a-4360-add2-f91ac0621d10` after duplicate check. No field edits, messages or calendar actions.

- **2026-10-19, 01:46 Eastern:** Santhosh confirms Workflow SDK documentation not received and application testing blocked; requests Wednesday reschedule, Atlas European GA confirmation and prior meeting minutes. Source: Gmail `1a152b2c835dbace`. UI access/earlier attempts remain confirmed; no new formal evaluation start or result.
- **2026-10-19, 09:17 Eastern daily refresh:** Attio meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2` now October 21, 09:05–09:50 Eastern. Deepika repeat decline `1a15261636381971` read (00:17 Eastern; reason and revised-date applicability unverified). Two incomplete reply drafts `1a1542960732e843` and `1a154476abf99c6f` observed as DRAFT, not sent. No new recording. Added opportunity note `97dfb23f-8a26-4118-a6e4-285cdcea3fd7`; no field edits, messages or calendar actions.

- **2026-10-20, 09:01 Eastern daily refresh:** Verified October 19 sent direct email at 15:25 Eastern (`1a155a09fdb8dda0`) and customer-thread reply at 16:13 Eastern (`1a155cbe8573af9c`), copied to Deepika/Harshit/Josh/Abhi. Same substantive SDK/API delay explanation, two-track and year-end purchase questions, and October 13 minutes; deduplicated. Supersedes draft-only/no-answer state and completes minutes sharing, but no SDK/MCP documentation delivery, customer reply, supported programmatic execution or European GA confirmation found. October 21 hold unchanged; revised-date Ryan/Abhi/Josh acceptances already recorded. No new recordings. Added opportunity note `ad597548-3e5b-44f2-bda9-0021f813020b`; no deal-field writes, customer messages or calendar changes.

- **2026-10-22, 09:12 Eastern daily refresh:** Verified Vinnie follow-up SENT at 00:00 Eastern (`1a161c455d302167`) and Abhi API beta onboarding at 02:59 Eastern (`1a16268a7b74c1d0`). Documentation, TypeScript setup, examples and results-browser instructions sent; customer execution and rule/reporting fixes unverified. Full October 21 Granola transcript re-read because Attio recording failed. No customer reply, expected-outcome delivery or future meeting through November 5 found. Added note `dce0b283-5054-4936-bbb4-5c18cbffc8ce`; no field writes, messages, meetings or commercial commitments by automation.

- **2026-10-26, 09:02 Eastern daily refresh:** Read Vinnie SENT follow-up (October 25, 21:58 Eastern, `1a175ededb17d8dc`), Harshit setup-blocker email (October 26, 05:59 Eastern, `1a177a7363742643`) and Abhi supported-alternatives/Python clarification (08:32 Eastern, `1a1783286bc27470`). Customer upload-host/Bun restrictions are confirmed; direct-URL/Node alternatives have not been customer-validated. TypeScript authoring/no Python SDK and Python HTTP execution are engineering-confirmed. Tailored code/results, Python-authoring follow-up and session remain open. No new call or future meeting through November 9. Added Attio note `e621e276-ec3d-4aab-a8d7-bf54ee454549`; no field edits, messages or calendar changes.

- **2026-10-28, 09:32 Eastern daily refresh:** Read Abhi’s October 27, 22:39 Eastern email (`1a18061127d8caff`): Python SDK setup and secure installation handoff sent; API-rebuilt Mortgage Loan Lending definitions shared by ZIP link in Python and TypeScript. Supersedes October 26 no-Python-SDK/pending-code assertions. Abhi reports workflow attempts in analytics October 27, but logs, code contents and customer success are unverified. No new customer reply, measured results or meeting found. New draft `1a17eb0a291afd15` is not sent evidence; three known messages deduplicated. Added Attio note `ef20c8de-8a76-42a5-a537-21d2369215ca` after duplicate check. No credential/download links, raw customer data, deal-field edits, outbound messages or calendar changes.

- **2026-10-29, 08:59 Eastern maintenance:** Reconciled October 28 sent follow-up from the newer shared CURRENT.md and preserved email body; Gmail reverified SENT ID `1a1831bdd90a71c3`. Friday/Tuesday proposals resolve to October 30/November 3, without an agreed time. No new customer evidence or call. Current restrictions, validation and qualification gaps unchanged. Daily automation now reads/syncs this private repository and includes Gong collection.

## Source index

### Daily refresh sources (2026-10-28)

- [Abhi: Python SDK and rebuilt mortgage workflow shared, October 27 22:39 Eastern](https://mail.google.com/mail/#all/1a18061127d8caff) — message `1a18061127d8caff`, thread `1a161c2f5b11ff2a`; full reply read, quoted history deduplicated. Internal report of workflow attempts; no inspected result artifacts.
- Vinnie follow-up DRAFT `1a17eb0a291afd15`, October 27 14:47 Eastern — metadata/snippet only; not sent.
- Attio note `ef20c8de-8a76-42a5-a537-21d2369215ca` on deal `686ad174-1bac-4dd6-b9ea-8cc8d0c0c30d` — created for this material update after checking existing notes.

### Daily refresh sources (2026-10-26)

- [Harshit reports upload-host and Bun restrictions](https://mail.google.com/mail/#all/1a177a7363742643), October 26, 05:59 Eastern.
- [Abhi provides supported alternatives and Python/TypeScript clarification](https://mail.google.com/mail/#all/1a1783286bc27470), October 26, 08:32 Eastern. Example URLs/credential details excluded.
- [Vinnie testing/code/session follow-up SENT](https://mail.google.com/mail/#all/1a175ededb17d8dc), October 25, 21:58 Eastern.
- All messages in thread `1a161c2f5b11ff2a`; Attio note `e621e276-ec3d-4aab-a8d7-bf54ee454549`.

### Daily refresh sources (2026-10-22)

- [Abhi API beta onboarding, October 22 at 02:59 Eastern](https://mail.google.com/mail/#all/1a16268a7b74c1d0); secure installation credentials remain in source email.
- [Vinnie sent follow-up, October 22 at 00:00 Eastern](https://mail.google.com/mail/#all/1a161c455d302167); thread `1a161c2f5b11ff2a`.
- [Full October 21 customer transcript](https://notes.granola.ai/d/d2bcfc10-2503-49bf-a8b8-b7aa774f1817), re-read without truncation. Attio meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2`, recording `da1b5069-65ae-4dca-9c4a-85a1215cc3c1` failed/no transcript; same event.
- Opportunity note `dce0b283-5054-4936-bbb4-5c18cbffc8ce`.
- Known-event notification/internal-forward IDs deduplicated: `1a15fdface008814`, `1a15fcf8da2bf450`, `1a15f608f9573f11`, `1a15f27f38339e54`, `1a15ed70376c9088`, `1a15ecad5790dd78`, `1a15ebf5ad8f7842`, `1a15eaf50168ef86`, `1a15e8fa1def9229`. No attachments or meeting credentials retained.

### Daily refresh sources (2026-10-20)

- [Vinnie customer-thread follow-up, October 19 at 16:13 Eastern](https://mail.google.com/mail/#all/1a155cbe8573af9c); thread `1a152b2c835dbace`. SENT; SDK/API delay explanation, purchase-path questions and minutes. No SDK/docs attached.
- [Separate direct follow-up, October 19 at 15:25 Eastern](https://mail.google.com/mail/#all/1a155a09fdb8dda0); same substantive content, deduplicated.
- Revised-date RSVP IDs: Ryan `1a1548afc7c6e64e`, Abhi `1a1553c358c4fc39`, Josh `1a1557915bd9fcd8`, already verified October 19; no new attendance inference.
- Attio meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2` unchanged October 21, 13:05–13:50 UTC. Opportunity note `ad597548-3e5b-44f2-bda9-0021f813020b`.

### Daily refresh sources (2026-10-19)

- [Santhosh confirms missing SDK documentation, requests EU GA and minutes, and asks to reschedule](https://mail.google.com/mail/#all/1a152b2c835dbace).
- [Deepika repeat decline](https://mail.google.com/mail/#all/1a15261636381971), October 19.
- Attio meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2`, now October 21 13:05–13:50 UTC; opportunity note `97dfb23f-8a26-4118-a6e4-285cdcea3fd7`. Draft message IDs `1a1542960732e843`, `1a154476abf99c6f` are not evidence of delivery.

### Daily refresh sources (2026-10-17)

- [Abhi accepts October 19, sent October 16 at 20:20 Eastern](https://mail.google.com/mail/#all/1a1473aefbb4b77b).
- Attio meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2` unchanged; opportunity note `49a557ad-9e8a-4360-add2-f91ac0621d10`.

### Daily refresh sources (2026-10-16)

- [Ryan accepts October 19](https://mail.google.com/mail/#all/1a140e0567b33681) and [Abhi replies Maybe](https://mail.google.com/mail/#all/1a1404181cb7e66b), both October 15.
- Attio meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2` unchanged; opportunity note `b7fae631-6ed0-4884-981c-701ffe97efe9`.

### Daily refresh sources (2026-10-15)

- [Harshit accepts October 19](https://mail.google.com/mail/#all/1a13e9ce4acfedca), [Josh accepts](https://mail.google.com/mail/#all/1a13b0d2e4fd9b41), [Deepika declines](https://mail.google.com/mail/#all/1a13e36552f9ecca).
- Attio meeting `a79c90e0-2e58-4dce-b57c-f2b0817c99c2`: October 19 13:05–13:50 UTC. Opportunity note `9c5af6cd-7afe-49fd-adf1-a31b4049243c`.

### Melanie leadership DM (verified 2026-10-14)

- Slack DM channel `D0BLAT9SMGV`: Vinnie's commercial summary/join request `1791914375.139979`, call recap `1791914384.108189`, Melanie's response `1791955104.263319`. Read the direct DM history. [Vinnie's summary](https://reductoai.slack.com/archives/D0BLAT9SMGV/p1791914375139979), [Melanie's response](https://reductoai.slack.com/archives/D0BLAT9SMGV/p1791955104263319).

### Daily refresh sources (2026-10-14)

- Full Attio customer recording `18815460-4b18-479d-8abd-376a061fb56e`, meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9`; October 13 09:04:36–10:07:32 Eastern. Same event as Granola `5d0b0df4-1e9b-4731-8d49-94a1d3deab42`.
- Completed-call opportunity note `e1d5a4c1-09a8-451f-8aae-8b0b399125df`.
- New email metadata reviewed/deduplicated as notifications for already-known events: Abhi tentative RSVP `1a136213aaba3fc7`, Josh debrief invite `1a135ec10a561b72`, Zoom recording notice `1a135c78f2d049de`, Gong notice `1a135c4f1c1428de`, Josh acceptance `1a135b6bd17c668d`, Circleback notes notice `1a1359abf633cf3c`. No recording URLs or meeting credentials retained. No derived email summary used instead of the full transcript.

### October 13 completed-call and debrief sources

- [Customer call, 2026-10-13 at 09:05 Eastern](https://notes.granola.ai/d/5d0b0df4-1e9b-4731-8d49-94a1d3deab42), meeting `5d0b0df4-1e9b-4731-8d49-94a1d3deab42`; Granola notes and full transcript read. Supersedes partial-call-only source status.
- [Vinnie/Josh debrief, 2026-10-13 at 12:00 Eastern](https://notes.granola.ai/d/21bd45ab-03d8-4f4c-a85f-51b2fe0be25c), meeting `21bd45ab-03d8-4f4c-a85f-51b2fe0be25c`; notes and full transcript read. Internal judgment separated from customer commitments.
- Granola meeting list searched October 5–13; customer call and later internal debrief are the latest relevant available results. Gong not queried; Gmail/Attio not rechecked beyond morning coverage.

- **2026-10-13, call in progress:** User supplies a partial transcript establishing access/customer attempts, five-packet/91-rule evaluation scope, claimed field/rule ground truth, proposed four-week timeline, and prerequisites for self-service workflow building, stepwise output, report/export and Python execution. Latency/credit/GA questions and business action after a pass remain unresolved. No final call outcome inferred. Source: user-pasted transcript in this Hexaware chat; private sample identities and values omitted.


### October 13 partial customer-call source

- User-pasted “Hexaware<>Reducto Atlas Workflow Testing and Next Steps” transcript, dated **2026-10-13**, supplied while the call is ongoing. Local attachment: `/Users/vinniesfolder/.codex/attachments/52a01d33-96c0-4eb5-80a3-f929d605ffe9/Pasted text.txt`. No recording ID or durable meeting URL supplied. Summaries omit private sample identities, document values and raw customer data.

### Latest refresh sources (2026-10-13)

- [Santhosh acceptance](https://mail.google.com/mail/#all/1a135403aca37ea3) and [Deepika acceptance](https://mail.google.com/mail/#all/1a1353febefb2b1c), October 13.
- [Abhi initial acceptance](https://mail.google.com/mail/#all/1a132ab412256bee) and [later tentative response](https://mail.google.com/mail/#all/1a132c9b3d4c028b), October 12 Eastern.
- Attio meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9`, retrieved October 13: 13:05–13:50 UTC. Opportunity note `7af54ac6-6543-4ba0-9284-2f5fa84dc530`.

### Internal preparation sources (2026-10-12 evening)

- [Reducto Design System export reference for Claude Design, October 2](https://reductoai.slack.com/archives/C08U6KF4AGM/p1790953106426999); channel `C08U6KF4AGM`, thread `1790953042.440159`. Read public thread during October 12 design revision. Repository README retrieval failed with 404; location is thread evidence, not independently verified token content.
- [Reducto Brand Assets folder](https://drive.google.com/drive/folders/1rBkVrSxkt1Bl1lLXg8It-LFfT8QZpASz); Drive metadata and direct child folders read during October 12 design revision. No customer materials or raw sample data copied.

- [Atlas POC kickoff: discovery, success criteria, and FDE alignment with Josh](https://notes.granola.ai/d/f3d22dcf-719a-455d-88dc-c535c90d5b02); Granola meeting `f3d22dcf-719a-455d-88dc-c535c90d5b02`, meeting timestamp 2026-10-12 at 16:52 Eastern. Notes and full transcript reviewed. Internal planning evidence, not a customer call or new validation result.

### Kickoff preparation sources (2026-10-12)

- [Vinnie's workflow-link reply to Deepika, sent 2026-10-12 at 09:40 Eastern](https://mail.google.com/mail/#all/1a130577bd0d3d59); message `1a130577bd0d3d59`, thread `1a0c220b3ce39246`.
- [Josh's internal Hexaware preparation invitation, 2026-10-12](https://mail.google.com/mail/#all/1a130c08265482b2); message/thread `1a130c08265482b2`. Hold: October 12, 17:00–17:15 Eastern.

- **2026-10-05:** At Vinnie's request, saved a follow-up email based on the 2026-10-05 customer transcript to Gmail Drafts, including his supplied workflow link and the written preparation questions. Gmail draft `r5091923972878134023`, message `1a10ddc8fa0dba0a`, thread `1a09ea7aa3b9dcf7`. Not sent; no calendar or workflow-permission changes performed.

### Prior refresh sources (2026-10-10)

- [Adit's executive outreach to Jith, sent 2026-10-09 at 11:30 Eastern](https://mail.google.com/mail/#all/1a121491e8288007); message/thread `1a121491e8288007`.
- Attio opportunity note `974377f0-3902-4651-a50b-8fb3fd778ba0`; October 13 meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9` unchanged.

### Prior refresh sources (2026-10-09)

- [DocuSign all-party completion notice, 2026-10-08](https://mail.google.com/mail/#all/1a11db1a7b67e1ea)
- [Deepika asks which environment Harshit should access, 2026-10-09](https://mail.google.com/mail/#all/1a1200427b0414aa)
- Attio material update note `1209b3fe-3328-45ac-91d5-5c519b096aa7`; October 13 meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9` unchanged in 2026-10-09 search.

### Prior refresh sources (2026-10-08)

- [Kaushal confirms Hexaware-side execution, 2026-10-08](https://mail.google.com/mail/#all/1a11a624c0297d9f)
- [Vinnie confirms resend request, 2026-10-07](https://mail.google.com/mail/#all/1a117d4aa429c940)
- [DocuSign void notice and reason, 2026-10-07](https://mail.google.com/mail/#all/1a117df297a6238e)
- [DocuSign copy notification, 2026-10-07; not proof of completion](https://mail.google.com/mail/#all/1a117de86541098e)
- [Josh accepts October 13 review, 2026-10-07](https://mail.google.com/mail/#all/1a1175e4052db712)
- Attio opportunity note `face31f9-f3a4-41da-a2a3-40a980f28e77`; next meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9` unchanged on 2026-10-08.

### Prior refresh sources (2026-10-06)

- [Kaushal confirms DocuSign non-receipt and requests legal-mailbox routing, 2026-10-06](https://mail.google.com/mail/#all/1a1100f8fbb35cbb)
- [Vinnie's sent workflow link and preparation questions, 2026-10-05](https://mail.google.com/mail/#all/1a10de06e96d55f8)
- Attio next meeting `df9bf08d-bee1-45e8-94d8-d9a0bcac62f9`, retrieved 2026-10-06: 2026-10-13T13:00:00Z–13:45:00Z (09:00–09:45 Eastern). No RSVP inference.
- Opportunity refresh note: `dc258c9d-5c46-4f5a-87ef-a7de4b3c730e`.

### Prior refresh sources (2026-10-05)

- Attio meeting `88fc608a-4658-47bb-a062-33f7b629e7b0`, full recording `fb2868b7-98c3-47e1-a6ed-e6f92b1e8584` — 2026-10-05 customer workflow review.
- Same meeting ID, recording `1312a03a-ffb1-4c9d-b21a-472239fc3873` — 2026-09-25 audio checks only; reused meeting metadata must not be treated as separate substantive validation.
- [Customer legal accepts changes for signature, 2026-09-24](https://mail.google.com/mail/#all/1a0d22e118546914)
- [Vinnie reports permission to continue/share workflow, 2026-09-25](https://mail.google.com/mail/#all/1a0d83ff95caa430)
- [Vinnie states signed and promises access, 2026-09-28](https://mail.google.com/mail/#all/1a0e662a95a98f7c)
- [Signature chase, 2026-10-04 Eastern](https://mail.google.com/mail/#all/1a109a4a9f79f2f7)
- [DocuSign sender/receipt follow-up, 2026-10-05](https://mail.google.com/mail/#all/1a10c1f0e8c7afbc)
- Attio deal and future-meeting searches retrieved 2026-10-05; no future meeting returned through 2026-10-19. This is connector evidence, not proof no calendar hold exists elsewhere.

### Direct meeting sources

- [Circleback — 2026-07-16 initial demo](https://circleback.ai/meetings/dQNPuD9LCMpJeEsYmUzNs)
- [Circleback — 2026-08-25 POC reconnect](https://circleback.ai/meetings/edkoJE2dwKgT62epTquBr)
- Granola full transcripts retrieved on 2026-08-26 (the connector returned record IDs but no durable citation URLs):
  - `63f1ec01-4529-4849-9c82-b77b65c09370` — 2026-07-16 direct Hexaware demo (duplicate source for the first Circleback call).
  - `0d1091b2-9d81-49a4-ae32-fc6a1b0b3a70` — 2026-08-25 direct Hexaware POC reconnect (duplicate source for the second Circleback call).
  - `32cde4c6-1ce8-4942-974a-10f113c484e5` — 2026-08-12 internal Vinnie/Melanie 1:1.
  - `b884bb55-5daf-4ebb-81ae-fb292f26e28d` — 2026-08-21 internal Monster Deal Prep.
- Attio call recording retrieved on 2026-08-31:
  - Meeting `7a2913fb-55f8-4165-8685-f9b63c95df57`; call recording `b015452b-4354-4680-afb6-6aa3786ddfd6` — 2026-08-31 Hexaware <> Reducto POC Workflow Review.

### Email and calendar

- [Gmail — NDA/follow-up thread, latest execution confirmation](https://mail.google.com/mail/#all/1a038b666763ddb2)
- [Gmail — Harshit sends business-rules workbook and eight-page sample, 2026-08-26](https://mail.google.com/mail/#all/1a03df9b43665137)
- [Gmail — Atlas workflow access and trial-agreement thread, latest sent message 2026-09-01](https://mail.google.com/mail/#all/1a060262926141c8)
- [Google Calendar — 2026-07-16 initial demo](https://www.google.com/calendar/event?eid=MDRjbjFtOGI4MjI5cTVrOTU5a2FhNzcwZ2MgdmlubmllQHJlZHVjdG8uYWk&ctz=America/Chicago)
- [Google Calendar — 2026-08-25 reconnect](https://www.google.com/calendar/event?eid=MW9tZ2tubzRiaHVjcG0yMnRjNTZvMXBpNTggdmlubmllQHJlZHVjdG8uYWk&ctz=America/Chicago)

### Drive

- [Hexaware POC plan](https://docs.google.com/document/d/1D472F_YcJC6XwU9nraz8jt4nckAygH3dctWS_lMddYc/edit)
- [Monster Deal Prep — Hexaware](https://docs.google.com/document/d/1sWflb1c-p7DlS6EXXBO4YHow8eY-kPfR8Hy6lcJ5DSg/edit)
- [Hexaware–Reducto account POV](https://docs.google.com/document/d/1HLpbppRaa-L5PFux-cZ2DkPFQ2lgqiWD/edit)
- [Fully signed NDA PDF](https://drive.google.com/file/d/1LUGgAJyMdReNqeuxcYaDkzudMNfzS-kA/view)

### Slack

- [Initial internal account/use-case summary](https://reductoai.slack.com/archives/C0B2A12EJUR/p1785430617401869?thread_ts=1785427441.835629&cid=C0B2A12EJUR)
- [Carlyle multi-threading discussion](https://reductoai.slack.com/archives/C0BLTPHPNUF/p1785526654766129)
- [Legal review and redline thread](https://reductoai.slack.com/archives/C0A7HKLLC4X/p1785796470221719?thread_ts=1785332491.747329&cid=C0A7HKLLC4X)
- [Post-NDA sales summary](https://reductoai.slack.com/archives/C0B2A12EJUR/p1787267283854579?thread_ts=1787261231.727409&cid=C0B2A12EJUR)
- [2026-08-21 forecast](https://reductoai.slack.com/archives/C0BMY7VU84X/p1787346876862019?thread_ts=1787343163.391329&cid=C0BMY7VU84X)
- [2026-08-24 leadership pre-call recap](https://reductoai.slack.com/archives/D0B9FAS2V5G/p1787586864671839)
- [2026-08-24 trial usage check](https://reductoai.slack.com/archives/C09UM59D9DY/p1787603224429109?thread_ts=1787602904.388839&cid=C09UM59D9DY)
- [2026-08-25 end-of-day status](https://reductoai.slack.com/archives/C0BDD08CXJS/p1787692688605069)

### CRM and search coverage

- Attio company record: `d39fca91-a751-41bb-8bbc-3e712d62af36`.
- Attio current deal record: `686ad174-1bac-4dd6-b9ea-8cc8d0c0c30d`.
- An older opportunity link appeared in Slack as `549bef15-7925-4ada-bcdd-cb9908bebba9`; likely a pre-migration/parallel record.
- Notion search produced no unique Hexaware-specific page beyond Slack/Drive-connected results.
- Circleback email search was unavailable because no email account is connected to Circleback; Gmail was queried directly instead.

## Source-quality notes

- **October 28 evidence:** Abhi’s October 27 email is direct evidence that engineering sent Python SDK instructions and workflow-definition links and reported a rebuild. The SDK/code contents and customer install/run success were not independently inspected. His analytics observation is an internal report of attempts, not verified telemetry, customer acceptance or a technical pass. No scores attached to the reply. Earlier no-Python-SDK/pending-rebuild statements are dated history, superseded only as described above. Secure credential and ZIP links remain in source email.

- **October 26 evidence:** Harshit directly confirms customer network/software-install restrictions. Abhi directly describes supported alternatives and current Python/TypeScript capabilities; customer success, security approval and resolved rule/reporting issues remain unverified. Vinnie's sent encouraging-results statement is an internal seller claim without inspected scores/artifacts. Do not convert it into a technical pass, completed code delivery or scheduled session.

- **October 22 evidence:** Abhi email establishes beta onboarding/docs were sent, not successful customer installation/execution. TypeScript is explicit; Python interoperability needs verification. Seller assurance of production readiness in the October 21 call is a promise, not a measured result. Attio transcription failed; Granola supplies full coverage. Credential material excluded.

- **October 21 review:** Primary customer and internal transcripts concern separate events. Qualitative extraction endorsement is not a numerical threshold pass. Missing reference files are a diagnostic lead, not a full explanation of all mismatches; prompt/context-load explanations remain hypotheses. API rebuild is planned, not completed. User's subsequent completion/access update supersedes the earlier “almost ready” status for the feature, without establishing delivered access or GA. “Abby” is normalized to established Abhi Arya identity. No raw sample values, packet identities, documents or credentials retained.

- **October 19 re-evaluation coverage:** Circleback full customer transcript is primary evidence; its summary's “internal mortgage underwriting” phrasing does not establish a funded internal production workload. Engineering Slack is primary evidence of internal readiness assessments, not customer agreement or a guaranteed release schedule. October 16 self-email is a dated CRM-derived forecast report, not live field verification; retain the older deal-record contradiction. Gong search feature unavailable; Circleback/Gmail/Slack used directly. User's new SDK/API explanation is consistent with engineering direction but exact customer access/date remains unconfirmed. No raw customer documents, sample values or meeting credentials retained.
- **October 14 leadership DM:** Direct Slack history verifies internal communication and Melanie's question. It does not establish a customer purchase decision, leadership approval of resource limits, or Melanie's attendance. Preserve the distinction between the proposed four-week evaluation and a started/agreed evaluation clock. The December 31 deadline is Vinnie's commercial concern, not a customer commitment.
- **October 13 completed primary transcripts:** Customer call and internal debrief now supersede partial-call-only status. Customer System audio groups multiple people; attribute by conversational context, not a repeated channel label. Internal Josh blocks are explicitly named; Vinnie's role follows this chat's identification and context. Participant metadata does not establish Abhi spoke/served as FDE. No transcript/sample raw data is stored here.
- **Summary overstatement corrected:** Granola customer summary calls the mortgage workload an internal ~100K-documents/month use case and characterizes sparse schema as a root cause. Transcript supports a prompted customer affirmation of the internal-volume reference, followed by demo/COE discussion; scope/cadence/production intent remains ambiguous. Sparse schema is a tentative diagnosis. GA/EU roadmap and key-control statements are seller estimates pending engineering confirmation. The internal summary's removal-from-forecast action is a proposed decision, not a verified mutation.
- **Scoring/timing limits:** 90% is proposed against ground truth; do not apply it independently to all rule outcomes without confirmation. Four weeks is proposed; no start is established. October 19 at 09:00 Eastern was verbally agreed; October 15 calendar evidence supersedes that with 09:05–09:50 Eastern. Staffing and actual attendance remain unverified beyond the recorded RSVPs.


- **October 13 live transcript:** Direct customer discussion supplied by the user, partial and ongoing. Speaker labels group several participants as “Them,” so attribution follows explicit conversational context rather than assuming one speaker. Reported dataset coverage and UI/run observations are customer statements, not independently audited artifacts or reproduced failures. Preserve ambiguous page units and rule-inventory arithmetic; no final acceptance, workshop date or evaluation start is inferred.

- Highest confidence: direct customer transcripts, customer/procurement email, signed NDA artifact, calendar event metadata.
- Medium confidence: internal Slack summaries, forecast entries, Granola/Circleback summaries, Attio interaction/identity records.
- Working assumptions only: derived account POV, public-stack research, inferred spend, inferred title/authority, and any volume not tied to a direct customer statement.
- **2026-10-08 WhatsApp evidence:** the user-supplied screenshot is direct customer-message evidence, not independently fetched from WhatsApp. Its Today label is interpreted using this chat's 2026-10-08 date; “tomorrow” becomes 2026-10-09 and Monday becomes 2026-10-12. The 90% statement supplies a target, not a measured result or fully defined acceptance metric. Limited ground truth exists according to Santhosh, but no files or intermediate/final-output coverage are established. This later evidence supersedes the morning refresh's absence of a numerical target or ground-truth availability confirmation; the morning refresh remains a historical source check.
- Source conflicts are preserved above. Do not silently convert the $0 Attio record into a $100K fact, treat 1M documents as current steady state, or treat the Unstructured-spend claim as customer-verified.

- Coverage as of 2026-10-29, 08:59 Eastern: Gmail after October 27/before October 30 returned two already preserved emails (`1a1831bdd90a71c3`, `1a18061127d8caff`), no next page. The sent follow-up body was read from preserved source evidence and SENT metadata reverified in Gmail. No new customer reply, results or commercial commitment. Attio title search October 27–29 12:59:14Z returned zero recordings; participant-OR meeting search through November 12 00:00 UTC returned zero meetings, both exhausted. Gong account Hexaware October 27–30 returned zero calls; seven historical transcripts already archived. No new access failure; prior Attio failed transcript covered by Granola/Gong. Slack/WhatsApp and code/analytics not refreshed. No CRM note warranted for already recorded seller follow-up alone; no deal-field writes, outbound messages or calendar changes. Repository paths replace the old ChatGPT folder; automation updated accordingly.
- **2026-10-12, 16:31 Eastern kickoff-preparation check:** Gmail search from 2026-10-10 returned Vinnie's October 12 workflow-link reply and Josh's internal preparation invitation, both read directly. Pagination exhausted. No new customer response or ground-truth delivery found in that search. This supersedes the morning check's no-new-email status, without establishing usable access, activation or validation. Attio and meeting transcripts were not re-queried during this preparation. Agenda, scorecard method, proposed roles and future milestones are planning recommendations, not newly agreed customer requirements.
- **2026-10-12 evening internal-call review:** Granola notes and full transcript read for `f3d22dcf-719a-455d-88dc-c535c90d5b02`. Josh is explicitly identified in system-audio blocks. Microphone-side preparation points are attributed to Vinnie from this chat's identification of his own call and the conversational context, not from the recorder identity alone. Summary transcription variants of Santhosh/Harshit are normalized to established project identities. The call's unzoned “6 AM” references do not change the verified **09:00 Eastern** customer hold. Its “V0 to V1” iteration language differs from earlier “V1” demo naming; no new version history is inferred. Internal claims of access provided and parsing/extraction proven coexist with unverified customer execution and absent measured acceptance results. Sample inconsistency descriptions are not independently audited; sample identities/raw data are omitted. Other account discussions are excluded from Hexaware planning.

## Daily maintenance

- Active automation: `daily-hexaware-opportunity-refresh`, created 2026-10-05, attached to this chat; scheduled daily at **09:00 America/New_York**.
- Refresh this file from new direct customer email/transcript evidence, retain source IDs and contradictions, and add material updates as Attio opportunity notes. Notify only on meaningful changes or required action.
- Attio deal-field writes were denied on 2026-10-05; do not repeatedly retry unchanged permissions. The field-limitation note is `f878c52a-f795-4acd-b334-178f8c5d73fa`.
- Daily refresh never sends customer messages or creates customer meetings. It observed a sent follow-up on 2026-10-05 at 17:02 Eastern and an existing October 13 meeting on 2026-10-06. Earlier draft-only/no-hold status is superseded.
- Last meaningful notification: **2026-10-28** — Python SDK setup and rebuilt Python/TypeScript mortgage-workflow links sent by Abhi; internally reported workflow attempts still lack customer-confirmed success and measured validation. Memory/Attio updated; next verify installation/execution and rule results. No outbound messages or calendar changes. Do not repeat unchanged alerts.


## October 29 evening source log

Archived three visible messages from the text-drafting conversation and re-read Gmail thread 1a161c2f5b11ff2a. All seven previously archived message IDs remain present, ending with Vinnie’s SENT message 1a1831bdd90a71c3 on October 28. Full available HTML is additionally preserved in the dated recheck; secure installation/download links are redacted. No code, customer samples, private ZIP contents or source-system edits were performed. The broader 08:59 source check remains a separate dated review.

## October 30, 2026 — Monday walkthrough invited; reply saved in Gmail Drafts

Harshit’s October 30 email confirms attempted testing and asks for an end-to-end walkthrough because the team may not be using Atlas correctly; he specifically wants help navigating results and identifying key outputs to validate. Calendar now shows **Monday, November 2, 10:00–10:45 a.m. Eastern** for “Hexaware<>Reducto Atlas Session and Testing,” superseding the earlier “proposed, not booked” status. Customer RSVP is not verified.

Saved an **unsent reply draft** to Harshit, copying Abhi, Santhosh, Deepika and Ryan in the existing “Atlas feedback and next steps” thread. Draft `r8810545979890040730`, message `1a18eba66d27d298`, thread `1a161c2f5b11ff2a`; Gmail DRAFT label and thread placement independently verified. No email sent.

Proposed agenda: Atlas API/Python SDK and setup, rule-level outputs/citations and expected-outcome validation, repeatability/reporting, integration/deployment gaps, and clear owners/next steps. These are agenda proposals, not agreed acceptance criteria or proof of production readiness. Ask Harshit to bring unclear/unexpected examples and available expected rule outcomes. Remaining work: use the walkthrough to validate an end-to-end run, establish scored repeated-run results and a concrete plan for remaining gaps.

- [Exact email draft](outputs/2026-10-30-harshit-monday-walkthrough-reply.md)
- [Customer email and calendar evidence](sources/email/2026-10-30-harshit-walkthrough-request.md)
