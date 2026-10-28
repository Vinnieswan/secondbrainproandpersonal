# Evidence gaps and decision questions

As of 22 October 2026. Proposed questions, not tasks accepted by DHL. See [sources](SOURCES.md) and [next steps](../../NEXT-STEPS.md).

| Priority | Missing evidence | Who to ask / source to obtain | Why it changes the decision |
|---|---|---|---|
| Before testing | Which customer/region documents are approved, what data-use terms apply, and whether formal POC redlines are agreed | Filipe, DHL legal/compliance, Reducto legal; actual permission and agreement | Filipe reports NDA/data-use agreements; formal terms and sample release remain separate gates |
| Before testing | Representative source files and independently labeled expected groups/fields/lines | Filipe/Alexandre plus operation reviewer | No credible quality, completeness or pricing comparison without ground truth |
| Before testing | Which operation is first; distinguish POD indexing from detailed inbound extraction | Filipe plus regional process owner | Prevents blending different value propositions and denominators |
| Before scoring | Definition of transaction and complete-document success; critical errors and review policy | Business owner, Filipe, Ryan | Cost/page and field accuracy can conceal expensive failure modes |
| Before scoring | Baseline including failed runs, review, IDP/service fees, manual entry and configuration | Operation finance/process owner | The 4–7 cents/page statement has unspecified currency and coverage; it is not a pricing ceiling |
| Before scoring | Sample strata, holdout design and stop/accept criteria | Alexandre, business reviewer, Ryan | No numeric DSC thresholds or evaluation duration agreed |
| Before Atlas proposal | Is the unsolved gap extraction or orchestration/review? Where do existing Power Platform/UiPath/WMS tools stop? | Filipe/Justin and system owners | APIs may be the best fit; Atlas must have distinct incremental value |
| Before Atlas proposal | Supported deployment, retention, identity/roles, continuous intake, SDK/API, audit and connector behavior | Atlas product/security with Ryan | Dated internal examples are not a DHL-ready deployment contract |
| Before Atlas proposal | Taiwan XML schema, TrackingID grouping policy, ZIP contents, SFTP auth/ack/retry contract | Forrest via Filipe/Justin, customer integration owner | Determines integration effort and whether Atlas is needed |
| Before WMS matching | Authoritative customer/supplier SKU mapping, orders, actual received quantities and correction rules | Inbound/WMS/master-data owner | Extraction alone cannot prove physical receipt or infer missing product identity |
| Before H3 | Krystian's role, existing invoice tools, rates/charges, reporting schema, finance owner and urgency | Justin → Krystian | Named request is not yet a qualified buying reason |
| Before H4 | Named RFQ/Solutions Design app owner and a gap in current BCG X-supported applications | Filipe/Kristin → application owner | Could disqualify expansion or identify a narrow complementary role |
| Before paid rollout | Economic buyer, contracting legal entity, budget source, procurement/security gates, buying alternatives and decision date | Sponsor and procurement/business owner | No customer-verified budget, amount or production deadline |
| DGF restart | Approval status, hard samples, 98–99% metric, authoritative volume and funded next decision | Emon/Sandeep | DGF remains distinct and exploratory; conflicting annual pages cannot support sizing |

## Facts requiring disciplined wording

- Oct 27 session: Filipe and Ryan accepted, Alexandre unresponded. No future attendance can be inferred.
- DSC NDA: Kristin confirmed Oct 14. Filipe additionally reports data-use agreements in his Oct 21 internal email. Terms/signed artifacts not inspected in this pass; do not infer blanket rights for all customer files or Atlas.
- Formal POC: customer expresses intent/agreement to do one; internal redlines exist. Execution/approval and sample receipt not established.
- Questionnaire: sent Oct 21 with attachment. Customer security acceptance not established.
- Demo: uses public documents and Reducto outputs per seller description. No DHL-sample benchmark. Login fix is seller-described; “helpful” is not explicit successful-access verification.
- CRM: one DHL + Land record, Sandeep primary contact, $100k and Jan 15 2027 are seller planning fields. Do not turn them into DSC facts.
- Incumbents: current DSC OCR/Tesseract/LLM and automation context is supported; Image2PDF/XBU details unknown. Historical ABBYY/Oracle references do not establish today's scoped stack.
- DGF scale: annual-page discrepancy remains open. DSC Spain numbers are one recalled candidate operation; neither is a global validated volume.
- Thresholds/timing: seller examples of 90%, 20% reduction and two weeks remain proposals. No committed January go-live.

## Update rules for this workspace

For each new interaction, date and link the evidence, identify division/workflow, preserve the distinction between customer words and seller recap, and mark changes to status explicitly. Reconcile email, transcript, seller notes and live calendar. Add completion only with evidence; retain open commitments and proposed recommendations separately. Update ACCOUNT-POV, OPPORTUNITY, NEXT-STEPS, TIMELINE and state JSON when conclusions change; append provenance to SOURCES. Preserve dated research and the original Adit voice note. This is a manual maintenance framework, not a newly scheduled automation.
