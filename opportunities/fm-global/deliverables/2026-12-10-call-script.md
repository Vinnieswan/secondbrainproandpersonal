# FM Global call script (Dec 10, 2026)

**Status: warm-ish cold.** No FM replies, meetings or opportunity yet. On Nov 18 your Nooks sequence ("question on FM documents") went to 44 FM contacts, including Jeremy Gallant, Christian Pope Campbell, Sunny Verma, Volker Brühl, Ryan Wilkes, Erik Owsik, Pentti Tofte, Tara Long, Toby Denbow and Laurel Rudnick. Only out-of-office auto-replies came back (Brenda Mora, Alexandra Cadario). Today you called Tyrone Diaz and Brenda Mora, and neither answered. *(SFDC Tasks, Gmail)*

**Notes: who to skip or coordinate on first.**
- **James Gashi's Insurance SDR '26 sequence:** Toby Denbow, Laurel Rudnick, Marty Semeraro, Andrew Bryson, Rojin Varghese and Suman Acharya. The research also lists Don Sanders, Chris O'Connor and Ke Ding there. James emailed Andrew on Dec 3 and called Marty today. Toby, Laurel and Marty got your email too, so agree with James who calls them.
- **James's Atlas PG Day sequence (emailed today):** David Johnson, Paulina Mandujano, Bryan Kalisch, James O'Brien, Thierry Masurel, Aysun Ceyhan, Andrey Robak, James Callahan, Tina Chapman, Stephen Konopelski, Rick Gillen, Christopher Majka and Lyndon Broad. Leave them to James.
- **Not interested:** Melissa Pierre (your call, Nov 11), and Brayden Whitney and Leon Steinfeld (James's calls, today).
- **Other:** Prabhat Tamrakar was marked "Wrong Person." Anne M. Ciresi was excluded as retired.

*(SFDC Tasks; repo CURRENT.md and research/2026-12-08-atlas-abm.md)*

---

## 1. Opener (ask permission)
**If they got your Nov 18 email:** "Hi [Name], it's Vinnie Vaswani from Reducto. I sent you a note a few weeks ago about the documents your team works through. Do you have 30 seconds for me to tell you why I'm calling, and then you can tell me if it's worth a longer chat?"

**If they didn't:** "Hi [Name], Vinnie Vaswani from Reducto. This is a cold call, so I'll be quick. Can I take 30 seconds to tell you why I'm calling, and you tell me if it's relevant?"

## 2. Why them (homework)
"I did some homework on FM. Three things stood out:
- In Jeremy Gallant's Claims Journal interview in February, he said fast-track claims under $150K went from about 180 days to about 90, and he sees no reason it can't be 60. He also talked about automating statutory filings and capturing data from documents, starting with OCR.
- Your submission agents pull 300-plus fields from spreadsheets, ACORD forms and scans for more than 130 underwriters in nine countries. The case study says the platform is now extending to claims and impairments.
- On claims, you're piloting GenAI on lease and contract reviews, with subrogation and forensic accounting next."

*(Claims Journal, Feb 2, 2026, and the FM claims podcast; Nimble Gravity case study, undated and vendor-reported; via repo research/2026-12-08-atlas-abm.md)*

## 3. The gap
"Here's what we usually see. Submission intake works because the formats are fairly known. Claims files are messier: estimates, invoices, proofs of loss, consultant and engineering reports, business-interruption workbooks and leases, often scanned or hundreds of pages long. OCR reads the text but loses the tables and the context, so someone still corrects it, re-keys it and files it. That's the time between 90 days and 60."

*(The 180, 90 and 60 figures are Gallant's. Whether OCR rework is the bottleneck is our hypothesis, so ask it as a question.)*

## 4. What Reducto is
"Reducto is a document intelligence platform. Your business runs on documents: submissions and location spreadsheets, engineering and loss-prevention reports, impairment notices, proofs of loss, repair estimates, invoices and leases. Most of what matters in them is stuck in PDFs, scans and spreadsheets that people still read and re-key. We take those documents, however messy, and turn them into accurate, structured data your teams and systems can act on, whether that's closing fast-track claims sooner, filing statutory documents without re-keying or giving underwriters clean location data. Every answer links back to the exact spot in the document it came from, so your people can trust it.

We sit underneath your stack. You keep what you've built, whether that's the submission agents on Azure or the engineering-standards assistant. We're the parsing layer that makes those agents work on the harder claims and impairment documents."

## 5. Question
"On a typical fast-track claim today, which documents still need a person to read, correct or re-key them before the file can move?"

Follow-ups: "Is the claims extension being built by the same team that built the submission agents?" and "What does the OCR step look like today, and where does it break?"

## 6. Close
"Here's an easy way to find out if we're any good. Pick 20 of your ugliest claim documents, like a scanned proof of loss, a messy estimate, a BI workbook or a long engineering report, and we'll show you what comes out as clean, cited data. 30 minutes. Can we put that on the calendar for next week?"

## 7. Objections
**"We build our own AI on Azure."**
"I know, and the submission agents are proof it works. We don't replace that. We're a component underneath it for the documents that are hardest to read, like scans, tables and long reports. The 20-document test shows whether we beat what you're using for that step today."

**"Our OCR already handles this."**
"OCR gets you text. It struggles with tables, handwriting and multi-page layouts, and it can't tell you where a number came from. We give structured fields with a link back to the page, so an adjuster confirms instead of re-keys."

**"Accuracy and governance are non-negotiable for us."**
"Agreed. That's why every value is cited to the exact spot in the source document. Reviewers can check any field in one click, and nothing gets taken on faith." *(FM's Microsoft story, May 2026: accuracy and governance)*

**"Claims AI is already planned through 2027."**
"Makes sense. Gallant said implementation runs into 2027. That's exactly when a proven parsing component saves build time. Is there one document type in that plan you'd want tested first?"

**"Send me something."**
"Happy to. Which document type should I tailor it to, claims or underwriting? And let's pencil in 20 minutes after you've read it."

---

## Persona variants

**Claims leadership (Jeremy Gallant; also Christian Pope Campbell, Sunny Verma, Volker Brühl, Erik Owsik)**
- **Hook:** "In your Claims Journal interview you described automating statutory filings, starting with OCR." *(SFDC Dynamic Hook)*
- **Pain:** "Where do filings and loss notices still need someone to correct or re-key what the OCR read?" *(SFDC Persona Pain)*
- **Value:** move fast-track from 90 days toward the 60-day goal, cut adjuster admin, and give claims finance clean figures from invoices and BI workbooks for forensic accounting and subrogation.
- **For Erik:** "How much of the handoff from adjusters is someone retyping figures from documents into a system?"
- **Close:** 20 documents from closed fast-track files.

**Head of AI or technology (Pentti Tofte, SVP Innovation, Analytics & AI; Tara Long, CIO; Jeevan Reddy P.; Toby Denbow only after coordinating with James)**
- **Hook:** "FM's submission agents are now being extended to claims and impairment."
- **Pain:** "Where do claims documents still need manual work before an agent can use them?" *(SFDC Persona Pain)*
- **Pitch:** "A parsing and extraction component your agents call, with strong table and spreadsheet fidelity, field-level citations and confidence scores. It complements the Nimble Gravity build instead of replacing it."
- **For Tara (portal):** "FM's client portal won a 2026 Business Insurance award. Where do uploaded documents still get read or re-keyed by hand?"
- **Close:** a technical bake-off on held-out claims and impairment documents, with field-level accuracy compared against the current pipeline.

**Underwriting and engineering (Laurel Rudnick, CUO, after coordinating with James; Christopher Dempsey, FM Intellium; Andrew Bryson is James's)**
- **Hook:** "In FM's 2026 predictions you wrote about AI that puts the right guidance in front of the person deciding." *(SFDC Dynamic Hook)*
- **Pain:** "How much time goes into assembling location details from submissions and engineering reports before an underwriter can act?"
- **Value:** clean data from submission spreadsheets, engineering reports and impairment notices feeds your risk models, so underwriters on fast-growing lines like FM Intellium data centers spend time deciding, not assembling.
- **Close:** 20 complex submissions or impairment notices.

---
*Sources: repo opportunities/fm-global/ (CURRENT.md, research/2026-12-08-atlas-abm.md); Salesforce FM account 001fn00000ee03FAAQ (contacts, persona fields, tasks; read Dec 10, 2026; no opportunities); Gmail (Nov 18 sends; FM inbound is auto-replies only); Granola (no FM customer meetings found).*
