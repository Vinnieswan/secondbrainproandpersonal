# Original Granola generated notes — SE: REDUCTO

- Event: November 2, 2026, 7:00 PM EST; source ID: `62be30f0-274e-4c31-a35c-b6027f64fc74`.
- [Canonical notes](https://notes.granola.ai/d/62be30f0-274e-4c31-a35c-b6027f64fc74) · [Original link](https://notes.granola.ai/t/62be30f0-274e-4c31-a35c-b6027f64fc74-008umkv4).
- Retrieved by 2026-11-03T01:26:19Z. Private notes were empty. The [original source response](2026-11-02-emtiaz-emon-granola-source.xml) retains participant metadata and screenshot descriptions; the images were not fetched.
- Coverage: the complete generated-summary section returned by Granola, copied verbatim below. These are condensed AI notes, distinct from the [full available transcript](../../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md). See the [dated context update](../../updates/2026-11-02-emtiaz-emon-context.md) for evidence qualifications and conflicts.

## Generated summary, verbatim

# Emtiaz (Iman): Background and Motivation

- Goes by “Iman”; currently at DHL, leading 18 people (17 in EU/India time zones)
  - Working 1 AM to 10 AM PST, taking a toll on health
  - Primary driver for leaving: time zone mismatch, not dissatisfaction with DHL itself
- Secondary driver: large-company bureaucracy limits his ability to recommend and implement new vendors
- 7+ years in document extraction; tracked Reducto since its early days (saw the original Hacker News post, different company name, \~2022-23)
- Interviewing for SE role; call with Justin (recruiter) scheduled tomorrow at 11 AM PST

# SE Role: What Reducto Looks For

- PM background maps closely to SE: both require architecting solutions to business problems
- Key traits sought: technical depth, curiosity, bias for action, customer-facing storytelling
- Startup context: processes still being built; SEs expected to figure things out with available tooling
- Earlier SE hires: young, bright, no prior customer-facing experience, picked it up fast
- Iman’s advice to himself: lead with passion for the space in the interview; it will resonate

# Interview Process

- Stage 1: Justin (recruiter) tomorrow, 11 AM PST; background + sell
- Stage 2: Dasanka (Head of SE; ex-Ironclad, early Salesforce employee)
- Stage 3: Elliot (Head of Go-to-Market), possibly Mel
- Stage 4: Adit (CEO)
- Final stage: mock role play (Iman not worried given his domain depth)

# DPDHL Org Structure (Critical Context)

- DPDHL = Deutsche Post (German government-owned, \~USPS equivalent) + DHL (commercial)
- DHL commercial has 4 independent entities, each with its own CEO:
  - Global Forwarding: largest business; B2B intercontinental shipping
  - Supply Chain: logistics/warehousing
  - DHL Freight: road/last-mile (sold US operations to FedEx/UPS in 2017)
  - GSC (Global Service Center): shared back-office/automation; \~6,000 employees across Mumbai, Chennai, Chengdu, Manila, Bogota, Budapest
- German law prohibits a single CEO across all 3 commercial entities; fully independent P&amp;Ls
- Decision-making hierarchy within each entity: CEO → CIO → Regional CIOs → VPs → Directors
  - VPs (typically 40-48 years old) are the real decision-makers
  - CIOs (often 50-55+) are largely middlemen
  - 100+ CIOs across DHL globally

# Selling Into DHL: Dynamics and Resistance

- Each country office is independent; country CEOs and local IT teams often have in-house tools they protect
  - GSC historically had hundreds of manual workers automated away in one year; deep fear of job loss remains
  - German labor law, unions, and collective bargaining amplify resistance to automation
- In-house tool owners will actively block external vendors to protect their roles
- DHL is a “government job” culture: no KPIs, no firing, people want to retire with their product
- US DHL is particularly resistant: won’t adopt global tools, heavy government regulation on customs/LLM outputs
- Pitching across entities: each must be sold separately; a win in Supply Chain does not transfer to Global Forwarding
  - Mentioning a Supply Chain relationship to Global Forwarding can be an insult if framed wrong; frame it as “already working with DHL” without specifying the entity

# Where the Real Opportunity Is

- Global Forwarding (customs clearance) is the biggest prize:
  - Customs is the highest-margin business; VP of Customs is the most powerful buyer
  - Global Forwarding has an “endless pit of money” and will invest heavily to beat FedEx on tech
  - If they love a vendor, they will invest and lock out competitors in the same market
  - CargoWise One precedent: started with a sub-€5,000 contract, grew to multimillion-dollar scale with DHL investment
- GSC is a separate pitch: shared services for all entities; Frank Schüler (MD, GSC, DHL Global Forwarding) is the key contact
  - Frank convinced German government to allow data to flow outside the EU; extremely influential
- Kristin Szekat (DHL Supply Chain, Global CoE Intelligent Process Automation / VP IT Strategic Planning) is a good entry point for Supply Chain but is not yet VP-level; needs her VP’s sign-off
- Iman’s core advice: get in at any price, even $5,000; it will ramp to millions within a year

# Demo Strategy for Philippe Meeting (Tomorrow)

- Philippe’s two use cases: proof of delivery (barcode extraction from separator pages) and inbound delivery notes (warehouse inventory invoices)
- Current stack: UiPath, open-source models, none working well; he reached out because existing tools are failing
- Justin Chia (on Philippe’s team) asking hard questions to protect his role; treat as noise, not a technical blocker
- Key demo recommendations from Iman:
  - Show output in tabular format, not raw JSON; DHL thinks in “headers” (key-value pairs) and “line items” (tables)
  - Map extracted fields to DHL’s standardized WMS schema (visible in DHL API Developer Portal)
  - Key standard fields: goods description, gross weight, net weight, UOM, package count, HS code, product number
  - Show that the system is layout-agnostic: one schema definition works across all document variants
  - Demo the evals/schema optimization product: define columns in natural language, system self-optimizes
  - Show bounding box citations back to source document; DHL rejected a prior tool for lacking this
  - Pitch human-in-the-loop (manual validation layer) as a feature
  - Offer on-premises deployment: European DHL entities will not send data outside their network; will pay 3-5x more for on-prem
  - Do not refuse customization requests; never say “we can’t do that”
- Downstream system is a WMS; exact provider unknown but DHL Supply Chain WMS API schema is public and should be used to pre-map the output JSON
- Incumbent OCR: IBM DataCap (built 1993), still considered best-in-class for enterprise OCR; Azure Doc Intelligence is not liked (expensive, no on-prem, requires legal sign-off up to German ministerial level)

# Reducto Traction (Shared for Iman’s Context)

- Founded \~2022-23 as a long-term memory product for LLMs; pivoted to document processing on customer demand
- Adit (CEO) sold solo Jan-Nov 2025; reached $12M ARR with one customer (Apple) before hiring sales
- Now at \~$45-46M ARR; targeting \~$150M next year
- Office Suite launched 2 weeks ago: 50 customer inquiries, one $50K commitment already
- New products (Atlas workflow builder, document agents) being held for January keynote announcement

# Next Steps

- **Hire a DHL Supply Chain WMS consultant before the Philippe demo**

  Iman strongly recommends paying $500/hr for \~10 hours with someone who has done WMS back-office work manually; will sharpen the pitch and surface VP-level pain points.
- **Map Reducto's extraction output to the DHL Supply Chain WMS API schema**

  Use the public DHL API Developer Portal to pre-build the outbound JSON structure; showing this in the Philippe demo will signal preparedness and close the gap to their downstream system.
- **Reformat the demo output as a table with standardized column names**

  DHL expects goods description, gross weight, net weight, UOM, package count, HS code, and product number; raw JSON or unstructured output will not land.
- **Confirm on-premises deployment option for European DHL entities**

  EU data residency is already available; make this explicit in the pitch as a deal-enabler for Global Forwarding and non-US markets.
