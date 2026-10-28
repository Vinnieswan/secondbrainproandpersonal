# Scientific-document example plan for the Wiley × Reducto Devin brief

Research checked on October 8, 2026. These are **candidate inputs**, not documents already uploaded, processed, or validated by Reducto. The page should preferentially use representative Wiley files supplied with permission. The public candidates below are a fallback and an early development corpus.

## Selection and evidence discipline

Choose six gallery cases, with three carrying the strongest connection to Wiley's own scholarly formats:

1. A true continued scholarly table, with repeated headers and page furniture.
2. A dense materials-science figure containing several chart types and chemical structures.
3. A reaction scheme and a dense substrate/product panel.
4. Equations alongside model diagrams and numerical parameter tables.
5. A statistical figure containing nested panels, posterior contours, legends and uncertainty.
6. A multi-series graph with explicitly documented logarithmic insets.

The following PDF targets were verified from the primary PDF's extracted page annotations and its figure/table captions. This research is **not** a visual QA or a successful parser trial. Devin must visually check the selected PDF pages, crop coordinates and any particular figure credit lines during asset ingestion; record checks in the asset manifest. Do not turn a caption-supported candidate into a claimed Reducto result.

Article-level CC BY evidence supports the proposed reuse route. Retain the authors, title, publisher/year, DOI and license link; indicate crops or other changes. Check any separately credited third-party material. Do not infer commercial-reuse rights merely from an “open access” label.

## Six verified document candidates

### 1. Continued table: PRISMA2020

**Haddaway, Page, Pritchard and McGuinness (2022), “PRISMA2020: An R package and Shiny app for producing PRISMA 2020-compliant flow diagrams, with interactivity for optimised digital transparency and Open Synthesis.”** Campbell Systematic Reviews; Wiley at publication.

- [Article / DOI](https://doi.org/10.1002/cl2.1230)
- [Wiley PDF](https://onlinelibrary.wiley.com/doi/epdf/10.1002/cl2.1230)
- [University repository and published version](https://irep.ntu.ac.uk/id/eprint/45996/)
- Licensing: the PDF page 1 explicitly states Creative Commons Attribution. The [current journal article](https://journals.sagepub.com/doi/10.1002/cl2.1230) identifies CC BY 4.0.
- Verified targets: **Table 1, PDF/printed pages 3–4**, including “Continues,” “TABLE 1 (Continued),” repeated eight-column header, multiline cells, filenames and placeholder values. Figure 1 is on page 5.
- Test: stitch one semantic table across pages while excluding running author headers, page numbers and continuation furniture.
- Rubric: adjudicate every row once, row order, eight header-to-column mappings, URLs/filenames, blanks versus literal `NA`, and multiline-cell boundaries. The repeated header must not become an extra data row.

This is an unusually direct, rights-clear example of the multi-page problem raised on the call. It is methodological research rather than a chemistry result; position it as a structure test.

### 2. Materials-science figures and difficult charts: dark-current photodetectors

**Nodari et al. (2024), “Dark Current in Broadband Perovskite–Organic Heterojunction Photodetectors Controlled by Interfacial Energy Band Offset.”** Advanced Materials; Wiley-VCH.

- [Wiley article](https://advanced.onlinelibrary.wiley.com/doi/10.1002/adma.202401206)
- [University-hosted published PDF](https://research.abo.fi/ws/portalfiles/portal/62783987/Advanced_Materials_-_2024_-_Nodari_-_Dark_Current_in_Broadband_Perovskite_Organic_Heterojunction_Photodetectors_Controlled.pdf)
- Licensing: **PDF page 2** states Creative Commons Attribution; [Edinburgh's record](https://www.research.ed.ac.uk/en/publications/dark-current-in-broadband-perovskiteorganic-heterojunction-photod/) identifies CC BY.
- Verified targets: Figure 2, **PDF page 5 / printed article page 4**: current–voltage traces, chemical structures, box chart and wavelength/frequency detectivity. Figure 3, **PDF page 6 / printed page 5**: linear dynamic range, extended linearity, spectral noise and transient times.
- The repository PDF has an extra cover: **never reuse printed-page numbering as the viewer page index.**
- Rubric: panel identity, legend-to-series mapping, units, exponents, bias/illumination conditions and solid/dashed distinction. Separate trace data, box statistics and molecular-image preservation. Record actual axis scale after visual inspection; no unverified precision claims for digitised points.

### 3. Chemical representations and dense figure labels: olefin dihydroxylation

**Hampton, Simonetti and Leonori (2023), “Olefin Dihydroxylation Using Nitroarenes as Photoresponsive Oxidants.”** Angewandte Chemie International Edition; Wiley-VCH.

- [Article / DOI](https://doi.org/10.1002/anie.202214508)
- [Publisher PDF](https://onlinelibrary.wiley.com/doi/epdf/10.1002/anie.202214508)
- Licensing: PDF page 1 states Creative Commons Attribution.
- Verified targets: **Scheme 1 page 1**; **Scheme 2 page 2**, with mechanism, reaction optimisation and yield conventions; **Scheme 3 page 4**, dense substrate/product scope with lettered notes.
- Test: preserve meaningful drawings and bind scheme, caption, compound identifiers, conditions, yield annotations and footnote markers.
- Rubric: uncropped bonds/arrows/stereochemistry in the image, panel/compound labels, caption association, correct yield-to-compound pairing and faithful reagent/temperature text. Review chemical sub/superscripts and minus signs.
- **Scope boundary:** retaining a chemical diagram with its textual context is distinct from recovering a chemically correct molecular graph. Do not claim validated SMILES, InChI, stereochemical interpretation or reaction prediction unless a separately supported chemical-recognition workflow is run and expert-validated.

### 4. Equations embedded inside tables: glioma model

**Scribner and Fathallah-Shaykh (2017), “Single Cell Mathematical Model Successfully Replicates Key Features of GBM: Go-Or-Grow Is Not Necessary.”** PLOS ONE.

- [Primary article and copyright statement](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0169434)
- [Publisher PDF](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0169434&type=printable)
- Licensing: article copyright section states Creative Commons Attribution.
- Verified targets: **Table 1 and equations (1)–(7), PDF page 3**; **Table 2 and Figure 1, page 4**; **Table 3 and equations (8)–(17), page 5**.
- Test: equations with underbraces and explanatory labels inside tables, Greek symbols, partial derivatives, fractions, thresholds, and parameter units adjacent to a cell-type diagram.
- Rubric: equation numbers, mathematical operator/structure equivalence, minus signs, derivative/subscript fidelity, and whether underbrace explanatory prose remains attached to the correct term. Table 2 must preserve ranges, scientific notation, units and literal “n/a” values.
- These are mathematical-model examples, not clinical product claims; the demo should describe document fidelity.

### 5. Multi-panel statistical charts and display mathematics: transcription

**Morrison, Razo-Mejia and Phillips (2021), “Reconciling kinetic and thermodynamic models of bacterial transcription.”** PLOS Computational Biology.

- [Primary article / copyright and data availability](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008572)
- [Publisher PDF](https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1008572&type=printable)
- Licensing: article copyright section states Creative Commons Attribution.
- Verified targets: **Figure 1 page 4**; **equations (3)–(4) page 6**; **Figure 4 page 15**. Figure 4 combines posterior contour plots, rate comparisons and theory-versus-experiment distributions.
- Test: preserve nested panels and compare different kinds of visual evidence without flattening them into one numerical series.
- Rubric: correct panel order/caption assignment; categorical operator labels; posterior probability contour levels; color/glyph identity; separation of observed data and theoretical curves; mathematical subscripts and superscripts.
- The article links [the authors' data/inference/figure repository](https://github.com/RPGroup-PBoC/bursty_transcription). Inspect repository licenses and identify exact matching data files before using them as a numerical gold standard. Do not label parser estimates as the published source data.

### 6. Logarithmic insets and multi-series curves: weighted networks

**Kamp, Moslonka-Lefebvre and Alizon (2013), “Epidemic Spread on Weighted Networks.”** PLOS Computational Biology.

- [Primary article / copyright](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003352)
- [Publisher PDF](https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1003352&type=printable)
- Licensing: copyright section states Creative Commons Attribution.
- Verified targets: **Figure 2, PDF page 6**, and **Table 2, page 7**. The Figure 2 caption explicitly documents logarithmic insets, grey dotted simulations, red solid/dashed analytical lines, orange corrected results and black early-growth references.
- Test: preserve parent-panel versus inset boundaries, different scale interpretations and overlapping line styles.
- Rubric: main/inset scale metadata, panel labels, series semantics, correct solid/dashed distinction, and no mistaking simulated curves for observations or approximation curves. Quantitative point-error evaluation needs independently annotated points and scale-aware tolerances; exact raw data are not guaranteed by the figure.

## Shared validation protocol

These are proposed **evaluation criteria**, not advertised performance already achieved.

1. Freeze each original PDF (hash, byte size, page count, source DOI, license, attribution, retrieval date and permissions). Map PDF viewer pages separately from printed article pages.
2. Create human-reviewed reference annotations: element IDs, page and bounding box, element category, captions, adjacent prose, table structure, equation transcription, chart axes/legend semantics and expected reading order.
3. Run the actual Reducto configuration and save the returned payload unedited. Record API/version/configuration, processing date, page count, measured timing and available warnings.
4. Keep the original output, human corrections and the adjudicated reference as **three separate artifacts**. Never silently turn a repaired answer into raw parser output.
5. Review element detection, crop completeness, reading order, caption association, table structure, cell content, mathematical fidelity and chart semantics independently. A single “accuracy” percentage is not a substitute for these dimensions.
6. Use failures as useful evidence: identify what needs review, whether a diagram was retained as an image, and whether numeric chart extraction was requested/supported. Do not hide an unsupported case behind a polished screenshot.

Suggested metrics:

| Element | Meaningful measurement | Avoid |
|---|---|---|
| Tables | Row/column/cell structure; exact-match or edit-distance content; merged-cell/header mapping; duplicated or missing rows across page boundaries | A visual resemblance score that ignores dropped cells |
| Equations | Rendered correctness plus token/structure equivalence checked by a knowledgeable reviewer; numbering and context association | LaTeX render success alone |
| Figures | Crop completeness, panel labels, caption match, page and coordinates, preserved labels/units | Calling a generic image summary complete extraction |
| Charts | Axis names/units/scale, series identities, panel/inset relationships, approximate points with calibrated uncertainty where actually extracted | Invented datapoints or false exactness |
| Chemicals | Image/bond/label preservation and mapping to schemes/captions; chemistry expert review for any structured chemistry step | Treating ordinary OCR text as a validated molecule |

For log axes, measure error in log space when appropriate and describe the tolerance explicitly. Distinguish magnitude fidelity from simply identifying that a plotted line rises. Select ground-truth points near crossings, small legends, multiple decades and boundary values; inspect unit prefixes and exponent signs. For uncertainty plots, avoid representing confidence regions as individual observations.

## Asset manifest and gallery behavior

The landing page can initially load metadata-only entries. Each entry should have:

- `id`, category, paper title, authors, year, publisher, DOI and source URL.
- `license_name`, `license_url`, `license_evidence_url`, attribution, any figure-credit restriction and rights-review status.
- Original PDF location, hash, page count, printed-page labels and PDF page targets.
- Figure/table/equation identifier and region coordinates, once verified.
- `status: "awaiting_input" | "awaiting_parse" | "ready" | "needs_review"`.
- Real Reducto raw-output artifact location and parse configuration/date, once produced.
- Human-reviewed reference location, review status, limitations and specific observed findings.
- Public/customer-provided classification, intended visibility, and separate permission status.

Use a side-by-side original-page/crop view and returned output. Provide separate tabs for rendered Markdown/table/equation view, actual JSON, and verified chart results if that feature was run. Show source provenance on every example. The right pane should say **“Output available after this document is uploaded and processed”** until the actual output exists. The user will upload documents later; sample metadata is not a substitute for the forthcoming assets.

Do not use a made-up “Wiley accuracy improvement,” invented baseline parser failure or invented timing to fill the page. A call-reported problem should introduce the test, while the actual comparison must depend on real uploaded input and real measured output.

## Excluded/permission-dependent alternative

A searched Wiley chemistry review, DOI **10.1002/ijch.202200057**, has a genuine continued table across pages 6–7 of [this university PDF](https://edoc.hu-berlin.de/bitstreams/3e2d6e4b-746f-43f3-948f-265515ea3d51/download). However, its first-page notice is **CC BY-NC-ND**, not CC BY. Do **not** automatically crop, adapt or publish it on a commercial sales landing page. The PRISMA2020 candidate above supplies a cleaner continued-table route. Merely finding a Wiley article on PMC, arXiv or an institutional repository does not resolve reuse rights.

