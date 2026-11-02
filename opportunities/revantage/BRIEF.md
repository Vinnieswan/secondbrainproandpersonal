# Revantage — consolidated account brief

## Latest verified status — November 2, 2026

Edward replied October 30 that workload is delaying the PoC and he will return when he resurfaces. Testing progress and restart date remain unconfirmed. The outbound October 30 check-in is verified sent, superseding older draft/no-reply statements below. Next Steps and eight MEDPICC narratives are refreshed and read back in Salesforce. Vinnie's planned November 2 action: acknowledge the delay and propose a light November 9 check-in, subject to customer agreement; review API outputs and qualify acceptance, paid scope, budget owner and buying sequence when the team is ready. No outreach was sent by this update. [Full fields and evidence](updates/2026-11-02-medpicc-refresh.md).

Assembled October 29, 2026 from preserved account evidence through October 28. This organization pass did not retrieve new customer activity. Use [CURRENT.md](CURRENT.md) for subsequent dated updates and [FILES.md](FILES.md) to find all preserved material.

## Business and initial use case

Revantage provides shared corporate services to Blackstone real estate investments. The initial evaluation concerns extracting reliable data from utility bills into a downstream data environment, with Databricks discussed as the destination. Discovery included varied provider layouts, long bills, and Danish/Dutch examples. The September discussion described PDFs converted to images, Azure OpenAI extraction and an automated LLM-as-judge pass. Edward estimated at least 10% of results were unsatisfactory; this was an estimate, not a measured evaluation baseline. [September call](transcripts/meetings/gong/5814860624738927061.md) · [POC source handoff](sources/cloud-recovery/01a15f23-262a-77d0-9d54-c90f9a1e20ec/RECOVERY.md).

The October kickoff discussed utility-bill scale, review effort, accuracy, cost, ground truth, onboarding new providers, security and deployment. Human double review described in the kickoff and the automated judge described earlier should not be conflated into a verified architecture. Exact production volume, review effort and cost baseline remain to be agreed. [October 23 kickoff](transcripts/meetings/gong/4170325094302780535.md).

## People and roles mentioned

- **Edward Wiener:** principal engineer in AI engineering and key evaluation contact.
- **Kimani:** participant in initial discovery; exact role should be confirmed.
- **Karin/Karan Singh:** data-team/document-extraction contact in the kickoff; provider summaries vary on spelling.
- **Jack Power:** product manager mentioned in the kickoff.
- **Reducto:** Vinnie Vaswani, Ryan Clymer (solutions engineering), and Melanie Geltz (sales lead).

Roles are drawn from the preserved call records, not a fresh contact verification. Purchasing authority and the final decision owner remain open. [Call source context](sources/GONG-CONTEXT.md).

## Evaluation direction and latest known status

The October 23 call ended with Revantage preferring direct API access to test its own utility bills first. Reducto offered setup guidance and help reviewing results and improving schemas. Earlier deck proposals described a supported 14-day POC, with scoping before Day 1, a Day 7 check-in and Day 14 readout; the archive does not establish a customer-approved start date or schedule. Customer-defined success measures should supersede earlier seller-proposed thresholds. [Kickoff transcript](transcripts/meetings/gong/4170325094302780535.md) · [Deck/coaching recovery](sources/cloud-recovery/01a15f23-262a-77d0-9d54-c90f9a1e20ec/RECOVERY.md).

The October 26 drafting work covers a reproducible test set, schema refinement, citations for mismatch review, support and a proposed 30-minute discussion. These are drafted recommendations, not evidence of testing. [Email handoff](sources/cloud-recovery/01a178d5-cc6b-747c-9549-068dc2ff70c3/files/handoff/2026-10-28-current-context.md).

On October 28, a follow-up to Edward was saved and read back as a Gmail draft. A later planner report says a testing-status follow-up was sent, but the preserved account record has no independently verified SENT message or customer reply. Testing progress, results and the next confirmed meeting remain unknown. [Draft and provenance](sources/email/2026-10-28-edward-follow-up-draft-body.md) · [Later planner report](sources/slack/2026-10-28-evening-planner-report.md).

## Questions and next steps

October 30 follow-up: a [direct email to Edward](deliverables/2026-10-30-edward-goals-and-timing-email.md) is prepared for Vinnie to send, asking about the business outcome and reporting/rollout milestone while offering testing support. This is an unsent proposal; customer status remains unchanged.

October 30 strategic research: [Blackstone alignment beyond utility bills](outputs/2026-10-30-blackstone-strategic-alignment.md) maps public priorities to candidate lease, reporting, insurance and debt workflows. Karan explicitly named leases and independent reuse; the other expansion paths need customer validation. Agree the downstream owner, remaining system gap, human effort and cost measures. Public initiatives do not establish a local deadline or authorized expansion.

October 30 timing clarification: Edward asked on October 15 to meet the following week and start the POC, then selected October 23. The kickoff included a tentative next-week follow-up, but no customer-committed test completion, purchase or production date was found. Qualify the remaining dates rather than treating the two-week process or December 12 forecast as buyer commitments. [Source-backed timing review](outputs/2026-10-30-timeline-and-urgency-review.md).

1. Confirm access, whether testing has started, and the next review with Edward and Ryan.
2. Agree representative documents, fields, ground truth and an evaluator. Distinguish field, document and workflow success measures.
3. Quantify current accuracy, review effort, cost and throughput using customer evidence.
4. Agree success criteria and the decision that follows a successful test, including the build-versus-buy comparison with Azure/Databricks.
5. Confirm security/residency requirements, integration acceptance, business owner, urgency, budget and purchasing authority.

These are proposed follow-ups derived from the preserved discovery gaps. No outreach or source-system changes were made in this organization pass.

## Evidence and completeness

The archive contains two Gong and three Granola transcript records, seven exported chats, email evidence and drafts, POC/deck deliverables, the earlier deck PDF with six slide renders, and later parsed deck content. The Granola set includes an internal 1:1 covering multiple accounts, an internal POC discussion, and a September customer call also represented in Gong. Transcript formats and repeated snapshots are not additional meetings.

The later native editable deck is unavailable; the saved PDF and parsed revision are different versions. The Slack screenshot is preserved as an excerpt, with its original image unavailable. Sample bills, final schemas, test outputs and completed evaluation results are not established by the recovered materials. Broader strategic hypotheses and seller product/performance claims remain historical proposals rather than customer commitments or verified guarantees. The [recovery reports](RECOVERED-WORK.md) retain detailed provenance and gaps.

## October 29 afternoon update — internal coaching

[Call context and actions](outputs/2026-10-29-mel-sync-context-and-actions.md) · [Full available transcript](transcripts/meetings/granola/2026-10-29-mel-vinnie-quick-sync.md) · [Coverage](sources/2026-10-29-granola-mel-evidence.json). This is the 3:30 PM EDT internal Mel/Vinnie call, not new customer activity.

Vinnie reports no reply from Edward and no observed testing signal. Actual customer testing remains unconfirmed. The central gaps are an ideal start date, a time-bound measurable business outcome, agreed evaluation measures and decision/sign-off ownership. Karan's reported “hands-off-the-wheel automation” goal has no verified deadline or metric. The independent Databricks comparison remains seller-recalled evaluation direction, not an accepted scorecard or measured result.

Proposed next steps are a light one-to-one check-in with Edward, business-goal and timing discovery, concise linked technical guidance with Ryan, specific review options and support for independent testing. Blackstone research was suggested, not performed. The source conversation's extra benchmarking ideas remain assistant recommendations. The user explicitly clarified that the results belong in this project folder; that context and all six available messages are now archived. No email, calendar, CRM or source-system change was made.
