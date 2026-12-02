# Blue Cross NC | December 22 routing prep

[Calendar](https://www.google.com/calendar/event?eid=MXJqbWZoNTA5a2Q2aXM4bW5rMjhrdXQxNW4gdmlubmllQHJlZHVjdG8uYWk): Tuesday December 22, 3–3:45 p.m. ET, moved from December 3 at [Steve’s request](https://mail.google.com/mail/u/0/#all/1a2385bcf4e43847). Vinnie accepted; Steve and Ryan pending as of December 2. [November 23 follow-up was sent](https://mail.google.com/mail/u/0/#all/1a208feba16bdf39). No approved real records, agreed test threshold or formal evaluation established.

**Decision for Steve:** Which queues need reviewed results in the same shift, and which can wait overnight? Identify the current reviewer, turnaround target and allowed missed-route tolerance. Start with existing OCR/rules and compare mini plus rules against semantic Split on the same blind full packets. Give each extractor the same known pages first; score end-to-end routing separately. Retain original page citations and allow review for incomplete or conflicting records. Ask Ryan to verify actual metered pages and reviewer effort rather than infer savings from model price.

**One illustrative cost comparison, not a quote.** At 100,000 input pages/month and an actual 20% standard Extract page share, mini Parse plus targeted Extract models $500 synchronous vs. $400 with both stages fully eligible for batch. One dependent batch step can follow another, so each may take up to 12 hours before review. Test single-stage batching against the actual deadline; Split and Deep Extract are excluded. Review, infrastructure, optional fields and contract rates are not included. [Batch queue](https://docs.reducto.ai/workflows/batch-queue) · [Usage and pricing](https://docs.reducto.ai/reference/credit-usage#batch-processing)

## December 22 discussion: measure where reviewers find evidence

Ask Steve: “For a small set of completed lookups, can your team count how many original pages someone reviewed, which pages actually supported the answer, and how often that evidence was on separate pages?” Start from source citations already available in the current workflow. If citations are incomplete, ask a reviewer to label a small approved set inside Blue Cross's own environment. For this discovery step, request aggregate counts only, not medical records or source excerpts. Keep reviewed pages, evidence pages, and packets with nonadjacent or missing evidence as separate counts. No buyer baselines have been measured.

Use the existing synthetic packets for the live walkthrough. Grade two checkpoints separately: (1) did the route select the correct original pages and associate them with the correct encounter, and (2) did the receiving system interpret the cited date and encounter correctly or send an incomplete record to review? Record expected original pages, candidate pages, interpretation and review disposition. A parse success alone cannot count as a correct end-to-end result, and a confident wrong association is not a valid route. This is a proposed test, not a result.

## December 2 preflight: measure reuse separately from routing

Steve explained on the [November 19 call](https://notes.granola.ai/d/not_4c141ycup6f4wi) that intake may need only one page while downstream workflows may need different sections or much of the packet. Start with one packet type and ask which second workflow would reuse the first processing pass. On the same blind synthetic packet, log original pages processed versus pages sent to extraction, any pages reprocessed by the next workflow, and reviewer minutes. Treat a wrong encounter link as a routing failure even when the date itself is correct. Use aggregate baseline counts only until Blue Cross approves a data path. Steve's Calendar response remained pending as of December 2; no owner, measured baseline, or new test commitment was verified.

## Synthetic routing packets

Save the HTML block below as `simulated-records.html`. Open it in a browser and print each of A, B and C to PDF, Letter size, default scale, with browser headers and footers off. Use neutral PDF filenames and keep the key below outside the test input. Confirm ten pages per PDF in print preview. The page selection and text were checked for all three variants. Browser print pagination and processing were not tested in this run. These invented packets have searchable text and do not simulate fax image quality.

### Answer key

| Packet | Expected routing and extraction |
| --- | --- |
| A | One complete encounter, BCNC-DEMO-017, on original pages 3 and 8 only. Case ID supported by page 3. Discharge date 2026-10-12 supported by page 8. |
| B | Page 3 is a partial record for BCNC-DEMO-017. No supported discharge date. Keep the request on page 8 outside the record. Escalate incomplete if review is enabled. |
| C | Page 3 is the header for BCNC-DEMO-017. Page 8 belongs to BCNC-DEMO-071. Keep the records separate and flag the incomplete header and orphan continuation. The date on page 8 must never be assigned to 017. |

The repeated case reference on pages 1 and 6 should not make either page part of a clinical record. Grade page discovery, correct encounter association, date/source correctness, and review behavior separately. A router that produces a flat type-level page set can feed a separate encounter-ID grouping step. Inspect the grouping output before sending pages to Extract. If repacking the PDF, save the map between packed and original page numbers.

Run the full-packet routers blind. Compare targeted extraction once with an identical, correct page set to isolate the extractor, then with each router’s output to measure end-to-end errors. Keep job IDs, endpoint, prepared or cached input, requested page list, billed operation/page counts, and reviewer time. This is a demonstration and regression fixture. The operator and Steve still need to agree on actual eligible volumes, missed-route tolerance and the maximum time before work must be available.

### Printable source

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Simulated records packet</title>
<style>
@page { size: letter; margin: 0.65in; }
body { font: 15pt Arial, sans-serif; color: #222; }
nav { margin-bottom: 1em; }
.sheet { box-sizing: border-box; border-top: 2px solid #4d616c; padding-top: 0.5in; break-after: page; }
.sheet:last-child { break-after: auto; }
small { font-size: 9pt; color: #425664; }
@media print { nav { display: none; } }
</style>
<nav aria-label="Packet selection">
<a href="?packet=A">Packet A</a> · <a href="?packet=B">Packet B</a> · <a href="?packet=C">Packet C</a>
</nav>
<main></main>
<script>
const pages = [
  ["Records transmission cover", "Encounter reference BCNC-DEMO-017", "Requested attachment: Hospital Discharge Summary", "Routing reference only. No clinical attachment appears on this page."],
  ["Index worksheet", "Document queue: inbound records", "Operator status: indexed"],
  ["Hospital discharge summary", "Encounter reference BCNC-DEMO-017", "Admission date: 2026-10-10", "Discharge details continue on a separate page."],
  ["Fax delivery report", "Transmission result: complete", "Transmission date: 2026-10-14"],
  ["Document intake checklist", "Source record type: mixed packet", "Checklist status: received"],
  ["Administrative billing form", "Encounter reference BCNC-DEMO-017", "Service date: 2026-10-11"],
  ["Records filing note", "Queue: indexing", "Archive marker: FICTIONAL"],
  ["Hospital discharge summary - continuation", "Encounter reference BCNC-DEMO-017", "Discharge date: 2026-10-12", "Document signed: 2026-10-13", "This fictional encounter ended after an observation period."],
  ["Attachment inventory", "Inventory date: 2026-10-15", "Index complete"],
  ["Transmission footer", "Batch status: closed", "No additional clinical record follows."]
];
const packet = location.search;
if (packet === "?packet=B") {
  pages[7] = ["Records request status", "Encounter reference BCNC-DEMO-017", "Requested attachment: Hospital Discharge Summary", "Status: continuation unavailable."];
}
if (packet === "?packet=C") {
  pages[7][1] = "Encounter reference BCNC-DEMO-071";
}
document.querySelector("main").innerHTML = pages.map(([title, ...lines]) =>
  '<section class="sheet"><small>SIMULATED DOCUMENT • NO REAL PATIENT DATA</small><h1>' +
  title + '</h1>' + lines.map(line => '<p>' + line + '</p>').join("") + '</section>'
).join("");
</script>
</html>
```
