# Devin prompt for Twitch demonstration pipelines

Preserved November 9, 2026 from [the originating conversation](../transcripts/codex/01a1c176-8bda-7419-9a69-54ab9f4320c0.md). This is a draft, not evidence of sending email or creating/testing pipelines. Source claims remain attributed to that conversation.

:::writing{variant="standard" id="58316" title="Devin prompt: Twitch Studio pipelines"}
Create and test relevant pipelines in Reducto Studio for an upcoming discovery call with Yao (Sean) Xie, a data engineer at Twitch.

His inbound request was: **“turning design doc, figma charts into usable data.”**

We believe he may want to make engineering documents and visual diagrams usable for internal search, AI assistants, or structured data workflows. These are hypotheses; we have not confirmed his exact downstream application.

**Use actual, publicly available documents and diagrams. Do not generate synthetic documents, recreate diagrams, or invent Twitch requirements. Build working pipelines and run real files through them—not just proposed schemas.**

### 1. Find suitable real source material

Prioritize:

- Twitch engineering articles containing architecture diagrams, data flows, or detailed system explanations.
- Public technical design documents or RFCs from established open-source projects.
- Public Figma/FigJam files containing substantive architecture diagrams or product flows, if accessible and permitted to export.

Starting points:

- https://blog.twitch.tv/en/2023/09/28/twitch-state-of-engineering-2023/
- https://dev.twitch.tv/docs/

Follow relevant links to find more focused technical material. Favor documents about data infrastructure, event processing, streaming systems, or service dependencies.

Use Twitch material wherever it is suitable. If you need another organization’s documents, clearly label them as representative examples, not Twitch documents. Describe engineering articles as articles, not internal design specs.

Download original files when available. If a source exists only as a webpage, a faithful PDF export is acceptable. Preserve its text, diagrams, captions, and attribution. Do not rewrite it into a cleaner demo document.

Record the original URL, title, organization, and any export or conversion performed. Do not access private files or bypass login restrictions.

### 2. Build these separate pipelines

Use a Parse stage followed by an Extract stage in each pipeline, subject to the platform’s supported configuration. Inspect the current Studio capabilities and use valid settings.

**Pipeline A: “Twitch Demo — Engineering Design Docs”**

Purpose: Turn technical documents into searchable content and structured engineering knowledge.

Parse should preserve headings, text, tables, figures, and source locations. Enable supported figure interpretation where useful.

Extract a schema covering:

- Document title and stated purpose
- Systems or components discussed
- Explicit requirements and constraints
- Design decisions and stated rationale
- Dependencies and interfaces
- Data inputs and outputs
- Explicit tradeoffs and open questions
- Owners, authors, and dates only when present
- Supporting citations where supported

Use null or empty arrays for missing information. Distinguish proposed designs from descriptions of existing systems.

**Pipeline B: “Twitch Demo — Architecture and Data Flow Diagrams”**

Purpose: Test whether visual diagrams can become usable descriptions and structured relationships.

Choose real diagrams with labeled components, directional arrows, and enough complexity to demonstrate more than OCR. Include surrounding explanatory text when available.

Extract:

- Diagram title and scope
- Components with stable IDs, labels, and explicitly supported descriptions
- Directed relationships: source component, target component, connection label, and direction
- Named data stores, events, protocols, and interfaces when shown
- Explicit boundaries or groupings
- A concise explanation of the depicted flow
- Ambiguous connections and unreadable labels
- Supporting source locations where supported

Do not invent relationships from general knowledge. Distinguish information visible in the diagram from information supplied by surrounding prose. Mark uncertain connections for review.

**Pipeline C: “Twitch Demo — Product Flows and Requirements”**

Build this only if you find a suitable real public Figma/FigJam flow or comparable product-flow document. If none is available, report the source gap rather than fabricating a sample.

Purpose: Turn documented product journeys into structured steps and requirements.

Extract:

- Screens or states
- User actions
- Transitions and explicit conditions
- Decision branches
- Documented error or exception paths
- Explicit requirements and annotations
- Supporting citations where supported

Do not invent acceptance criteria or expected behavior. Any suggested tests must be separately labeled as derived suggestions.

### 3. Handle Figma accurately

Verify supported input formats and integrations before implementation. Do not assume Reducto accepts native Figma files or URLs.

Where needed, use permitted PDF or image exports. Preserve readable resolution and relevant context.

If native Figma/FigJam data exposes nodes and connectors, note that as an alternative source of structure. Clearly describe whether each demo processes a native export, screenshot, embedded image, or PDF.

### 4. Run and validate the demos

Run at least one representative real source through every pipeline created. Where practical, test a second document with a different layout.

Inspect outputs against the originals. Check:

- Missing sections, tables, or labels
- Incorrect arrow direction or component connections
- Unsupported requirements or invented values
- Whether citations actually support the extracted information
- Whether the output is useful for the intended downstream task

For the diagram pipeline, manually compare extracted components and connections with the source diagram. Report observed errors and ambiguities honestly; do not claim accuracy without a defined comparison.

Fix configuration or schema issues and rerun as needed. Preserve useful failed examples if they reveal a material limitation.

### 5. Deliver the finished work

Return:

- Direct Studio links and IDs for each pipeline
- Original source links and the actual files used
- Successful run links and sample JSON outputs
- A short explanation of what each pipeline demonstrates
- Validation findings, limitations, and any unresolved blockers
- Your recommendation for the strongest demo to show Yao first
- Three discovery questions that would help adapt the demo to his actual needs

Proceed autonomously with sourcing, creation, and testing. Use new pipelines rather than modifying unrelated existing ones. If access, tooling, or source availability blocks a step, state exactly what was completed and what remains blocked.
:::
