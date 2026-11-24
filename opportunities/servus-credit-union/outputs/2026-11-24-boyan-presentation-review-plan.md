# Servus — Boyan presentation review, November 24

**Scheduled:** today, November 24, 2026, **4:00–4:45 PM America/New_York**. Granola calendar identifies Boyan Marinov, Cuong Lieu, Gary Leung, Yichuan Cao, Ryan Clymer and Vinnie as invitees. [Preserved mailbox evidence](../sources/email/2026-11-23-testing-results-and-presentation-review.md) records Boyan and Yichuan accepting and Quamran tentative; invitees are not confirmed attendees. Source transcripts render some names inconsistently; use the calendar spellings.

**Goal:** equip Boyan and Cuong for Friday, November 27, with a clear recommendation, an honest comparison and a named plan to close remaining architecture/security questions. The earlier prep characterized Friday as an internal guidance readout; yesterday's call describes an infrastructure committee. Confirm the exact requested decision. It is not an established purchase or budget approval.

## Suggested opening

Suggested wording, not a transcript quote:

> Yesterday established that both approaches produce strong results on the tested files. Today I'd like us to resolve the Databricks and review workflow, make the full costs comparable, and agree what you want the committee to decide Friday. Boyan and Cuong, what recommendation are you planning to make, and what is still missing for you to support it?

## Before 4 PM — Vinnie and Ryan

1. Confirm Ryan can attend and lead the architecture portion. Verify Cuong, Yichuan and Gary can participate; calendar inclusion alone is insufficient. If an evaluator is absent, identify who can validate that evaluator's requirements and when.
2. Prepare one architecture slide: document intake → extraction → staged output → human review/approval as required → approved Databricks records. Treat this as a discussion outline, not a confirmed integration design. Identify who owns storage, orchestration, review UI, database write, permissions, retries and support. Bring an actual example or engineering-verified reference; previous integrations do not prove this implementation works.
3. Bring a written deployment comparison for SaaS, Hybrid and on-prem. Have engineering verify Azure support, where storage and inference execute, networking, residency, retention, subprocessors, SSO and operating responsibilities for the exact offered configuration. State unknowns and owners. Do not imply customer storage automatically means all inference is in Servus's tenant or Canada.
4. Confirm the commercial table internally: USD; $20 per 1,000 pages; covered endpoints/configuration; any separate charges; fixed fee by deployment; annual versus one-time treatment; year-two terms; included support and implementation. Yesterday's spoken terms are not an executed contract. Have an approved answer on the fixed fee before proposing a concession.
5. Confirm whether yesterday's deck was actually delivered. A targeted fresh Gmail search surfaced seller drafts, which do not establish delivery. Use the current customer-facing version, not automatically the older November 2 executive vision deck. This task did not inspect or edit the current deck. Prepare a short committee summary with results, architecture, costs, open risks and the decision requested.

## 45-minute agenda

| Time | Lead and questions | Desired output |
| --- | --- | --- |
| 0–7 min | **Vinnie → Boyan/Cuong:** Is Friday choosing a vendor, approving architecture diligence, or authorizing a pilot? Who presents, recommends, approves budget and can block it? What happens after Friday? | Exact committee ask, decision roles and subsequent gate. |
| 7–22 min | **Ryan → Cuong/Yichuan:** Walk one file through extraction, validation and Databricks write. What has already been tested on each option? Which schema/table receives approved values? When does a human intervene? How do corrections, citations, access controls, duplicate writes and failures work? What specific evidence makes this acceptable? | One agreed target design or a bounded validation task, test owner, acceptance evidence and due date. |
| 22–28 min | **Ryan/Vinnie → Gary:** Which deployment constraints are mandatory? Is SaaS acceptable? Is the requirement customer-owned Azure storage, in-tenant execution, Canadian inference, private networking or some combination? Which security questions remain and who clears them? | Viable deployment route and explicit unresolved security gates. |
| 28–38 min | **Vinnie → team:** Reconcile actual sample usage and projected Treasury total cost. What internal implementation, review, maintenance, monitoring and support remain? What does the fixed fee cover? Is broader infrastructure in scope now or a later request? | Comparable cost boundaries, credible base case and commercial follow-up owner. |
| 38–45 min | **Boyan/Cuong rehearse; Vinnie closes:** Explain the recommendation as the committee will hear it. Which objection is hardest to answer? What evidence is still missing? | Revised committee summary, owners/dates and the next decision checkpoint. |

## Questions worth getting answered verbatim

These are proposed questions, not customer quotes:

- **Boyan:** “If both designs meet your requirements, what would make you recommend Reducto? What would make you recommend the internal build?”
- **Cuong/Yichuan:** “For each option, what remains to build, who would own it, and what is a realistic implementation estimate? What would demonstrate that the Databricks requirement is met?”
- **Gary:** “Which deployment constraints are hard requirements, and what written evidence do you need to clear them?”
- **Boyan/Cuong:** “Is the $50K fee the blocker, or is it unclear what it buys? If that were resolved, what else would prevent a recommendation?”
- **Boyan:** “If you want shared document infrastructure, which next workload has an owner, approximate volume and a funding path? Should that be part of Friday's decision or kept for later?”

## Cost discussion to bring

Show the same eight files, USD, page counts, actual/modelled usage, latency boundaries, included processing stages and review effort. State that Boyan reports similar aggregate sample cost and strong outputs, with a minor internal quality edge. Do not call this an accepted production benchmark or generalize the observed roughly 24-page average into a universal break-even point. Confirm the actual competitor model/version instead of repeating the inconsistent transcript labels.

Using Boyan's rough Treasury volumes at the discussed $0.02/page, usage is **$6,000 for the 300k-page backfill**, **$1,800 per 90k-page recurring year**, or **$7,800 for both**. If $50K recurs annually, those last two totals become **$51,800** and **$57,800** before other charges. Fee recurrence, endpoint scope, deployment eligibility and inclusions need verification. Financial-statement sample costs do not establish credit-application costs. See the [critique's assumptions](2026-11-24-last-call-critique.md).

Do not lead with another per-page discount. First determine the least costly deployment that meets the actual requirements and the measurable implementation/operating advantage. If economics still fail for Treasury alone, say so internally and consider an approved phased offer or qualify a funded broader scope. Do not assume speculative expansion will justify the fee.

Split math at the discussed equal rates is unfavorable: 89 × $0.02 for Split plus 7 × $0.02 for Extract is $1.92, versus $1.78 for extracting 89 pages. Page selection could be investigated only if its full cost and retained evidence are verified; it is not an established savings claim.

## Close with a concrete next step

Suggested wording:

> Let me read back what is ready for Friday, what remains provisional, and who owns each remaining item. If the architecture and commercial questions are resolved, is Reducto the option you intend to recommend? If that is still undecided, what specific evidence would settle it? What is the next decision checkpoint after the committee?

Record named owners and actual agreed dates during the call. Seek a plan with Boyan/Cuong for the committee recommendation, Ryan plus the Servus architects for technical evidence, Gary for security questions, and Vinnie for written terms/deck. These are proposed responsibilities until accepted. Agree the next checkpoint while together, allowing time for a Friday outcome; do not presume US Thanksgiving availability.

## Evidence and boundaries

- [November 23 full available Gong transcript](../transcripts/meetings/gong/4619916970314337916.md): 02:37–04:40 quality/architecture; 08:04–11:30 price/currency; 13:16 Split correction; 18:54 integration gate; 20:06 premature concession; 22:01 fixed-fee objection; 23:25 expansion limits; 27:29–29:30 committee and follow-up.
- [November 18 customer volume assumptions](../sources/email/2026-11-18-phase2-eight-statements.md).
- [Fresh Granola notes and calendar snapshot](../sources/granola/2026-11-24-testing-review-and-calendar.json) and [source registry](../sources/2026-11-24-call-critique-evidence.json).

No new deck content, approved discount, security clearance, integration acceptance, customer purchase, current CRM change or sent communication is established by this preparation.
