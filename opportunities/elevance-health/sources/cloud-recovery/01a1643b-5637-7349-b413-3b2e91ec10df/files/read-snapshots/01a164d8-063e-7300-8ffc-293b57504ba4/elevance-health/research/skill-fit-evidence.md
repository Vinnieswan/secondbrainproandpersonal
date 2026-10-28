# POV skill fit evidence and scoring

As of October 22, 2026. Applied the actual local [Reducto Account POV skill](../../.agents/skills/reducto-account-pov/SKILL.md), including its full product/ICP reference and research-dossier method. This is a generic Reducto ICP assessment, not a qualification of an Atlas opportunity. Public sources below were read on October 22, 2026.

## Result

**63/75 substance score, HIGH fit; MEDIUM timing; HOT generic Reducto ICP band.**

**Fit reason:** Elevance has observed medical-record AI, explicit review volume, predictive AI and named HIPAA obligations; difficult document structure and extraction-specific accuracy consequences remain inferred, while a June Health OS/Epic implementation update supplies one recent timing event, but the exact parser, remaining exception burden, buyer commitment and Atlas PHI eligibility remain unverified.

Three different assessments must remain separate:

| Assessment | Meaning and current disposition |
|---|---|
| Skill-derived generic ICP **HOT** | Research prioritization from the six signals and timing rubric below. Does not establish dissatisfaction, budget, purchase intent or an Atlas deployment path. |
| CRM account tier **HOT** | Existing internal prioritization in the [Attio account](https://app.attio.com/reducto/custom/accounts/record/aa1fd6b0-77c3-5a28-aa98-a5ec8d8a549c), retrieved October 22. Independent of this calculation; see [relationship evidence](account-relationships.md). |
| Atlas clinical-document production eligibility | **Blocked pending current product/legal/security clearance.** October 19–21 internal evidence identifies Atlas-specific PHI restrictions and unresolved data paths. Generic/API HIPAA or deployment statements in the skill do not resolve them; see [Atlas product evidence](atlas-product.md). |

## Six-signal calculation

Observed means the source directly supports that signal and a short quotation is retained below. Inferred signals receive the lower weight even when their business rationale is strong. An observed account-level signal does not prove a problem in the proposed claims queue.

| Signal | Evidence level | Points | Source, evidence and boundary |
|---|---|---:|---|
| `ai_ml_on_documents` | **Observed** | 20 | Elevance's April 13, 2026 [payment-integrity article](https://www.elevancehealth.com/our-approach-to-health/digitally-enabled-healthcare/how-ai-helps-fight-fraud-waste-and-abuse) describes tools that “summarize thousands of pages of medical records.” Existing document AI is verified; its residual errors and component vendor are not. |
| `complex_documents` | **Inferred** | 7 | The same article identifies medical records, provider contracts and medical claims, including format alignment. Mixed record/claim packets and variable tables are plausible. Actual scans, handwriting, nested tables, rotations and their prevalence have not been verified in the candidate queue. Named PDFs alone do not meet the skill's observed structural-complexity threshold. |
| `accuracy_requirements` | **Inferred** | 7 | The June 23, 2026 [Health OS release](https://www.elevancehealth.com/newsroom/elevance-health-makes-clinical-review-faster-more-connected-with-health-os) reports reductions in “denials due to insufficient clinical information.” This verifies consequences of missing information; it does not identify parser errors as their cause. Wrong case/record associations or omissions could cause rework or wrong administrative action, but those extraction-specific consequences remain a hypothesis. |
| `high_document_volume` | **Observed** | 13 | The April 13 payment-integrity article describes an “annualized volume of nearly 23,000 reviews” in one clinical-auditing program. This meets the skill's explicit-volume criterion. It is reviews, not pages, and is not the claims-attachment queue's addressable workload. |
| `ai_ml_usage_general` | **Observed** | 10 | The April 13 article identifies “AI-driven lead identification or predictive AI” applied to claims/payment patterns. This is separate evidence of non-document AI maturity. |
| `compliance_audit` | **Observed** | 6 | The [2025 Form 10-K](https://s202.q4cdn.com/665319960/files/doc_financials/2026/ELEVANCE-HEALTH-INC-_10K_BOOKMARK_2026_VFINAL.pdf), published 2026, printed p19, identifies “contracting requirements for HIPAA business associate agreements.” The filing also discusses privacy/security and state-law obligations. A buyer's regulation does not certify a vendor or approve a specific data path. |
| **Total** | **4 observed, 2 inferred** | **63** | **20 + 7 + 7 + 13 + 10 + 6 = 63.** Skill substance bands: HIGH ≥50; MEDIUM 25–49; LOW <25. |

The three quotations from the payment-integrity article total 22 words. Quotes from the other sources also remain below 25 words per source in this document.

## Timing assessment

Use April 22–October 22, 2026 as the working six-month window, rather than treating every recently crawled page as a new event.

| Date | Evidence | Treatment |
|---|---|---|
| **June 23, 2026** | [Health OS/Epic update](https://www.elevancehealth.com/newsroom/elevance-health-makes-clinical-review-faster-more-connected-with-health-os): live connected clinical-review/ePA workflows, advanced analytics, more than 30 participating health systems, and reported operational results. | **One qualifying implementation/partnership update.** A concrete current investment in the target information flow. The release does not establish a newly shipped document-AI feature, so do not automatically assign HIGH on that basis. It also strengthens the incumbent alternative. |
| July 6, 2026 | [Carelon PA reform progress](https://www.carelon.com/perspectives/prior-authorization-reform-progress): 95% portal intake, 80% real-time closure; Q4 2026 FHIR API rollout target. | Relevant operating context and planned integration. Do not double-count a progress article as a separate shipped feature, or turn the future target into a completed release. |
| September 28, 2026 | [Distinguished Engineer, AI Adoption posting](https://careers.elevancehealth.com/distinguished-engineer-ai-adoption/job/229CA90F2170AB55BA8D1244A5BE0032), JR208555: seeks enterprise AI evaluation, prototypes and cross-functional vendor assessment. | Verified hiring intent and evaluation capability. An open role is not a completed senior AI hire; excluded from qualifying event count. |
| April 13, 2026 | Payment-integrity AI article cited above. | Strong fit evidence, outside the working six-month window; no additional timing point. |

**Count = 1; timing = MEDIUM. HIGH substance + MEDIUM timing = HOT.** The skill allows roughly six months; this assessment uses a conservative dated cutoff and avoids equating communications, plans and openings with completed events. Recalculate when a second qualifying event or a verified document-AI launch is found.

## Harder dossier fields

**Snapshot and headcount.** Official domain: [elevancehealth.com](https://www.elevancehealth.com/). Classification and primary buyer type: **INTERNAL**, health insurance and healthcare services. The 2025 10-K printed p20 reports “approximately 97,100 individuals” as of December 31, 2025, including full-time, part-time and temporary workers: 71,900 US and 25,200 international. This is the latest dated workforce count verified here, not a claim about October 2026 headcount. Strategic executives and operating queue managers play different buying roles at this scale. Carelon may serve external plan clients, but the proposed Atlas use is its operators' internal document preparation, not a confirmed embedded customer-facing software sale.

**Current approach.** Observed alternatives are Health OS and Epic integration; Carelon's existing AI-assisted records review and format alignment; portal submission; and expert human review. These are meaningful incumbent investments. The September AI-engineering posting verifies an internal capability to evaluate vendors and reusable architectures. None of these identifies the OCR/parser behind the candidate queue. The work should therefore compare Atlas with the actual existing exception workflow, then the APIs plus Elevance-built review/orchestration if the need is a component.

**Exact OCR/parser vendor: unknown.** Narrow primary-source searches on October 22 covered Elevance/careers pages with OCR, Textract and Azure Document Intelligence terms. An [employer Workday result](https://elevancehealth.wd1.myworkdayjobs.com/en-US/ANT/job/Business-Information-Consultant_JR187900) mentions NLP, document digitization and OCR oversight, but the live page exposed no readable job body and named no vendor. Retain this only as a research lead. No evidence reviewed supports labeling Textract, Azure, ABBYY, Kofax, Hyperscience or a particular in-house parser as installed. Enterprise-scale existing parsing capability is an **inference**, as the skill directs, not permission to invent a vendor.

**Volume with denominator.** In addition to the roughly 23,000 annualized reviews in one Carelon program, the June Health OS release reports more than 250,000 medical-service ePA requests during January–April 2026. Neither figure measures exception pages, residual manual preparation, unique patients, or the proposed Health Benefits claims-attachment queue. Membership, revenue and total corporate claims are not convertible to Atlas volume. Obtain monthly cases, pages per case, peak arrival rate, exception share and minutes spent by task from the specific owner before a business case.

**Data quality: SPECIFIC for operating context; incomplete for the proposed wedge.** Medical records, claims and provider-contract data, existing automation, one review-volume denominator and a live cross-organization information flow are company-specific. Layout difficulty, error rates, incumbent cost and the remaining manual work are still unobserved. Do not fill those gaps with the skill's healthcare industry defaults and relabel them as facts.

**Compliance and clinical boundary.** Validate entity, permitted data classes, BAA scope, all subprocessors/model routes, retention/deletion, access controls, audit history and integration/egress for the exact Atlas workflow. Administrative extraction can identify and prepare evidence; coverage, medical necessity, clinical interpretation and payment decisions remain with authorized existing processes. A PHI restriction is a practical entry constraint even when the generic ICP score is strong.

## Evidence that would change the decision

1. A named claims-attachment owner confirms a material residual queue, frequent document preparation rather than provider response/clinical review as the bottleneck, and an accountable success measure.
2. A representative, appropriately authorized sample identifies exact hard layouts and errors, with baseline manual minutes and rework. This can upgrade complexity/accuracy evidence and distinguish Atlas from an API-only need.
3. Architecture identifies the installed parser, review system and integration contracts. If the incumbent workflow is adequate, reject the replacement thesis.
4. Reducto engineering/legal/security provide current written Atlas-specific permission and supported configuration for the intended data, or the owner validates a useful non-PHI workflow.
5. The prospect confirms an evaluation sponsor, decision process and consequence of doing nothing. Until then, the strong ICP score is a reason for discovery, not a compelling buying reason by itself.
