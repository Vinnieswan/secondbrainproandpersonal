## 6. Document-Interacting Agents They're Likely Building

**Existing capability:** Blue Cross NC describes a deployed predictive-analytics platform that uses claims, clinical and social-vulnerability data to identify members for outreach by human care managers. This confirms analytics and human review, not a generative document agent. Its Care Affiliate portal separately offers Precheck and Cite AutoAuth; the public notice does not establish that these use generative AI. [Machine learning overview, February 4, 2025](https://www.bcbsnc.com/blog/expert-takes/transforming-health-care/machine-learning-improve-health-lower-costs), [Care Affiliate, January 8, 2026](https://www.bcbsnc.com/providers/provider-news/2026/reminder-save-time-on-prior-authorizations-with-care-affiliate-functionality).

| Agent or assistant | Status and evidence | Document dependency | Reducto contribution and validation |
| --- | --- | --- | --- |
| Medical-record extraction assistant | Plausible first project, based on actual sales-call document needs; deployment not established | Long mixed clinical packets | Classify/Split, Parse and Extract to agreed schema; compare against reviewer-adjudicated truth |
| Clinical-review evidence assembler | Inferred extension of existing authorization workflows and planned APIs | Attachments plus the applicable policy version | Source-cited evidence organization; clinical decisions remain with the authorized reviewer |
| Itemized-bill completeness/reconciliation assistant | Inferred from required bill-plus-record review process | Charge lines and associated clinical documents | Preserve line structure and missing-document flags; reconcile identifiers before a case proceeds |
| HEDIS evidence locator | Inferred from recurring record collection | Charts, lab dates/results and measure requirements | Find candidate evidence with source location; measure logic and clinical validation require separate controls |
| Credentialing exception assistant | Inferred, adjacent to Verifiable/CAQH | COIs and missing attachment information | Extract dates/identifiers and route ambiguous documents; do not replace primary-source verification |
| Policy/benefit knowledge assistant | Plausible, supported by extensive public criteria and benefit PDFs; no deployed agent found | Nested policy logic and plan-specific tables | Layout-aware chunks with source references; test policy version and plan attribution |

### Public AI and data guardrails

Blue Cross NC's August 16, 2025 ethics article states: **“the platform alerts our care managers, who reach out directly.”** It also describes a **“governance council comprising medical, legal and business leaders”** reviewing model interventions. These statements concern analytics rather than a comprehensive current generative-AI procurement or cloud policy. [Company ethics article](https://www.bcbsnc.com/blog/expert-takes/transforming-health-care/ethics-of-predictive-analytics-in-healthcare).

The October 2026 API bulletin adds treating-provider access controls, onboarding/authentication and member opt-out for data sharing. Public material reviewed did not establish a company-wide model-provider allowlist or data-residency requirement. Validate those requirements with the technical/security owners before choosing deployment. [API access requirements](https://www.bcbsnc.com/providers/provider-news/2026/new-interoperability-and-prior-authorization-apis).

**Verified system names:** Blue e Clinical Data Exchange, Care Affiliate, Cite AutoAuth, Precheck, Machinify provider portal, Verifiable, CAQH and NC CarePoints Connect. NC CarePoints Connect provides shared care-coordination visibility; it is not identified as a document-AI platform. [HEDIS channel](https://www.bcbsnc.com/providers/provider-news/2025/hedis-measurement-year-2025-medical-record-review-begins-02-2026), [DRG process](https://www.bcbsnc.com/providers/provider-news/2026/update-drg-pre-payment-review-starting-11-26-25), [care coordination](https://www.bcbsnc.com/blog/expert-takes/healthy-blue-care-together).

