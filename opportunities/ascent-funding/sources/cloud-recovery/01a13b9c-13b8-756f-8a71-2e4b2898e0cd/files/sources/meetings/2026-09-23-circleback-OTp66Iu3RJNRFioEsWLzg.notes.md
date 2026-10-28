# Reducto<>Ascent Funding — meeting notes

Provider: Circleback. Meeting ID: `OTp66Iu3RJNRFioEsWLzg`. Meeting: 2026-09-23T19:30:26.016Z. Recovered: 2026-10-28T15:10:39Z.

These are AI-generated meeting notes, not a full transcript. See the separately archived full available provider transcript. Provider action statuses may be stale; the historical source register reconciles some handoffs against later email.

#### Overview
* Reducto demoed transcript, bank statement, and W-2 extraction pipelines built from docs Ascent sent over — Chris thinks it looks good and wants to move forward
* Transcripts are the internal business case hurdle at Ascent — there's been longstanding pushback that technology can't handle the variability, so getting transcripts right is the key to unlocking the broader deal
* Chris's path to a decision: InfoSec review (meeting already scheduled for **September 24th**), budget review, and a separate conversation with Garrett on testing scope
* Vinnie will draft success criteria (targeting **95%+** accuracy with exceptions routed to a human) for Chris to review
* Atlas wasn't fully demoed due to time — Chris and Garrett will cover it in their Monday conversation

#### How Ascent found Reducto
* Garrett met Reducto's team (Nikhil) at the AI4 conference in Las Vegas, spent about an hour hands-on with the product, and brought it back to the org
* Garrett passed the product evaluation to Chris, Ascent's VP of Operations, who owns underwriting and document flows

#### Document authenticity and fraud flags
* Chris wants the ability to flag potentially fraudulent or low-quality documents — e.g. screenshots vs. actual scans, off-brand fonts on social security cards
* Josh confirmed Reducto has handled similar cases before, like detecting hidden white text in documents
* Chris asked whether a predetermined list of bad-actor SSNs or known fraud signals could be fed into the system as rules — Josh said it's possible if the flags are predefined
* Ascent currently rejects phone screenshots of documents, though Chris acknowledged this is a policy they haven't updated to match current technology

#### Transcript extraction demo
* Vinnie walked through pipelines built on Ascent's sample docs, pulling school, academic level, major, credit hours by term, and GPA across transcripts from multiple universities
* The schema handled heterogeneous formats — including one transcript with no school name listed — without needing separate templates per institution
* Vinnie noted this wasn't a particularly complex schema to build, and that the same pipeline handles all transcript formats

#### Bank statement and W-2 extraction
* The bank statement pipeline extracted statement dates, name, address, beginning and ending balance, deposits (**$2,553.87**), and withdrawals (**$2,114.21**) from a Chase checking statement
* Chris wants deposit type broken out, not just the deposit total — the sample doc didn't include that detail, so it wasn't captured
* W-2 extraction is straightforward given the structured format — Chris and Garrett aren't concerned about W-2s or pay stubs

#### Document types in scope
* Basic income docs (pay stubs, bank statements, W-2s) are the largest volume — Ascent reviewed **24,000–30,000+** of these in the prior academic year, all manually
* Complex income docs include tax documents and 1099s
* Identity docs include passports, permanent residence documents, and driver's licenses — Chris thinks these will take more time to get comfortable with
* Transcripts are the smallest volume bucket but the biggest internal fight

#### Transcripts as the internal business case hurdle
* The core pushback internally is that no technology can reliably parse transcripts given how varied they are across institutions — this belief has blocked adoption before
* Chris and Garrett's view: if Reducto can demonstrate strong accuracy on a meaningful sample of transcripts, it removes the main objection and makes the broader adoption conversation much easier
* Garrett suggested sending the last **~1,000** transcripts Ascent processed to validate results at scale

#### Testing plan and success criteria
* Vinnie suggested narrowing the test to transcripts and identity documents rather than running **10** separate pipelines, to keep resource allocation manageable
* Vinnie will draft success criteria — his starting point is **95%+** accuracy with exceptions automatically routed to a human reviewer
* Chris's version of success: high accuracy, a clear exception-routing process so edge cases still go to a human, and a sampling process to validate the system over time
* Chris and Garrett will align separately on what additional testing they need before coming back to Reducto

#### Atlas underwriting workflow and InfoSec next steps
* Vinnie briefly showed Atlas using a commercial loan underwriting workflow — ingesting a packet of documents, classifying them, extracting key values, running underwriting calculations, and drafting a cited credit memo — as a preview of what a student loan version could look like
* Chris ran out of time before the full demo; he and Garrett will cover Atlas in their Monday conversation
* Chris has already submitted Reducto through Ascent's InfoSec process and has a meeting on **September 24th** — he expects an update shortly after
* After InfoSec clears, Chris will do a quick budget review to confirm what spend he's reallocating to bring Reducto in

## Returned attendees

- Vinnie Vaswani <vinnie@reducto.ai>
- Josh Rosenblum <josh.rosenblum@reducto.ai>
- Garrett Galley <ggalley@ascentfunding.com>
- Landon Anderton <landerton@ascentfunding.com>
- Chris Boynton <chris.boynton@ascentfunding.com>
- Reducto

## Returned action items (provider snapshot)

- 28052257: Connect with Garrett on Monday to align on testing plan — PENDING. Align on what additional transcript testing is needed to build the internal business case before re-engaging Reducto.
- 28052258: Push InfoSec review forward and update Vinnie on outcome — PENDING. Has an InfoSec meeting on Thursday (Sep 24) and will update Vinnie after.
- 28052259: Share transcript pipeline access with Ascent team — PENDING. Give Chris and Garrett access to the transcript pipelines built from the sample documents so they can run additional tests.
- 28052260: Draft success criteria doc for Ascent transcript testing — PENDING. Draft what 95%+ accuracy and exception routing would look like for Ascent's transcript use case, as a starting point for Chris to react to.
