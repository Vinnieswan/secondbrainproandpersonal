# Revantage — Salesforce next steps and MEDPICC refresh

Updated November 2, 2026. [Salesforce opportunity](https://reducto.my.salesforce.com/006an00000xHFgjAAG).

User explicitly requested the Revantage SFDC update using current project context. Salesforce schema confirmed all written fields were updateable; a subsequent SOQL read verified all nine intended values exactly. Amount ($85,000), stage (2. Scope), close date (December 12, 2026), competitor selections and the existing November 2 next-step action date were preserved. Economic Buyer and Champion contact lookups remain empty because authority/champion qualification is unconfirmed; their narrative notes are completed.

November 9 is a seller-proposed light check-in, not a booked meeting, customer commitment or automation. No outreach was sent.

## Immediate Next Step

11/2: Vinnie acknowledge Edward's 10/30 workload delay; propose a light 11/9 check-in (unconfirmed). On restart, review untuned API outputs with Ryan/Karan; agree success criteria, paid workload, budget owner and buying timeline.

## Metrics

As of Nov 2, 2026: Customer-estimated current accuracy is ~90-91%; reporting aspiration is near-99.9%, not an agreed scored acceptance threshold. Potential scale is tens of thousands of utility bills/month; actual committed volume is unconfirmed. Define critical fields, denominator, document-level success, exceptions, human-review hours, model/double-pass cost and total cost per accepted bill net of Reducto. Karan's North Star is 'hands off the wheel': measure effort to onboard unseen providers and reuse extraction beyond utilities. Oct 26 seller guidance proposed ~30 representative bills, a held-out test set, checked ground truth and three consistency runs; customer acceptance/results remain unverified. Edward's Oct 30 reply confirms workload delay, with no restart date. The separately recorded $250K Q1 expansion is outside this $85K initial-land forecast. Sources: Sep 9/Oct 23 customer calls; Oct 26 guidance; Oct 30 Edward email.

## Economic Buyer Notes

As of Nov 2, 2026: Economic buyer and signer are unconfirmed. Edward Wiener is Principal Engineer, heading AI engineering, and the primary evaluation contact; technical leadership does not establish budget authority. Karan Singh is on the data team and Jack Power is a product/reporting stakeholder. Tony Vigilante is an additional contact, not a verified buyer. On re-engagement, identify the business owner, budget holder, approval amount and signer for the initial reporting workload; establish access through Edward. Sources: Oct 23 kickoff and existing account evidence. No buyer authority established in the Oct 30 workload-delay reply.

## Decision Criteria

As of Nov 2, 2026: Customer wants an independent, untuned API baseline in its Azure/Databricks environment before joint tuning, with an apples-to-apples comparison to Databricks AI extraction. Assess accuracy and total cost versus double-pass extraction plus human review; multilingual Danish/Dutch bills, long/scanned documents, unseen utility providers, repeatability and exception handling. Karan requires independent reuse across new document types; leases (rent, start/end dates) are a stated future example, not contracted scope. Confirm InfoSec/data storage, EU residency, retention and deployment requirements; hybrid VPC/on-prem options discussed are not an accepted architecture. Supplier longevity matters. Agree customer-owned scoring and acceptance thresholds; seller claims and Oct 26 test recommendations are not accepted results. Sources: Sep 9 and Oct 23 customer calls; Oct 26 guidance.

## Decision Process

As of Nov 2, 2026: Oct 23 kickoff occurred. Edward/Karan chose self-directed untuned API testing before sharing samples for supported optimization. Oct 26 setup/evaluation guidance, Oct 28 progress request and Oct 30 direct check-in were sent. On Oct 30 Edward replied: 'I'm deluged with work right now. I promise to get back to our PoC as soon as I resurface.' Testing/results and restart date remain unconfirmed; capacity is the current stated blocker. Proposed seller action Nov 2: acknowledge delay and offer a light Nov 9 check-in, subject to customer agreement. Once ready: review initial schema/outputs with Ryan and Karan, agree a scored corpus/holdout and success measures, then qualify production scope, decision owner, budget and approval sequence. No review meeting, evaluation end, purchase or go-live date is committed. Dec 12 remains a seller forecast date; no mutual close plan supports it yet. Sources: Oct 23 call; Oct 26/28/30 email activity.

## Paper Process

As of Nov 2, 2026: Countersigned NDA returned Oct 15, verified in the preserved customer email history. Earlier Demand Management/legal involvement related to NDA processing; it does not establish the production buying process. Procurement owner, InfoSec/architecture review, MSA/order form, budget approval, signer, required steps and lead times remain unqualified. Reconfirm EU residency, retention and deployment requirements for the initial workload, and determine whether Blackstone or Revantage approvals apply. Oct 30 workload delay provides no procurement restart or signature date. Sources: Sep-Oct NDA email history; Sep 9/Oct 23 calls; Oct 30 reply.

## Identify Pain

As of Nov 2, 2026: Utility-bill data feeds Databricks reporting. September discovery described PDF-to-image conversion, Azure OpenAI extraction and a second LLM-as-judge pass; October kickoff also described double-pass/human review. Exact current review architecture needs confirmation. Edward said extra passes/review cost time and money; Jack said accuracy problems have prevented broad deployment. Customer-estimated ~90-91% accuracy falls short of its reporting aspiration. Karan wants 'hands off the wheel' automation that generalizes to new providers and, later, leases without repeated vendor engineering. Quantified review labor, downstream error impact and net savings remain unknown. Broader Blackstone alignment is a discovery hypothesis, not a confirmed mandate or deadline. Edward reported workload delaying the PoC on Oct 30. Sources: Sep 9/Oct 23 calls; Oct 30 email.

## Champion Notes

As of Nov 2, 2026: Edward Wiener assembled the evaluation team, arranged the kickoff and remains the primary technical sponsor/prospective champion. His Oct 30 reply confirms continued stated intent to return to the PoC but says he is overloaded; testing progress and restart timing are unconfirmed. Karan articulates the reusable, low-touch automation goal; Jack supplies reporting requirements; Tony is another route to broaden engagement. Ability to mobilize resources, secure budget, influence a funded selection and provide economic-buyer access is not established. Continue supportive one-to-one contact and qualify these attributes before marking a confirmed champion. Sources: Oct 23 kickoff; Oct 29 internal coaching; Oct 30 Edward reply.

## Competition Notes

As of Nov 2, 2026: Customer-selected direct comparison is Databricks AI extraction/functions versus Reducto's untuned API in the customer's own environment. Existing alternative is in-house Azure OpenAI extraction with second-pass validation/human review; competing on accepted accuracy, review effort, generalization and total cost is essential. AWS Textract/Tesseract were discussed alternatives, not verified active bidders. Current evaluation also faces internal workload/prioritization: Edward deferred PoC work Oct 30 without a restart date. No customer-scored technical win, replacement decision or accepted ROI comparison is evidenced. Sources: Sep 9/Oct 23 calls; Oct 30 email.

## Evidence and coverage

- Live Salesforce opportunity and completed activity history read November 2, 2026; returned 25 activity records, latest October 30. Activity history is bounded and does not establish absence of activity elsewhere.
- October 30 inbound Edward reply, Salesforce activity 00Tan00001YW1I0EAL: “Vinnie, my apologies. I’m deluged with work right now. I promise to get back to our PoC as soon as I resurface.” The quoted outbound check-in verifies that the October 30 project draft was subsequently sent. This supersedes older draft-only/no-reply status statements while retaining their history.
- [October 23 full available customer call](../transcripts/meetings/gong/4170325094302780535.md), Gong call 4170325094302780535; [September 9 discovery](../transcripts/meetings/gong/5814860624738927061.md), call 5814860624738927061.
- [October 29 internal coaching and actions](../outputs/2026-10-29-mel-sync-context-and-actions.md), [October 30 timing review](../outputs/2026-10-30-timeline-and-urgency-review.md), and [prior Salesforce refresh](2026-10-30-medpicc-refresh.md).
- [Salesforce before/after values and write verification](../sources/salesforce/2026-11-02-medpicc-refresh.json).

Retrieved at 2026-11-02T15:47:11.643Z. No accepted test score, restart date, buying deadline or completed procurement was established by the reviewed evidence.
