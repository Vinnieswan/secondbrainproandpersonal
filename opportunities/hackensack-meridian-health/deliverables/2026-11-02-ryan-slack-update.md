Ryan — here’s the Hackensack Meridian Health context ahead of our reconnect with Lane on November 2, 3:30–4:00 PM EST.

**Where the deal stands**
Salesforce and Attio both currently show Scope / Pipeline, $50K, with a January 15, 2027 target close. Those are our planning values; we haven’t established an approved customer budget or agreed pilot. Lane re-engaged October 29 after I introduced Reducto Office and accepted the meeting with you and me. Mike isn’t on the invite. September 17 is still the latest completed substantive customer review; October 6 was a no-show.

**The customer problem**
HMH’s Phase 1 oncology research nurses manually turn sponsor/CRO protocols into separate nursing visit guides/order drafts. These nurses also coordinate studies, see and consent patients, and support recruitment. Lane’s example was a 172-page protocol requiring about 12 separate visit orders.

The work goes beyond extracting test names: requirements are scattered across schedule-of-activities tables, footnotes and narrative sections. Each instruction needs the right visit, timing/window, conditions, exceptions, sequence and source citation.

Amendments are a core part of the use case. Lane’s example was an added CBC at Cycle 1 Day 14: the nurse has to identify the affected order, revise it and obtain provider validation. HMH wants both initial drafting and updates to existing orders. The aim is less preparation/rework and more nursing capacity; we haven’t measured savings yet.

**People and buying process**
Lane Glenn (lane.glenn@hmhn.org), Applications Analyst V, Epic Research & Cosmos, is our IT/research liaison and internal coordinator. Mike, the primary Phase 1 research nurse who requested this, is the key end-user evaluator. Lane wants the output in a familiar format before bringing him in.

Lane is not a confirmed economic buyer. The path she described is nurse endorsement and preliminary economics, then IT intake/review, applicable advisory councils—likely Clinical, AI and Research—and Enterprise Steering, where the VP of Health Apps presents. The budget owner, approval dates and procurement requirements still need confirmation.

Josh built the original workflows and has the historical SE context. Alina Kim is listed as Product FDE in the product tracker; her capacity, start date and deliverables need confirmation.

**What has been demonstrated**
Lane responded positively to selected extracted content in the September 17 V1, but wanted formatting improved before Mike’s review. That feedback doesn’t establish that the entire output is clinically correct.

The latest saved Atlas repair, verified just after midnight November 2, is materially further along. For BG-C0979-101 v2.0, Phase 1a monotherapy, Q3W, Cycle 1 Day 1, it assembles 54 source-linked instructions and 14 timing records. Generation and text read-back completed; the prepared content is retained, patient/dose/execution/signature fields remain blank, and the draft is waiting at manual review.

The key issue: it expanded to **18 pages versus HMH’s three-page example**. Text retention is verified; clinical accuracy, visual layout and nursing usability still require review. The verification uses version-specific protocol excerpts, so this doesn’t establish support for other protocols, regimens or visits.

**What remains technically open**
• Make the Word output concise and usable without dropping required conditions or timing.
• Resolve ECG postdose anchoring, PK/vitals sequencing, local timing-grid mappings, lab-panel/kit mappings and pharmacy/lab-manual dependencies with HMH reviewers.
• Finish source-reference cleanup and review unresolved/partial coverage. Coverage labels and assembly checks are not clinical validation.
• Build and test amendment-to-existing-order updates using a real paired example; this capability is still unvalidated.
• Confirm which artifacts need provider signature and how edits, versions and approvals are recorded. The original scope was paper/PDF visit guides, potentially scanned into Epic Media Manager; executable Epic order entry hasn’t been scoped.

We have the customer protocol and example order, plus internally reconstructed/converted templates. Receipt of an authoritative blank hospital template and paired customer amendment examples is still unverified. The older NOVA demo packet is mock material, not customer validation evidence.

**What I’d like us to accomplish**
Let’s use Office to review the actual output with Lane, agree what makes it ready for Mike, and book his evaluation. I’d like you to lead the technical review, surface the remaining product/FDE work, and help define a small, measurable evaluation.

Proposed next steps:
1. **You + Lane/Mike:** agree the output format, source-completeness checks, handling of unknowns and clinical review/sign-off owner.
2. **Lane:** confirm/provide the authoritative template, original protocol + amendment + affected orders, relevant local/manual inputs, and a delivery date for each missing item.
3. **You + Josh/Alina, subject to capacity:** define the implementation work and test the selected visit plus amendment update end to end. Agree how to test a fresh protocol before claiming broader support.
4. **Me + Lane/Mike:** quantify active/new trials, orders per trial, amendments per year, and actual drafting, correction and review time. The “3–4 hours” in older notes has an unclear denominator; we shouldn’t build ROI on it.
5. **Me + Lane:** identify the budget owner, budget cutoff, required governance meetings and preliminary commercial fit; agree evaluation scope, success criteria, owners and a results-review date.

The product tracker’s $117K projection conflicts with the $50K CRM value, and its “silent since October 6” / “Not in Salesforce” fields are stale. We need to reconcile those internally. Our next milestone should be an agreed evaluation with Mike, measurable acceptance criteria and a credible approval path.

Workflow: https://workflows.reducto.ai/workflows/47c7bbd0-b621-4805-905b-49a3fea4342d
Latest technical report: https://github.com/vinnie-reducto/reducto-sales-project/blob/main/opportunities/hackensack-meridian-health/deliverables/2026-11-01-atlas-repair/README.md
Customer review: https://notes.granola.ai/d/363b05d6-d36d-473b-8f9a-b94827b5e19a

