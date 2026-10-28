# H&R Block engagement plan and open questions

As of 2026-10-22. Recommended actions below have not been sent, scheduled, assigned to colleagues, or written to CRM. This project is the working record; [internal account evidence](research/internal-account.md) preserves source dates and the closed-lost history.

## Recommended next conversation

**Purpose:** decide whether to reopen a narrowly scoped evaluation, and whether it is an Atlas or direct API opportunity.

**Route:** Vinnie coordinates the existing relationship with Bob. If Bob has capacity and sees a current gap, ask him to bring Mike Brown and the person accountable for assisted-tax preparation/review outcomes. Abhi can explain what the earlier workflow actually did; Annabeth can help recover NDA/trial history. The named participants are suggested based on prior involvement, not new assignments.

Suggested agenda, with sequence more important than duration:

1. Revisit the September timing pause and what changed. Confirm whether the work that displaced evaluation now addresses the same problem.
2. Walk through one brokerage packet that still takes extra work, from upload and interview data to extracted fields, professional corrections and final accepted system record. Compare one ordinary packet.
3. Separate extraction errors, document inconsistencies, unavailable client information, UI/import limitations and tax judgment. Identify which work a new component can actually remove.
4. Confirm owner, baseline, document mix, existing checks, expected output, review location and the real release/security window.
5. Select the next step: no action/nurture, an API benchmark, a current configured Atlas intake/check/webhook workflow, or an explicitly scoped newer API design partnership.

## Open questions and decisions

| ID | Question / missing evidence | Best source to resolve it | Decision affected | Status |
| --- | --- | --- | --- | --- |
| Q01 | Has Bob's evaluation capacity or priority changed since Sep 2? | Bob via Vinnie | Whether to restart at all | Open |
| Q02 | Who owns the residual assisted document-work outcome, and is it part of the FY2027 consultative pilot? | Bob/Mike plus assisted product/operations | Business sponsorship | Open |
| Q03 | Which brokerage forms/sections still cause corrections, and how frequently? | Current logs, representative approved cases, preparers | Addressable scope | Open |
| Q04 | How much active time is checking/rekeying versus waiting for the client or interpreting tax law? | Workflow observation and baseline timing | Incremental Atlas value | Open |
| Q05 | Which interview/case fields define expected documents and authoritative client/year IDs? | Intake/product owner, Tax Institute reviewer | Safe completeness criteria | Open |
| Q06 | Can current Atlas API intake/webhook output support required orchestration with review in H&R Block? | Reducto product/SE and H&R integration owner | Current product versus roadmap | Open |
| Q07 | Is Atlas-managed review or programmatic configuration required inside H&R Block's app? | Bob and UI/product owner | Broader API/design-partner dependency | Open |
| Q08 | What are the current late-2026 change freeze, testing and procurement windows? | Mike/product/release lead | Timing; July estimate is superseded | Open |
| Q09 | What security questionnaire, agreement scope, retention, access/audit and deployment requirements apply specifically to Atlas? | Bob's vendor-risk route and Reducto legal/security | Feasible data/deployment route | Open |
| Q10 | What exact production acceptance criteria and budget authority follow a successful test? | Business sponsor, procurement, Mike | Qualified opportunity/purchase path | Open |
| Q11 | What current performance should a challenger meet by document class and channel? | Engineering baseline: accuracy, tail latency, cost | API economics and fit | Open |
| Q12 | Who owns packet-level completion, repeated/corrected webhook events, failed inputs and re-review? | Integration owner and operations | Reliable downstream handoff | Open |
| Q13 | Who owns Block Advisors readiness/catch-up service, and what are its tools and unit economics? | Small-business service leader and bookkeeper | Separate H2 opportunity | Open |
| Q14 | Is notice intake sufficiently recurring/centralized, and who validates dates and case linkage? | Tax Notice Services operator | H3 advance/reject | Open |
| Q15 | Has any other H&R contact replied outside searched sources? | Existing account team | Coordination, avoid duplicate outreach | Open |

## Proposed work order

| Order | Action | Accountable role to confirm | Concrete output / completion test |
| --- | --- | --- | --- |
| 1 | Reconcile relationship and old demo with account owner | Vinnie; Abhi/Annabeth as prior participants | One agreed current status, old artifacts, outstanding security item and contact path |
| 2 | Validate current Atlas delivery route before describing capabilities | Reducto product/SE | Demonstrable input/output/review contract; current versus roadmap separation |
| 3 | Requalify Bob's timing and business problem | Vinnie with Bob | Customer-confirmed restart or next trigger; no assumed meeting or deadline |
| 4 | Identify outcome owner and a single narrow packet class | Bob/Mike and business lead | Named owner, expected output, sample permissions and metrics |
| 5 | Establish baseline and comparison design | H&R operator + engineering + Reducto SE | Agreed holdout, severity definitions, latency/cost budget, reviewer acceptance |
| 6 | Run an approved non-production evaluation only after scope/data route is agreed | Evaluation team to be named | Results with failures, total effort and Atlas-versus-API decision |
| 7 | Qualify or close the hypothesis based on evidence | Account owner and customer sponsor | Business case, buying path and actual next step; update project and authorized CRM work |

Do not use the old CRM amount as a new forecast. A demo, scheduled meeting, outbound email or public strategy announcement alone does not reopen or advance an opportunity.

## Messaging building blocks

These are draft examples to adapt, not sent messages. Keep the customer-specific history in one coordinated account thread. The snippets below are conditional opportunities, not proven outcomes.

**Three use-case ideas:**

1. Accurately parse brokerage 1099s into cited fields for professional review.
   Why: Bob identified the brokerage tail; measure accuracy against today's stack.
2. Reconcile tax-packet facts and route conflicting evidence for review.
   Why: tests Atlas's additional value after extraction.
3. Organize bookkeeping receipts and statements into reviewed expense schedules.
   Why: matches Block Advisors' separate preparation service; owner and economics need discovery.

**Leader opener:** Where does document checking still consume professional time? Asking because the planned consultative expansion makes the remaining exceptions worth separating from the work already automated.

**Doer opener:** Which brokerage packets still need corrections after Azure extraction? Asking because you described W-2s as solved and wanted structured output in H&R Block's existing interface.

**Trigger:** The August 11 earnings call described expanding the consultative pilot for tax season 2027. Ask whether that creates a relevant workstream for Bob's team; do not assert it does.

**Insight:** An extraction improvement and a reduction in total reviewer effort are different outcomes. Atlas must demonstrate the latter if it adds workflow overhead.

**Value hypothesis:** A reviewed, cited handoff could reduce rework on the hard packet tail while preserving H&R Block's application and professional judgment.

**Subject-line options:** brokerage packet follow-up; remaining document checks; a smaller evaluation scope.

**Peer proof:** No comparable, verified H&R Block Atlas production result or agreed head-to-head benchmark was found. Do not borrow unrelated customer metrics or claim superiority over their Azure deployment. A representative account-specific comparison is the proof to develop.

**Example LinkedIn message, for Vinnie to adapt:**

> Bob, has capacity opened up since we paused in September? I'd like to narrow the question to brokerage-packet checks and structured output into your existing UI. Is that still worth revisiting, or has the team solved it another way?

**Example email, for Vinnie to adapt:**

> Subject: brokerage packet follow-up
>
> Hi Bob,
>
> Has capacity opened up since the September pause? You described W-2s as solved and wanted structured results in H&R Block's existing interface.
>
> I'd narrow a restart to one brokerage-packet workflow: what still needs correction after extraction, which checks your team already handles, and whether Atlas would remove any remaining work. We'd first confirm the supported integration and review path.
>
> Would it be useful to walk through one current exception with you and the business owner, then decide whether a small evaluation is worth the team's time?

## Engagement and thoughtful gifting principles

The immediate useful contribution is a concise, account-specific comparison plan or a synthetic packet showing a traceable discrepancy and clean handoff. Do not build another tax-calculation demo or treat a fictional return as product proof. A working session that reduces evaluation effort is more relevant to the stated bandwidth objection than a generic campaign gift.

No personal preferences, gift acceptance rules or appropriate delivery arrangements have been established. If gifting becomes appropriate later, use explicitly learned interests and company-appropriate choices; do not infer private interests or use a gift to bypass a pause. Keep any proposed item, business rationale, known preference source, recipient choice and approval/purchase status in an engagement log. No gift or outreach is authorized by this research plan alone.

## Maintenance as evidence arrives

For every new call, email, evaluation result or public filing: record event date separately from capture date; link the primary source; label customer statements, seller interpretation and hypotheses; preserve contradictions; update the affected hypothesis and stakeholder role; then refresh the brief and decision log. A newer seller follow-up is not a newer customer position.

Refresh current roles before targeted outreach. Recheck product capability with the current guide and responsible product owner before promising a feature. When the planned December strategy update or new earnings material is available, use it to revise timing, not to infer a project budget. This project has no scheduled monitor; future updates occur when new evidence is brought into the work.

## Decision log

| Date | Decision | Basis | Revisit trigger |
| --- | --- | --- | --- |
| 2026-10-22 | Treat as requalification of a paused account, not greenfield outreach | Sep 2 customer pause and Closed Lost CRM state | New customer reply |
| 2026-10-22 | Lead with assisted brokerage exceptions through Bob | Direct June/July workflow evidence and known relationship | Changed problem, owner or priority |
| 2026-10-22 | Keep Atlas and API routes separate | Existing UI preference; current versus roadmap product distinction | Proven orchestration need and feasible contract |
| 2026-10-22 | Keep Block Advisors readiness as second, separate hypothesis | Explicit service, unverified owner and labor economics | Owner discovery and current case examples |
| 2026-10-22 | Park corporate operations and avoid generic W-2/Wave capture pitch | Weak account-specific evidence; incumbent capabilities | New evidence of unmet work |
