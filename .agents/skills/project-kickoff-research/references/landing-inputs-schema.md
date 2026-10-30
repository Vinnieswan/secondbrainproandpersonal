# landing-inputs.json: the dossier-to-landing-page hand-off

Written by `/project-kickoff-research` (Step 7.5) beside `dossier.md`. Read first by `/reducto-landing-page`. One file per account. Worked example: `~/Documents/Reducto/Prospect-Research/bnp-paribas/landing-inputs.json`.

Every fact carries a `source` (URL, or a first-hand reference like "9/9 call, Jordan's recap email") and `private` (true when it came from a call, email or CRM rather than a public page). The landing page may use a private fact only after the seller says OK. A prospect telling us a number on a call is not consent to print it on a page that gets forwarded.

```json
{
  "company": "BNP Paribas",
  "slug": "bnp-paribas",
  "generated": "2026-10-20",
  "languages": ["en", "fr"],

  "hero_facts": [
    {"fact": "LLM@CIB serves 65,000+ CIB employees", "source": "https://...", "date": "2026-09-24", "private": false}
  ],

  "internal_names": [
    {"name": "Doc Factory", "what": "in-house IDP platform that outputs ALTO for LLM workflows", "source": "9/9 call", "private": true}
  ],

  "policy_quotes": [
    {"quote": "certain categories of data will not be stored in a public cloud environment", "speaker": "BNP Paribas / Google Cloud release", "source": "https://...", "date": "2026-09-24", "our_answer": "Full VPC or air-gapped on-prem deployment"}
  ],

  "proof_pages": [
    {"title": "2Q26 results presentation, CIB revenue chart", "url": "https://...", "page": 5, "doc_type": "results deck", "what_breaks": "chart dropped; the number only exists in the bars", "status": "candidate | rendered | used"}
  ],

  "benchmark": {
    "name": "r-1 vs Mistral OCR, public financial docs, blind judge",
    "url": "https://bnp-external.reducto.ai",
    "prospect_can_open": false,
    "date": "2026-09-17",
    "headline": [{"label": "Pages with at least one error", "ours": 117, "theirs": 194, "of": 445}],
    "losses": "33 pages, mostly low-DPI scans; fix status: ask SE",
    "private": true
  },

  "stack": {
    "today": ["Doc Factory (pre-LLM IDP, ALTO output)", "Mistral OCR", "LLM as a Service (own GPUs)"],
    "models": ["Mistral", "Gemini"],
    "consumers": ["LLM@CIB", "credit memo agents"],
    "where_reducto_sits": "between Doc Factory intake and the models; ALTO bridge keeps legacy readers working"
  },

  "readers": [
    {"role": "platform owner", "who": "Alexander Tarkin (LLM@CIB)", "cares_about": "answer quality on charts, latency"},
    {"role": "budget", "who": "Charles Holive (CIB Chief AI Officer)", "cares_about": "credit memo agents"},
    {"role": "security / architecture", "who": "Group IT (Marc Camus)", "cares_about": "deployment, data residency, model policy"}
  ],

  "use_cases": [
    {"name": "Doc Factory ingest", "status": "tested_public_docs | evaluated | strong_fit | available", "owner": "Martin Caupin", "private": true}
  ],

  "do_not_use": ["pricing", "close date", "competitor intel beyond what the prospect named", "the 33 losing pages as images"]
}
```

## Field rules

- **hero_facts**: the prospect's own numbers. The hero headline is always one of these, never a Reducto stat.
- **internal_names**: use their names on the page (Doc Factory, LLM@CIB), not Reducto's vocabulary.
- **policy_quotes**: verbatim, with the date. They feed the "Built for your review" section. `our_answer` must trace to docs.reducto.ai or the claims reference.
- **proof_pages**: their OWN public documents first. `status` moves from candidate to rendered once a crop exists in the landing folder's `img/` directory.
- **benchmark.losses**: required whenever `benchmark` exists. The page shows one honest line about where we lose.
- **benchmark.prospect_can_open**: say whether the prospect can actually log in. Reducto Access sites default to Reducto staff only. A page must not point at a site the reader can't open.
- **use_cases.status** maps to the landing page chips: `tested_public_docs` → "Tested on public docs", `evaluated` → "Evaluated", `strong_fit` → "Strong fit", `available` → "Available". The tense rules in the landing skill's claims.md apply.
- **do_not_use**: anything internal that must never reach a forwardable page.
- Leave arrays empty rather than padding them. An empty `proof_pages` tells the landing skill to fall back to the illustrative figure.

## KPI hypotheses

Role-based KPI guesses, proposed company alignment and inferred product benefits are internal sales analysis. Do not place them in hero_facts, customer quotes, benchmarks or verified proof. If retained in the handoff, keep them in a separate internal hypotheses section with inference labels, assumptions and validation questions; preserve all private and do_not_use restrictions.
