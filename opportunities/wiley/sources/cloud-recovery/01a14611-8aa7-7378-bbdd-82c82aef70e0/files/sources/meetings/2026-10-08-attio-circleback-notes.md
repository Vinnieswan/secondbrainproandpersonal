# Wiley <> Reducto — recovered meeting notes (NOT a full transcript)

- Provider: Attio note, generated from Circleback.
- Note ID: 14a65ccb-1de1-4376-a673-5bf759c99dc3.
- Parent company: b81c9a15-7318-459d-9071-2b31acce994b.
- Event: 2026-10-08.
- Note created: 2026-10-08T18:48:52.507Z.
- Original retrieval: this chat on 2026-10-16 via attio.get-note-body.
- Recovery: 2026-10-28 from source text visible in this conversation; no original local file.
- Coverage: complete note body returned to this chat, below. This is generated notes, not a verbatim meeting transcript.
- Provenance caveats: original note misidentifies Sathindu as “Sahila” and contains superseded October 15 scheduling. Preserve those original words as evidence; the later email names Sathindu and confirms October 16 discussion. Confidence 1.0 is a seller demo display, not independently measured accuracy. Initial corpus units are unresolved.

---

[View full meeting in Circleback](https://circleback.ai/meetings/jPTjv7CArnwu28coGUARf)
### Overview
- Wiley is actively trying to improve document parsing accuracy — specifically for tables spanning multiple pages, equations, and chemical compounds — to feed internal and external AI agents
- Their in-house solution handles most docs but certain document categories (equation-heavy, chemical compound docs) are being held back entirely because the output quality is too poor to ingest
- Vinnie demoed Reducto's parsing on the Transformer paper and a physics textbook, with Sahila noting tables looked good and parse confidence on equations came back at **1.0**
- Next step: Sahila checks which docs she can share (open access or under NDA), Vinnie builds pipelines, and they reconvene **Thursday, October 15th at 4:00 PM EST** to review outputs and talk pricing
- Rough pricing baseline: parsing is **$0.01/page**, with batch discounts available — Sahila wants a cost-benefit estimate before proceeding
### Wiley's doc processing use case
- Wiley processes research papers and proprietary document types at scale to power both internal agentic applications and B2B content licensing to enterprise clients
- Sahila's primary interest areas for the call were pricing, accuracy benchmarks, API latency, and per-page or per-document cost — all in the context of millions of documents
- Accuracy is the top priority, specifically for tables, equations, and chemical compound representations, with cost and latency secondary
### Current in-house solution and gaps
- Wiley has a built-in parsing pipeline that handles the majority of documents, but specific categories — multi-page tables, equation-heavy docs, and chemical compound representations — fall short
- Certain document categories are being actively held back from ingestion because the in-house solution can't produce acceptable output for them
- Sahila has tried vision language models and tools like DocLing alongside the in-house solution, but none fully resolve the edge cases
### Downstream impact of parsing failures
- Bad parsing feeds directly into agents — both internal apps and content licensed to enterprise clients — producing incorrect outputs for end users
- Sahila gave a concrete example: a researcher using Wiley's platform to gather facts on a chemical compound could get incorrect information if the source PDF was parsed poorly, eroding trust in the platform
- The held-back document categories mean Wiley's AI products aren't fully serving all potential use cases for customers yet
### Reducto parsing demo
- Vinnie demoed parsing on the Transformer paper at Sahila's request, focusing on equations and tables — Sahila noted tables looked good
- Parse confidence on a specific equation on page **4** came back at **1.0** (100%)
- Vinnie showed a multi-page table example with footers, explaining Reducto separates footers from table content — exactly the scenario Sahila flagged as a known failure mode in their current solution
- Reducto's approach decomposes documents into regions (tables, headers, figures, footers) and routes each to a dedicated model, now unified into one model for better accuracy and lower cost
### Document sharing and trial setup
- Sahila needs to check whether her edge-case documents are open access or require an NDA before sharing — Vinnie noted Reducto has zero data retention
- Vinnie suggested an NDA as an option if proprietary docs need to be shared
- Agreed approach: Sahila identifies shareable docs, Vinnie builds pipelines against them, they review outputs and discuss a formal trial at the follow-up meeting
### Pricing and volume estimates
- Parsing is **$0.01/page** at standard rates, with discounts for batch processing
- Sahila's rough volume estimate: an initial batch of **20–30 million** documents (e.g. a life sciences or health sciences collection could be **50–60 million** pages in one batch), then ongoing at roughly **1 million** documents per month averaging **10** pages each — about **10 million** pages/month or **120 million** pages/year at steady state
- Batch processing is acceptable for this use case, which qualifies for additional discounts
- Sahila wants a concrete pricing estimate before the next meeting to run a cost-benefit calculation
