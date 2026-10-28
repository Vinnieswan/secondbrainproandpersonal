# H&R Block — Bob Crawford | June 25, 2026

---

## Call Recap

**Meeting:** reducto <> H&R Block connect
**Date:** June 25, 2026, 3:00 PM EDT
**Attendees:** Vinnie Vaswani, Adit Abraham, Annabeth (Reducto) | Bob Crawford (H&R Block, Engineering Manager — Document Extraction)

### Who is Bob
Bob is an engineering manager at H&R Block who owns the document extraction team. He had no prior context on Reducto — the previous conversation from late last year was with product/research folks, and Bob only got a brief introduction. He came into this call fresh.

### Current Stack
- **Azure Document Intelligence** (primary) + **Azure Content Understanding** (secondary)
- H&R Block co-developed these models directly with Microsoft's product team — they provided the training documents, Microsoft built the models. Deep, multi-year relationship with a favorable pricing arrangement.
- Average extraction time this tax season: **~9 seconds**. Content Understanding occasionally hits 25–30s and feels less predictable.
- System is stateless — no cross-document context, designed originally to assist with manual data entry.

### Volume & Document Types
- **W-2s** — solved, high volume, bread and butter
- **1099s** — high volume, fairly structured despite issuer formatting inconsistencies
- **1098s** — present, relatively structured
- **K-1s** — lower volume, more complex
- **Brokerage statements** — the hard problem; multiple 1099 types in one document, inconsistent formats (often farmed to third-party printers)
- Pay stubs / bank statements — used only as supplemental evidence by tax pros, not commonly processed today

### Pain Points & Priorities
1. **Accuracy** on the long tail of documents (especially brokerage statements / multi-form PDFs) — #1 priority
2. **Latency** — DIY platform needs sub-30s (ideally ~9s); Assisted/tax-pro channel is async, so minutes are acceptable
3. **Cost** — DIY margins are thin; token costs must be managed carefully
4. **Cross-document reconciliation** — current system is fully stateless; no document-to-document validation today

### "Dream State"
Bob articulated this clearly: upload all documents, auto-generate a **first-draft tax return**, have the tax pro review/correct rather than do manual entry. Lets tax pros spend time consulting, not data entering. Not built yet primarily because of the long-tail complexity and assembling all necessary client data — not purely a prioritization gap.

### Product Demo
Vinnie demoed Reducto's layout model on a 1099 brokerage statement — schema extraction, table handling, citation back to source. Bob acknowledged the output concept is similar to what they see today; the proof will be in a side-by-side accuracy comparison on their actual documents.

Adit demoed the workflow builder — multi-document aggregation, conditional logic, validation/formula support, webhook delivery. Bob's reaction was positive, especially on the workflow layer, calling it "really interesting."

### Key Context
- NDA is already executed
- Bob was NOT given platform access yet
- Bob is out all of **next week** (company holiday)

---

## Follow-Up Email

**To:** bob.crawford@hrblock.com
**From:** vinnie@reducto.ai
**Subject:** Reducto <> H&R Block — July 16 Follow-Up + Platform Access

Hi Bob,

Really enjoyed the conversation today — thanks for taking the time even from the stairwell.

A few things to follow up on:

**1. Calendar invite for July 16**
Adit will send you a hold for the 16th. Looking forward to going deeper on the workflow layer and the multi-document reconciliation use case you described.

**2. Platform access**
We'd like to get you set up in Reducto ahead of that call so you can start running your own documents through — specifically the brokerage statements and any 1099 variants that give you trouble today. There's no charge for the POC; our goal is for you to see the accuracy delta on your actual documents before we have any commercial conversation.

Can you share a few sample documents (even anonymized or synthetic) that represent your hard cases? That'll let us configure a schema that's tuned to your extraction targets before the 16th.

**3. What we'll cover on the 16th**
- Side-by-side accuracy comparison on your documents vs. your current Azure stack
- Multi-document reconciliation demo scoped to your use case (cross-validating W-2 + 1099 + brokerage statement)
- Walk through the workflow builder in the context of the DIY pre-load and assisted/async flows you described

Enjoy the week off — we'll be in touch when you're back.

Best,
Vinnie

---

## Call Critique

### What Went Well

**Discovery quality was strong.** The team surfaced Bob's full stack (Azure DI + Content Understanding, co-built with Microsoft), his document volume hierarchy, his latency constraints by product line (DIY vs. assisted), and his "dream state" (first-draft return) — all in the first 15 minutes. The question "what does pretty well actually mean to you?" was a great move.

**Adit's positioning was crisp.** Framing Reducto as the layer that handles every interaction a language model has with a document — not just extraction — opened the door to the workflow discussion. The Basis and Plante Moran references added credibility without name-dropping for its own sake.

**Demo was relevant.** Using a brokerage 1099 for the live demo was the right choice given what Bob surfaced about that being his hardest document type.

### What Could Have Been Better

**Bob's context should have been confirmed earlier.** The team assumed prior engagement and started with "as you know, the dialogue was going on late last year." Bob immediately corrected this — he had zero context. A quick pre-call check or opening qualification question would have avoided the awkward reset.

**Not enough time for the demo.** The discovery + positioning portion ran ~40 minutes, leaving only 8 minutes for the product. The demo was cut short ("I know we burned through that in five minutes") and the workflow demo was rushed. For a technical buyer like Bob, the product IS the pitch — this was a missed opportunity.

**The Microsoft relationship wasn't handled strategically.** When Bob revealed they co-built models with Microsoft's product team and have a favorable pricing arrangement, the conversation moved on without adequately addressing the switching cost/inertia that creates. The question of "what would make you consider swapping out or augmenting Azure here?" was never asked.

**No specific success metric established.** Bob mentioned accuracy is the top priority but no baseline was captured. What is their current accuracy rate on brokerage statements? What would "good" look like? Without this, the POC will lack a clear win condition.

**Multi-doc reconciliation wasn't demo'd.** Adit mentioned it and briefly showed the workflow builder, but the actual cross-document use case Bob described (their "dream state") was never concretely shown. This is the most compelling hook and it was left on the table.

---

## MEDDPICC

| Element | Status | Detail |
|---|---|---|
| **M — Metrics** | 🟡 Partial | Current avg extraction: ~9s. DIY hard cap: ~30s. Accuracy is top priority but no current baseline % captured. Cost is a factor (thin DIY margins). **Gap: need to establish current accuracy rate on brokerage statements and define what "better" means quantitatively.** |
| **E — Economic Buyer** | 🔴 Unknown | Bob is an engineering manager who owns the extraction team. It's unclear who controls budget for a new vendor or POC-to-production decision. Product/research contacts from last year are also unknown stakeholders. **Need to map the org and understand who approves spend.** |
| **D — Decision Criteria** | 🟡 Partial | Accuracy on long-tail documents, latency (especially DIY <30s), cost control, multi-document reconciliation capability. **Not yet formalized — POC design should anchor these explicitly.** |
| **D — Decision Process** | 🔴 Unknown | No information on how H&R Block evaluates and procures new vendors. Given the Microsoft co-development relationship, internal inertia and a formal vendor process is likely. **Need to ask on the 7/16 call.** |
| **P — Paper Process** | 🟡 Partial | NDA is signed. No visibility into procurement, legal, or security review timelines. Tax season timing will likely drive urgency (January deadline). **Need to surface this.** |
| **I — Identify Pain** | 🟢 Strong | Pain is well-identified: (1) accuracy on long-tail/brokerage docs, (2) stateless system limiting cross-doc intelligence, (3) gap between current state and "dream state" of auto-drafted returns. Bob articulated this clearly and unprompted. |
| **C — Champion** | 🟡 Developing | Bob is engaged and technically curious. He runs the relevant team. But he came in with zero context and this was a first real conversation. Needs more qualification — does he have organizational influence to push this forward? |
| **C — Competition** | 🟡 Identified | Azure Doc Intelligence + Content Understanding is the incumbent with a co-developed, favorably priced arrangement. Microsoft relationship is a significant moat. No other vendors mentioned. Reducto needs to win on accuracy delta and multi-doc capability, not price. |
