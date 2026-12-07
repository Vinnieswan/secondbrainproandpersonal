# Justworks — workspace context

<!-- snapshot:start -->
## Snapshot — as of 2026-12-07

- **Status:** nurture
- **Outcome:** open
- **Stage / forecast:** existing customer (payroll-history ingestion) · renewal opp in Discovery, June 30 seller date (per Dec 3 entry) · not in Q4/Q1 forecast · amount not verified
- **Next step:** get a reply to the Dec 7 Slack ask for a call this week (C-0088) — due 2026-12-11; still qualify the Nov 3–Dec 2 usage ramp with Ryan/Billing
- **Last customer touch:** 2026-12-07 — Vinnie's Slack follow-up asking for a call; Jason Lillie introduced as CSM, no reply yet ([message](https://reductoai.slack.com/archives/C0CK22WE2EM/p1796677428220159)). Earlier: 2026-11-03 — Clark Minns support thread, API working (Vinnie cc'd) ([source](sources/email/2026-11-16-clark-minns-support-thread.json)); last sales call 2026-10-16 with Malvika Varma ([transcript](transcripts/meetings/gong/7287640347411777841.md))
- **We owe them:** nothing promised; Oct 16 "reconnect late November" window passed with no meeting booked
- **They owe us:** a reply on a call time this week (C-0088); no reply to Clark email (Nov 16) or Slack product update (Nov 18)
- **People:** Malvika Varma (onboarding priorities, sponsor not confirmed) · Clark Minns (Manager, Tax Notices, user) · Mike Seckler (target of Adit's drafted note) · decision maker and technical owner not confirmed
- **MEDDPICC gaps:** economic buyer, decision process, paper process, champion, metrics for onboarding use case
- **Risks:** no response since Oct 16; Studio unsupported in their Hybrid VPC org; Atlas/Doc Agents deployment fit unverified; usage ramp source unreconciled
- **Newest source:** [Dec 7 Slack follow-up](https://reductoai.slack.com/archives/C0CK22WE2EM/p1796677428220159); earlier: [Dec 3 usage-ramp entry citing Devin's Slack analysis](https://reductoai.slack.com/archives/C0BDD08CXJS/p1796321076369339); [Dec 2 Adit note, drafted, not seen sent](deliverables/2026-12-02-adit-note-to-mike-seckler.md)
<!-- snapshot:end -->

## December 7, 2026 PM — Slack follow-up; Jason Lillie introduced as CSM
Vinnie followed up in the Justworks Slack Connect group DM on his Nov 18 product-update note (onboarding and tax-prep initiatives), introduced Jason Lillie as Customer Success Manager, and asked for a quick call later this week ([message](https://reductoai.slack.com/archives/C0CK22WE2EM/p1796677428220159)). No reply as of 4:40 PM ET. Waiting item C-0088. No Salesforce change (no meeting held). Source: daily capture PM sweep.


## December 3, 2026 — usage ramp worth qualifying

[Devin’s 30-day account-level analysis](https://reductoai.slack.com/archives/C0BDD08CXJS/p1796321076369339) reported roughly 60K product pages Nov 3–Dec 2 versus 3K in the prior 30 days, with 10–12K pages in each of the last two weeks. This is an attributed trend, not independently reconciled billable production or proof of the workflow responsible. Verify production org, endpoint mix, recurring jobs, duplicate processing/retries and test traffic with Ryan/Billing; then use the existing contact thread to identify workload owner and near-term volume/review needs. Do not attribute to tax notices or onboarding without evidence. [Q2 renewal](https://reducto.lightning.force.com/lightning/r/Opportunity/006an000012zpstAAA/view) remains Discovery, June 30 seller date. No outreach, pricing or CRM change made.

This index was assembled on 2026-10-28. It locates preserved work; it does not assert a newly verified deal status.

## Recent conversations

- [Build Justworks upsell context](transcripts/codex/01a10c9f-e9f9-7b73-83b6-93df1b9e6990.md)

## Next update

Read the latest dated account materials and evidence, reconcile changes, then maintain the current status, decisions, open questions and next steps here. Preserve supporting emails and full available meeting transcripts separately.

<!-- gong-archive:begin -->
## October 28, 2026 — Gong archive evidence added

Preserved 1 verified matching call transcripts, dated 2026-10-16 through 2026-10-16. [Call index and coverage](transcripts/meetings/gong/INDEX.md) · [Dated source context and next steps](sources/GONG-CONTEXT.md).

Latest source: [Justworks<>Reducto Reconnect](transcripts/meetings/gong/7287640347411777841.md), provider date 2026-10-16T13:00:35-07:00.

Gong-generated historical summary: Vinnie from Reducto, along with Malvika from Justworks, discussed Reducto's current and potential use cases at Justworks, focusing on automating customer onboarding and creating a knowledge management repository. Malvika highlighted the critical need for a "golden data set" for onboarding, which Reducto's new Atlas product could facilitate by extracting and verifying information from documents. They agreed to reconnect in late November to discuss testing and implementation as Justworks clarifies its onboarding sequencing.

The full transcript is the primary evidence. This historical import does not supersede later emails or updates above, verify seller claims, or establish completion of proposed next steps.
<!-- gong-archive:end -->

## November 16, 2026 — Clark Minns collaboration outreach drafted

Clark Minns (Manager, Tax Notices) confirmed his MCP/API was working in a November 3 support thread, now preserved under [email evidence](sources/email/2026-11-16-clark-minns-support-thread.json). Prepared a [collaborative email draft](deliverables/2026-11-16-clark-minns-collaboration-email.md) connecting Malvika’s October 16 onboarding conversation to an invitation to discuss Clark’s workflow and get up to speed on Doc Agents and Atlas. No message sent and no meeting agreed. Next step: user review/send; learn Clark’s actual workflow and confirm capability/deployment fit before proposing implementation. [Session record and provenance](transcripts/codex/2026-11-16-clark-minns-email-session.md).

## November 17, 2026 — live status reconciled and onboarding sketch prepared

**Supersedes the November16 draft-only status above:** Gmail verifies Clark outreach was sent Nov16 at 5:15pm ET; no reply in retrieved thread. Do not duplicate it. No upcoming Justworks/Malvika event was found in primary-calendar searches Nov17–Dec15. Malvika's October16 reconnect window was **end November**, not a booked meeting or close date.

Prepared [onboarding expansion brief and proposed workflow sketch](deliverables/2026-11-17-onboarding-expansion-prep.md), separating existing payroll use, planned EIN/KYB launch and golden-dataset discovery. Studio remains unsupported in their Hybrid VPC org per Nov3 support and engineering; separate-org testing changes storage and should use non-sensitive samples only. Atlas/Doc Agents deployment fit remains unverified. No workflow run, customer-data transfer, new outreach or CRM change. [Email evidence](sources/email/2026-11-17-status-check.json).

## November 18, 2026 — reusable signup outreach drafted

User reports multiple Justworks Reducto signups and unsuccessful phone contact. Prepared a [generic individual email template](deliverables/2026-11-18-signup-email-template.md) using Malvika's October 16 priorities: faster onboarding, less manual document review and reusable customer information across tax, benefits and workers comp. Signup identities were not independently verified. Recipient workflow remains open; proposed next step is a 15-minute chat. User review/send is next. No message sent or external draft created.

Gmail recheck of Clark's existing thread shows the November 16 sent introduction plus a Superhuman reminder and pre-existing unsent follow-up draft; no customer reply in three messages returned. Avoid duplicating Clark's introduction. [Email context](sources/email/2026-11-18-signup-email-context.json) · [Session record](transcripts/codex/2026-11-18-signup-email-session.md). Existing full Malvika transcript remains primary evidence; November 18 call metadata recheck returned the same single matching call.

## November 18, 2026 — product update since June drafted

Prepared a [short customer email](deliverables/2026-11-18-product-update-since-june.md) describing r-1 mini, Extract v4, Document Agents and Atlas, tied to payroll-history ingestion, EIN/KYB extraction and the shared onboarding dataset. Verified current product documentation and relevant internal product context. Savings and workflow applications are proposals to evaluate; no achieved results, GA Document Agents availability or Hybrid VPC compatibility promised. Atlas/Document Agents deployment fit remains open. No message sent or external draft created. Next step: user review/send, then evaluate one onboarding workflow and confirm deployment compatibility. [Evidence and limits](sources/product-updates/2026-11-18-product-capabilities.md) · [Visible conversation capture](transcripts/codex/01a1f063-c4ed-7961-9b36-c3cb441d1a17.md).

### November 18 revision — outcome first

User requested combining Document Agents and Atlas and leading with business outcomes. Saved the [revised customer email](deliverables/2026-11-18-product-update-since-june-v2.md), organized around less repeated onboarding work, lower payroll-history ingestion cost and less manual data entry. Prior draft and evidence preserved. Deployment fit remains unverified; no message sent.

### November 18 wording clarification

User clarified the combined section format: “Doc Agents and Atlas” as the label, then the outcome, then what the products are. Updated the [current product email](deliverables/2026-11-18-product-update-since-june-v2.md) accordingly. Scope remains a draft; no message sent or deployment commitments added.

### November 18 full-email assembly

User requested the full email with the same format for all three sections: product name, outcome, then what it is. Saved the [assembled email](deliverables/2026-11-18-product-update-since-june-v3.md), retaining combined Doc Agents/Atlas and applying the format to r-1 mini and Extract v4. Source evidence and prior drafts preserved. No message sent; deployment fit and realized savings remain unverified.

## November 21, 2026 — November 18 Slack delivery verified

The product update email remained a draft. Vinnie posted the outcome-first update in the [existing Justworks Slack thread](https://reductoai.slack.com/archives/C0CK22WE2EM/p1795036605057189) on November 18 at 4:16 p.m. ET and offered a walkthrough. No reply in the checked thread or later booking was found as of November 21. Do not resend the product update. For the late-November planning check, verify whether EIN/business verification is live, where manual review remains, and who from Engineering owns the first step. If a test is warranted, confirm the existing API route with Ryan first; Studio is unsupported in the current setup, and Atlas/Doc Agents compatibility remains unverified. Clark’s tax-notice follow-up and Lena’s outreach are separate.

## December 2, 2026 — CEO note drafted for Mike Seckler

Prepared [Adit Abraham’s note to Mike Seckler](deliverables/2026-12-02-adit-note-to-mike-seckler.md) thanking Justworks for its existing payroll-history work with Reducto and tying Malvika Varma’s onboarding goals to faster setup, fewer manual reviews, and shared verified customer information across tax, benefits and workers’ comp. Business verification is a proposed starting point for the 15-minute conversation. User review and sending are pending. No customer reply or new business-verification milestone was verified. [Session record](transcripts/codex/01a23837-0afe-75e0-98a6-b7ce985a2715.md).

### December 2 revision — introduce Reducto and lead with faster onboarding

Revised [Adit’s note](deliverables/2026-12-02-adit-note-to-mike-seckler.md) for a recipient who may be unfamiliar with Reducto. The draft introduces Adit, describes Justworks’ existing payroll-history use, and states faster onboarding as a company priority. The user requested direct language without naming the person who shared the priority. The proposed next step is a 15-minute conversation. The note remains a draft.
