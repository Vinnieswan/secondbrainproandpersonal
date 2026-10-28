# H&R Block account POV for Reducto Atlas

**Research cut: October 22, 2026. Recommendation: requalify the existing assisted-tax relationship around a bounded document-exception workflow.** H&R Block is a strong strategic fit for Reducto, but the prior opportunity is closed lost for timing. Atlas earns a place only if it adds useful checking, orchestration or review around the extraction H&R Block already has, while respecting its preference for its own interface.

## The account decision

Start with **Vinnie Vaswani → Bob Crawford → Mike Brown and the assisted-tax business owner**, subject to Bob's renewed interest. Bob leads the document-extraction engineering team; Mike was identified as his director, but participation, current exact title and budget authority are not verified. The first conversation should establish whether bandwidth has returned and which unresolved workflow merits a test. Do not restart with a generic Atlas tour or a draft-tax-return demonstration. [June 25 customer call](https://notes.granola.ai/d/955af9cf-3625-4649-8a49-87d9350f73c7); [July 30 customer call](https://notes.granola.ai/d/fbda0523-1e29-4b1c-802b-520dfa539557).

The prior **H&R Block Land** opportunity, owned by Vinnie, closed lost on **September 2, 2026**, reason **Timing**. Bob explicitly paused evaluation for lack of bandwidth. Its historical **$400,000 CRM value is a seller estimate, not verified budget**. No later customer response was found in the searched email sources; September 14 was outbound activity. The existing NDA/testing history and custom Atlas demo provide a real relationship, not a qualified purchase path. [September 2 email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a06246210da6cd8); [September 4 internal forecast](https://reductoai.slack.com/archives/C0BMY7VU84X/p1788549491410249).

## What matters about the business

H&R Block combines company/franchise assisted tax, virtual services, DIY software, Block Advisors services, Wave and adjacent financial products. It reports one operating segment, so these commercial areas should not be presented as separately reported segments. FY2026 revenue was **$3.945 billion**, including **$2.561 billion U.S. assisted preparation**, **$384.6 million DIY**, and **$122.7 million Wave**. It reported **11.3 million U.S. assisted returns**. Return counts are not Atlas document volume. [FY2026 results, August 11](https://investors.hrblock.com/news-releases/news-release-details/hr-block-reports-fiscal-2026-results-and-enters-fiscal-2027); [FY2026 10-K, filed August 14](https://www.sec.gov/Archives/edgar/data/12659/000001265926000026/hrb-20260630.htm).

The strongest timing signal is management's planned expansion of a **five-office consultative pilot to a full designated market area for tax season 2027**, with technology taking collection/entry work off professionals. The same August call announced year-round Area Experience Leaders and planned higher investment in related automation. This supports a conversation about remaining document work; it does not prove Bob owns that initiative or that a vendor slot remains open. [Official earnings transcript, August 11, pp. 5–6 and 9–10](https://investors.hrblock.com/static-files/7da5a5ad-c5aa-4b26-87e2-c6772d5a2702).

Seasonality cuts both ways. Revenue is concentrated in February–April; the company has discussed late-season capacity/overtime pressure. In July, Bob described trying to finish changes in late October, with November possible. His September pause means that historical window cannot be treated as a current commitment. [FY2026 Q3 transcript, May 6](https://investors.hrblock.com/static-files/d70cd13d-40b8-483d-88f8-2ac68050c721); [July 30 call](https://notes.granola.ai/d/fbda0523-1e29-4b1c-802b-520dfa539557).

## Strongest hypothesis and its challenge

**Hypothesis:** difficult brokerage packets and inconsistent or incomplete document evidence may still consume professional review time after extraction. A cited inventory, agreed cross-document checks and a reviewed structured handoff could reduce rework before the professional exercises tax judgment.

**Verified supporting evidence:** Bob described brokerage statements containing multiple 1099 types as difficult, W-2s as solved, and a process where professionals review extracted information, identify gaps and return to customers. He preferred API/webhook output into existing systems. **Counterevidence:** Azure Document Intelligence/Content Understanding already works, H&R Block has a close Microsoft relationship, existing tax-law validation is in place, and documents do not contain all necessary client information. The missing evidence is the residual workload, economic impact, owner and buying priority. [June 25](https://notes.granola.ai/d/955af9cf-3625-4649-8a49-87d9350f73c7) and [July 30](https://notes.granola.ai/d/fbda0523-1e29-4b1c-802b-520dfa539557) customer calls.

**Proposed boundary:** packet → factual extraction → explicit consistency checks → cited exceptions → human approval → structured output to H&R Block. Interview completion, missing-item requests, tax calculation/advice, return approval and filing stay with H&R Block's people and systems. Completeness can only mean completeness against an approved expected list, not a document-only guarantee of a complete tax return.

## Ranked opportunities

| Priority | Workflow | Why it is worth exploring | Main obstacle / route |
| --- | --- | --- | --- |
| 1 | Assisted brokerage-packet exception handoff | Direct customer evidence; known technical relationship; relevant to consultative model | Timing pause and existing UI; compare direct API with scoped Atlas orchestration |
| 2 | Block Advisors readiness/bookkeeping exceptions | Explicit document-preparation service and reviewed schedules | New owner and unit economics unverified; strongest separate Atlas UI discovery |
| 3 | Tax-notice evidence assembly | Defined service with factual intake and professional review | Unknown volume/process; no autonomous deadline or tax decisions |
| 4 | Corporate invoice/support checks | Possible recurring internal review work | No demonstrated account-specific pain; park |
| 5 | DIY hard-document fallback | Direct evidence of document/latency needs | Primarily a direct API opportunity, not current Atlas UI |

The [full hypothesis register](hypotheses.md) details inputs, review, output, owners, metrics, timing, alternatives and rejection criteria for each. Block Advisors and Wave must be kept distinct: the former sells professional services; the latter already offers receipt OCR and automated bank transactions. [Block Advisors readiness, accessed October 22](https://www.blockadvisors.com/small-business-tax-preparation/tax-pro-services/year-end-tax-filing-readiness-service/); [Wave receipts, accessed October 22](https://www.waveapps.com/receipts).

## Why change, why now, why Atlas

**Why change, if validated:** improve the amount of professional attention needed to turn a hard packet into usable, reviewed facts. Standard forms already process well; the business case must come from specific remaining exceptions and handoffs, not a claim that H&R Block lacks OCR.

**Why now:** connect to the announced FY2027 consultative experience and establish whether an evaluation slot remains. A prior timing objection and the approach of seasonal delivery windows make a tightly scoped requalification more appropriate than assuming urgency.

**Why Atlas, conditionally:** Atlas adds configured comparisons, cross-document aggregation, source-linked human review and operational ownership around the same extraction models exposed by Reducto's APIs. It may save the team from building that layer. If H&R Block already has it, or only wants better extraction, the direct API is the cleaner route. [Internal Atlas guide, September 6](https://app.notion.com/p/3ab4a78a1c87810db1a5ec9e98ad71a9); [current guide, October 21](https://app.notion.com/p/3ab4a78a1c8780a383aaf889fd181b65).

**Product constraint:** current Atlas UI/intake/webhooks are documented. Validate whether those can orchestrate the checks while review stays in H&R Block's application; an existing-UI preference does not automatically require embedded Atlas review. Broader API/SDK and Atlas-managed embedded review were still selected design-partner scope in the October 16 roadmap. Prototype progress does not establish general availability. Retention, audit controls, deployment, integrations, packet-completion rules and peak service commitments need Atlas-specific confirmation. [Atlas API roadmap](https://app.notion.com/p/3fa4a78a1c87806a8e74d174570203c1); [October 16 engineering update](https://reductoai.slack.com/archives/C0A70783Y1X/p1792170048793259).

## Fit and commercial readiness

**POV-skill fit: HOT for structural Reducto fit and current company investment; Atlas commercial readiness: unqualified and paused.** Document AI, difficult brokerage packets, consequential accuracy, enterprise scale, broader AI adoption and explicit security review are all observed signals. May/August 2026 automation initiatives provide timing context. No validated budget, measurable residual gap, approved production route or renewed customer priority has been established. The CRM's existing HOT tier must not obscure its Closed Lost stage.

## Next decision

Requalify Bob before investing in a new demo. Ask for one current hard packet, its accepted result, the checks/rework after extraction, the outcome owner and the implementation window. If the gap is real, agree a non-production comparison with representative cases and a holdout, measure critical-field errors and total review effort, and choose the supported API or Atlas route. If timing is still blocked, record the next customer-agreed trigger; if only extraction is missing, pursue APIs honestly.

The [stakeholder map](stakeholders.md), [actions and open questions](engagement-and-open-questions.md), and [source ledger](sources.md) make this an updateable account workspace. No outreach was sent, CRM stage changed, gifts ordered or customer documents uploaded.
