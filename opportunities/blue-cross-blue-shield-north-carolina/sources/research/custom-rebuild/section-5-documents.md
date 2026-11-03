## 5. Document Sources — Volume × Revenue-Impact (+ what's inside each)

**Ranking method:** The volume ratings are seller hypotheses based on workflow breadth, not measured Blue Cross NC counts. High/medium/low translate to 3/2/1 for a directional priority score. Impact rates the consequence of a material parsing error, not the probability of that error. Annual packet/page counts remain unknown. Clean claims EDI, databases and FHIR API records are outside this document ranking.

| Document Source | Where in Workflow | Est. Volume | Impact if Misparsed | Priority | Evidence |
| --- | --- | --- | --- | --- | --- |
| Long medical-record packets | Shared input to extraction, clinical review and quality workflows | High (3), hypothesis; seller notes some packets as long as 500 pages, not annual throughput | High (3): missed clinical facts, wrong record associations, review rework | High — Breadth (9) | [October 26 CRM notes](https://reducto.my.salesforce.com/00Tan00001X8HJlEAN); [HEDIS record use](https://www.bcbsnc.com/providers/provider-news/2025/hedis-measurement-year-2025-medical-record-review-begins-02-2026) |
| Prior-authorization requests and clinical attachments | Utilization management and requests requiring supporting records | High (3), hypothesis; no public request count verified | High (3): incomplete evidence, avoidable pend cycles or wrong facts presented to a reviewer | High — Access (9) | [Care Affiliate](https://www.bcbsnc.com/providers/provider-news/2026/reminder-save-time-on-prior-authorizations-with-care-affiliate-functionality) |
| Itemized bills plus supporting medical records | Prepayment review for facility claims over $50,000 in applicable lines | Medium (2), hypothesis: subset of facility claims | High (3): payment errors and documentation-related denial/rework; charges are not a savings estimate | High — Exposure (6) | [IBR requirement and scope](https://www.bcbsnc.com/providers/provider-news/2026/enhanced-claims-review-for-claims-over-50000-beginning-09-26) |
| HEDIS medical-record submissions | Annual clinical quality evidence not captured in claims | Medium (2), seasonal hypothesis | High (3): wrong measurement evidence and follow-up effort | High — Quality (6) | [Annual collection notice](https://www.bcbsnc.com/providers/provider-news/2025/hedis-measurement-year-2025-medical-record-review-begins-02-2026) |
| Appeals, claim inquiries and reconsideration attachments | Disputed claims and additional supporting evidence | Medium (2), hypothesis | High (3): misrouted cases, missing attachments and repeated handling | High — Rework (6) | [Provider forms and Blue e transition](https://www.bcbsnc.com/providers/forms-documents) |
| Credentialing/enrollment documents | Provider primary-source verification and exception resolution | Medium (2), hypothesis | Medium (2): delayed provider onboarding or incorrect identifiers | Medium — Onboarding (4) | [Verifiable](https://www.bcbsnc.com/providers/provider-news/2025/vendor-verifiable-for-credentialing-recredentialing-process) |
| RADV medical charts | CMS-selected risk-adjustment validation sample | Low (1), sample-based hypothesis, sample size unknown | High (3): unreliable audit evidence and risk-adjustment validation | Medium — Audit (3) | [2026 RADV notice](https://www.bcbsnc.com/providers/provider-news/2026/medicare-advantage-risk-adjustment-validation-audit-april-2026) |
| Policy, criteria and benefit PDFs | Reference evidence for staff or a future knowledge assistant | Low (1) refresh frequency relative to transactional packets | High (3): policy, plan or coverage-condition confusion at downstream reuse | Medium — Reuse (3) | [Public PDF test candidates](proof-candidates.md) |

**Inside each input — document anatomy.** Clinical record components below marked industry-standard are plausible sample-design categories, not a claim that Steve supplied them. The confirmed seller-described difficulties are handwriting, tables, scans/PDFs and length. The target is reviewer-usable structured output with source references, not an automated clinical or payment decision.

### Medical-record and clinical evidence packet

| Component | Structure | Parsing challenge | Reducto capability |
| --- | --- | --- | --- |
| Scanned/handwritten record pages (seller-reported) | Scanned / handwritten | Legibility and correct association with nearby text | Parse plus schema-based Extract; validate on actual samples |
| Laboratory/result grids [industry-standard] | Table-heavy | Preserve date, test, unit and result associations | Parse tables, Extract typed fields |
| Visit/progress notes [industry-standard] | Free-text narrative | Separate dates, conditions and negation; avoid unsupported inference | Layout-aware parsing and source-grounded retrieval |
| Referral/request cover sheets [industry-standard] | Fixed/semi-structured form | Patient/member identifiers, sender and request scope | Classify, Split and Extract |
| Reports from multiple encounters [industry-standard] | Mixed narrative/table/scanned | Logical boundaries and chronology across a long packet | Split, Parse and provenance |

### Itemized-bill review packet

| Component | Structure | Parsing challenge | Reducto capability |
| --- | --- | --- | --- |
| Complete itemized bill (company-required) | Table-heavy | Charge-line alignment, totals and continuations | Parse tables; Extract schema |
| Applicable medical records (company-required) | Mixed / free-text / scanned | Link clinical evidence to the correct stay or claim | Classify/Split; Parse with provenance |
| Fax/mail cover sheet (historical channel guidance) | Fixed form | Member ID, dates of service and sender details | Extract and deterministic validation |

The current $50,000 threshold supersedes older $100,000 Medicare guidance. The older guidance establishes historical ProviderLink/fax/mail channels, not a verified current threshold or every business line's submission method. [2024 submission guidance](https://www.bcbsnc.com/providers/provider-news/2024/how-to-submit-applicable-medical-records-and-itemized-bills-for-medicare-member-high-dollar-review).

### Prior-authorization and policy evidence packet

| Component | Structure | Parsing challenge | Reducto capability |
| --- | --- | --- | --- |
| Request form [industry-standard] | Fixed/semi-structured form | Associate requested service, code and member | Extract |
| Uploaded clinical documents (confirmed channel) | Narrative / tables / scans | Extract evidence needed for a reviewer without fabricating absent facts | Parse and Extract |
| Applicable medical policy/criteria (public reference) | Free-text and nested conditions | Keep policy version, AND/OR logic and approval/renewal scope | Parse, chunk and source citations |

### HEDIS and audit record bundle

| Component | Structure | Parsing challenge | Reducto capability |
| --- | --- | --- | --- |
| Requested member list and record guidance (confirmed for HEDIS) | Semi-structured/list | Match requested record to correct member and period | Extract with identifier validation |
| Submitted chart (confirmed) | Mixed clinical records | Locate required evidence rather than treat missing extraction as absent care | Classify/Split, Parse, Extract |
| Lab/visit evidence [industry-standard] | Table/free text | Preserve most-recent dates, values and qualifying evidence | Typed extraction and source references |

### Credentialing and appeal packet

| Component | Structure | Parsing challenge | Reducto capability |
| --- | --- | --- | --- |
| Certificate of Insurance (confirmed credentialing exception) | Semi-structured form | Correct insured, coverage dates and completeness | Extract; human review for ambiguity |
| CAQH record/profile (confirmed) | Structured/semi-structured source | Avoid reprocessing fields already available directly | Document extraction only for remaining attachments |
| Appeal representation form and supporting evidence (confirmed form category) | Fixed form + narrative/scans | Distinguish authority/identity from case merits | Classify/Split and Extract |

Reducto capabilities in these tables are product mappings; their applicability and accuracy on Blue Cross NC documents remain evaluation hypotheses. [Live API overview](https://docs.reducto.ai/overview).
