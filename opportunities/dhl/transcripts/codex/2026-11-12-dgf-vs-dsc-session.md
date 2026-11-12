# DHL revenue comparison and regional MD preparation: visible session

All visible messages returned by read_thread at capture time; active turn final response saved with task deliverable. Tool calls, reasoning and system/developer instructions excluded. Prepared final text included; completion timestamp is not yet available.

## User (request)

Please explain the difference between DHL Global Forwarding and DHL Supply Chain. Which business unit contributes more to DHL’s total revenue, and what are the approximate revenue percentages for each unit? Specifically, provide the revenue share of each business unit relative to DHL’s total revenue.

Additionally, outline the operational challenges DHL Global Forwarding faces and how Reducto could help. I have meetings with managing directors from DHL Global Forwarding in various regions around the world.


## Assistant (commentary)

I’ll check the DHL account context and latest financial reporting, then tailor the Reducto use cases to your regional managing director meetings.


## Assistant (commentary)

I’m using the Reducto account POV skill to ground the meeting advice in DHL’s business. One important distinction: DHL reports Global Forwarding both separately and alongside Freight, so I’ll make the revenue basis explicit.


## Assistant (commentary)

The latest figures show a change from last year: in the first nine months of 2026, the reported Global Forwarding division, including road freight, contributed about 22.3% of Group revenue versus Supply Chain’s 21.5%. Supply Chain was slightly larger on that basis in full-year 2025.

For the MD meetings, the strongest angle is profitable shipment throughput: test where document preparation limits capacity, delays handoffs or holds up billing, then measure Reducto’s effect on that specific workflow.


## Assistant (final)

DHL Global Forwarding organizes the movement of goods between markets; DHL Supply Chain operates customers’ warehousing, fulfilment and related logistics processes.

| | DHL Global Forwarding (DGF) | DHL Supply Chain (DSC) |
|---|---|---|
| Core work | Arrange air/ocean freight, customs services and multimodal transport | Run warehouses, inventory handling, order fulfilment, returns and distribution |
| Example | Move a manufacturer’s goods from China to Germany and prepare the customs documentation | Receive those goods, store them, pick customer orders and manage returns |
| Business economics | Purchase carrier capacity and sell transport/services; exposed to freight rates and trade flows | Deliver contracted logistics operations; longer-term contracts help moderate volatility |

Both provide transport-related services, so the distinction is their operating focus. [DGF business model](https://reporting-hub.group.dhl.com/2025-fy/en/combined-management-report/general-information/global-forwarding-freight-division/), [DSC business model](https://reporting-hub.group.dhl.com/2025-fy/en/combined-management-report/general-information/supply-chain-division/).

**Which contributes more revenue? The period and reporting boundary matter.**

The latest available results cover **January–September 2026**, when DHL Group generated **€65.445 billion**. Using external revenue, which excludes sales between DHL divisions:

| Reported division | External revenue | Share of DHL Group revenue |
|---|---:|---:|
| Global Forwarding, including road freight | €14.606bn | **22.3%** |
| Supply Chain | €14.099bn | **21.5%** |

**The reported Global Forwarding division is slightly larger in the latest results.** Calculation: division external revenue ÷ Group revenue. [DHL Q3 2026 financial statements](https://reporting-hub.group.dhl.com/2026-q3/en/selected-financial-information/).

For the latest completed financial year, **2025**, the comparison was different:

| Business boundary | External revenue | Share of €82.855bn Group revenue |
|---|---:|---:|
| Global Forwarding alone, excluding the separate Freight business | €13.452bn | **16.2%** |
| Global Forwarding + Freight combined | €17.302bn | **20.9%** |
| Supply Chain | €17.689bn | **21.3%** |

Thus, **Supply Chain was larger in full-year 2025**, including when compared with the combined forwarding/freight division. The 2026 table reports the broader division; it does not separately establish air/ocean DGF’s current share. [2025 revenue by business unit](https://reporting-hub.group.dhl.com/2025-fy/en/consolidated-financial-statements/notes-to-the-consolidated-financial-statements-of-deutsche-post-ag/income-statement-disclosures/).

**For your managing director meetings, lead with profitable shipment throughput.**

DGF must manage volatile capacity, freight rates and changing trade flows while converting shipment growth into earnings. Its reported Q3 2026 EBIT margin was **4.6%**, making operating efficiency commercially relevant even during growth. [DHL Q3 operating review](https://reporting-hub.group.dhl.com/2026-q3/en/business-performance/).

There is a direct connection to DHL’s stated agenda: its March investor presentation targets **30% productivity improvement by 2030 versus 2024**, with priorities covering workflow automation, faster and more accurate invoicing, and shared-service operations. That is DHL’s target, not a Reducto savings promise. [DHL investor presentation, slide 29](https://group.dhl.com/content/dam/deutschepostdhl/en/media-center/investors/documents/presentations/2026/DHL-Group-March-2026-Roadshow-Presentation.pdf#page=29).

The following are **workflow hypotheses to validate in each region**, rather than established problems at every DHL office:

| Operational challenge | How Reducto could help | Outcome to measure |
|---|---|---|
| **Customs preparation:** invoices, packing lists and transport documents contain missing or inconsistent shipment details | Extract headers and every line item into a common schema, retain source citations, and feed checks that flag missing or conflicting values for broker review | Time from complete packet receipt to ready-to-file; correction rate |
| **Shipment-desk workload:** operators rekey data and resolve exceptions across customer/carrier formats | Structure scanned and digital documents for existing DHL applications; route uncertain fields for review | Minutes per shipment, accepted shipments per operator, overtime |
| **Billing delays and revenue leakage:** supporting documents or charge details need reconciliation | Extract carrier invoices and shipment references for downstream matching against approved rates and shipment records | Completion-to-correct-invoice days, disputes, missed charges |
| **Fragmented handoffs:** countries and service centers use different layouts, languages and interfaces | Reuse extraction schemas with country-specific mappings and validation rules | Rework between teams; effort to deploy in a second country |
| **Auditability:** reviewers need to verify where a value came from | Enable field-level citations showing the supporting page and document region | Review time and traceability of accepted fields |

DHL itself emphasizes consistency across air-cargo documents and country variation in customs requirements. Reducto supports structured extraction of logistics documents with source citations; matching rules, system integration and local operating acceptance must be implemented and tested. [DHL documentation guide](https://www.dhl.com/sg-en/home/global-forwarding/freight-forwarding-education-center/air-cargo-documentation.html), [Reducto logistics capabilities](https://reducto.ai/industries/logistics-supply-chain).

**A useful meeting opener:**

> “Where does document preparation constrain your operation today: customs readiness, shipment handling or billing? If we reduced that work, would the benefit show up as more capacity, less overtime or faster invoicing?”

Then establish:

- **The local bottleneck:** which country, trade lane, document type and exception consumes the most effort?
- **The baseline:** monthly shipments, manual minutes, correction rate and queue time.
- **The owners:** who owns the operating result, application integration and country adoption?
- **The test:** representative local packets, agreed required fields and a measurable success threshold.

For export-heavy operations, start by testing invoice/packing-list ingestion and booking handoffs. For import-heavy operations, test customs preparation and document completeness. For regional/shared-service leaders, test repeatability across countries. These are starting hypotheses; let each MD’s actual workload determine the priority.

Your existing DHL customs demo gives you something concrete to show: extraction, source evidence and exception review. Present it as a demonstration awaiting broker validation. Keep the separate Supply Chain evaluation and its incumbent costs distinct from DGF’s business case.

[Saved meeting brief](/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/dhl/outputs/2026-11-12-dgf-vs-dsc-regional-md-brief.md).

