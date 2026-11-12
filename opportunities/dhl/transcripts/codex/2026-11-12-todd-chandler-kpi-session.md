# Todd Chandler KPI and demo discussion: visible session

Visible user and assistant messages returned by read_thread; tool calls, reasoning and system/developer instructions excluded. Active final response appended as prepared text.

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


## Assistant (commentary)

DHL’s stated priorities support this approach: it targets 30% productivity improvement by 2030 versus 2024, including workflow, invoicing and shared-service automation. I’m saving the brief with discovery questions that connect each regional workflow to a measurable operating result.


## Assistant (final_answer)

**DHL Global Forwarding moves goods between markets; DHL Supply Chain runs customers’ warehousing, fulfilment and related logistics operations.**

| | DHL Global Forwarding (DGF) | DHL Supply Chain (DSC) |
|---|---|---|
| Core services | Air/ocean freight forwarding, customs services and multimodal transport | Warehousing, inventory handling, order fulfilment, returns and distribution |
| Example | Arrange shipment from a Chinese factory to Germany and prepare customs documentation | Receive those goods, store them, pick customer orders and manage returns |
| Business economics | Buy carrier capacity and sell transport/services; exposed to freight rates and trade flows | Operate logistics under customer contracts; longer-term contracts help moderate volatility |

Both provide transport-related services, so their activities overlap. Their main operating focus differs. [DGF business model](https://reporting-hub.group.dhl.com/2025-fy/en/combined-management-report/general-information/global-forwarding-freight-division/), [DSC business model](https://reporting-hub.group.dhl.com/2025-fy/en/combined-management-report/general-information/supply-chain-division/).

**Revenue contribution: the period and reporting boundary matter.**

The latest results cover **January–September 2026**, when DHL Group generated **€65.445 billion**. Using external revenue, which excludes sales between DHL divisions:

| Reported division | External revenue | Share of total DHL Group revenue |
|---|---:|---:|
| Global Forwarding, including road freight | €14.606bn | **22.3%** |
| Supply Chain | €14.099bn | **21.5%** |

**The reported Global Forwarding division contributes slightly more in the latest results.** These percentages equal division external revenue divided by consolidated Group revenue. [DHL Q3 2026 financial statements](https://reporting-hub.group.dhl.com/2026-q3/en/selected-financial-information/).

For the latest completed financial year, **2025**, DHL provides a separate Global Forwarding figure:

| Business boundary | External revenue | Share of €82.855bn Group revenue |
|---|---:|---:|
| Global Forwarding alone, excluding the separate Freight business | €13.452bn | **16.2%** |
| Global Forwarding + Freight combined | €17.302bn | **20.9%** |
| Supply Chain | €17.689bn | **21.3%** |

Therefore, **Supply Chain was larger in full-year 2025**, even compared with Global Forwarding and Freight combined. For your meetings specifically with air/ocean DGF leaders, **16.2% is the clean standalone FY2025 comparison**; the latest 22.3% figure includes road freight. [2025 revenue by business unit](https://reporting-hub.group.dhl.com/2025-fy/en/consolidated-financial-statements/notes-to-the-consolidated-financial-statements-of-deutsche-post-ag/income-statement-disclosures/).

**For your managing director meetings, connect Reducto to profitable shipment throughput.**

DGF manages volatile carrier capacity, freight rates and changing trade flows while converting shipment growth into earnings. Its reported Q3 2026 EBIT margin was **4.6%**, making operating efficiency commercially relevant even during growth. [DHL Q3 operating review](https://reporting-hub.group.dhl.com/2026-q3/en/business-performance/).

DHL’s published agenda supports this conversation: it targets **30% productivity improvement by 2030 versus 2024**, with priorities covering workflow automation, faster and more accurate invoicing, and shared-service operations. That is DHL’s target, not a promised Reducto result. [DHL investor presentation, slide 29](https://group.dhl.com/content/dam/deutschepostdhl/en/media-center/investors/documents/presentations/2026/DHL-Group-March-2026-Roadshow-Presentation.pdf#page=29).

These are **workflow hypotheses to validate with each MD**, rather than confirmed problems in every region:

| Operational challenge | How Reducto could help | Business outcome to measure |
|---|---|---|
| **Customs preparation:** missing or inconsistent details across invoices, packing lists and transport documents | Extract headers and line items into a common schema; feed checks that flag missing or conflicting values for broker review | Time from complete packet receipt to ready-to-file; correction rate |
| **Shipment-desk workload:** rekeying data and resolving exceptions across customer/carrier formats | Structure scanned and digital documents for existing DHL applications, with uncertain fields routed for review | Minutes per shipment, shipments per operator, overtime |
| **Billing delays and leakage:** reconciling supporting documents and charge details | Extract carrier invoices and shipment references for downstream matching against approved rates and shipment records | Completion-to-correct-invoice days, disputes, missed charges |
| **Country and service-center handoffs:** different layouts, languages and interfaces | Reuse extraction schemas with country-specific mappings and validation rules | Handoff rework; effort to deploy in a second country |
| **Auditability:** reviewers need to verify extracted values | Enable field-level citations showing the supporting page and document region | Review time and traceability |

DHL emphasizes consistency across shipping documents and country variation in customs requirements. Reducto supports structured extraction of logistics documents with source citations; matching rules, integration and local operating acceptance still need implementation and testing. [DHL documentation guide](https://www.dhl.com/sg-en/home/global-forwarding/freight-forwarding-education-center/air-cargo-documentation.html), [Reducto logistics capabilities](https://reducto.ai/industries/logistics-supply-chain).

A useful opening question is:

> “Where does document preparation constrain your operation today: customs readiness, shipment handling or billing? If we reduced that work, would the benefit show up as more capacity, less overtime or faster invoicing?”

Then establish four things:

- **The bottleneck:** which country, trade lane, document type and exception consumes the most effort?
- **The baseline:** shipment volume, manual minutes, correction rate and queue time.
- **The owners:** who owns the operating result, application integration and country adoption?
- **The test:** representative local packets, agreed required fields and a measurable success threshold.

For export-heavy operations, investigate invoice/packing-list ingestion and booking handoffs. For import-heavy operations, investigate customs preparation and document completeness. For regional or shared-service leaders, investigate repeatability across countries. Let each MD’s actual workload determine the priority.

Your existing DHL customs demo gives you something concrete to show: extraction, source evidence and exception review. Present it as a demonstration awaiting broker validation. Keep the separate Supply Chain evaluation and its incumbent costs distinct from DGF’s business case.

[Saved meeting brief](/Users/vinniesfolder/Documents/Codex/reducto-sales-project/opportunities/dhl/outputs/2026-11-12-dgf-vs-dsc-regional-md-brief.md), synced to your private repository.

## User (request)

how do the way that Reducto can help can either save money or make money? what is Todd Chandler's KPIs? make an inference if you need to. here is his linkedin: nz.linkedin.com/in/todd-chandler-53407814

In short, I am trying to understand, if I show a demo of Reducto that supports those use cases, how can I camke the discusion more pointed to what Todd cares about 


## Assistant (commentary)

I’ll check Todd’s role and connect the demo to the financial outcomes he’s likely responsible for, with inferred KPIs clearly marked.


## Assistant (commentary)

Todd’s indexed LinkedIn profile places him at DGF in New Zealand and Fiji, but it doesn’t expose his title or internal scorecard. I’d use country profit, profitable growth, productivity, service reliability and cash as the working KPI hypotheses.

The key distinction for the demo is that saving staff time creates capacity. It saves cash only if DHL reduces or avoids spending; it makes money only if that capacity supports additional profitable business.


## Assistant (final)

**The strongest hypothesis for Todd is: “Can I grow shipment volume and gross profit without operating costs growing just as fast?”** Your demo should connect document work to that business question.

His indexed [LinkedIn profile](https://nz.linkedin.com/in/todd-chandler-53407814) places him at DHL Global Forwarding in New Zealand and Fiji. His exact title and personal scorecard weren’t publicly visible, so the priorities below are **inferences for a country business leader**, not verified individual targets.

**What Todd is likely measured on**

| Likely KPI, in priority order | What he would care about | How your demo connects |
|---|---|---|
| **Operating profit / EBIT versus budget** | How much profit the business keeps after operating costs | Less paid preparation, review and rework per completed shipment |
| **Gross-profit growth and conversion into operating profit** | Win profitable business and retain more of the earnings from it | Handle additional business without proportionate hiring; reduce missed billable charges |
| **Productivity and cost per shipment/customs entry** | More completed work per operator or broker, at acceptable quality | Remove rekeying and repeated document checks; leave specialists the decisions requiring judgment |
| **Customer retention and service reliability** | Meet commitments, prevent escalations and protect important accounts | Find missing or conflicting information before a filing handoff is missed |
| **Cash collection / billing cycle** | Invoice correctly and promptly, then collect | Reduce document-related billing holds and disputes |

I would put the **first three at the center of the meeting**. DHL explicitly links Global Forwarding’s IT investment to operating efficiency, customer experience and profit conversion, which supports this inference. [DHL business profile, page 17](https://group.dhl.com/content/dam/deutschepostdhl/en/media-center/investors/documents/business-profiles/DHL-Group-2026-Business-Profile.pdf#page=17).

**How Reducto can save or make money**

**1. Save money: reduce or avoid actual spending.**  
Extract invoice lines, packing details and transport references; check them through the workflow; show reviewers the source evidence. If that reduces manual effort and corrections, DHL could spend less on overtime, temporary staff, outsourcing or planned hires.

The pointed question is:

> “When volumes rise, do you need more people to prepare and check the paperwork? Could removing this work let you avoid the next hire or reduce overtime?”

**Time saved becomes cash savings only when spending changes.** If the same people remain on the same payroll, the immediate benefit is capacity.

**2. Make money: use that capacity for additional profitable business.**  
If document preparation is limiting throughput, released capacity could let DHL handle more customs entries or shipments with the existing team.

> “Is there business you could take on, or onboard faster, if your operations team could handle more files?”

Measure **additional contribution after carrier and other incremental costs**, rather than counting the entire freight invoice as profit. This benefit requires customer demand and sufficient capacity in the rest of the operation.

**3. Protect earnings: reduce errors and recover missed charges.**  
Document reconciliation could reduce corrections, credits and DHL-borne exception costs. Billing checks could identify supported charges that would otherwise go unbilled.

> “Where do paperwork problems actually cost DHL money: corrections, customer credits, unbilled services or account escalations?”

Establish who pays. Storage or delay charges paid by the importer are customer value; they are not automatically DHL savings.

**4. Improve cash timing: remove billing delays.**  
Getting a correct invoice out earlier may accelerate collection. That releases working capital; it does not create additional revenue by itself.

**Make the demo a business diagnosis**

Open with:

> **“Todd, I want to test whether the work between receiving a shipment packet and having it ready for a broker is limiting capacity or adding cost. Where does your team spend the most time today?”**

Then show three things:

| Show | Ask immediately afterward |
|---|---|
| Invoice, packing-list and bill-of-lading data extracted into one record | “Which of these fields does someone enter or check manually today?” |
| A missing document or conflicting quantity flagged with source evidence | “When would your team normally catch this, and what happens if they catch it late?” |
| A preparation record and exception list for broker review | “How much work remains before this can enter your existing customs system?” |

Reducto supports schema-based extraction and source citations; the business test is whether the complete workflow reduces **accepted-case effort**, including review and corrections. [Extract documentation](https://docs.reducto.ai/extract/overview), [citations](https://docs.reducto.ai/configs/extract/citations).

Your current customs demo can illustrate those steps. Its cases still require professional review, and it has not established DHL time savings or production readiness. Use **ready for broker review** as the demonstrated outcome.

**Put a simple economic question beside the demo**

Illustration only: **10,000 eligible cases/month × 6 minutes removed = 1,000 hours/month released.**

Ask Todd:

> “If we could prove that capacity on your own files, would you use it to avoid hiring, reduce overtime or handle more business?”

That answer determines the business case. Subtract Reducto, integration, support and remaining review costs, and avoid counting the same released hours as both eliminated labor and growth capacity.

Close with:

> **“Which matters most for your plan: lower cost per file, more files with the current team, or fewer service failures? Let’s have your operations and finance owners measure that on representative NZ shipments against today’s process.”**

That gives Todd a concrete operating decision and gives you a measurable next step.

