# Claude Design prompt for the Servus executive deck

Create a polished, editable first draft of a Reducto executive discussion deck for Servus Credit Union, using the attached **Servus Credit Union Reducto Account Dossier** as the primary source.

## Purpose and audience

I am Vinnie at Reducto. I am engaged with **Muhammad Shalwani, Head of Partnerships at Servus**. I will review this draft informally with Muhammad to get his feedback on the executive audience, the most relevant themes, and the meeting agenda.

**This is the first draft of the actual executive deck that Adit, Reducto's CEO, and I will ultimately present.** Design the slides for Servus's senior leadership. Put the questions about shaping the meeting into a separate review guide for my conversation with Muhammad.

The eventual CEO-led session should help Servus leadership understand:

- What Reducto does and why it could serve as shared document infrastructure for Servus.
- How the current Treasury/credit-data engagement provides a concrete starting point.
- How APIs, Atlas Workflows, and document agents fit together.
- What these capabilities could enable across Servus's businesses.
- Which product, vision, and roadmap topics deserve a discussion with Adit.
- Which practical opportunities Servus would want to explore next.

Make the deck useful for an interactive executive conversation. It should work on a laptop in a discussion and be polished enough for Muhammad to circulate for feedback. Use a small “Working draft” label. Keep the wording leadership-facing throughout.

## Source and factual rules

Read the attached dossier before designing. Its Sections 0–4 establish the engagement and product model; Section 2 contains the business-line mappings; Sections 5–9 contain workflows, owners, and value hypotheses. Section 10 explains source coverage.

The dossier includes internal sales material. **Exclude CRM amounts, forecast categories, close dates, contact ownership, MEDPICC, private contact details, fit scores, buying assessments, and internal sales commentary from the deck.** Do not copy the dossier's hypothetical ROI figures, inferred personal KPIs, or customer analogue claims into customer-facing slides.

Preserve these distinctions:

- **Current engagement:** borrower financial statements and credit applications, contextual labels, collateral/facility relationships, and usable data for Treasury/credit work.
- **Proposed opportunities:** the broader Atlas, agent, and business-line applications. Use wording such as “Example to explore” or “Potential application” where needed.
- **Product vision:** topics to discuss with Adit, not promised roadmap deliverables or dates.

The existing evaluation has not established a production rollout, an accepted accuracy result, or a winning benchmark. Do not present proposed 95% accuracy or 50% handling-time targets as achieved results. If volume is mentioned, 50–75K describes an initial historical population, not monthly processing or an enterprise-wide total. Default to leaving detailed test figures and volume out of the main story.

Servus has described Databricks as its downstream environment and wants ownership of approved mappings, approvals, and business rules. Preserve that boundary. Do not depict Reducto replacing Databricks or autonomously making lending, investment, coverage, legal, or payment decisions.

Differentiate owned businesses from partner offerings. Insurance partners, Concentra Trust, Alberta Central, and joint arrangements have distinct responsibilities and data boundaries. The dossier's 22 areas are an offering-coverage map, not 22 reported financial segments or 22 qualified projects.

Use readable evidence notes and public source footers where useful. Keep an author-only source ledger separate from the customer deck. The dossier's relative links may point to files that are not attached; do not claim to have inspected those files. Use the dossier's embedded evidence and accessible public references, and flag any claim needing confirmation in the author notes.

## The central narrative

Build around this proposition:

**“A shared document foundation for Servus: turn complex documents into reliable data, repeatable workflows, and more capable document work across the business.”**

Treat “document infrastructure for Servus” as a proposed strategic role. Explain its practical meaning: reusable capabilities for reading, organizing, extracting from, and updating documents; source citations; review; and connection to Servus's existing systems and teams.

Connect the story to operating capacity, time to a usable file, consistent evidence, reviewer effort, integration reuse, and the member experience. Describe benefits as mechanisms to evaluate, not guaranteed percentage savings or revenue uplift.

The current Treasury work should give the conversation credibility. Broader possibilities should feel like a natural extension of the same foundation. Muhammad has said it would help to advance the existing use case before the broader discussion; the draft should respect that and show where current work ends and exploration begins.

## Product model to communicate accurately

Show **one shared document foundation with two complementary ways to orchestrate work**. APIs provide building blocks that can also be integrated directly into Servus-owned applications. Atlas and document agents use those capabilities in different ways.

**Atlas Workflows: fixed orchestration.** A configured pipeline follows defined steps, such as Parse → Split → Extract → review → Edit. It suits repeatable processes with known inputs, required fields, and outputs. Under the supplied product model, results can land in cited tables with review and a run trace. Explain the value as consistency of process, visibility, and repeatable operation at volume.

“Deterministic” refers to the graph and sequence. AI inside a step can still vary or make mistakes. Do not promise identical answers or error-free processing. Arrows can represent conceptual validation, approval, and integration steps; do not imply every Servus business rule is a built-in Atlas node.

**Document agents: adaptive orchestration.** An LLM receives instructions, documents, and permitted tools, then chooses steps at runtime. Tools can include Reducto document capabilities, file read/write, a sandbox, and HTTP/MCP connections where configured. An agent can investigate changing evidence, compare documents, and draft an output such as an edited DOCX for review. These are flexible tasks with variable paths and outputs; under the supplied model they are typically slower and more expensive per task than a fixed workflow. Agents can still retain citations and logs.

Use Servus examples: financial-statement intake, collateral review, commitment amendments, lease packets, advisor preparation, and operational exceptions. Keep the examples in Servus's financial-services context.

## Deliverable and slide structure

Create **10 main slides and 6 appendix slides**, in 16:9 format. Design the actual slides with finished copy and diagrams. Keep everything editable in Claude Design. Provide a presentation/PDF export if supported by the tool.

Use one clear idea per main slide, a short sentence-case headline, and a visual that explains the idea. Aim for roughly 35–60 visible words on each main slide, excluding brief source footers. Put supporting detail into presenter notes or the appendix.

### 1. Document infrastructure for Servus

Open with the central proposition. Presenters: **Adit, CEO, and Vinnie | Reducto**. A simple visual should connect documents to reliable data, repeatable work, and useful outputs. This is an opening to an executive conversation, so keep it calm and direct.

### 2. Document work connects Servus's businesses

Show the common pattern across teams: receive documents → understand and extract → compare or apply context → review → act through an approved process. Pair it with the outcomes leaders care about: preparation time, operating capacity, evidence quality, and member service. Avoid implying all Servus processes are manual or all teams have reported the same pain.

### 3. Starting with Treasury and credit data

Use the confirmed engagement as the concrete example: financial statements and credit applications → cited financial/collateral records → Servus-owned mapping, approval, and data use in Databricks. Clearly label this as the current engagement/evaluation. Make the value understandable without discussing schema versions or internal deal mechanics.

### 4. One foundation, connected to Servus's systems

Create the deck's central architecture visual:

- Document inputs: PDFs, scans, statements, forms, agreements and spreadsheets.
- Shared Reducto capabilities: Parse, Split, Extract, Edit, with API access.
- Two execution paths: Atlas Workflows and document agents.
- Useful outputs: cited records, reviewed tables, completed templates, draft memos and updated documents.
- Servus systems and people: Databricks, existing applications, reviewers and business teams.

Make the relationship between the layers obvious. Keep technical terms secondary to what each layer enables. Label integrations and workflow illustrations as conceptual where appropriate.

### 5. Atlas for work with a repeatable process

Illustrate a proposed recurring financial-review or lending-intake workflow. Show the input packet, fixed processing steps, a small cited output table, review, and the useful business output. Explain why this is attractive when the same checks and fields recur. Preserve the distinction between an illustrative Atlas route and Servus's current API/Databricks design.

### 6. Document agents for work that changes case by case

Use this task: **“Compare this commitment amendment with the original, investigate the changes, and draft an updated credit-review memo.”** Show instructions, an agent choosing relevant documents/tools, and a cited comparison plus draft DOCX for human review. Communicate adaptive behavior and the flexibility/cost/latency trade-off in plain language.

### 7. Three concrete opportunities to explore

Use three compact workflow stories from different businesses:

1. Commercial/credit review: financials, applications and security evidence → reviewed borrower data and a draft credit memo.
2. Stride equipment leasing: invoices, asset schedules and lease documents → a funding-file checklist and amendment analysis.
3. Wealth/advisor preparation: statements and planning records → an organized review package and a cited briefing.

For each, show the repeatable Atlas task, the adaptive agent task, the resulting output, and one benefit to measure. Treat these as examples to explore. Clearly distinguish evidence of the current extraction engagement from proposed expansion.

### 8. Value across Servus's business lines

Provide a readable enterprise opportunity map using five families:

- Lending and finance, including mortgages, Halal, consumer, SME, commercial, agriculture and Stride.
- Wealth, estates and protection, including the relevant insurance offerings.
- Member and business services, including retail/non-profit servicing, payments, FX, workplace programs and registries.
- Institutional and credit-union services, including Alberta Central and the debit Mastercard arrangement.
- Shared functions, including Treasury, risk, operations, finance, legal and compliance.

Each family should connect an example task to a useful business output and an operating benefit. Point to the detailed appendix for complete offering coverage. Avoid suggesting every family is ready for an identical rollout.

### 9. Product and vision: what we could build on this foundation

Make space for Adit's product perspective. Separate **capabilities described today**, **workflow patterns to design with Servus**, and **product/roadmap questions for discussion**. Use concrete questions about reusable document services, richer document work, review, and integration. Do not invent future features, delivery dates, product commitments, or quotations from Adit.

### 10. Choose the opportunities worth exploring together

Close with a leadership discussion, focused on identifying two or three valuable workflows, the relevant business/technology owners, and how value would be evaluated. Suggested prompts: “Which outputs would make the biggest difference?”, “Where is repeatability most valuable?”, and “Which work needs more flexible investigation?” Give a practical next step without a procurement or budget ask.

### Appendix: complete business-line coverage

Create six readable slides covering **all 22 areas below**, using up to four compact cards per slide. Each card must have: business area, a specific Atlas task, a specific document-agent task, and the benefit to evaluate. Use the dossier's actual examples. Distinguish partner-delivered services in the card where it matters.

1. Retail deposits and everyday banking.
2. Personal lending.
3. Residential mortgages.
4. Servus Halal mortgages.
5. Personal and business credit cards.
6. Small business and professional-practice banking.
7. Commercial lending and commercial real estate.
8. Agriculture and agri-business.
9. Non-profit and community banking.
10. Stride equipment leasing and sale/leaseback.
11. Wealth, investments and financial planning.
12. Trusts and estates.
13. Life, disability and living-benefit insurance.
14. Home and auto insurance.
15. Commercial and equipment insurance.
16. Travel insurance.
17. Creditor and debt protection.
18. Payments, merchant services, cash management and foreign exchange.
19. Payroll, employer services and workplace savings.
20. Servus Registries.
21. Alberta Central institutional services.
22. Debit Mastercard services for other credit unions.

Keep details about indirect investments in the source/author notes unless relevant to the selected audience. They should not appear as additional qualified Servus projects.

## Separate guide for reviewing with Muhammad

Alongside the deck, provide a concise review guide for me, outside the customer-facing slides. Include:

- One feedback question per main slide.
- A proposed executive audience by role: executive business sponsor, Treasury/risk, operations, technology/data/AI, and selected business-line owners. Muhammad can decide who belongs in the room. Any named people from the dossier must be labeled as candidates, not confirmed attendees or budget owners.
- Questions to choose the two or three executive themes and most relevant use cases.
- The progress or evidence Muhammad would want from the current use case before the broader session.
- Product and roadmap questions he would want Adit to address.
- A draft 40-minute agenda: Servus priorities/context 5 minutes; document foundation/product 8; business examples 10; product vision 7; discussion and next steps 10. Label this as proposed.

For each main slide, also provide a short presenter note, an optional discussion question for the eventual Servus audience, and a suggested presenter: Vinnie for relationship/current-work context, Adit for product/vision, and either for business examples and discussion. These are draft speaking roles.

## Visual direction

Follow Reducto's design language: neutral-first, generous space, warm white/light-gray surfaces, dark neutral ink, fine hairline separators, and restrained cards. Color should convey meaning. Use Geist for body copy and labels; use Reducto Serif for major display headlines if the authentic font is available. Otherwise keep typography consistent with Geist. Keep type comfortably readable: main body roughly 22–26 pt, appendix body at least 18 pt, large concise headlines.

Use the authentic Reducto logo if supplied or accessible through approved brand assets. Otherwise use the company name as ordinary text; do not approximate the logo. Use Lucide icons sparingly if useful. Use clear architecture diagrams, document-to-output journeys and concise comparisons as the main visuals. If illustrating a workflow or table, label it “Illustrative” and use synthetic content. Follow canonical node colors only if the actual node-identity tokens are available; otherwise use monochrome diagrams. The brand is neutral-first; retired plum should not become a new brand accent.

Create enough visual variety to sustain the conversation while keeping a consistent grid and hierarchy. The slides should feel like a thoughtful founder-led product conversation, with the business outcome clear before the technical detail.

## Final checks

Before delivering, check that a reader can explain Reducto's role, distinguish Atlas from agents, and see how the same foundation supports several Servus businesses. Verify all 22 appendix areas have both modes and a business benefit. Confirm proposed use cases, illustrative outputs, current engagement and vision topics are distinguishable. Ensure internal sales material and unsupported outcome/roadmap claims are excluded. Deliver the designed deck, presenter/review guide, and a brief author-only source/verification ledger.
