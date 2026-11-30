# Justworks: end-November expansion preparation
As of 2026-11-17 UTC. Internal preparation, not a customer-approved scope, implemented workflow, product availability claim, or forecast commitment.

## Verified status
- October 16 Malvika call: payroll-history ingestion was the main existing use case; she did not know its operational results (03:14–04:24).
- Automated EIN and KYB extraction into a separate verification service were described as launching soon, not confirmed live (04:26).
- Company-level onboarding goal: faster onboarding with less manual intervention (08:50). Eight onboarding workstreams consume overlapping inputs through an existing orchestrator; fraud's verification results are not yet a common source of truth (10:51–15:26).
- Desired future state: a continually refreshed golden dataset AND document-level verified status, reusable across fraud, benefits, tax and workers comp. Bulk-document pre-onboarding remains discovery, not a specified solution (05:25, 12:53, 15:26).
- Malvika explicitly expected sequencing clarity at END OF NOVEMBER and would then know which engineers to include (27:37–28:13). This is a reconnect window, not a close date.
- Vinnie's Clark Minns email was SENT November 16 at 5:15pm ET, proposing a 20-minute chat that week. The live thread has one message and no reply as retrieved. Do not duplicate this outreach.
- No event found in primary-calendar searches for Justworks or mvarma@justworks.com, Nov17–Dec15. Absence is bounded to those searches, not proof no meeting exists elsewhere.
- Public customer-channel search after Oct16 returned no messages. Recent Slack results include a Nov13 lkrug@justworks.com signup; treat as an adoption signal, not a new stakeholder commitment.

## Existing vs new preparation
Existing account materials: archived Oct16 full available Gong transcript, historical account POV/conversation, and Nov16 Clark email draft. The October16 demo was a generic loan-underwriting example; Vinnie explicitly said no Justworks-specific example was prepared (17:07). No implemented Justworks onboarding demo was verified in this review. The following sketch is newly prepared internal design reasoning.

## Proposed workflow sketch (hypothesis to validate)
1. **Intake in Justworks-approved storage:** receive entity documents and payroll-history packets; keep tenant/company identity and source-document references.
2. **Classify and extract via supported API path:** legal entity name, EIN, document type and relevant payroll/onboarding fields. Validate actual endpoint/model and Hybrid VPC compatibility before implementation.
3. **Normalize and reconcile:** retain each extracted value with its source; flag conflicting names/EINs, missing documents and uncertain values rather than silently selecting a winner.
4. **Route verification:** Justworks' existing fraud/AML vendor and internal checks remain authoritative. Extraction is NOT authenticity, fraud clearance or legal verification.
5. **Human exception queue:** present conflicting values and document-level review state for authorized ops review. Visual-cue checks require an explicit rubric and validation; no autonomous approval claim.
6. **Versioned golden dataset:** only accepted results become the shared onboarding record, with evidence, reviewer/verification source and freshness timestamps. The existing Justworks orchestrator distributes accepted values to benefits, tax and workers comp.
7. **Refresh:** on new documents or tax-season checks, create proposed changes, reverify affected fields and preserve history rather than overwriting the last accepted record.

### Small internal example to prepare, not run on customer data
Use synthetic entity documents: matching legal name/EIN, one conflicting EIN, and one missing document. Show extracted evidence, conflict handling and a proposed output record. Keep verified status unset until simulated verifier/reviewer response. This is a discussion artifact, not evidence of a deployed Atlas/Doc Agents workflow.

## Deployment guardrails
November3 support and engineering explicitly confirmed Studio cannot operate with Justworks' Hybrid VPC organization: Studio needs Reducto-hosted result storage, while their results remain in configured customer storage. Clark confirmed MCP/API works; ticket closed. A separate non-Hybrid-VPC Studio organization was offered for non-sensitive/sample testing under Reducto standard data handling, NOT their own storage. No evidence it was created or approved. Do not promise Studio in their existing org or transfer customer documents to another org. No current Atlas/Doc Agents Hybrid VPC deployment compatibility was independently established; validate internally before any demo claim.

## Next conversation objectives (no new customer tasks issued)
- Which onboarding slice is now sequenced first, and who owns engineering and ops acceptance?
- Did EIN/KYB launch, and did payroll history test the newer model?
- Which document-level and field-level verification rules are authoritative?
- Can the existing orchestrator consume a versioned shared record?
- Establish baseline elapsed onboarding time, manual touches and exception rate; separate one-time backlog from recurring volume.
- Keep Clark's tax-notice discovery distinct until his actual workflow is understood.

## Commercial posture
Do not size expansion or mark commit from the reconnect window. Historical account research reported a $50K annual platform/Hybrid VPC fee plus monthly usage, no initial usage commitment, and about 100K pages/year as an early estimate, not guaranteed demand. These are historical secondary research facts, not freshly revalidated commercial terms. Oct16 rough volumes (few hundred new customers/month, minimum five to eight documents with payroll packets sometimes much larger) do not establish billable page volume. Success and workload sizing should precede any larger minimum.

## Sources and coverage
- [Oct16 full available Gong transcript](../transcripts/meetings/gong/7287640347411777841.md), archived Oct28; 105 utterances, 00:00–29:06. [Gong](https://us02-20917.app.gong.io/call?id=7287640347411777841)
- [Nov16 sent email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1e66dcbb53c812)
- [Nov3 support email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1a28c4dad64645); [separate-org caveat](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1a2a0888d8db0d)
- [Nov3 engineering confirmation](https://reductoai.slack.com/archives/C0A0DG5DGG0/p1793727766153279)
- [Nov13 signup signal](https://reductoai.slack.com/archives/C0BU3SD1LE4/p1794593072705229)
- [Historical research conversation](../transcripts/codex/01a10c9f-e9f9-7b73-83b6-93df1b9e6990.md)
- [Dated email evidence](../sources/email/2026-11-17-status-check.json). Gmail domain search after Oct16 returned seven messages, no next page; read both live threads. Slack search was public-only and not an exhaustive workspace export. No customer documents fetched, workloads executed, messages sent, meetings booked or CRM changed.

## Nov 26 evidence check: ask which EIN exception still reaches Ops

Malvika and her engineering counterpart described owning verification and internal tools; a separate PM covers customer-facing onboarding. The [Nov 18 Slack walkthrough offer](https://reductoai.slack.com/archives/C0CK22WE2EM/p1795036605057189) has no reply in the retrieved thread. No go-live or test result is verified. If the workstream is ready, ask which mismatch still reaches the Ops queue, who authoritatively resolves it, and whom to include. If the issue is a shared onboarding record, ask which new evidence triggers re-verification. Do not send another general product update. Keep Clark, Lena and payroll-history follow-up separate.

[Justworks Payroll’s EIN guide](https://help.justworks.com/hc/en-us/articles/25283851598875-Justworks-Payroll-EIN-Verification) allows several kinds of IRS records and calls for company legal name, EIN and matching primary address. The [enrollment checklist](https://help.justworks.com/hc/en-us/articles/38958548562715-Justworks-Payroll-Enrollment-Checklist) distinguishes legal/DBA and primary/mailing addresses. These are public Payroll requirements, not confirmed rules for Malvika’s path or other onboarding teams.

Four text-only synthetic checks, no IRS-form replicas or real identifiers: (1) exact legal name/EIN/primary address with inspectable evidence; (2) DBA or mailing address differs, preserving field distinctions and applying only approved normalization; (3) matching EIN but missing or conflicting legal name/address, retaining the exception rather than clearing it; (4) newer conflicting evidence, preserving provenance and flagging affected fields for re-verification without overwriting the prior decision. Measure manual touches and time to a verifiable disposition separately from extraction. Use one approved example and the existing verifier only if discovery warrants it. No test run, new customer task or deployment change.
