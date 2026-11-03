# DHL call: screenshot-to-transcript map

All seven diagrams in the supplied Reducto parse are matched to the November 2 call. They tell three connected stories: separate DHL business divisions; the CEO/CIO/VP hierarchy Emon describes; and GPAM's relationship to operating functions such as Customs and Finance.

[Screen-linked full transcript](../transcripts/meetings/granola/2026-11-02-emtiaz-emon-screen-linked.md) · [Original transcript](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md) · [Original parse and image archive](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/README.md) · [Structured mapping](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/screenshot-transcript-map.json).

These are still screenshots, as you described. The map relates each captured state to surrounding speech and later explanations; it does not infer a continuous video or unseen intermediate actions. Emon's business descriptions remain attributed advice, not an official or independently verified DHL organization chart.

## Quick reference

| Parse page | Capture position in transcript | Relevant part of screenshot | Spoken explanation |
| --- | --- | --- | --- |
| [1](#page-1) | 22:02 | Separate business divisions | [20:21–20:45](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L645); [21:51–23:35](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L717); [23:38–24:27](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L787) |
| [2](#page-2) | 33:43 | Divisional and country CEOs; CIO being added | [32:52–33:42](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1133); [24:30–28:20](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L825) |
| [3](#page-3) | 33:53 | CIO and regional CIO hierarchy | [33:35–34:08](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1159) |
| [4](#page-4) | 34:13 | The VP is the decision point in Emon's explanation | [34:05–34:21](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1183) |
| [5](#page-5) | 37:23 | Finance is an example function within DGF | [36:36–37:14](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1283); [39:14–39:51](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1399) |
| [6](#page-6) | 37:33 | Customs Clearance is added beside Finance | [37:04–37:53](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1301); [39:14–41:20](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1399) |
| [7](#page-7) | 39:43 | GPAM supplies the operating functions | [39:14–40:34](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1399); [41:42–43:02](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1477) |

## How the clocks were aligned

The transcript's first timed passage is **2026-11-02 23:59:36.193 UTC**, or **6:59:36 PM EST**. Each screenshot's Granola capture timestamp is converted to a transcript position by subtracting that origin. For example, page 1 was captured at 00:21:37.792 UTC on November 3, which is **7:21:37 PM EST on November 2** and **22:01.599 into the transcript**, displayed here as 22:02.

The screenshot's own desktop clock reads 4:21 PM; it is preserved as on-screen evidence, not treated as Eastern time. The relative screenshot offsets in the meeting's attachment list start at the first screenshot rather than transcript zero. Capture positions are rounded to the nearest second; the linked speech spans provide context rather than word-level synchronization.

## The diagrams together

**Division sketch, page 1.** This reproduces the relationships drawn in that frame; its simplified corporate structure and legal explanations are Emon's account.

```mermaid
flowchart TB
  DPDHL["DPDHL, as drawn"] --> DHL["DHL"]
  DHL --> DGF["Global Forwarding"]
  DHL --> DSC["Supply Chain"]
  DHL --> FREIGHT["DHL Freight"]
```

**Management layers, pages 2–4 plus the supplemental frame.** This normalizes the in-progress labels using the speech and the later Directors label. The separately drawn India CEO is a country/division example, not the same person as the center CEO.

```mermaid
flowchart TB
  CEO["CEO"] --> CIO["CIO"] --> RCIO["Regional CIOs"] --> VP["VPs"] --> DIR["Directors"]
  INDIA["India DHL Global Forwarding"] --> ICEO["Its country/division CEO"]
```

**Functions inside DGF, pages 5–7.** Lines below mean association in Emon's sketch, not a document workflow or verified reporting/procurement authority. The drawing says GPAM; its official acronym expansion is not established.

```mermaid
flowchart LR
  GPAM["GPAM: application/software group"] --- DGF["Global Forwarding"]
  DGF --- CUSTOMS["Customs Clearance"]
  DGF --- FIN["Finance"]
  DGF --- OTHER["Other functions; Emon says about 10 total"]
```

The practical distinction comes from the speech: GPAM supplies technology, an operating VP needs the outcome, and country teams can still resist adoption. The detached GSC box in page 2 is a separate shared-services topic; no connector was drawn from that box to DHL in that frame.

## Page 1

**Separate business divisions — captured at transcript 22:02.**

![Page 1: Separate business divisions](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/page-01.png)

**Look here:** Center canvas: DPDHL at the top, DHL below it, then Global Forwarding at lower left, Supply Chain in the middle and DHL Freight at lower right.

**What the speech adds:** The three lower boxes distinguish business divisions. Emon explains that a Supply Chain relationship does not make Global Forwarding adopt a tool; treat the buying paths separately.

- [20:21–20:45](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L645) (surrounding explanation): Emon introduces DPDHL, Deutsche Post and the DHL commercial grouping.
- [21:51–23:35](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L717) (surrounding explanation): He identifies Supply Chain, Freight and Global Forwarding and explains separate adoption authority.
- [23:38–24:27](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L787) (surrounding explanation): He describes the Freight branch as the road/truck part of his sketch.

**Reading the screenshot correctly:**

- The original drawing spells Global Forwarding as GLOBAL FORWARDNG. The sketch is Emon's explanation, not an independently validated corporate/legal chart.
- GSC is not drawn in this page. Its shared-services role comes from later speech and the separate box visible in page 2.

Parse locator: page 1, block index 18 (zero-based), figure box `[16.0, 26.5, 56.4, 64.0]` in percent [left, top, width, height]. These coordinates locate the full parsed diagram region; the named subregions above are visual descriptions, not invented node-level boxes.

## Page 2

**Divisional and country CEOs; CIO being added — captured at transcript 33:43.**

![Page 2: Divisional and country CEOs; CIO being added](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/page-02.png)

**Look here:** Far-left detached DHL GSC box; center Global Forwarding -> CEO -> selected CIO field; lower-right India DHL Global Forwarding -> its own CEO.

**What the speech adds:** The right-hand India example explains a separate country/division CEO, while the center chain begins the technology hierarchy. The GSC box is a different topic from the CIO chain.

- [32:52–33:42](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1133) (surrounding explanation): Emon contrasts country/division CEOs, then introduces CIOs and regional CIOs.
- [24:30–28:20](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L825) (earlier explanation of the detached GSC box): The earlier explanation describes GSC as back-office/shared services and a separate selling route.

**Reading the screenshot correctly:**

- The parse renders the selected field as cid. It is an active text edit; page 3 and the spoken CIO reference resolve the intended label.
- The GSC box has no visible connector to DHL in this frame. Granola's automatic attachment description lists it as a branch, but the image and uploaded parse show it separately.
- Do not interpret the two CEO boxes as one shared executive or infer a named buyer.

Parse locator: page 2, block index 46 (zero-based), figure box `[15.0, 26.3, 66.5, 64.2]` in percent [left, top, width, height]. These coordinates locate the full parsed diagram region; the named subregions above are visual descriptions, not invented node-level boxes.

## Page 3

**CIO and regional CIO hierarchy — captured at transcript 33:53.**

![Page 3: CIO and regional CIO hierarchy](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/page-03.png)

**Look here:** Center-left chain Global Forwarding -> CEO -> CIO -> selected Regional CIOs; separate India/CEO example on the right.

**What the speech adds:** The selected Regional CIOs box completes the technology-management portion that was being typed in page 2. This also resolves the earlier cid reading to CIO.

- [33:35–34:08](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1159) (surrounding explanation): Emon introduces CIOs, regional CIOs, then moves to VPs and directors.

**Reading the screenshot correctly:**

- Emon's approximate count of CIOs is a spoken estimate, not a count established by the diagram.
- The page shows labels and connections, not verified reporting lines, names or signing authority.

Parse locator: page 3, block index 72 (zero-based), figure box `[15.2, 26.1, 67.6, 64.4]` in percent [left, top, width, height]. These coordinates locate the full parsed diagram region; the named subregions above are visual descriptions, not invented node-level boxes.

## Page 4

**The VP is the decision point in Emon's explanation — captured at transcript 34:13.**

![Page 4: The VP is the decision point in Emon's explanation](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/page-04.png)

**Look here:** Center-left vertical chain CIO -> Regional CIOs -> VPs; a second lower VPs box is selected. The India/CEO example remains to the right.

**What the speech adds:** When Emon refers to the person who calls the shots at 34:11-34:21, his next words identify the VP. This is the functional sponsor he recommends understanding, not a named person or a proven signatory.

- [34:05–34:21](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1183) (surrounding explanation): Emon names VPs and directors, then identifies the VP as the person driving the decision.

**Reading the screenshot correctly:**

- The repeated VPs label is a transient drawing state. A separately retrieved screenshot ten seconds later labels the lower box Directors, consistent with speech at 34:08.
- The normalized hierarchy is CEO -> CIO -> Regional CIOs -> VPs -> Directors; the duplicate selected box is not evidence for two VP ranks.

Parse locator: page 4, block index 98 (zero-based), figure box `[15.0, 26.5, 68.0, 63.0]` in percent [left, top, width, height]. These coordinates locate the full parsed diagram region; the named subregions above are visual descriptions, not invented node-level boxes.

**Supplemental confirmation, transcript 34:23:** the later image below shows Directors in the lower box. It was retrieved separately to check the interpretation and is not an eighth page of your parsed upload.

![Supplemental frame: Directors below VPs](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/hierarchy-directors-confirmation.png)

## Page 5

**Finance is an example function within DGF — captured at transcript 37:23.**

![Page 5: Finance is an example function within DGF](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/page-05.png)

**Look here:** Selected Global Forwarding box near the center, connected downward to Finance. DHL Freight is separately visible above-left with its parent off-canvas.

**What the speech adds:** The conversation shifts from management layers to functions inside Global Forwarding. Finance is the first function drawn; it is not an assertion that Finance is this opportunity's buyer.

- [36:36–37:14](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1283) (surrounding explanation): Emon corrects the iCAP/GSC confusion and starts explaining DGF functions using Finance as an example.
- [39:14–39:51](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1399) (later explanation): He later returns to Finance, GPAM and Customs Clearance to explain the functional/application distinction.

**Reading the screenshot correctly:**

- The nearby DHL Freight box is retained from another part of the larger canvas; there is no visible Finance-to-Freight or DGF-to-Freight edge.
- Emon's subsequent spending/investment anecdotes do not establish an approved budget.
- The preceding iCAP clarification places that tool in DGF, not GSC; iCAP is not a label drawn in this page.

Parse locator: page 5, block index 123 (zero-based), figure box `[15.0, 26.5, 68.8, 64.0]` in percent [left, top, width, height]. These coordinates locate the full parsed diagram region; the named subregions above are visual descriptions, not invented node-level boxes.

## Page 6

**Customs Clearance is added beside Finance — captured at transcript 37:33.**

![Page 6: Customs Clearance is added beside Finance](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/page-06.png)

**Look here:** Global Forwarding in the center; Customs Clearance to its right; Finance below. DHL Freight is a separate leftover box above-left.

**What the speech adds:** Customs Clearance becomes another business function in the same DGF sketch. The later dialogue gives its operating VP a demand/decision role and distinguishes that role from the technical application team.

- [37:04–37:53](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1301) (capture context): Emon introduces functions inside Global Forwarding while the drawing is expanded.
- [39:14–41:20](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1399) (later explanation): He identifies Customs as an operating function and explains why its VP can drive demand for technology.

**Reading the screenshot correctly:**

- Capture time is 37:33, while the detailed Customs/GPAM explanation occurs later at 39:14-41:20. Do not attribute the later words to the capture second.
- The arrows associate functions in a sketch; this is not a document-processing pipeline or a proven procurement sequence.

Parse locator: page 6, block index 147 (zero-based), figure box `[15.0, 26.0, 63.0, 63.5]` in percent [left, top, width, height]. These coordinates locate the full parsed diagram region; the named subregions above are visual descriptions, not invented node-level boxes.

## Page 7

**GPAM supplies the operating functions — captured at transcript 39:43.**

![Page 7: GPAM supplies the operating functions](../sources/meetings/screenshots/2026-11-02-emtiaz-emon/page-07.png)

**Look here:** Global Forwarding in the center; GPAM on the left; Customs Clearance on the right; Finance below; a selected 10 different placeholder above. DHL Freight remains separate above-left.

**What the speech adds:** The left box is the application/software group Emon says serves the operating functions on the right and below. The core buying question is how that technology group and the business VP participate together.

- [39:14–40:34](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1399) (surrounding explanation): Emon identifies GPAM as the software/application team serving Finance, Customs and other functions; the Customs VP asks that group for tools.
- [41:42–43:02](../transcripts/meetings/granola/2026-11-02-emtiaz-emon.md?plain=1#L1477) (later buying/adoption explanation): He says GPAM would buy/supply a tool, an operating VP would promote it to country teams, and local systems can still create resistance.

**Reading the screenshot correctly:**

- 10 different is shorthand for Emon's approximate number of functions, not a department name, ten legal entities or an enumerated organization.
- The screenshot's Customs Clearance label does not itself say VP; the operating VP role comes from speech.
- GPAM's acronym expansion remains tentative in the transcript. The visible label verifies GPAM, not its full official name.
- DGF's described route does not establish the same route or budget for DSC.

Parse locator: page 7, block index 171 (zero-based), figure box `[15.0, 26.3, 68.5, 64.2]` in percent [left, top, width, height]. These coordinates locate the full parsed diagram region; the named subregions above are visual descriptions, not invented node-level boxes.

## What this adds to the opportunity context

- Keep **DGF, DSC and GSC distinct**. The diagrams help explain Emon's separate sales routes; they do not transfer approvals or budgets.
- For DGF, distinguish **the technology/application group, the operating VP and the country adopter** when qualifying the buying process. That route is described in the 39:14–43:02 dialogue, rather than proven by arrow direction alone.
- The figures do **not** establish a named economic buyer, a signed agreement, budget, exact CIO/function counts, or a production rollout. They also do not show the later API/WMS or profile screens.

Source registry: S-DHL-20261103-EMON-DIAGRAMS. The user-supplied parse is archived byte-for-byte; original transcript text is preserved. The screen-linked copy adds clearly marked pointers between the original passages. Expiring image URLs and authentication query parameters are excluded from the archive.
