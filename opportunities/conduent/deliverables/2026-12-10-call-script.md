# Conduent call script (Dec 10, 2026)

**Status: warm-ish cold.** No Conduent replies, meetings or opportunity yet. On Dec 7 you sent step-1 emails ("question on Conduent documents") to Vincent Olmo, Susan Dockett, Alex Hawkins, Santhosh Panchapakesan Subramanian and Tarun Khatri. Narayanan Sundaresan, Sarra Kell and Jesse Martinez have seen the Atlas ABM ads (Influ2). *(Gmail Sent, SFDC Tasks)*

**Notes: who to skip.**
- **Jitender Bhatia:** he's in James Gashi's sequence. Check with James first.
- **Gopal V and Ranjita Bhowal:** excluded in the repo.
- **Courtney Cosgrove:** marked "Not Interested" on Nov 11 and asked not to be called on his personal number.
- **Ericka Browne and Jim Madole:** in your event sequence, so don't double up.

*(Repo CURRENT.md, Dec 8 ABM research, SFDC)*

---

## 1. Opener (ask permission)
**If they got your Dec 7 email:** "Hi [Name], it's Vinnie Vaswani from Reducto. I sent you a note on Monday about the documents your team handles. Do you have 30 seconds for me to tell you why I'm calling, and then you can tell me if it's worth a longer chat?"

**If they didn't:** "Hi [Name], Vinnie Vaswani from Reducto. This is a cold call, so I'll be quick. Can I take 30 seconds to tell you why I'm calling, and you tell me if it's relevant?"

## 2. Why them (homework)
"I did some homework on Conduent. Three things stood out:
- At Investor Day in September, George Wehbe showed GenAI automating about 60% of roughly 1.2 million EOBs a year, and said the same capability will be reused for purchase orders, property damage forms and mortgage documents.
- On the Q3 call, Conduent announced an enterprise AI Center of Excellence, and scaling unstructured document processing was one of the first targets.
- Harsha talked about 14 billion claims and documents processed, and called handwriting recognition key in claims and in bank documents."

*(Investor Day transcript Sept 30, 2026 (partial); Q3 2026 call, via repo research/2026-12-08-atlas-abm.md)*

## 3. The gap
"Here's what we usually see after a win like the EOB one. The first 60% are the clean, predictable layouts. The other 40% is where people still read and re-key: scans, faxes, handwriting, tables that span pages, and a new client layout every time. Then each new document family, like POs, property damage forms or mortgage packets, turns into another build. And with margins and cash under pressure, every manual touch on a per-transaction contract comes straight out of margin."

*(The 60/1.2M figures and the reuse plan come from Investor Day. The 40% residual is our hypothesis, so ask, don't assert.)*

## 4. What Reducto is
"Reducto is a document intelligence platform. Your business runs on documents: EOBs, claims and attachments, eligibility and verification paperwork, purchase orders, contracts and invoices. Most of what matters in them is stuck in PDFs, scans and spreadsheets that people still read and re-key. We take those documents, however messy, and turn them into accurate, structured data your teams and systems can act on, whether that's adjudicating claims faster, verifying eligibility sooner or getting invoices out the door. Every answer links back to the exact spot in the document it came from, so your people can trust it.

We sit underneath your stack. You keep what you've built, whether that's your EOB GenAI, ADS, FastCap or Conni. We make the next document family a configuration job instead of a rebuild, and that becomes something you can build into your own client offerings."

## 5. Question
"When a new client or a new document type comes in, how long does it take your team to get it automated, and which documents still end up with a person reading them line by line?"

Follow-ups: "Is that the AI CoE's call, or does each business unit build its own?" and "What are you using for the EOB work today?"

## 6. Close
"Here's an easy way to find out if we're any good. Pick 20 of your ugliest documents, like the EOBs that didn't automate, handwritten forms or a property damage packet, and we'll show you what comes out as clean, cited data. 30 minutes. Can we put that on the calendar for next week?"

## 7. Objections
**"We already built this ourselves (EOB GenAI, ADS)."**
"That's great, and it's why I called. We don't replace it. We sit underneath it for the hard 40% and for new document families, so your team isn't rebuilding for every layout. The 20-document test shows whether we add anything on top of what you have."

**"We have FastCap and Conni for this."**
"Those are workflow and orchestration layers. We're the reading layer that feeds them. Cleaner input means fewer exceptions downstream."

**"We're cutting costs right now, not buying."**
"That's exactly the point. You've publicly committed to $120 million in savings and roughly a 10% margin by 2028. On per-transaction work, automating the manual remainder is margin. Start with one document family and measure it." *(Q3 2026 release; Investor Day, ASCEND)*

**"The AI CoE owns this, not me."**
"Makes sense. Who on the CoE is choosing the shared document layer? Would you be open to pointing me to them, or joining a 30-minute session?"

**"Send me something."**
"Happy to. What document type should I tailor it to? And let's pencil in 20 minutes after you've read it."

---

## Persona variants

**Commercial president or ops leader (George Wehbe; also Bill Nicholson, Marco Mejía)**
- **Hook:** "Your Investor Day EOB example stuck with me: 60% of 1.2 million automated, with POs, property damage forms and mortgage documents next."
- **Pain:** Commercial revenue fell 16% in Q3 after Conduent lost its largest client, so cost to serve and client retention both matter. *(Q3 2026 call)*
- **Question:** "Across the Commercial portfolio, which client processes still need the most people reading and keying documents?"
- **For Bill (Health Solutions Plus):** "How many claims and attachments still need a person to read them before HSP can adjudicate?" Mention that the HHS claims-attachment standard has a May 2028 compliance date.
- **Close:** a test on the 40% of EOBs that's still manual.

**Government Solutions (Anna Sever; also Shanker Balakrishnan, Chris Malley)**
- **Hook:** "Your November piece made a sharp point: Y2K had a finish line, but January 1, 2027 is the start of a new operating reality for Medicaid." *(SFDC Dynamic Hook)*
- **Pain:** the AI CoE named benefits fraud across the program life cycle as a target. Verification runs on documents caseworkers read by hand, like pay stubs, identity documents and exemption proof.
- **Question:** "As the guidance keeps changing, how much of the new verification will rest on documents someone has to read?"
- **Value:** caseworkers review only flagged items, and every field is cited back to the page. Government runs at about a 28% margin, so protect it. *(Q3 2026)*
- **Close:** 20 redacted verification packets.

**Head of AI or technology (Narayanan Sundaresan, CITO; also Saurabh Prabhat, Vincent Olmo, Nitin Jain)**
- **Hook:** "Congrats on the CITO role. Q3 paired your appointment with a new AI Center of Excellence."
- **Pain:** "How many teams across Conduent are building their own way to read documents for AI right now?" *(SFDC Persona Pain)*
- **Pitch:** "One governed parsing and extraction layer for the CoE, with an API, field-level citations and confidence scores. Agents and your EOB pipeline work from clean data, and each new family is a schema, not a project."
- **For Vincent:** "Where does recognition still fall short today: handwriting, faxes, checkboxes, or tables that span pages?"
- **Close:** a technical bake-off on your worst set, with field-level accuracy compared against your current stack.

---
*Sources: repo opportunities/conduent/ (CURRENT.md, research/2026-12-08-atlas-abm.md, executive brief); Salesforce Conduent account 001fn00000ee4E7AAI (contacts, persona fields, tasks; read Dec 10, 2026); Gmail Sent, Dec 7 step-1 emails, with no Conduent replies found.*
