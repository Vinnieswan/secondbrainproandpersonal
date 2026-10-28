# Reducto Account POV: Jeppesen ForeFlight
_2026-07-01 · 1 companies_

## How fit is scored

Fit combines how well the account matches Reducto's ICP (six signals: AI on documents, complex documents, accuracy stakes, document volume, general AI maturity, compliance) with timing (funding, a shipped document-AI feature, a senior AI hire, or a partnership in the last ~6 months).

- **HOT**: strong fit and a live timing signal. Reach out now.
- **WARM**: strong fit but quiet, or a moderate fit with a timing signal.
- **COOL**: moderate fit, no urgency.
- **COLD**: weak fit and quiet.
- **EXCLUDE**: a competitor or no document workflows.

Each account's "Why this fit" line states what was seen and what was missing.

---

## Jeppesen ForeFlight
jeppesen.com · Aviation data & flight-planning software (aeronautical information services) · ~2,000 (estimates range 1,800-3,200 across sources) people · Buyer: INTERNAL · Fit: HOT

Jeppesen ForeFlight (formerly Jeppesen, a Boeing company) is the world's leading provider of aeronautical navigation data, charts, and flight-planning software, used by more than 75 percent of the world's pilots. Boeing sold it to Thoma Bravo for $10.55B; the sale closed November 3, 2025, and it now operates as an independent company alongside ForeFlight, AerData, and OzRunways.

**Why this fit:** HOT: complex_documents, accuracy_requirements, high_document_volume, and compliance_audit are all observed and quoted directly from Jeppesen's own materials (up to 47,000 source items from 246 providers in 195 countries reviewed every 28 days; DO-200A/DO-272C, ED-99C, ISO 9001, FAA LOA Type 1/2, EASA Type 1 DAT). ai_ml_usage_general is observed via the Airflow agentic AI engine and ForeFlight AI Connector, both announced 2026-07-01, plus CEO Brad Surak calling AI the company's 'north-star.' What is missing: no confirmed statement that AI/ML is applied to the raw AIP/NOTAM ingestion step itself, so ai_ml_on_documents is marked inferred, not observed, which is exactly the gap to test rather than assume.

**Dossier**

- Documents: Aeronautical Information Publications (AIPs) from 195 countries and 246+ providers, NOTAMs (free-text Notices to Airmen) from the FAA, EuroControl, and individual states, plus source chart, terrain, and obstacle data that feed Jeppesen NavData and ARINC 424 records
- Edge cases: AIPs arrive in wildly inconsistent formats and languages across 195 sovereign sources with no shared template; NOTAMs are dense, abbreviated free text that must be parsed into standardized fields (runway status, closures, restrictions) without losing meaning; charts carry layered geospatial and tabular procedure data that must translate cleanly into structured records
- Volume: Up to 47,000 pieces of source data reviewed every 28-day cycle from 246+ global providers in 195 countries, with nearly 600,000 database transactions edited and verified per cycle by 1,000+ analysts (jeppesen.com NavData page)
- AI / ML use case: Just launched (2026-07-01) Jeppesen ForeFlight Airflow, an agentic AI engine spanning crew/fleet planning, day-of-flight ops, and flight deck solutions, reasoning over 'certified inputs' with 'regulatory provenance' and producing a 'visible why-trail'; also previewing the ForeFlight AI Connector (an MCP server linking ForeFlight Mobile to a customer's ChatGPT environment). Not yet confirmed whether AI is applied to the raw source-document ingestion step itself.
- Current approach: Primarily a large in-house analyst workforce (1,000+ experts) manually interpreting, translating, and classifying raw AIP and NOTAM source documents using internal tooling (e.g. the Jeppesen Aviation Data Engine, JADE), plus rules-based extraction of key NOTAM fields; no evidence of a modern LLM-based document parsing layer in the ingestion pipeline
- Consequence if wrong: A misread AIP procedure, chart detail, or missed NOTAM can put an aircraft into terrain, a closed runway, or restricted airspace; on the compliance side, ingestion errors put DO-200A/DO-272C, FAA LOA Type 1/2, and EASA Type 1 DAT certifications at risk, which are existential to a data business whose entire value proposition is being the trusted source
- Signals: ai_ml_on_documents: Airflow is a company-wide AI commitment, but no quoted statement ties AI/ML specifically to AIP/NOTAM ingestion (inferred); complex_documents: 47,000 source items across 195 countries and 246+ providers, AIPs plus free-text NOTAMs (observed, jeppesen.com); accuracy_requirements: safety-critical NavData/terrain data with CFIT-prevention framing and DO-200A certification (observed, jeppesen.com); high_document_volume: ~600,000 database transactions verified per 28-day cycle by 1,000+ analysts (observed, jeppesen.com); ai_ml_usage_general: Airflow engine and AI Connector launched 2026-07-01; CEO calls AI the 'north-star' of the roadmap (observed, press releases); compliance_audit: DO-200A/DO-272C, ED-99C, ISO 9001, FAA LOA Type 1/2, EASA Type 1 DAT Certificate (observed, jeppesen.com certifications page)
- Recent events: 2026-07-01: Jeppesen ForeFlight unveils Airflow, an agentic AI engine, plus previews the ForeFlight AI Connector (manilatimes.net/GlobeNewswire, theaircurrent.com); 2025-11-03: Boeing completes $10.55B sale of Jeppesen/ForeFlight/AerData/OzRunways to Thoma Bravo, which stated plans to invest further in AI (thomabravo.com, aerotime.aero)

**Point of view**

- Biggest pain: Turning up to 47,000 inconsistent government source documents from 195 countries into DO-200A-certifiable data every 28 days still rides on roughly 1,000 human analysts, and that manual layer is the ceiling on how fast and how confidently the new Airflow AI engine can trust its own 'certified inputs.'
- Where it breaks: The raw-source ingestion step, before data ever reaches NavData or Airflow's aviation context graph: multilingual, multi-format AIPs and abbreviated free-text NOTAMs that don't fit one template are exactly where rules-based extraction and analyst headcount become the scaling constraint
- Why Reducto: Reducto's Agentic OCR and Extract handle structurally inconsistent, high-stakes documents (nested tables, nonstandard layouts, scanned and multilingual government publications) at benchmark-leading accuracy (90.2 percent on RD-TableBench versus sub-83 percent for AWS Textract, Azure Document Intelligence, and Google Document AI), with sentence-level citations and bounding-box provenance that map directly onto the 'regulatory provenance' and 'why-trail' language Jeppesen ForeFlight just used to describe Airflow. Against the current approach (manual analyst review plus in-house tooling), the pitch is headcount and ceiling: this is the team that keeps growing at 195-country scale, and Reducto is what lets that ceiling move without adding to it. For the parts of the pipeline that touch defense/government source data, Reducto's on-prem and air-gapped deployment (used by Scale AI for public-sector work) matches Jeppesen's military NavData line.
- Recommended angle: Lead with a doer (a data or software engineer on the aeronautical information production or Airflow data-platform team), by email, hooked on the July 1 Airflow launch and its own 'certified inputs' and 'why-trail' language, since that is proof they already committed publicly to the exact provenance guarantee Reducto is built around. Leader alternate: a VP or Director of Data / Aeronautical Information Operations, framed around analyst headcount scaling and certification/audit risk.

**3 ways Reducto helps**

1. Accurately parse and extract data from AIPs and NOTAMs for NavData.
   Why: this is the exact ingestion step feeding NavData, charts, and now Airflow
2. Attach bounding-box citations to every extracted field for DO-200A audits.
   Why: citations map directly onto the 'why-trail' and 'regulatory provenance' Airflow promises
3. Handle multilingual, multi-format AIP source documents from 195 countries reliably.
   Why: this is the structural edge case that caps analyst throughput every 28-day cycle

**Messaging building blocks**

Leader opener: Is analyst headcount the ceiling on how fast AIP and NOTAM data becomes certified NavData? Asking because Airflow's 'why-trail' only holds if ingestion scales past 195 countries of inconsistent formats.
Doer opener: Are the messy AIP formats and free-text NOTAMs from 195 countries still routed to manual review? Asking because that's usually where ingestion pipelines hit their accuracy ceiling first.

Extra angles:
- Trigger event: You just launched Airflow with a 'why-trail' built on certified inputs and regulatory provenance. Curious how the AIP/NOTAM ingestion feeding that data holds up across 195 countries of source formats.
- Peer / proof: Scale AI runs Reducto on-prem inside air-gapped environments for public-sector work, a similar bar to Jeppesen's government-source and military NavData lines.
- Insight line: An AI engine is only as trustworthy as its 'certified inputs'; most of that trust gap traces back to the parsing step, one layer below the model.
- Value hypothesis: If Airflow's why-trail depends on certified inputs, the ingestion layer that certifies them is the real accuracy ceiling.
- Subject lines: the why-trail behind your why-trail; ingestion ceiling before Airflow; 195 countries of AIP formats

**Example messages** (rewrite in your own voice, swap in your real offer)

Example LinkedIn message:
Hi {first}, noticed the Airflow launch and its regulatory-provenance framing. Curious how the AIP and NOTAM ingestion feeding it holds up across 195 countries of source formats. Open to comparing notes on the parsing layer under that data?

Example email:
Subject: the why-trail behind your why-trail

Hi {first},

How much of the 28-day AIP and NOTAM cycle still depends on manual review before that data is certified enough to feed Airflow? Asking because free-text NOTAMs and inconsistent AIP formats across 195 countries tend to be exactly where ingestion pipelines hit their accuracy ceiling first, headcount or not.

Most parsing setups handle the clean majority and plateau on multilingual, nonstandard, scanned source pages. We built layout-aware OCR plus field-level citations specifically for that tail.

Worth a short walkthrough with the engineer behind it, or a test on a few of your hardest source documents? Not a pitch, and you'd keep the comparison either way.

**Paste-ready**
USE_CASE_1: - Accurately parse and extract data from AIPs and NOTAMs for NavData.
USE_CASE_2: - Attach bounding-box citations to every extracted field for DO-200A audits.
USE_CASE_3: - Handle multilingual, multi-format AIP source documents from 195 countries reliably.
OPENER (leader): Is analyst headcount the ceiling on how fast AIP and NOTAM data becomes certified NavData? Asking because Airflow's 'why-trail' only holds if ingestion scales past 195 countries of inconsistent formats.
OPENER (doer): Are the messy AIP formats and free-text NOTAMs from 195 countries still routed to manual review? Asking because that's usually where ingestion pipelines hit their accuracy ceiling first.

**Sources**

- https://ww2.jeppesen.com/navigation-solutions/navdata/
- https://en.wikipedia.org/wiki/Jeppesen
- https://www.cnbc.com/2025/04/22/thoma-bravo-in-advanced-talks-to-buy-boeings-jeppesen-unit.html
- https://www.thomabravo.com/press-releases/boeing-to-sell-portions-of-digital-aviation-solutions-to-thoma-bravo-for-10.55-billion
- https://developer.boeing.com/apis/notams-3/
- https://nbaa.org/aircraft-operations/safety/safety-through-innovation/jeppesen-foreflight-vp-flight-data-plus-ai-will-strengthen-aviation-safety/
- https://www.manilatimes.net/2026/07/02/tmt-newswire/globenewswire/jeppesen-foreflight-unveils-agentic-ai-strategy-and-engine-for-the-aviation-industry/2377009
- https://theaircurrent.com/industry-strategy/boeing-jeppesen-foreflight-aviation-ai-software-brad-surak/
- https://www.jeppesenforeflight.com/news/jeppesen-foreflight-launches-as-a-standalone-company-to-redefine-the-future-of-aviation-software
- https://ww2.jeppesen.com/data-certifications-and-letters-of-acceptance/

---
