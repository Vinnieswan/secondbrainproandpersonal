# Keywords

The existing Reducto targeting reference supplies 52 profile keywords, described as derived from analysis of 1,391 users/customers. Preserve them as targeting inputs; these historical figures are not a forecast of current provider performance.

## Evidence scope

Use a provider keyword filter only when its documented scope and OR semantics support the intended query. Otherwise evaluate terms against accessible profile or current-role evidence after title-based discovery. Record matched terms, source URL, and field/excerpt. A generic keyword search hit is not proof that a term appears in a person's profile. Missing profile text means unknown evidence, not zero matches.

Headline/About/past-experience mentions do not establish current ownership. Check the current employer and title independently. For Data Platform and broad Software Engineering personas, apply the minimum evidence rules in `personas.md`; keep unavailable evidence in the review bench.

## All 52 keywords (the master list)

```
RAG, retrieval augmented generation, document extraction, PDF parsing, document AI, OCR, optical character recognition, intelligent document processing, IDP, unstructured data, document chunking, table extraction, Textract, LangChain, LlamaIndex, Tesseract, document intelligence, document embedding, PDF extraction, PDF processing, invoice processing, contract extraction, claims processing, document pipeline, document processing, semantic chunking, document understanding, content extraction, data extraction, PDF pipeline, document parsing, form extraction, VLM, vision language model, extraction pipeline, document retrieval, Unstructured, scanned documents, vector database, LLM pipeline, grounding, context window, multimodal, text extraction, structured data extraction, document digitization, document workflow, document ingestion, document automation, data ingestion, PDF workflow, information extraction
```

## Tier 1 — Highest signal (explicit document-LLM work)

These are the keywords that appeared most frequently in actual user profiles. If a contact has any of these, the signal is very strong.

- `OCR` (24 user occurrences)
- `document processing` (18)
- `RAG` / `RAG pipeline` (23 combined)
- `document workflow` (199 in evidence)
- `document ingestion` (37)
- `document automation` (26)

## Tier 2 — High signal (technical implementation)

Direct industry/practitioner terminology.

- `document extraction` (core verb)
- `PDF parsing` (specific pain point)
- `document intelligence` (industry term)
- `intelligent document processing` / `IDP` (enterprise term)
- `retrieval augmented generation` (spelled-out RAG)
- `optical character recognition` (spelled-out OCR)
- `vision language model` / `VLM` (cutting edge)
- `LangChain` / `LlamaIndex` (tool signals)
- `Textract` / `Tesseract` (competitor signals — explicit mentions of competing products)

## Tier 3 — Strong signal (architecture / pipeline framing)

Engineering language that signals someone is building a real system.

- `document pipeline`, `extraction pipeline`, `LLM pipeline`, `PDF workflow`
- `data ingestion`, `information extraction`
- `document embedding`, `semantic chunking`, `vector database` (RAG infrastructure)

## Tier 4 — Use-case signals (industry vertical)

These narrow to specific industries; useful when targeting verticals.

- `invoice processing` — fintech / accounts payable
- `contract extraction` — legal
- `claims processing` — insurance
- `scanned documents` — cross-industry
- `form extraction` — cross-industry

## Synonyms that DO NOT WORK

The historical targeting reference reports low occurrence for these terms. Prefer document terminology by default, but honor explicit user choices:

- `content parsing` (0 occurrences)
- `content processing` (0)
- `content intelligence` (0)
- `content analysis` (0)
- `file parsing` (1)
- `file extraction` (0)
- `file processing` (1)

Explain that broad content/file terms may add noise. Do not promise zero incremental matches. The master list already includes `content extraction`; do not treat it as a prohibited user addition.

## Recommended pairings

The persona reference (`personas.md`) lists which keyword bundle to pair with each persona. Default for most personas is **all 52**. Title-Only Sniper is the only persona that runs without keywords.

Use the master list by default where appropriate. Broader OR matching can increase both coverage and noise; record actual evidence and apply persona-specific qualification rules.

## Custom keywords

Users may add their own keywords beyond the 52. Accept these but:

1. Warn if the proposed keyword is a known dud (the "content" / "file" family above).
2. Append custom keywords by default; if the user requests a subset or replacement, honor it.
3. Note in the run summary which keywords were custom-added.

Example: *"Including your 3 custom keywords (`embedding model`, `document QA`, `RAG eval`) on top of the 52 default keywords."*
