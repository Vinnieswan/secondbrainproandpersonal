# Ascent Funding — opportunity context

Updated September 24, 2026. Owner: Vinnie Vaswani, Reducto. This project is dedicated to the Reducto opportunity with Ascent Funding (ascentfunding.com).

## Current assessment

Ascent is evaluating Reducto to reduce manual student-loan document review. The September 23 tailored demo was positively received. Chris Boynton, VP of Operations, said he was comfortable with the direction and identified InfoSec as his biggest immediate hurdle, followed by budget review. Garrett Galley, CTO, wants confidence in results at larger scale and a workable technical implementation. This is an active evaluation with buying intent; approval, production readiness and a purchase commitment are not yet established. [S1, S3]

The key sales insight: **transcripts are the proof point that unlocks the internal business case, while income documents represent most of the operational volume.** Chris and Garrett are trying to overcome longstanding internal skepticism that technology can handle transcript variation. A successful transcript test would strengthen the case for broader adoption; it would not itself validate accuracy on every other document type. [S1, S2]

Vinnie's September 18 forecast moved Ascent from Pipeline to **Q4 Best Case at $27,000**. This is an internal forecast, not an agreed contract value. No confirmed customer close date or signed order was found. [S7]

## People and buying process

| Person | Verified role / involvement | Opportunity significance |
|---|---|---|
| Chris Boynton — chris.boynton@ascentfunding.com | VP of Operations; leads underwriting and loan processing; manages document flows | Primary business sponsor and evaluation owner; driving InfoSec, budget review and business case. Final signing authority is unconfirmed. |
| Garrett Galley — ggalley@ascentfunding.com | CTO, self-identified on September 23 | Technical sponsor; discovered Reducto at AI4, tested it hands-on with Nikhil, brought it into Ascent; owns implementation discussion and broader testing. |
| Landon Anderton — landerton@ascentfunding.com | Evaluation participant; title not established in reviewed records | Raised image/background and fraud-signal questions; participated in pricing math. |
| Garry McMichael — gmcmichael@ascentfunding.com | Copied on the main email chain; title and decision role unconfirmed | Stakeholder to qualify; do not assume economic-buyer status. |
| Courtney Roth — croth@ascentfunding.com | Legal Assistant | Coordinated NDA review and signatures. |
| Vinnie Vaswani — vinnie@reducto.ai | Reducto Enterprise AE | Account owner; demo pipelines, access and success-criteria follow-up. |
| Josh Rosenblum — josh.rosenblum@reducto.ai | Reducto Solutions Engineer, self-identified September 23 | Technical validation, schemas, implementation and capability qualification. |

Chris requested a deck to build a recommendation for executive leadership on August 13. The identity of the final approver, procurement process and approval thresholds remain unknown. [S1, S4]

## Business need and operating environment

- Underwriters manually review the vast majority of documents. Only roughly 15–20% of applicants avoid document collection. Chris wants his team to stop manually inspecting thousands of documents.
- Estimated total volume: **40,000–50,000 documents/year**. Basic income documents are over half; September discussion put the prior academic year's manual income-document volume around **24,000–30,000+**. These are rough buyer estimates, not a measured page inventory.
- Work is highly seasonal. Chris said roughly **70% of work happens in August** in the August 12 transcript. Granola summarized July–August; use the direct transcript wording until reconfirmed.
- Current review often verifies only a minimum income threshold rather than capturing all useful fields, such as employer and actual income.
- Inputs are frequently phone photos or photos converted to PDFs. Format variability and image quality matter.
- Chris mentioned Plaid as an alternative route to income information, with pricing he did not find attractive. This was an alternative discussed, not proof of an incumbent parsing vendor or formal competitive bake-off.
- Existing loan origination logic varies by bank partner and dynamically generates tasks. Garrett initially preferred **API integration**. He described an S3-style landing location and Redshift external-table/data-warehouse destination. These were discussed architecture directions, not a validated implementation plan.
- Atlas remains a possible broader workflow option. A commercial-loan workflow was shown briefly September 23; a complete student-loan Atlas solution has not been demonstrated or selected. [S1–S3]

## Documents, fields and evaluation

| Area | Buyer need / observed demo | Remaining validation |
|---|---|---|
| Academic transcripts | School, major, GPA, credit hours; demo also covered academic level and credit hours by term across multiple university layouts, including a missing school name | Scale across heterogeneous schools and scan quality; resolve cumulative vs. term values and missing fields; define a scored evaluation set. |
| Basic income | Pay stubs, W-2s and bank statements; largest volume. Transcript, bank-statement and W-2 pipelines shown September 23 | Bank deposit **type**, not only totals; representative transaction-detail samples. Ascent supplied transcripts and a bank statement; it did not supply the W-2 used for the demo. |
| Complex income | Tax documents and 1099s | Required fields, page counts and scope not yet defined. |
| Identity / KYC | Driver's licenses, passports, permanent-residence documents; SSN integrity concerns | Fraud examples and acceptance rules; confidence in identity handling; decide whether identity belongs in first test. |
| Fraud / document quality | Screenshot versus photo, background/frame visibility, font anomalies, hidden text, predefined bad-actor rules | Discussed capabilities and prior examples are not a validated fraud-detection solution. No representative fraudulent sample set was established. |

Chris supplied the explicit transcript fields in his September 16 email. Vinnie's September 18 email questioned the limited bank-statement detail; September 23 clarified the need to distinguish deposit types. [S4, S5, S1]

**Success criteria discussed:** approximately **95%+ extraction accuracy**, exceptions routed to a human, ongoing sampling, and anomaly flags (Chris's example: a stated junior with 200 credit hours). Chris reacted positively to this direction, but there is no signed or fully defined acceptance plan. Field-level versus document-level accuracy, denominator, normalization, treatment of missing values, exception thresholds and acceptable review rate are still open. Do not confuse a confidence-score threshold with measured accuracy. [S1, S3]

Garrett floated testing roughly **1,000 historical transcripts**. This is a proposed scale, not a committed dataset: Chris said he needed to establish what they could share and align with Garrett. Vinnie suggested a bounded scope, potentially transcripts plus identity, rather than ten pipelines. Scope remains to be agreed. Granola's shorthand “8–10 out of 10” is not a formal acceptance threshold; preserve the more explicit 95% discussion and qualify it as a draft. [S1, S3]

## Commercial and security context

The August 12 discussion used **$25,000/year platform fee**, **$0.0175/credit**, one credit for parse and two for extract, associated with a Growth plan and zero data retention. Chris explicitly wanted zero data retention. These are historical opportunity-specific statements, not a current price sheet or finalized offer. [S2]

**Pricing correction:** Vinnie's August 14 email explicitly confirmed billing **per page**, not per document. Parse plus extract was described as three credits per page. Model usage as:

`parse-only pages × $0.0175 + parse-and-extract pages × 3 × $0.0175`

At the discussed rate, parse plus extract is $0.0525/page. The initial 30,000 parse-and-extract plus 20,000 parse-only discussion was framed as document counts. Treating each as one page would yield 110,000 credits, $1,925 usage and $26,925 with the platform fee, but **that is only a one-page assumption**, not a quote. Recalculate using actual page counts and endpoint mix. [S2, S4]

NDA email trail: Ascent sent a form August 24; Reducto proposed a Section 6.2 change August 27 to permit evaluation processing while retaining a restriction on model training/improvement; Courtney said updates were accepted and Ascent had signed September 2; Vinnie returned the signed NDA September 9. Treat the NDA step as completed based on the emails. The attachment's executed text and signatures were not separately inspected. [S4]

Chris had submitted InfoSec materials and reported an internal InfoSec meeting for **Thursday, September 24**. No outcome was found in the reviewed record. Budget review follows; Chris described deciding what he would not spend next year to bring Reducto in. This does not establish a funded 2026 purchase or a 2027 start date. [S1]

## Deal history

| Date | Event / change | Source |
|---|---|---|
| Before August 12 | Garrett encountered Reducto at AI4 in Las Vegas, spent about an hour hands-on and brought it to Ascent | S1 |
| August 12 | Discovery and product demo; manual underwriting, API preference, volumes, fraud questions and rough pricing | S2, S8 |
| August 13–14 | Chris requested executive-recommendation deck and page-pricing clarification; Vinnie sent “Reducto Slides.pdf” and confirmed per-page metering; NDA requested before working-document sharing | S4 |
| August 24–September 9 | NDA review, limited redline, Ascent signature, then Reducto signed return | S4 |
| September 9–10 | Chris asked about sandbox/next steps and began collecting sample documents | S4 |
| September 16 | Chris supplied transcript fields and sample documents; requested existing W-2/pay-stub example | S4, S5 |
| September 18 | September 23 demo scheduled; internal forecast changed to Q4 Best Case, $27k | S5–S7 |
| September 23 | Tailored demo; Chris comfortable; transcript business case, larger test, InfoSec and budget discussed | S1, S3, S6 |
| September 24 | Internal InfoSec meeting expected, per Chris; outcome unconfirmed | S1 |
| September 28 | Next Monday: Chris/Garrett internal discussion of testing and Atlas, inferred from September 23 conversation; not a confirmed calendar invite | S1, S3 |

Calendar searches found the August 12 and September 23 customer meetings. No future Ascent meeting appeared in the searched primary-calendar window through December 31, 2026. This does not prove that Ascent's internal meetings are absent. [S6, S8]

## Open actions and recommended next moves

| Action | Owner | Status as of September 24 |
|---|---|---|
| Share transcript pipeline access | Vinnie | Explicit September 23 action; no completion evidence found. |
| Draft and align evaluation success criteria | Vinnie + Josh; Chris reviews | Explicit action. Start from 95%+, exception routing and sampling; define measurement and test scope. |
| Confirm InfoSec outcome and remaining requirements | Chris; Vinnie follows up | Internal review expected September 24; outcome unknown. |
| Align on additional testing, permissible dataset and Atlas interest | Chris + Garrett | Planned internal Monday conversation; inferred September 28. |
| Validate budget, approval owner, procurement steps and timing | Chris + Vinnie | Budget review discussed; approver and purchasing timeline unconfirmed. |
| Recalculate commercial estimate using pages and endpoint mix | Vinnie + Ascent | Recommended follow-up; initial document-based estimate is insufficient. |
| Qualify document-authenticity requirements with examples and explicit rules | Josh + Vinnie + Ascent | August action partially revisited September 23; end-to-end capability not proven. |
| Consider a student-loan Atlas demo | Vinnie | Listed in Granola next steps; transcript shows an offer to build and a brief demo, not a clearly agreed delivery deadline. Keep secondary to scoped validation and InfoSec. |

The old Circleback actions to send the deck and obtain sample documents still show “PENDING,” but emails demonstrate both were completed (deck August 14; samples September 16). The table above reconciles actions against later evidence rather than copying stale task status. [S2, S4, S5]

Recommended next customer conversation: obtain the InfoSec result, agree what evidence is still required to approve the purchase, settle the transcript dataset and scoring plan, and confirm budget/approval timing. No message, invitation or external task update was sent during this context-building work.

## Coverage and remaining gaps

Reviewed two Circleback meetings with full notes and targeted transcript verification; both corresponding Granola notes via the desktop app; the complete 20-message “Follow Ups” thread and four-message “FW: Document Favor” thread; September 18 forecast; and primary Google Calendar searches for Ascent/name/domain. Gmail searches were unbounded by date and exhausted returned results. Calendar searches covered 2025–2026 by name and 2026 by domain.

Granola connector keyword search, natural-language query and meeting listing failed. Desktop-app retrieval recovered both relevant meetings, so Granola was included. See [source register](SOURCES.md) for links, retrieval details and limitations.

Still unknown: final approver/signatory, exact purchasing process and close date, approved budget, measured ROI/manual-review baseline, production start date, full technical/security requirements, current parsing incumbent, agreed evaluation dataset and scorecard, and post-September-23 completion of actions.
