# New Zealand customs demo proposal — November 11, 2026

Source: Codex chat 6af4c8e7-9b40-8191-83cd-80caaf46f0fa, retrieved November 12. Preserved proposal, not a built demo or validated customs advice. Source tariff claims and linked public documents were reported by the originating chat; this persistence task did not independently recheck them or retrieve document bytes. Fictional shipment and benefit hypotheses are distinct from customer evidence.

Let’s take **one ocean shipment that DHL is clearing for an importer**.

A company buys 1,000 electric motors from an overseas supplier. The container is headed to the destination country. Before the importer can receive the goods, the authorities need answers to several questions:

| Question | Information needed |
|---|---|
| **What is entering the country?** | Product descriptions, quantities, tariff classifications |
| **Who is responsible?** | Importer, exporter, relevant registration numbers |
| **What is it worth?** | Prices, currency, freight/insurance and applicable valuation adjustments |
| **Where was it made?** | Country of origin and supporting evidence |
| **Is it allowed in?** | Applicable restrictions, permits, certifications |
| **What charges apply?** | Duties, taxes, fees |

**DHL’s customs team assembles those answers into an electronic declaration.** The underlying information is scattered across the commercial invoice, packing list, bill of lading, customer records, and sometimes additional certificates.

That creates three distinct kinds of work:

1. **Read and assemble the facts.** Open the documents, identify the shipment, extract the fields, and enter them into customs software. This is the clearest Reducto use case.

2. **Make and validate customs decisions.** Determine the correct tariff code, customs value, origin treatment, and required permits. Document extraction supplies evidence; broker expertise, approved product data, and country-specific rules determine the answers.

3. **File and resolve the response.** Submit the declaration. Authorities may release the goods, request more information, or require inspection. DHL handles the response and tracks the shipment through clearance.

**The Reducto opportunity is to make the first step faster and give the second step cleaner evidence.**

For example, an operator currently might:
> Open three PDFs → copy 40 invoice lines → look up the bill number → compare quantities → discover missing origin information → chase the customer.

The proposed workflow:
> Extract the three documents → match their shipment and product references → populate the record → highlight quantity differences and missing origin evidence → let the operator resolve those exceptions.

The key discovery question for Todd is: **“Of the work required to prepare a customs entry, how much is reading and rekeying documents versus making customs judgments?”** That tells us how much of his “customs clearance automation” goal Reducto can directly address.

**I’d use cotton T-shirts, ceramic coffee mugs, and laptops.** They give us an easy-to-follow **10% / 5% / 0% duty** comparison, with 15% GST and a shipment levy.

We can find public sample documents and product information for these. **For a consistent New Zealand shipment, we should build a clearly labeled fictional packet using those examples.** The public documents I found belong to different example shipments.

| Product | NZ normal tariff duty | What makes it useful for the demo |
|---|---:|---|
| **Adult knitted cotton T-shirts** | **10%** — 6109.10.12 | Extract fabric composition, quantity, unit price, and origin. [Official tariff, PDF p. 98](https://www.customs.govt.nz/media/rxuexxcm/section-xi-effective-20-october-2026.pdf#page=98) |
| **Stoneware ceramic coffee mugs** | **5%** — 6912.00.01, statistical key 02H | Extract material and quantities; distinguish individual mugs from cartons or dozens. [Official tariff](https://www.customs.govt.nz/media/xeqlrljh/section-xiii-effective-20-october-2026.pdf) |
| **Standard laptop computers under 10 kg** | **0%** — 8471.30.00 | Demonstrate that zero tariff duty still leaves GST and shipment levies. [Official tariff, PDF p. 63](https://www.customs.govt.nz/media/tttlhbds/section-xvi-effective-20-october-2026.pdf#page=63) |

These are **normal tariff rates**. Origin and eligibility for preferential treatment can reduce the T-shirt and mug rates. For the initial fictional case, use US-origin T-shirts and mugs with no preferential claim.

**Here are the public documents we can start with:**

| Product | Public material available |
|---|---|
| **T-shirts — strongest starting point** | A matching [commercial invoice PDF](https://exportdocpro.com/samples/exportdoc-commercial-invoice-sample.pdf) and [packing-list PDF](https://exportdocpro.com/samples/exportdoc-packing-list-sample.pdf): 500 cotton T-shirts, USD 1,400, 20 cartons. Both are explicitly demonstration documents. |
| **Mugs** | A [public product specification](https://www.pekata.dk/en/p/mugs/classic-300-ml-ceramic-mug) identifies stoneware, country of origin, weight, and 24 units per master carton. This is product evidence; we would create the fictional invoice and packing list. |
| **Laptops** | A [filled invoice/packing-list example PDF](https://cdn.cocodoc.com/cocodoc-form-pdf/pdf/129542816--COMMERCIAL-INVOICE-amp-PACKING-LIST-EAX-WorldWide-.pdf) includes a Toshiba laptop, model, serial number, manufacturing country, quantity, and value. It is an example shipment to Canada. |

There is also a readable [sample ocean bill of lading](https://kchain.solutions/showcase/templates/template-bill-of-lading.pdf) we can use as a structural reference for our fictional packet.

**The simplest demo would be one shipment, three product lines, and three documents: invoice, packing list, and bill of lading.**

For illustration, use these amounts in **NZ dollars**, with invoice goods values assumed to equal customs values:

| Item | Quantity × unit price | Customs value | Duty |
|---|---:|---:|---:|
| Cotton T-shirts | 1,000 × $5 | $5,000 | $500 |
| Stoneware mugs | 500 × $10 | $5,000 | $250 |
| Laptops | 10 × $1,000 | $10,000 | $0 |
| **Total** | | **$20,000** | **$750** |

Add **$1,000 international freight and insurance**:

- **Import GST:** 15% × ($20,000 + $750 + $1,000) = **$3,262.50**. [GST calculation](https://www.customs.govt.nz/sending-and-receiving/duty-and-gst/duty-and-allowances)
- **Standard high-value sea-import levy:** $118.44 excluding GST, or **$136.21 including GST**, under rates effective April 2026. Apply once to this assumed single leviable importation. [Official levies](https://www.customs.govt.nz/business/goods-levies)
- **Illustrative duty, GST, and levy total: $4,148.71**, before brokerage or additional service charges.

The demo action is straightforward: **Reducto extracts the three product lines, reconciles quantities against the packing list, and supplies cited facts to a configured tariff-and-tax calculation.** Add one deliberate discrepancy—invoice says 500 mugs, packing list says 480—and show the operator exactly what needs review.