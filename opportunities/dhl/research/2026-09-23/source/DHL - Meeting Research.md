# DHL meeting intelligence
Research as of 23 September 2026

## DHL: what changes the meeting
Research brief • 23 September 2026 • Prepared for Reducto

Both attendees lead functions within DHL Supply Chain. The strongest opening is a discussion about improving document accuracy and exception handling inside established automation and AI programs. Public evidence does not establish that either attendee owns document processing across DHL Group.

### Five findings to act on

- RFQ automation already exists. DHL announced RFQ analysis and proposal support built with BCG X in October 2024. Our RFQ example should demonstrate an improvement they can measure. [S07]

- Finance has a newer incumbent than the ABBYY case alone suggests: Oracle Fusion's built-in intelligent document recognition, supported by Wipro. Native ERP functionality is a serious alternative to another document platform. [S08]

- UiPath is relevant to Kristin today. Her public discussion of a UiPath quarterly business review emphasizes reliable, deterministic automation where appropriate. [S03]

- DHL has its own shipment-document system, iCAP. Its extraction engine is not publicly identified in the evidence reviewed. [S13]

- The broader estate includes Dataiku/Scema, Doxis and Laserfiche, alongside historical ABBYY, Kofax and IBM references. Ownership and implementation stage differ by division. [S10, S16–S22]

### Commercial assessment

Strong technical fit; buying readiness unconfirmed. Existing deployments demonstrate document volume and AI investment. They do not demonstrate dissatisfaction with incumbents, available budget, a replacement mandate or a current procurement. Proposed Reducto value must be tested on their own exception documents.

### How to read this brief

Company publications and named executive statements anchor the findings. Vendor outcomes are reported claims, not independently audited benchmarks. Historic installations, pilots, capability-only connectors and unresolved leads are explicitly separated. Sources and dates appear in the evidence register. No current internal architecture or contracts were available.

## The people in the room
Responsibilities, priorities and likely influence

### Christophe Theys | Global Head of AI, Data & Analytics

His April 2026 interview places him in DHL Supply Chain, reporting directly to Global CIO Sally Miller. His remit covers product management, data engineering, data science, AI engineering and governance. He joined the division's Belgian IT team in 2010 and subsequently worked in the Netherlands, Scandinavia and Germany. [S01]

He describes a centralized organization that selects valuable use cases and scales them globally. Its foundation integrates data from hundreds of systems with harmonization, quality checks and a shared semantic layer. His priorities include secure production deployment and reuse across regions. Applications span warehouse operations, transport planning and corporate functions. [S01]

Meeting implication, inferred: treat him as an architecture and AI-product sponsor. Show how extracted facts retain provenance and become governed data products, then demonstrate measurable quality, operating cost and reusable integration. His purchasing authority and ownership of individual document platforms are unconfirmed.

### Kristin Szekat | Global Head, IPA Center of Excellence

Her own appointment post says she added the global Intelligent Process Automation CoE to her Incubation role, effective May. The post dates to 2025. A 2024 interview identifies her as VP Digital Transformation and Incubation at DHL Supply Chain. She discusses strategy, people and data quality, including decisions about building versus buying and integration into existing processes. [S02, S04]

Her subsequent UiPath QBR post argues for matching the amount of AI to the problem: many processes benefit from predictable rules. An IPA team post places the CoE in Supply Chain's Digital Transformation Office and documents collaboration with DHL Global Forwarding and DHL IT Services. Collaboration does not establish group-wide ownership. [S03, S26]

Meeting implication, inferred: she is a likely sponsor/evaluator for selecting, piloting and scaling process automation. Show the boundary between extraction, deterministic checks, AI explanation and human decisions. Public evidence did not establish her exact reporting line, team size or spend authority.

### Other stakeholders to recognize

Sally Miller: Christophe's confirmed CIO reporting line. Graham Walker: Global Head of Accounting and Finance Process Digitalization in Oracle's customer story, a relevant finance process owner. Christian Rittel: named alongside Christophe in Snowflake event materials, a useful data-platform contact to validate. Dinesh Vontivillu: public voice from the IPA delivery organization. These are stakeholder leads, not a verified buying committee. [S01, S08, S26–S28]

## Which services do they support?
Their functions are horizontal; neither is established as a service-line P&L owner

DHL Supply Chain's core business is contract logistics: warehousing, transport and value-added services. Its FY2025 disclosures report €17.778 billion revenue and 181,921 average full-time-equivalent employees. These are divisional figures, not total DHL Group size. [S05, S06, S30]

### Supply Chain's seven accelerated growth solutions

- Inbound to Manufacturing: logistics feeding factories.

- eCommerce & Omnichannel: fulfillment across selling channels.

- Returns & Circularity: reverse flows and product lifecycle services.

- Service Logistics: support-parts and service-related logistics.

- Fulfilment Network: shared fulfillment infrastructure.

- Pharma Specialized Network: specialized healthcare logistics.

- Lead Logistics Partner & Supply Chain Orchestration: coordinating supply-chain activity across providers. [S05; short descriptions are plain-language interpretation]

Their AI/data and automation functions can enable these services and internal functions. Public sources do not provide a one-to-one list of services personally assigned to each executive. Commercial sales/RFQ and Solutions Design are especially relevant because DHL has publicly identified document-driven AI applications there. [S07]

### Keep the divisions separate

Supply Chain: closest match to this meeting, our RFQ workflow, PO validation and operational/finance automation. Global Forwarding, Freight: international air/ocean/overland forwarding; our invoice/packing-list/bill-of-lading reconciliation example is most naturally here. Express: time-definite international delivery, customs documentation, the Global Imaging Archive and the aviation cases. Group/shared services: some finance references span Deutsche Post/DHL without assigning ownership to Supply Chain. [S06, S12–S19, S24–S25]

### A better aggregation example for these attendees

Proposed, not a confirmed DHL gap: compare one customer RFQ with its amendments, service-level appendices and volume spreadsheets. Resolve changes in deadlines, service scope, units and capacity assumptions, retaining the document/page for every finding. This keeps the aggregation demonstration within Supply Chain's commercial and Solutions Design context.

## Supply Chain: the incumbent stack
Applications, extraction engines, orchestration and delivery partners

### Oracle Fusion Cloud ERP + native document recognition + Wipro

Oracle's named customer case describes consolidation from five ERPs, a reduction of supporting finance applications by 70%, and use of AI-powered intelligent document recognition for invoice intake. It cites well over three million invoices annually. Graham Walker is the named finance sponsor; Wipro supported implementation and continuing innovation. The case is undated. [S08]

A dated October 2025 Walker interview describes Reimagine Finance beginning in 2021, regional accounting hubs, phased rollout and a preference for Oracle-delivered features over another custom build. It gives 60% application reduction, not Oracle's 70%. Treat these as different snapshots; neither establishes today's country-by-country rollout or whether ABBYY was retired. [S09]

### Deloitte DIDP + UiPath + ABBYY FlexiCapture

Deloitte's 2020 report documents the sequence: UiPath captures invoices; ABBYY FlexiCapture extracts, classifies and validates; people verify unmatched values; UiPath processes data and updates ERP. The case involved thousands of invoices from 124 vendors. Reported 98.9% accuracy refers to Dutch/English characters, not complete invoice correctness. Global expansion and POD/sales-order use were prospective in that report. UiPath separately reported over 30% invoice-processing capacity improvement. Current FlexiCapture scope is unresolved. [S10, S11]

### In-house GenAI applications supported by BCG X

DHL's October 2024 release identifies RFQ/customer-requirement analysis and proposal support, plus customer-data cleansing, sorting and initial analysis for Solutions Design. Legal and customer-support teams also used commercial GenAI tools. The release does not identify the underlying OCR engine or model provider. [S07]

### PO document validation proof of concept

DHL describes testing purchase-order extraction/validation against diverse layouts, structures and handwritten/printed content. It reports up to 95% accuracy for structured data from leading solutions, without naming the vendors, metric denominator or production rollout. This is a relevant discovery topic, not proof of a deployed standard. [S13]

### UiPath remains an orchestration relationship

Kristin's QBR post and the CoE's cross-business collaboration support continued UiPath engagement. The platform is not itself evidence of which extraction model every DHL workflow uses. [S03, S26]

## Other DHL document environments
Relevant context and expansion paths; do not assign these to the attendees

### iCAP | shipment intake; DGF implementation signal

DHL describes an in-house system that classifies and extracts booking/customer documents and triggers notifications and back-office entries, at over 140,000 shipments monthly. Its accuracy description is unquantified. An August 2026 syndicated DGF Vietnam IT & BPO job listing names iCAP AI v7, extraction validation, missing-field checks, prompt comparisons and regression testing. It signals local implementation work, not a company-wide error rate. Backend and global ownership remain unknown. [S13, S14]

### Scema + Dataiku | European Air Transport / Express

The December 2025 case describes 40-plus-page audit reports and fuel receipts becoming validated information for Excel and Power BI. Dataiku provides the user application, orchestration and governance around internal AI. Reported work drops from 40–50 hours to 30 minutes. Marcus Neufeldt is the named BI analyst. The underlying extraction model is not identified. [S16]

### Doxis / SER + historical HP services | Express archive

Doxis names DHL's Global Imaging Archive and currently advertises over 8.5 billion stored documents and 130 million monthly additions, with no measurement date. An older detailed case describes a 2010 selection, HP SaaS hosting/integration, 66 document types and links to customer portals, customs, operations and finance. This proves a major content-management estate; it does not prove use of today's Doxis AI.dp. [S17, S18]

### Laserfiche Cloud + Canella | Latin American aviation

A case beginning with the 2020 electronic flight bag project describes collecting flight documents from separate systems for pilot access and approvals. It expands to HR records, flight-hours forms and mechanics' certification reminders/review. Contract management and AIMS integration were described as future work at the time. Current adoption scope is unverified. [S19]

### ABBYY + RPA/SAP context | Deutsche Post payment exceptions

A separate remittance case describes the difficult 10% of incoming payments remaining after roughly 90% automation: variable advice formats and poor data quality. It reports 70% efficiency improvement and names Stefan Wenzel, then VP Center of Digitization. This is not a current Supply Chain AP accuracy metric. [S12]

## Additional platforms and evidence limits
Avoid confusing a connector, a vendor capability and an actual deployment

### Historical and lower-confidence platform references

Kofax/Yakidoo: Windmill's current DHL Express case embeds a 2011 presentation. Its modern Tungsten wording should not be read as a fresh deployment announcement. IBM: a current product page carries a DHL document-processing testimonial; a 2012 IBM presentation references Datacap at Global Forwarding. Current versions, contracts and ownership were not established. [S20–S22]

XEMI: a December 2025 vendor-only case claims 2,000-plus nightly export documents, AI splitting/classification of combined PDFs, extraction, missing-document/mismatch checks and eSanchit preparation. Claimed improvements include 95% less manual entry and 80% fewer filing errors. DHL-specific corroboration, named operational sponsor and precise organizational scope were not found. Treat it as a qualification lead. [S23]

### Channels and adjacent automation

myDHLi: Global Forwarding's portal includes document access and a GenAI assistant. DHL's May 2024 release reported over 20,000 customers and 450,000 tracked shipments per month. Those are historical portal metrics, not document extraction throughput. [S24]

Paperless Trade: Express accepts electronically submitted commercial/pro forma invoices, either customer-provided or generated in DHL tools. This is a document submission channel; it does not identify an OCR provider. [S25]

HappyRobot: Supply Chain publicly confirmed agent deployments for appointments, driver calls and warehouse coordination in November 2025. Its annual targets cover hundreds of thousands of emails and millions of voice minutes. This is an operational communications platform, not evidence of an OCR engine. [S15]

Snowflake: event-host and attendee accounts connect Christophe and Christian Rittel to the Divisional Data Warehouse. Treat detailed architecture as a discovery lead; no document extraction deployment was established from that evidence. [S27, S28]

### Textract: capability confirmed, DHL usage not confirmed

UiPath officially supports Amazon Textract activities. That explains how an automation platform can sit above an OCR provider. The actual historical DHL integration we verified is UiPath plus ABBYY FlexiCapture. No reliable DHL deployment evidence was found for Textract, Azure Document Intelligence, Google Document AI, ABBYY Vantage specifically, or Doxis AI.dp specifically. Absence of public evidence is not evidence they do not use them. [S10, S29]

## Meeting plan and proof required
Position the existing workflows against what DHL already has

### Recommended opening

“We saw the RFQ work with BCG X, Oracle's invoice recognition, and the UiPath relationship. Where do difficult documents or cross-document checks still require someone to intervene, and what would an additional component need to prove before you would adopt it?”

### Use the two workflows deliberately

- RFQ intake: acknowledge their existing application. Show the original evidence, structured outputs and precise reasons for review. A category being present is not approval, completeness or readiness to quote. A polished PDF is useful, but the measurable product is reliable information and reduced review work.

- Shipment reconciliation: explain the compare-and-aggregate capability, while acknowledging that the current ocean-freight packet belongs most naturally to Global Forwarding. Public source documents are examples, not DHL records. Obtain their actual comparison policies before presenting any rule as a DHL control.

- For Kristin: emphasize fixed checks, exception routing, auditability and integration into the current automation estate. For Christophe: emphasize provenance, data quality, reusable schemas and secure integration into data/AI products. These are interpretations of their stated priorities.

### Questions that reveal the actual opportunity

- Which document services does the IPA CoE own, and which are owned by finance, AI/data, regional IT or DHL IT Services?

- What currently sits beneath UiPath: FlexiCapture, UiPath extraction, Oracle IDR, a cloud OCR service, or a mix by process?

- How does the BCG X-supported RFQ application handle appendices, amendments, spreadsheets and conflicting facts? Which inputs still require manual preparation?

- What happened after the PO proof of concept? Which vendors were compared, and how was accuracy measured?

- Which invoice/document exceptions survive the move to Oracle, and who owns improving them? Is an external extraction component acceptable within the simplification strategy?

- For aggregation, how do you identify one business packet, choose the authoritative revision and distinguish missing evidence from a discrepancy?

### A concrete benchmark

Propose an agreed, permissioned sample of routine and exception-heavy documents, stratified by language, format and customer. Compare against today's production path. Measure critical-field and line-item accuracy, false clean passes, correct abstentions, human minutes per packet, end-to-end latency and total cost including review. Use a held-out set and agreed source-grounded labels. No promised Reducto uplift before that test.

[S01: Christophe Theys interview](https://www.cionews.com/post/dhl-supply-chain-christophe-theys-global-head-ai-data-analytics)
2026-04-13 | First-person interview
Scope, reporting line, career and AI/data priorities.

[S02: Kristin Szekat: CoE appointment](https://www.linkedin.com/posts/kristin-szekat-25354467_digitalbydefault-dhlsupplychain-dhlgroup-activity-7330134849132916736-z322)
May 2025 post; effective May | First-person professional post
Adds global IPA CoE leadership to Incubation; DHL Supply Chain.

[S03: Kristin Szekat: deterministic automation](https://www.linkedin.com/posts/kristin-szekat-25354467_%F0%9D%97%A0%F0%9D%97%BC%F0%9D%98%80%F0%9D%98%81-%F0%9D%97%AF%F0%9D%98%82%F0%9D%98%80%F0%9D%97%B6%F0%9D%97%BB%F0%9D%97%B2%F0%9D%98%80%F0%9D%98%80-%F0%9D%97%BD%F0%9D%97%BF%F0%9D%97%BC%F0%9D%97%AF%F0%9D%97%B9%F0%9D%97%B2%F0%9D%97%BA%F0%9D%98%80-activity-7465764048731607040-kVSr)
2026 post; exact date not displayed | First-person professional post
Discusses UiPath QBR and selecting the right level of intelligence.

[S04: Kristin Szekat expert interview](https://www.digitalbusiness-magazin.de/digitale-supply-chain-und-ki-der-grosse-expertentalk-a-f78e624f126ee0e37b7697d12a30a2f4/)
2024-10-08 | First-person industry interview
VP Digital Transformation and Incubation; strategy, people, data quality and build-versus-buy.

[S05: DHL Supply Chain service portfolio](https://reporting-hub.group.dhl.com/2025-fy/en/combined-management-report/general-information/supply-chain-division/)
FY2025 report | DHL primary disclosure
Core services and seven accelerated growth solutions.

[S06: DHL segment disclosures](https://reporting-hub.group.dhl.com/2025-fy/en/consolidated-financial-statements/notes-to-the-consolidated-financial-statements-of-deutsche-post-ag/segment-reporting-disclosures/)
FY2025 report | DHL primary disclosure
Divisional separation; Supply Chain average FTEs 181,921.

[S07: DHL Supply Chain GenAI applications](https://group.dhl.com/en/media-relations/press-releases/2024/dhl-supply-chain-implements-generative-ai.html)
2024-10-24 | DHL primary announcement
BCG X supported RFQ/proposal and Solutions Design applications.

[S08: DHL Supply Chain Oracle customer story](https://www.oracle.com/customers/dhl-supply-chain/)
Undated; accessed 2026-09-23 | Named vendor/customer case
Oracle Fusion, native intelligent document recognition, >3m invoices/year; Wipro.

[S09: Graham Walker interview at Oracle AI World](https://diginomica.com/dhl-supply-chains-oracle-cloud-journey-standardizing-finance-operations-across-55-countries-ai)
2025-10-15 | First-person executive interview
Reimagine Finance, regional hubs, phased migration, preference for native innovation.

[S10: Deloitte intelligent document processing report](https://www2.deloitte.com/content/dam/Deloitte/uk/Documents/consultancy/deloitte-uk-intelligent-document-processing-report.pdf)
2020; pp12–13 | Implementation partner report
UiPath → ABBYY FlexiCapture → human verification → ERP; historical pilot.

[S11: Deloitte/UiPath DIDP announcement](https://www.uipath.com/newsroom/deloitte-and-uipath-collaborate-to-deliver-didp)
2020 | Vendor announcement with DHL quote
DHL Supply Chain; invoice capacity improvement above 30%.

[S12: ABBYY remittance processing case](https://www.abbyy.com/customer-stories/deutsche-post-dhl-group-increases-efficiency-by-70-with-rpa-and-abbyy-idp/)
Undated historical case | Vendor case with named DHL executive
Incoming-payment exceptions and remittance formats; SAP/RPA context.

[S13: DHL Logistics Trend Radar: Gen AI](https://www.dhl.com/fr-en/home/innovation-in-logistics/logistics-trend-radar/gen-ai.html)
2026 content; no exact publication date | DHL primary publication
iCAP >140,000 shipments/month; separate Supply Chain PO proof of concept.

[S14: iCAP AI v7 testing internship](https://jobs.joinimagine.com/companies/deutsche-post/jobs/90173778-ai-testing-intern-icap-ai-v7-6-month-ho-chi-minh-city)
2026-08-17 listing | Syndicated employer job description; official listing not recovered
DGF Vietnam IT & BPO; extraction testing, missing fields, business-rule exceptions, regression tests.

[S15: DHL and HappyRobot](https://group.dhl.com/en/media-relations/press-releases/2025/dhl-boosts-operational-efficiency-and-customer-communications-with-happyrobots-ai-agents.html)
2025-11-11 | DHL primary announcement
DSC appointment, driver and warehouse communications; email and voice scale targets.

[S16: European Air Transport Scema](https://www.dataiku.com/blog/european-air-transport)
2025-12-03 | Vendor case with named DHL practitioner
Dataiku orchestration; operational PDFs → validated data → Excel/Power BI.

[S17: DHL Express Global Imaging Archive](https://www.doxis.com/en/medialibrary/dhl-express-the-worlds-largest-commercial-document-archive)
Undated; accessed 2026-09-23 | Doxis vendor case
Vendor claims >8.5bn archived documents and 130m monthly additions; measurement date unspecified.

[S18: DHL Express detailed historical archive case](https://www.doxis.com/es/referencias/detalle/dhl-express-733)
Historical project begun 2010 | Doxis vendor case
HP-hosted Doxis4; 66 document types, 32k users and 3.1bn documents at an older snapshot.

[S19: DHL Aviation Laserfiche case](https://www.laserfiche.com/resources/customer-stories/dhl-aviation/)
Undated; project began 2020 | Vendor case with named DHL practitioners
Latin America, Canella, EFB, HR records and mechanics' certificates.

[S20: DHL Express Kofax/Yakidoo case](https://www.windmill.services/success-stories/dhl-express)
2011 underlying presentation | Implementation partner historical evidence
Current Windmill branding embeds a 2011 presentation; not proof of new Tungsten deployment.

[S21: IBM document processing DHL reference](https://www.ibm.com/products/document-processing)
Undated testimonial | Vendor reference; scope unclear
Jack Moore, DHL; content/IDP integration. Current division and product scope unresolved.

[S22: IBM Datacap roadshow](https://public.dhe.ibm.com/software/es/events/doc/pdf/ECM_Roadshow_BILBAO_DATACAP_21-02-2012.pdf)
2012-02-21 presentation | IBM historical presentation
DHL Global Forwarding reference; historical only.

[S23: DHL export filing case](https://www.xemi.io/case-studies/dhl-high-volume-export-filing)
2025-12-04 | Vendor-only claim; no independent DHL corroboration located
XEMI Clear/DataFlow/XI; combined PDF splitting, classification, checks and eSanchit preparation.

[S24: myDHLi meets GenAI](https://group.dhl.com/en/media-relations/press-releases/2024/for-increased-usability-and-efficiency-mydhli-meets-genai.html)
2024-05-16 | DHL primary announcement
DGF customer portal, Documents and assistant; not proof of extraction backend.

[S25: DHL Paperless Trade](https://www.dhl.com/discover/en-sg/ship-with-dhl/start-shipping/paperless-trade)
2025-03-26 | DHL primary service description
Electronic submission of commercial/pro forma invoices; own or DHL-generated documents.

[S26: IPA CoE India offsite](https://www.linkedin.com/posts/dineshbabuvontivillu_togetherunstoppable-dhl-dhlgroup-activity-7395256787484069888-iVxQ)
2025 offsite | First-person employee post
DSC Digital Transformation Office; cross-BU collaboration with DGF and IT Services, UiPath.

[S27: Snowflake World Tour host recap](https://www.linkedin.com/posts/jonahrosenboom_it-was-one-of-those-days-that-you-will-remember-activity-7379470795237990400-29sB)
2025 event; exact page date not displayed | Event organizer post
Theys and Christian Rittel keynote speakers; Theys acknowledges participation.

[S28: Snowflake event attendee account](https://in.linkedin.com/in/sharveshwaranpv/de)
2025 event; date not displayed | Independent attendee account; architecture lead only
Describes Snowflake supporting DSC Divisional Data Warehouse; exact deployment unverified.

[S29: UiPath Amazon Textract activities](https://docs.uipath.com/marketplace/automation-cloud/latest/user-guide/amazon-textract-about)
Current documentation accessed 2026-09-23 | Official product documentation
Connector capability only; no evidence DHL invokes it.

[S30: DHL Supply Chain FY2025 financial performance](https://reporting-hub.group.dhl.com/2025-fy/en/combined-management-report/report-on-economic-position/supply-chain-division-1/)
FY2025 report | DHL primary disclosure
Revenue €17.778bn; automation, standardization and productivity priorities.
