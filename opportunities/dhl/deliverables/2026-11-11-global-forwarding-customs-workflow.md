# DHL Global Forwarding customs workflow proposal

Preserved from completed chat 6af4c8e7-9b40-8191-83cd-80caaf46f0fa on November 11, 2026. User reported an upcoming meeting with Todd Chandler and expanding outreach with SDR James. This is separate from the existing DHL GSC evaluation. Todd’s current role is unverified. Proposed workflow and pilot are hypotheses; source links below were retrieved by the originating chat, not revalidated by this persistence run.

**For tomorrow, I’d lead with: “Turn incoming shipment documents into checked customs-entry data before the freight arrives.”** That connects his interest in bill-of-lading extraction to a practical business outcome: less rekeying, fewer document discrepancies, and more capacity per customs operator.

“Automating customs clearance” usually means automating the work required to obtain government permission for goods to enter or leave a country:

1. **Collect the shipment information:** what the goods are, who is importing them, their origin, quantity, and value.
2. **Prepare the declaration:** apply the appropriate tariff classifications, valuation rules, duties, and permit requirements.
3. **Submit electronically** through the broker’s customs software.
4. **Handle responses:** fix rejected entries, supply missing evidence, arrange duties and taxes, and resolve holds.
5. **Track release and retain records.**

The exact process varies by country. For example, New Zealand describes clearance as submitting goods information, paying charges, completing risk screening and required actions, and obtaining authorization to enter. **Software can automate preparation and submission; customs authorities decide release.** [NZ Customs overview](https://www.customs.govt.nz/media/c3gltztc/importing-goods-for-business-or-commercial-use-1.pdf)

For Reducto, the most relevant starting point is **document intake → extraction → reconciliation → a prepared declaration record.**

A bill of lading is only one piece of that workflow:

| Document | Useful information to extract |
|---|---|
| **Bill of lading** | House/master bill numbers, shipper, consignee, vessel/voyage, ports, containers, seals, package counts, gross weight, cargo description |
| **Commercial invoice** | Seller/buyer, product lines, quantities, unit prices, totals, currency, Incoterms, stated origin and tariff codes where present |
| **Packing list** | Packages, item quantities, packaging units, net/gross weights, container allocation |
| **Supporting certificates or permits** | Origin evidence, permit references, product-specific information |

If by “values” he means **monetary goods values**, those typically come from the commercial invoice. Customs value may require adjustments under local rules; extracting an invoice total does not establish the final customs value.

Here’s the workflow I’d propose for DHL Global Forwarding:

```mermaid
flowchart TD
    A[Shipment PDFs and scans arrive] --> B[Reducto: classify and extract with source citations]
    B --> C[DHL workflow: match shipment and reconcile documents]
    C --> D{Complete and consistent?}
    D -->|Yes| E[Populate customs software for broker approval]
    D -->|No| F[Operator reviews flagged fields and missing documents]
    F --> E
    E --> G[Existing customs system submits and tracks authority responses]
```

**The compelling demo is catching a discrepancy across documents.** For an illustrative shipment:

- The bill of lading says **100 cartons, 1,250 kg gross**.
- The packing list says **100 cartons, 1,180 kg net**. Those weights can be consistent because they measure different things.
- The invoice lists **1,000 units**, but the packing list lists **960 units**. Flag that discrepancy with both source locations.
- The country of origin is missing. Request evidence rather than infer it from the loading port.

The output is a structured shipment record, supporting citations, and a short exception queue. DHL’s rules, product master data, customs software, and brokers then handle classification, valuation, and filing decisions. Reducto already publishes an [invoice/packing-list reconciliation example](https://reducto.ai/cookbooks/customs-shipment-reconciliation) that provides a concrete starting point; production orchestration and DHL integration would be additional work.

**For DHL specifically, position this as improving the data feeding its existing systems.** DHL Global Forwarding already offers electronic customs capabilities and TradeConnect integrations. It also launched TradeNavigator in September 2026 for analyzing customs declaration data. My hypothesis is that the opportunity lies upstream: customer PDFs and scans that still require manual preparation before those systems can use them. Validate that bottleneck with Todd. [DHL customs services](https://www.dhl.com/us-en/home/global-forwarding/products-and-solutions/customs-services.html), [TradeNavigator announcement](https://group.dhl.com/en/media-relations/press-releases/2026/dhl-global-forwarding-launches-tradenavigator-tool.html)

A useful opener for you and James:

> “When you say automated customs clearance, which part still consumes the most operator time—reading documents, reconciling them, preparing the entry, or resolving customs exceptions? We could start with your bill-of-lading extraction and expand into a checked shipment record that feeds your existing customs software.”

Then establish:

- **Where is the manual work?** Which fields are people typing, and into which system?
- **What causes exceptions?** Missing invoices, inconsistent quantities, vague descriptions, origin evidence?
- **What is already digital?** How much arrives through EDI/API versus PDFs?
- **Who owns the workflow?** Forwarding operations, customs brokerage, or a centralized processing team?

I’d propose a pilot using **50–100 historical shipment packets from one import country and one workflow**, measured on critical-field accuracy, operator minutes per shipment, missed discrepancies, and percentage ready for broker approval without rekeying. That makes the value measurable without promising a reduction in government inspection time.

I couldn’t read Todd’s full LinkedIn profile, so his current title and remit remain unverified.
