# DHL Global Forwarding — NZ customs preparation demo

## November 12, 2026 — native Atlas implementation now available

[Open the working Atlas demo](https://workflows.reducto.ai/workflows/dhl-global-forwarding-nz-customs-preparation-real-documents-scenarios) · [Native runbook and verified scope](atlas/README.md) · [QA summary](atlas/qa-summary.json).

The local continuation built and ran the native graph: eight source PDFs, six cases, 59 principal priced invoice rows, 25 passing native financial fixtures, cited source checks and a manual broker-review stop. Actual routes remain outside NZ; S01's NZD 978.30 calculation is a labeled what-if. Five cases remain invoice-only, and original mug/laptop documents are unavailable. Atlas S06 is the SK05 apparel candidate packet; the original source register's excluded S06 electronics candidate remains a different, excluded source. See [case mapping](atlas/case-mapping.json).

The older Studio/Atlas-unavailable status, platform-neutral plan and manually transcribed fixtures below are retained as historical handoff evidence. The native graph, execution evidence and current limits are in atlas/. No actual customs filing or release is implemented.

Built November 12, 2026. This is a separate Global Forwarding demonstration, not the existing DHL Supply Chain evaluation.

## Built and blocked

- Created a new Reducto **Studio** Parse + Extract pipeline and imported five original public commercial-invoice PDFs. Existing DHL pipelines were not edited.
- Pipeline ID: `k9773030khm7qp1eqhbe6ajdc98j3zkg`. Open [Reducto Studio](https://studio.reducto.ai) and search for **DHL Global Forwarding | NZ customs preparation | 5 original apparel invoices | 2026-11-12**.
- Built a runnable deterministic customs calculator, evidence-linked rules, packet checks, a clearly labeled NZ what-if calculation, and financial/exception regression tests.
- **Atlas creation is blocked.** Discovery found the connected Studio MCP, whose tool inventory contains no Atlas workflow/node/compute/review creation tools. Plugin discovery did not expose Reducto Atlas. A connection request was sent in chat. No live Atlas workflow, native compute node, review queue or integration is claimed.
- All five Studio extraction jobs completed successfully with `hasResult=true`; see `studio-completed-run-receipt.json`. Earlier timed-out waits are retained as history. The Studio MCP available here has no separate tool to export the actual extracted row results; no extraction-accuracy measurement is claimed.

## The five original documents

These are actual publicly available business invoice files, not newly generated samples. They are **not five complete NZ shipment packets**: the original destinations are China or Singapore, and matching packing lists/transport documents have not been sourced. Public availability does not independently establish authenticity, final invoice approval or completed shipment.

| Case | Original source | Useful difficulty |
|---|---|---|
| S01 | [Shinwon cotton T-shirts, AS022412210005](https://nextstone-rama.oss-cn-guangzhou.aliyuncs.com/user-file/PD202410080041_CI_AS022412210005_TpMN1741748626857.pdf) — USD 1,436.40; 630 units; Indonesia → Shanghai | Repeated style, age sizes, source origin different from seller location; freight and insurance absent |
| S02 | [Cambodia apparel, AS022411210012](https://nextstone-rama.oss-cn-guangzhou.aliyuncs.com/user-file/PD202410080065_CI_AS022411210012_Jboa1735538592840.pdf) — USD 68,368; 11,350 units; Cambodia → Shanghai | Dense color/size table; Chinese seller name; product description and invoice date unresolved in available text |
| S03 | [Chelsea Mills two-piece sets, CM20242025002043](https://nextstone-rama.oss-cn-guangzhou.aliyuncs.com/user-file/PD202412220001_CI_AS022502220005_oaAu1741066170797.pdf) — USD 9,250; 1,000 sets; India → Shanghai | One set = two pieces; two HS categories; repeated value/quantity tables; origin printed as 印度 |
| S04 | [Refat apparel, AS022504290022](https://nextstone-rama.oss-cn-guangzhou.aliyuncs.com/user-file/PD202502280014_CI_AS022504290022_yIxl1747477740665.pdf) — USD 11,348.13; 1,389 units; Bangladesh → Shanghai | Style/age table and repeated totals; description unresolved in available text |
| S05 | [Vans T-shirts, shipment 5011959415](https://docs.ftgs.us/applications/co/45086-invoice-vans_singapore_sid_5011959415_ci.pdf) — USD 35,703.33; 6,529 pieces; US export → Singapore | 20 lines, long PO/style codes, repeated SKUs across POs, EXW, explicit OPEN/Pending Approval warning, Mexican factory address separate from origin |

A sixth mixed-laptop/electronics invoice candidate returned server import errors and subsequently HTTP 404. It is excluded from the completed corpus. The earlier EAX laptop example and synthetic T-shirt samples were not used as real shipment evidence. No real mug invoice was successfully retrieved; mug and laptop tariff treatment is implemented and tested using explicitly synthetic financial test cases only.

Original PDF bytes for the five imported files reside in Studio; local files retain their original URLs, import receipts and storage references. Local shell access to external source domains was denied by the execution environment's HTTP network policy; this was not an approval-review rejection. Web research and Studio URL imports remained available.

## Workflow behavior

1. Receive one shipment packet; retain its original identity and route. Do not group solely by seller or concatenate unrelated invoices.
2. Parse and extract all document pages with field citations. Copy original HS codes, quantities, sets, currencies, explicit origin and source status. Do not calculate or invent missing fields in extraction.
3. Match invoice/packing/transport documents by printed shipment references or a documented reviewed join. Compare quantities only when units match; require verified conversions for sets/cartons/dozens. Keep gross and net weights separate.
4. Require a reviewed NZ classification, customs valuation, entry date, consignment grouping and preference decision. Invoice-date exchange rates and foreign-country tariff codes are not substituted for NZ decisions.
5. Calculate duty, import GST, agency levies, levy GST and evidenced additional fees deterministically. Missing freight, insurance, classification or value coverage suppresses the full total.
6. Present cited source values, calculations, unresolved exceptions and assumptions to the broker. Stop at manual review. No declaration filing, authority response integration, payment or customs release is enabled.

`atlas-workflow-plan.json` is a platform-neutral build plan, **not a validated native Atlas import payload**. The calculator is Python, not a saved Atlas compute field. Its binding to Atlas must be implemented using the actual available Atlas tool schemas when that connection is exposed.

## Customs logic

`rules.json` records the sources and verification window. It supports ordinary commercial air/sea goods and these normal NZ tariff lines: cotton T-shirts 10%; non-porcelain ceramic tableware 5%; qualifying portable computers 0%. Other classifications are unresolved, not duty-free by default.

- Official USD rate for entries November 9–22, 2026: **USD 0.55 per NZD**. Divide USD by 0.55. The entry date selects the rate; historical invoice dates are preserved.
- Duty = line customs value in NZD × applicable documented rate. The demo rounds duty per line to cents.
- Import GST = 15% × (customs value + duty + international freight + insurance), for ordinary high-value goods in scope.
- Above NZD 1,000, standard sea levies: Customs NZD 73.87 + MPI NZD 44.57 excluding GST; total NZD 136.21 including GST under the agency-component rounding used here. Air levies use Customs 7.24 + MPI 44.57 excluding GST. Confirm the receiving broker's billing/rounding convention before production use.
- At/below NZD 1,000, the scoped ordinary-goods demo does not collect border duty/GST. It retains low-value levies separately, identifies the usual freight-forwarder payer, and does not assume pass-through to the importer. Aggregation and point-of-sale GST require checking.
- Preferential treatment requires a separate documented broker tariff decision and origin evidence. A country name, loading port, seller address or product brand is not an entitlement decision.
- Brokerage, disbursement, inspection/treatment, storage, port and delivery fees require actual amounts/evidence and explicit tax treatment. Statutory subtotal is not full landed cost.
- Excise goods, special exemptions/concessions, trade remedies, UPU mail, complicated valuation and unsupported tariff categories require a separate assessment. There is no catch-all zero-tax branch.

## Run locally

No packages or credentials are needed for the local calculator/tests:

```bash
python3 -m unittest -v test_customs_rules
python3 customs_rules.py manual-source-checks-input.json --output manual-source-checks-output.json
python3 customs_rules.py s01-nz-what-if-input.json --output s01-nz-what-if-output.json
```

The five `manual-source-checks` inputs are **manual source transcriptions**, not saved Reducto inference output or an extraction accuracy benchmark. S02/S05 are header-and-total checks rather than full row transcriptions. Their original non-NZ destinations correctly produce no NZ tax charge.

The S01 what-if case uses the real USD 1,436.40 invoice value but explicitly assumes a NZ destination/current entry date, normal-rate provisional classification, NZD 1,000 freight and NZD 0 insurance. It yields NZD 261.17 duty, NZD 580.92 import GST and NZD 136.21 levies including GST: **NZD 978.30 estimated statutory charges**. These are scenario amounts, not taxes actually due on the Shanghai shipment. Valuation, origin preference, freight and classification remain for review.

## Files and evidence

- `studio-pipeline-spec.json`: exact extraction specification used to create the Studio pipeline.
- `studio-*-receipt.json`: creation, imports and execution receipts; not hidden authorization/session credentials.
- `source-register.json`: document provenance, original routes, scope and candidate failure.
- `customs_rules.py` / `rules.json`: executable calculator and dated legal/rate evidence.
- `test_customs_rules.py`: financial examples and critical failure paths, including mixed-rate shipment, levy once, FX direction, missing freight, unsupported classification, partial coverage, preference evidence, CIF double counting, threshold, unrelated packet joins and sets/pieces.
- `manual-source-checks-*.json`: five source-only review results, original destinations retained.
- `s01-nz-what-if-*.json`: separate illustrative NZ assessment, assumptions explicit.
- `atlas-workflow-plan.json`: remaining native workflow build and connection requirements.

## Official source references

- [NZ Customs rates of exchange](https://www.customs.govt.nz/business/import/customs-rates-of-exchange)
- [Goods management levies](https://www.customs.govt.nz/business/goods-levies)
- [Duty and GST](https://www.customs.govt.nz/sending-and-receiving/duty-and-gst/duty-and-allowances)
- [Customs valuation](https://www.customs.govt.nz/business/import/valuation-for-import)
- [Working Tariff Document](https://www.customs.govt.nz/business/tariffs/working-tariff-document)

The stored rule snapshot is verified through November 12, 2026; refresh it before assessing later entries. Exact classification, valuation, documentary completeness and broker acceptance remain unverified.
