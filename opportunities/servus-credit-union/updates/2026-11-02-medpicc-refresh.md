# Servus Salesforce update — November 2, 2026

Updated and read back [Servus Credit Union Land](https://reducto.lightning.force.com/lightning/r/Opportunity/006an00000xGpyAAAS/view).

The immediate next step now covers the November 3 Vinnie/Muhammad discussion, Boyan's ground-truth progress update expected November 2–4, scoring/configuration alignment, security questions and a dated Azure Document Intelligence comparison plan. Next Step Date is November 3, 2026.

All eight MEDPICC narrative fields were refreshed. Key changes: named Azure Document Intelligence as the comparison, incorporated Boyan's October 30 collateral priorities and Servus ownership of Databricks approvals/business rules, recorded Ryan's sent V2/V3 configuration explanation and corrected Muhammad's title from the older CFO description to Head of Partnerships.

Final spending authority and a qualified buying champion remain unconfirmed, so their contact lookups remain unset. Security clearance, accepted scoring thresholds, completed ground truth, POC kickoff, ROI and final commercial terms remain open. Volume retains the corrected one-time backfill vs ongoing annual distinction.

The Mutual Action Plan includes owners, commitments and recommended actions. Deal Notes retain prior entries and add source references. Stage remains 2. Scope.

## Verification and coverage

All 12 changed fields were verified by a follow-up SOQL read; Deal Notes include Salesforce's automatically prepended next-step history entry. [Before/after values and full returned activity text](../sources/salesforce/2026-11-02-medpicc-refresh.json).

Source order: current private main branch account files, October 28 Gong transcript, October 28–30 email sources and 25 current Salesforce activity-history records. Salesforce newly establishes Ryan's October 30 sent reply (Task 00Tan00001YWq5sEAD), Vinnie's sent-invite confirmation (00Tan00001YR3QuEAL) and an acceptance entry (00Tan00001YSdGwEAL). These supersede the account's earlier unsent/unconfirmed status for those specific follow-ups. The broader CEO session and production POC remain unconfirmed. Email timezone wording is inconsistent; no fresh calendar read was made and no meeting time was asserted in the updated immediate next step.

## Updated values

### Immediate Next Step

11/3: Vinnie + Muhammad discuss POC progress, executive briefing and buyer path. Boyan: ground truth/holdout ETA (update due Nov 2-4). Ryan: align scoring/configuration; Vinnie: close security questions and confirm dated Azure comparison plan.

### Next Step Date

2026-11-03

### Metrics

Updated Nov 2, 2026. Volume: 50K-75K documents is a one-time backfill; estimated ongoing 5K-10K/year, not monthly. Oct 28 planning example was ~50K existing docs. Initial samples: 10 members, 11 credit applications + 19 financial statements. Boyan proposed initial ground truth plus a separate holdout; exact benchmark composition and internal approval remain open. Proposed 95% target is not an accepted/measured pass: define extracted-value vs mapping scoring, printed statements vs analyst spreads, signs, categories and denominators. Oct 30: Boyan allows flexible label matching unless an explicit mapping table is supplied; this does not relax value accuracy. Compare accuracy, time to output, configuration effort and capability vs Azure Document Intelligence. Baseline handling time, pages/doc, ROI and realized savings unmeasured. Historical Jul 31, 2027 readiness/Nov 1, 2027 regulatory milestones are buyer context, not a Reducto signing deadline.

### Economic Buyer Notes

Updated Nov 2, 2026. Final budget owner, spending authority and signer unconfirmed. Muhammad Shalwani is Head of Partnerships per his Oct 29-30 email signature, correcting the older CFO description. He requested commercial/leadership engagement in prior discovery and on Oct 29 asked to advance the current use case before a broader executive meeting. He selected Nov 3 for a discussion; SFDC logs Vinnie's sent-invite confirmation and an acceptance on Oct 30. This supports sponsor engagement, not verified economic-buyer authority. Use the discussion to identify the funded owner, approval chain, budget and business-case requirements.

### Decision Criteria

Updated Nov 2, 2026. Extract full financial statements and credit-application data with source citations, hierarchy/context and auditable label mapping into Databricks. Oct 30 collateral priorities: value, type, collateral-facility relationships (including many-to-many), total lending secured by each collateral item and LTV. Servus owns mapping approvals and annual-sales business rules in Databricks; current scope is technical feasibility/architecture, not building the entire approval workflow. Boyan wants hands-on configuration visibility, contextual debt classification, standard_item_id/match_type/mapping_note behavior and a possible hierarchy starting point. Ryan's Oct 30 sent reply describes working V2 extraction-plus-mapping and V3 extraction then deterministic mapping; performance claims remain seller statements pending holdout validation. Security/residency, subprocessors, model use and feature-specific retention must pass review. Agree numeric-value and label-mapping scorecards, configuration effort and time-to-output comparison vs Azure. Earlier requirements include overwritten/struck-through values and varied document versions.

### Decision Process

Updated Nov 2, 2026. Boyan leads output/schema review with Cuong, Yichuan and technical/credit stakeholders. Oct 30: customer is analyzing results and preparing ground truth; promised progress update first half of Nov 2-6 (Nov 2-4), not completed data. Ryan sent V2/V3 configuration explanation Oct 30 and proposes placing the chosen design in a callable Studio pipeline when the POC kicks off. Next: agree scoring, holdout, architecture and security clearance; confirm internal evaluation approval, owners and dated comparative POC vs Azure Document Intelligence. Security is a gate; no approved kickoff, winner or production pass established. Vinnie/Muhammad executive-briefing/roadmap discussion invite was sent and acceptance logged Oct 30 for Nov 3; actual calendar timezone should be checked because email wording is inconsistent. Muhammad wants existing use-case progress before a broader CEO discussion. Final commercial approval chain, budget and purchase date remain unknown.

### Paper Process

Updated Nov 2, 2026. Earlier discovery requires NDA and comprehensive security review; legal was to review Reducto NDA and may supply Servus NDA. Completion remains unverified. Obtain written feature-specific answers for Gary/security stakeholders on subprocessors, frontier-model use/future changes, retention and Canadian data residency/processing; API and Atlas may need separate review. Seller assurances and Trust Center offer do not establish security approval, and Trust Center delivery remains unverified in reviewed evidence. Identify procurement/legal owners, funded buyer, contracting sequence, agreement requirements and authorized signer. Commercial proposal, approved terms and signed contract not established; price one-time backfill separately from ongoing annual consumption.

### Identify Pain

Updated Nov 2, 2026. Prior discovery identifies post-merger data gaps, inconsistent structures, collateral and annual-sales data unavailable in usable databases, and financial analysis/ratios manually assembled in Excel. Servus links extraction to regulatory capital/risk-model requirements and better credit workflows. Oct 28-30 work makes the immediate problem concrete: reliably extract heterogeneous statements/applications, resolve contextual labels and capture collateral-to-facility relationships into Databricks while Servus retains approvals and business rules. Reduce manual review/rekeying and improve traceability; labor cost, cost of delay, compliance impact and savings remain unquantified. Broader lending support, memos, communications and Atlas workflows are seller proposals, not agreed expansion scope.

### Champion Notes

Updated Nov 2, 2026. Boyan Marinov, Director Capital and Balance Sheet Management (Treasury), is the strongest evidenced technical champion candidate: supplies schema/edge-case requirements, reviews outputs, engages technical stakeholders and is preparing ground truth. Oct 30 he requested actual configuration visibility, clarified Servus ownership and promised a source-of-truth progress update Nov 2-4. Rajat Varma coordinates use-case/data-volume context and previously requested actual-document evaluation. Muhammad Shalwani, Head of Partnerships, provides sponsor/leadership access and wants current-use-case progress before a broader discussion. Engagement is established; internal selling, business-case ownership, budget access and ability to secure the decision remain unverified. Champion lookup is left unset pending qualification rather than implying a confirmed buying champion.

### Competition Notes

Updated Nov 2, 2026. Azure Document Intelligence is the named alternative in Boyan's Oct 28 proposed comparative evaluation, superseding the earlier 'no named competitor' note. Benchmark remains subject to security and internal technical agreement; no winner established. Compare held-out accuracy, time to output, configuration/development effort, functionality and capability under agreed scoring. Manual Excel processing/internal development are status-quo alternatives. Databricks is the downstream environment and Servus-owned approval/mapping layer, not established as a competing extraction vendor. API vs Atlas is a separate scope/architecture choice; Atlas cost/data handling and broader workflow scope remain open.

### Mutual Action Plan

Next actions as of Nov 2, 2026 (owner commitments vs recommended actions distinguished): | 1. Boyan: progress update on ground truth promised for Nov 2-4; confirm delivery date, one row per statement/application, required fields, explicit mapping/hierarchy where available, signs/categories and unseen holdout files. Completion not yet evidenced. | 2. Ryan + Servus technical team: review the configuration explanation sent Oct 30 (V2 maps within extraction; V3 separates printed extraction from deterministic mapping). Agree the scorecard/value vs mapping rules and chosen configuration, then set up the callable Studio pipeline at POC kickoff. Draft designs are not accepted benchmark results. Prior architecture follow-up sent Oct 28; attachment content not independently inspected. | 3. Vinnie + Gary/security stakeholders: resolve written feature-specific security/subprocessor/model/retention/residency questions; verify Trust Center delivery and customer access to recordings. Security clearance remains open. | 4. Boyan/Cuong/Yichuan + Reducto: confirm internal approval, ground-truth/holdout composition and dated Azure comparison plan; keep Servus Databricks approvals/business rules distinct from any separately scoped Atlas work. | 5. Vinnie + Muhammad: Nov 3 discussion on POC progress and executive briefing/roadmap; invite confirmation and acceptance logged Oct 30. Confirm calendar timezone, budget/economic buyer, procurement path, decision dates and pricing for backfill vs ongoing use. Broader CEO meeting not yet established.

