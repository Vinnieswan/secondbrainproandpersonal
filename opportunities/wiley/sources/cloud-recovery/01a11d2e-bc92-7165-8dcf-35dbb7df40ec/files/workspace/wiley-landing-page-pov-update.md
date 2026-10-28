# Devin: add the Wiley point of view and hypothesis to the existing landing page

## The requested update

Update the landing page you have already built. Render the research-backed argument below as visible page content, with explicit **Our point of view** and **Our hypothesis** labels. Place it immediately below the hero and before the document gallery/viewer. Keep the scientific examples easy to reach.

The research must become an argument that the Wiley evaluator can read on the page. A research document, source list, generic feature section, metadata, or unopened accordion does not fulfill this request. Connect the argument to specific examples in the existing Studio-style viewer.

## What the research established

Research cutoff: October 8, 2026. These are company-level facts; the call did not establish that the evaluator owns any named initiative.

1. **Wiley is distributing scientific knowledge into AI workflows.** AI Gateway emphasizes interoperable access, citation integrity, and methodological context. [Wiley AI Gateway announcement, October 14, 2025](https://newsroom.wiley.com/press-releases/press-release-details/2025/Wiley-Launches-Interoperable-Platform-to-Power-Scientific-Discovery-in-Worlds-Leading-AI-Technologies/default.aspx).
2. **Those workflows need full scientific evidence.** Wiley's AWS collaboration describes a research agent accessing full methods and results. Tables, plots, experimental conditions, and equations can carry evidence absent from an abstract. [AWS technical account, May 19, 2025](https://aws.amazon.com/blogs/industries/accelerating-life-sciences-innovation-with-agentic-ai-on-aws/).
3. **AI-ready content and knowledge feeds are an explicit commercial direction.** Wiley describes products for AI developers and corporate R&D, and its earnings discuss subscription knowledge feeds. [AI/data leadership announcement, January 13, 2026](https://newsroom.wiley.com/press-releases/press-release-details/2026/Wiley-Appoints-Armughan-Rafat-as-Chief-AI-and-Data-Services-Officer/default.aspx), [SEC earnings release, September 3, 2026](https://www.sec.gov/Archives/edgar/data/107140/000162828026060252/ex991earningsrelease.htm).
4. **Wiley already has structured-content infrastructure.** Its life-sciences knowledge-base offering describes API-delivered, machine-readable content. The proposed Reducto role is to address residual scientific-input gaps and fit the existing pipeline. [Wiley's AWS Marketplace listing](https://aws.amazon.com/marketplace/pp/prodview-264vbui4jkfk2).
5. **Chemistry is relevant to the broader portfolio.** Wiley's Spectral Analysis APIs show domain-specific chemistry/data products. They provide strategic context for a chemistry-paper example; parsing a drawing and validating a chemical interpretation are distinct tasks. [Spectral Analysis API announcement, August 19, 2026](https://newsroom.wiley.com/press-releases/press-release-details/2026/Wiley-Launches-Its-First-Spectral-Analysis-API-Portfolio-Giving-Labs-a-Faster-Path-from-Unknown-Substance-to-Validated-Answer/default.aspx).

On the call, the evaluator described an existing pipeline, an accuracy priority, difficult continued tables/equations/chemical content, internal and licensed customer-agent use cases, and some document categories held back from ingestion. Those details motivate the proposed evaluation. They do not establish a failure percentage, accepted Reducto result, or downstream revenue impact.

## The point of view

**Scientific AI depends on evidence surviving conversion.** As Wiley delivers research into internal agents and licensed knowledge products, scientific structure becomes consequential: a unit, a table footnote, an equation definition, or a figure caption can change what an agent understands from the source. Specialized parsing has a potential role where difficult source documents lack usable structure or fail the existing pipeline's acceptance criteria.

This is our interpretation of the research and call. It recognizes Wiley's existing infrastructure and identifies a concrete remaining problem to investigate.

## The testable hypothesis

**For an approved sample of difficult documents, Reducto can preserve enough scientific structure and context to make more documents acceptable for Wiley's existing ingestion workflow.** Test that on continued tables, equation-heavy papers, difficult figures/charts, and chemical diagrams with surrounding labels/conditions. Measure the outcomes with Wiley's agreed criteria and compare against authorized existing output when available.

The commercial implication to investigate is broader usability of eligible scientific content and less correction work. A sample evaluation must establish that value before any corpus-wide or revenue conclusion.

## Required visitor-facing copy

### Why scientific detail matters for Wiley's AI strategy

**Our point of view: scientific AI depends on evidence surviving conversion.**

Wiley's AI Gateway emphasizes citation integrity and methodological context. Its AWS collaboration brings full methods and results into literature-search agents, while licensed knowledge feeds extend research into customers' AI workflows. That makes the details inside tables, equations, and figures consequential: a missing unit or detached definition can change what the evidence says.

Wiley already has structured-content and delivery infrastructure. We see specialized parsing adding value at the remaining gaps: difficult scientific source files whose usable structure is absent, incomplete, or not yet accepted for ingestion.

**Our hypothesis: stronger parsing can make more difficult scientific content usable.**

On an approved sample of the difficult documents discussed, we believe Reducto can preserve more usable scientific evidence while fitting Wiley's existing validation workflow. We would evaluate continued table headers and footnotes, mathematical notation and definitions, chemical diagrams and associated conditions, and figures connected to their captions and source locations.

The examples below make that hypothesis inspectable. Compare each original document with its actual formatted output and Parse JSON. Review what survives, what needs correction, and where specialist validation remains necessary. The next step is to measure whether those results make additional documents acceptable for Wiley's existing workflows.

**CTA:** Explore the scientific examples.

You may tighten this copy to fit the layout, while preserving the specific Wiley context, existing infrastructure, proposed parsing role, and testable outcome.

## Required research-to-example cards

Below the narrative, render four concise cards. Use a visible **Wiley initiative** line and a separate **What we propose to evaluate** line. Each card must contain its source link and a button that opens a matching example in the viewer.

| Card title | Wiley initiative | What we propose to evaluate | Viewer button |
| --- | --- | --- | --- |
| Scientific context for AI Gateway | Transformation with citation integrity and methodological context; link to the Gateway announcement above. | Preservation of table units/footnotes, equation definitions, and source references. | Inspect a continued table |
| Evidence inside full-text agents | Access to full methods/results through the AWS collaboration; link to the AWS account above. | Difficult plot/figure content, caption association, conditions, and supported data output. | Inspect a difficult scientific figure |
| Usable content for licensed knowledge feeds | AI-ready content for developers and R&D, including knowledge feeds; link to the AI/data announcement and SEC release above. | Whether difficult eligible documents meet existing ingestion criteria. | Inspect equation-heavy content |
| Preserving chemistry evidence | Wiley's chemistry-related Spectral Analysis API portfolio; link to its announcement above. | Reaction diagrams, labels, experimental conditions, and accompanying equations, with specialist review where needed. | Inspect a chemistry paper |

Use actual source URLs from this document in the rendered cards. Keep sources near the claim. If the matching document is pending, show an honest pending state rather than a broken button or fabricated result. Partnership names establish Wiley context; the proposed Reducto contribution remains clearly labeled.

## Connect the viewer to the hypothesis

Maintain the original PDF on the left, swipeable document selection, and **Formatted output / Parse JSON** tabs on the right. Each example must have a short, visible **Why this matters to Wiley** annotation:

- **Continued table:** “Units, headers, and footnotes can determine the meaning of an experimental result. Inspect whether they stay connected across pages.”
- **Equation-heavy paper:** “Mathematical relationships depend on notation and definitions. Inspect the representation against the source before using it downstream.”
- **Difficult figure/chart:** “The central evidence may be visual. Inspect panel, legend, caption, and supported data associations.”
- **Chemistry paper:** “Preserve the scheme and its labels/conditions, then identify what still requires specialist interpretation.”

Initiative-card buttons must select the corresponding document and update both panes. Use real saved results and preserve partial/failed cases. An inspectable demo supports evaluation; its presence alone does not establish improved scientific answers.

## Render a short evaluation strip

Label it **What we would measure**:

1. **Evidence fidelity:** reviewed errors in structure, values/units, notation, caption association, and source mapping, reported by content type.
2. **Content usability:** share of an approved difficult-document sample meeting Wiley-agreed ingestion criteria, plus correction effort. Include partial and failed outputs.
3. **Operational fit:** processing cost, batch completion time, and compatibility with the existing pipeline at agreed settings.

Keep the wording prospective until results exist. A comparison needs identical inputs, actual authorized baseline output, and agreed review criteria. Improved downstream answers can be tested separately if in scope; hold the model, questions, prompts, and retrieval setup constant.

## Completion criteria for this update

- [ ] The live preview visibly states both the Wiley-specific point of view and the labeled hypothesis immediately below the hero.
- [ ] Four sourced initiative cards connect to matching examples or accurate pending states.
- [ ] The evaluation strip explains how the hypothesis would be tested.
- [ ] Each example links its scientific challenge to the Wiley context.
- [ ] Facts about Wiley, Reducto's proposed role, and measured results are distinguishable.
- [ ] Desktop and mobile screenshots show the new narrative actually rendered on the updated page.
- [ ] Return the updated preview URL and those screenshots so Vinnie can verify the requested content is present.

The deliverable is the updated landing page with this argument visible, alongside the working document inspection experience.
