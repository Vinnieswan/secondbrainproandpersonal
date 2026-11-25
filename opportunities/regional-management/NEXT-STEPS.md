# Regional Management next steps

## November 25, 2026 — NDA and pilot evidence gates

1. **Verify NDA routing first.** [Mark’s Nov 3 Deal Desk reply](https://reductoai.slack.com/archives/C0B8QJ7796D/p1793735278752189) says he had not received it and asked that Vinnie be included for internal routing. [Vinnie’s Nov 11 reminder](https://mail.google.com/mail/u/0/#all/1a1cb21842a27756) is the last verified send in scoped checks. Confirm receipt/clearance internally before another customer touch or processing customer files. No new reply, NDA clearance, or booked follow-up verified.
2. **Make a small Classify pilot scorable.** [Prabhash on Nov 3, 3:10 p.m. ET](https://notes.granola.ai/d/3b55659b-e120-4358-9c1c-6c0e75902cd7) said acceptability policy is broad, detailed judgments sit with people, and he does not want bespoke rules per issuer or geography. With clearance and approved samples, have two Regional reviewers independently label a small set of clear accepted, wrong category, explicitly ineligible, unreadable and borderline examples. Have a Regional policy owner resolve disagreements and capture reasons. For anything still ambiguous, route to human review; report these cases separately rather than inventing ground truth. Track reviewer agreement, wrong-document acceptance, false rejections, review share and time; score extraction separately. Scope post-upload document triage only, not underwriting or fraud/authenticity. Proposed: no reviewers, thresholds or start date agreed.
3. **Size only the proposed channel.** [Dossier](outputs/dossier/dossier.md): intake 50K–150K pages/month vs discovery about 700K loans/year and a rough 5–6 documents/loan. Do not merge figures or quote off them. Ask for one recent month of the pilot channel’s starts, upload attempts, unique accepted documents, pages and repeats (and whether retries are metered). Separate actual usage and any rollout projection.
4. **Separate CRM forecast from buyer timing.** [Salesforce](https://reducto.my.salesforce.com/lightning/r/Opportunity/006an00000zI5PVAA0/view) currently shows $100K Best Case/Scope, Dec 15 seller close date and stale Nov 3 Next Step. Prabhash’s stated target was architecture/vendor-list finalization by year-end, not signature. Keep this as a forecast qualification issue until a buyer-owned next step and dates are verified. No CRM action or outreach.

Updated October 30, 2026 after discovery. Agreed actions below come from the call; recommendations are explicitly marked.

| Status | Action | Owner | Timing / completion condition |
| --- | --- | --- | --- |
| Completed | Discovery and preservation of full available Gong/Granola transcripts | Vinnie / project record | October 30; master dossier refreshed |
| Agreed, delivery unverified | Send the November 2 2 p.m. EST hold and confirm attendance | Vinnie | Before Monday; calendar invitation not found in current bounded searches |
| Agreed, completion unverified | Bring a technical resource and send them the recap | Vinnie | Before follow-up; technical attendee not yet identified; no message sent in this task |
| Customer plan | Define requirements/vendor direction and architecture | Prabhash | About a month; architecture by December, roughly December 1; not a purchase commitment |
| Customer target | Launch revised experience | Regional; implementation owner not named | Late Q1/early Q2 2027 inferred from call date; depends on underwriting-engine change |
| Proposed | Agree capture, category/quality, extraction, policy and authenticity boundaries | Prabhash / technical resource | Follow-up; confirm supported product surface and ownership |
| Proposed | Reconcile 700k annual loans and 5–6 docs/loan with 50–150k monthly pages | Prabhash / business owner to confirm | Before pricing, throughput sizing or ROI |
| Proposed | Obtain acceptance policy and labeled sample set | Customer owner to be named | Agree owner/date on follow-up; no samples received or delivery committed |
| Proposed | Confirm latency, false accept/reject, field accuracy and review thresholds | Customer product/risk/integration owners + Reducto technical resource | Before evaluation starts |
| Proposed | Identify budget/procurement, capture, underwriting-engine and fraud/risk owners | Vinnie / Prabhash | Validate roles directly; researched contacts are not confirmed committee members |

## Technical follow-up agenda

1. Walk through one category-specific mobile upload and the exact point feedback must appear. Distinguish pre-shutter/on-device needs from post-upload APIs.
2. Compare accepted address proof with a mailer. Obtain policy, allowed variants and expected rejection explanations; separately test blur/glare or unreadability.
3. Confirm required JSON, null behavior, citations/confidence and application-data inputs. Regional retains underwriting; determine where exact comparisons run.
4. Have the technical resource qualify document-agent availability, latency and policy reasoning. Keep authenticity/AI-generated-document detection with a separately qualified provider. Do not treat future expiry dates alone as fraud.
5. End with named owners, reconciled sizing, samples/date, test thresholds and a review date supporting the December architecture target.

The earlier [Devin prompt](outputs/atlas/Devin-prompt.md) remains simple Source → Extract preparation using the [master dossier](outputs/dossier/dossier.md). No classification, splitting or demonstration run was authorized for that task. The discovery call supplies broader customer context; it does not authorize execution here.

October 30 CRM housekeeping: later archived salesforce-updates chat reports a user-directed March 1, 2027 close date. Validate customer purchase timing separately; no customer deadline was established by that edit. See CURRENT.md for provenance.

Later October 30 forecast update supersedes the March 1 housekeeping note: chat reports Stage 2 — Scope, December 15, 2026, Best Case. Validate customer purchase timing separately. See CURRENT.md for provenance.

Latest scheduling evidence: October 30 sent email proposes November 3, 2 p.m. ET. Confirm invitation and customer acceptance; earlier Monday notes are historical. Confirm Arth received/reviewed the user-reported intake form and brief the technical owner.

October 31 update: originating chat reports the November 3, 2:00–2:45 p.m. ET invitation sent to Prabhash and Ryan. Next verify RSVPs and prepare samples, policies and technical agenda; do not resend based on older pending-invite notes.

## November 3, 2026 — technical evaluation with Prabhash, Ryan and Omar

[Full available Gong transcript](transcripts/meetings/gong/5983182100209660226.md). All 23 exposed chunks verified; 35,928 characters. This call supersedes earlier speculation that a Document Agent is the selected first implementation.

- **Near-term scope (26:26–32:41):** Prabhash says general classification, extraction and highlighting uncertain/yellow cases for underwriters would be enough initially, with humans continuing review. Priority examples are rejecting a cat as ID and rejecting an unacceptable foreign ID. Splitting is not a major use case. Classification-score optimization is a later phase.
- **Architecture choice (22:27–25:54; 32:10):** he is weighing a standalone document agent against feeding Reducto primitives into a broader decision engine combining application, DMV and credit-bureau information. No agent/Atlas architecture is selected. Omar offers either approach; agent capabilities and self-improvement remain seller positioning to evaluate.
- **Authenticity (31:39):** Prabhash explicitly needs a different solution for AI-generated/fraudulent documents. Classification is not proof of authenticity.
- **Samples/legal gate (30:38–30:57; 33:08):** customer documents require the mutual NDA/legal process first. Prabhash asks for the Reducto signer; Vinnie offers to resend Mark's email. No signed NDA or received samples are established by this call.
- **Evaluation support (29:09–30:38; 33:08–34:40):** Omar offers access to a beta evaluation tool; Ryan/Omar request documents and expected outputs/ground truth. Vinnie proposes assisted classify/extract pipelines and one or two weeks of tests after the NDA and documents. Prabhash will work through the options and seek support. Existing Studio API access is acknowledged; beta enrollment, test kickoff and quantitative acceptance thresholds are not verified.
- **Timing (32:59; 34:40):** Prabhash reiterates architecture and vendor-list finalization by year-end 2026, with use beginning early next year. This broader latest wording does not prove acceleration from the earlier late-Q1/early-Q2 2027 launch dependency. Budget, signed order and delivery date remain unqualified.

Next: complete NDA routing, obtain representative allowed/disallowed documents plus ground truth and policy, define classification/error-review criteria, and confirm whether Regional or Reducto owns agent reasoning. No outreach, legal execution or CRM mutation was performed by this import. Prior dated evidence remains historical below.


## November 20 MEDPICC reconciliation

Salesforce qualification is now aligned to the archived technical evidence. Remaining gates: mutual NDA and approved samples/ground truth, agreed classification/extraction scorecard, architecture ownership, economic buyer and a customer-confirmed buying milestone. [Verified receipt](updates/2026-11-20-medpicc-sfdc-refresh.md).

## November 24, 2026 — optional self-serve Classify handoff

**First gate:** Verify NDA receipt with Mark at the next account review. [Mark asked to include Vinnie](https://reductoai.slack.com/archives/C0B8QJ7796D/p1793739803970899); [Vinnie gave Prabhash the routing instructions on November 11](https://mail.google.com/mail/u/0/#all/1a1cb21842a27756). Scoped checks found no later verified receipt, approved sample or replacement meeting. Mark’s mailbox was not checked. No outreach from this prep. Year-end was Prabhash’s architecture/vendor-list target, not an order deadline.

**When Prabhash reengages:** [He described using Claude to try APIs; Ryan confirmed Classify access at the time](transcripts/meetings/gong/5983182100209660226.md#L103). Offer the [agent guide](https://docs.reducto.ai/agent-guide) and [Classify API reference](https://docs.reducto.ai/api-reference/api/sections/classify/operations/classify). [Classify chooses the closest configured category](https://docs.reducto.ai/classify/best-practices), so add an explicit `other` category and test that it cannot silently pass an upload. Run the fictional cases only if the evaluation resumes:

- Unrelated photo in an ID slot: expected `other` or mismatch; request the right upload.
- Readable fictional ID that fails an agreed mock issuing-authority rule: preserve the detected type; record the caller’s document-policy result separately and request an alternative or review, per Regional’s rule.
- Unreadable fictional ID: do not treat the chosen category as sufficient; request recapture or send to manual review according to the agreed rule.

Record expected versus observed class, criterion signals, policy disposition, reason and review route. Measure phone-upload-to-visible-feedback time apart from API duration; score wrong-upload passes, reviewer routing and required-field accuracy. Ryan can review schema setup. Regional owns allowed documents, any threshold and reviewer handling; classification is not authenticity, identity verification or a lending decision. No real samples, benchmark results or implementation are implied.
