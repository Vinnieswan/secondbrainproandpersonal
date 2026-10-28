# DHL business, technology and information flows

Research as of 22 October 2026. Source IDs link through [SOURCES.md](SOURCES.md). Public company priorities establish relevance; current customer statements establish workflow pain. An inference about who pays or how a handoff works is not an organizational fact.

## Account structure and where to enter

The current public structure lists five divisions: Express, Global Forwarding, Supply Chain, eCommerce and Post & Parcel Germany. Historical reporting often calls the second division “Global Forwarding, Freight”; Freight remains an important operating distinction within it. Current board responsibilities identify Oscar de Bok with Global Forwarding, Hendrik Venter with Supply Chain, John Pearson with Express, Pablo Ciano with eCommerce and Nikola Hagleitner with Post & Parcel Germany. Tobias Meyer is CEO and has Global Business Services responsibility. These names are strategic context, not a recommended first outreach list or verified economic buyers. [W01]

DHL's structure update describes the parent DHL AG concentrating on strategy/governance/cross-divisional services, with operational subsidiaries; the page labels the new structure from Sep 1 2026 while retaining planned-registration language. It says existing contacts and contracts continue. Do not infer a procurement reset or new budget merely from this restructuring. [W02]

| Division | Operating/economic model | Technology and buying implications | Recommended posture |
|---|---|---|---|
| Supply Chain | Contract logistics: warehousing, transport and value-added services for customers; long-term relationships and customer-specific operations | Observed global IPA/AI sponsors plus regional operations. WMS, customer integration and contract economics matter. Likely shared platform governance with local process funding; precise authority unverified | First focus: existing Filipe/Alexandre evaluation and one operation |
| Global Forwarding | Brokers purchased carrier transport; air/ocean/overland, customs and specialist services; less capital intensive | iCAP/CW1 already automate Emon's process. Global templates and country/process variation. Separate DGF sponsor, approval and budget path | Maintain Emon/Sandeep track; lead with extraction quality |
| Express | Time-sensitive door-to-door shipments; network/service economics | Separate operating technology and process owners. No reviewed direct relationship establishes an entry or stack for this campaign | Research later if a named problem/owner emerges |
| eCommerce | Domestic parcel and deferred cross-border services | Country/network context matters. No direct workflow/buyer evidence recovered | Do not borrow DSC pain or DGF CW1 architecture |
| Post & Parcel Germany | German mail/parcel services | Distinct national operations and systems; no reviewed direct opportunity | Low initial priority given existing DSC access |

Source basis: business models W01/W03/W04; technology/buying implications are N02/N08/C01 plus explicitly labeled inference. Cross-divisional IT services or innovation coordination do not establish a single group-wide software buyer.

## Business priorities and reasons to act

**DSC economic context.** H1 2026 reported revenue was €9.223bn and EBIT margin 6.3%; Global Forwarding reported €9.975bn and 4.0%. This makes transaction cost and operating effort sensible discovery dimensions, but it says nothing about the Reducto budget. DSC's first-half EBIT comparison includes a prior-year one-off effect; do not portray the reported decline as proof of operational deterioration. [W05]

**Latest financial context.** On Oct 16 DHL raised its full-year earnings outlook and reported preliminary Q3 momentum, especially in Express. Full Q3 results were due Nov 5. The account is pursuing profitable growth; a crisis narrative or an older March guidance figure would be misleading. [W06]

**Strategic fit.** Strategy 2030 emphasizes divisional growth, quality/efficiency, digital interactions and automation. DSC's published growth solutions include inbound manufacturing, returns, fulfillment and orchestration. A repeatable way to configure customer-specific document processes is a plausible enabling capability (I), not a stated Atlas program. [W07, W03]

**External pressure.** DGF is exposed to changing trade flows, carrier rates and tariffs. DSC depends on customer activity and outsourcing decisions; physical receiving and customer documents cross company boundaries. Labor capacity and variable demand can make exception workload consequential (I). DHL's March release links efficiency and Fit for Growth to ongoing volatility. None of this verifies a customs incident, chargeback, shipment delay or process-specific loss. [W04, W03, W13]

**Real urgency is local.** Filipe recruited participating operations with an Oct 22 response request and intended next-week kickoff, allowing extensions. Oct 27 has an accepted working session. This creates a near-term preparation point, not an agreed deployment deadline. DSC previously described 2027 transport automation and rejected a promised January live solution. DGF has no verified current urgency. [N02/N04, G04, N07]

## Existing technology: mature build-and-buy capability

| Capability | What is supported | Sales implication |
|---|---|---|
| DSC automation CoE | Filipe described Power Platform, UiPath/RPA and AI tooling; current experiments include OCR/Tesseract and LLMs [G03, N08] | Discovery must explain what Atlas saves beyond tools already owned |
| DSC RFQ/GenAI | DHL announced internal Solutions Design data cleansing and proposal applications, supported by BCG X, with a dedicated GenAI team [W09] | Treat internal program as an alternative and potential integration owner; no failure established |
| DSC agentic communication | Public HappyRobot partnership covers scheduling, driver follow-up and warehouse coordination [W10] | Evidence that DHL buys and integrates agents. Complement communication with document evidence; do not claim Reducto already sees DHL data |
| DGF capture | Customer says current workflow is automated; extraction is the deficiency [C01] | Replace/improve the weak component rather than assuming a greenfield platform |
| DGF TMS and portal | Customer CW1 statement corroborates historical CargoWise case; myDHLi already includes documents, analytics and customs views [C01, W11–W12] | Preserve operational systems and existing customer visibility |
| APAC DSC named tools | Justin asks about Image2PDF and “XBU Document AI” [N02] | Names/ownership/functions unverified; no head-to-head comparison performed |

DHL's Sep 24 Trend Radar recognizes agentic execution and human collaboration [W08]. This supports business language for Atlas, but not a top-down purchasing instruction. Historical Oracle/ABBYY references in September research are not confirmed incumbents for the present DSC or DGF tests.

## Information moves across organizations

The following maps distinguish directly described steps from plausible consequences. They are discovery models, not a verified end-to-end system inventory.

| Flow | Documents/data and handoffs | Observed friction | Consequences to validate |
|---|---|---|---|
| DSC POD | Carrier/driver → warehouse scan → splitting/grouping/index → DHL/customer archive; TW candidate adds TrackingID XML + PDF/ZIP → customer SFTP | Cost/reliability of splitting; varying customer requirements [N02/N08] | Retrieval failures, rework, customer queries and delayed evidence delivery are plausible, unquantified |
| DSC inbound | Vendor note/invoice + physical goods → receiving team → comparison against order in WMS | Vendor formats, SKUs, annotations and omitted lines [N02/N08] | Receiving delays, incorrect inventory and extra checking are hypotheses to measure |
| DSC carrier cost | Carrier PDF invoice → regional transport/finance validation → shared database/file → customer profitability reporting | Explicit new request; exact deficiency not supplied [N02] | Cost-capture lag, allocation errors and leakage remain unverified |
| DSC bids | Customer sales/procurement sends PPTX/Excel/PDF → DSC commercial/Solutions Design → cleansing/analysis → logistics concept/proposal | Complex mixed inputs discussed; existing internal applications [G03/W09] | Time lost, incorrect assumptions or bid rework need baseline and owner |
| DGF shipment/customs | Shipper/supplier instructions/invoice → capture/classify/assign → extract → CW1 → operational/customs process | Layout/language variation, long tables, omissions/timeouts [C01] | Customs quantity mismatch was a hypothetical customer example; no actual incident proved |

Missing document, mismatched shipment ID, ambiguous correction, unknown SKU, late revision and stale reference data should be separate exception classes in discovery. Models can read source evidence; they cannot create missing authoritative records. Carriers/customers and customs authorities may use structured messages as well as documents: prioritize residual document gaps rather than duplicating EDI/API flows.

## Directions deliberately not promoted to top hypotheses

- **Customer onboarding:** plausible contracts, customer instructions and integration setup; no named DHL pain/owner surfaced. First ask whether configuration onboarding is slow before proposing Atlas.
- **Claims:** POD/damage evidence could feed investigation, but no current claims workflow, losses or authority established. Keep as adjacent research, not a buying reason.
- **Group-wide customs platform:** high-level relevance does not justify combining DGF/Express processes or claiming a universal compliance gap. DGF's named extraction problem is narrower.
- **Knowledge base/PowerPoint:** Adit's recap mentions these, but current DSC evaluation is transport documents. Preserve the interest without replacing scope.

## Buying structure to validate

Observed path: global DSC IPA sponsorship → Filipe coordinates → Alexandre executes → regional operations nominate samples → legal/security review. Inferred next decisions: business owner validates operating outcome, technical owners accept integration/support, and procurement/economic buyer approve funded rollout. Do not draw a reporting line from a CC list. Kristin/Christophe's global roles do not establish contractual authority. Identify the contracting entity, paid-production funding source, standard supplier path and decision forum explicitly. DGF requires its own mapping and permissions.
