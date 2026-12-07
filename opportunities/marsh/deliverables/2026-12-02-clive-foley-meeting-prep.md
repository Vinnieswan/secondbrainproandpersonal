# Clive Foley (Marsh McLennan Agency): meeting prep and talk track

Prepared December 2, 2026 for Vinnie Vaswani. Meeting date not found on the calendar or in email. Confirm the time and how it was booked.

**Meeting goal:** Clive should leave wanting a second, technical session. In that session his team and a Reducto engineer benchmark the "find the parts of the policy" step on 20–50 of his longest real policies. His current cost, time and accuracy are the baseline.

---

## 1. Who he is (one paragraph)

Clive Foley is **Director of AI Engineering at Marsh McLennan Agency (MMA)**, based in Ireland. His team builds MMA's in-house **coverage gap analysis platform**. That system reads a client's insurance policies and shows producers where coverage is missing. It went from beta to production around October 2026. He thinks like a systems engineer, not an AI enthusiast. In his view an LLM is only the "perception layer" (the part that reads the document). Everything after that is deterministic code built on a domain model of the policy. Today his biggest problem is the reading step. In his own words it is the platform's **largest cost in money and time**.

| Fact | Confidence | Source |
|---|---|---|
| Director of AI Engineering, MMA | Secondary (event listing); his own profile says only "Marsh" | [CDM event listing](https://th.linkedin.com/company/cdm-media), [profile](https://www.linkedin.com/in/clivefoley/) |
| Based in Ireland; 20+ years as a technology/product leader | Profile snippet (the full profile blocked automated fetches) | [profile](https://ie.linkedin.com/in/clivefoley) |
| MMA is building a team of 20+ engineers at Marsh's Ireland innovation center | MMA COO, Apr 2026 | [Insurance Business, Apr 15 2026](https://www.insurancebusinessmag.com/us/news/technology/marsh-mclennan-agency-tackles-fragmentation-with-data-platforms-and-targeted-ai-investment-571858.aspx) |
| Clive leads that Ireland team | **Inference only.** His location, title and MMA unit line up, but no source says it | — |
| Education (one snippet says TU Dublin) | Unverified; the snippet may describe a different person | — |

## 2. What he has said publicly (his LinkedIn posts, read Dec 2 2026; ages are relative)

| ~When | What he said | Why it matters |
|---|---|---|
| ~5 months ago | The platform is "more than an LLM wrapped around a PDF." The LLM is the perception layer. Clauses become nodes and endorsements become transformations, and deterministic algorithms compute the policy. | He respects people who understand architecture. **Never pitch "AI magic."** |
| ~3 months ago | LLMs are for when "the solution is unknown." His team builds a **domain-specific language for each carrier** that software runs deterministically, and humans validate what is learned. | Each new carrier format costs engineering effort. The reading step that feeds the DSL has to be precise and consistent. |
| ~2 months ago | Beta: they planned for policies of **up to 300 pages**, and **800-page policies** are arriving. "Coming soon: Quote Comparison." | Long, messy documents break his assumptions. Quote Comparison is next on his roadmap. |
| ~2 months ago | The workflow has **13 stages**. The long tail is stretching to **almost 10x the target time**. Next sprints aim to make it "boringly predictable." "Coming soon: Umbrella & Excess." | Tail latency and predictability are live problems. He is adding lines of business. |
| ~2 months ago | Production launch. Lessons: "knowing where not to use an LLM," model/test/evaluate extensively, and production "introduces you to reality." | He will want to see evals and benchmarks, not a slide deck. |
| ~1 month ago | Classification (finding the carrier, declarations, coverage forms and endorsements across hundreds of pages) is **"our largest cost both in terms of dollars and time."** They use an LLM for it today and are **testing "Jev-esque" models** (TypeSafe AI's System One) as a cheaper replacement. "The model is not the architecture… Models come and go." | **This is the opening.** He is actively shopping for a better classification layer and has already said the swap should be drop-in. |

Sources: [classification-cost post](https://www.linkedin.com/posts/clivefoley_one-of-the-most-expensive-parts-of-our-coverage-activity-7512794655621685248-Dugk), with the other posts visible on that page. People he credits: Patrick McElhinney and Duncan Healy, likely teammates (unverified).

## 3. Where he sits in Marsh

```
Marsh (MRSH, formerly Marsh McLennan) — ~95,000 colleagues, CEO John Doyle
├── Risk & Insurance Services
│   ├── Marsh Risk (global brokerage) — COO Puneet Satyawadi
│   │   └── Marsh McLennan Agency (MMA) — US middle market, ~2,800 producers
│   │         COO Luke Solomou · CIDO Carrie Lonze
│   │         └── AI Engineering (Ireland) — Clive Foley  ← coverage gap platform
│   └── Reinsurance (Guy Carpenter)
├── Consulting — Oliver Wyman, People & Investments (Mercer)
└── Business & Client Services (BCS) — Paul Beswick, CIO/COO
      shared services: client onboarding, data ingestion, document ingestion; LenAI
```

**The key line to remember:** in April 2026, MMA's COO named his top AI priorities as **coverage-gap analysis, quote comparison, contract review and data ingestion**. He measures them by **sales velocity and new business per producer**. Clive's shipped product is priority #1, and his next feature is priority #2. Clive is building the COO's agenda directly.

## 4. Company priorities Clive is measured against

| Marsh / MMA initiative | Evidence | How Clive's work feeds it |
|---|---|---|
| **AI-driven producer productivity and growth** (one of Doyle's AI pillars) | Q3 2026 call; Q1 2026: AI-assisted quoting and coverage analysis pilots raised **sales velocity 50%** | Coverage gap analysis gives producers cross-sell and new-business openings faster |
| **Soft pricing is squeezing organic growth** | Q3 global commercial rates **-5%**, property **-10%**; US/Canada underlying growth +4% | With prices falling, growth has to come from more new business per producer. That is what coverage gaps and quote comparison produce |
| **Thrive efficiency program: $600M savings by end of 2028** (raised from $400M), about $750M cost | Q3 2026 call | Lower cost per analysis and less manual policy review |
| **Data/document ingestion at scale** (BCS) | BCS document ingestion cited at **+20% efficiency**, "thousands of documents weekly" | His classification layer is document ingestion for policies |
| **MMA consolidation: about 600 systems moving onto Applied Epic; 130+ acquisitions, "string of pearls" M&A continuing** | Apr 2026 article; Q3 2026 call | Every acquired agency brings new carriers, forms and messy policy PDFs, so more per-carrier DSL work |
| **Build-first, model-agnostic AI** | Marsh Risk COO: "future firmly in our hands," no single-LLM commitment; LenAI runs privately hosted models | Matches Clive's "the model is not the architecture." Reducto has to come in **as a component under his architecture**, not as a replacement platform |
| **Pilot first, measure before rollout** | MMA COO: small pilots, pre/post metrics | The benchmark ask fits how MMA already buys |

Sources: [Q3 2026 transcript](https://www.fool.com/earnings/call-transcripts/2026/10/15/marsh-mclennan-mrsh-q3-2026-earnings-call-transcript/), [Q3 press release](https://www.sec.gov/Archives/edgar/data/0000062709/000006270926000256/mmc3q2026ex991newsrelease.htm), [MMA article](https://www.insurancebusinessmag.com/us/news/technology/marsh-mclennan-agency-tackles-fragmentation-with-data-platforms-and-targeted-ai-investment-571858.aspx), [Marsh AI build article, Aug 2026](https://www.insurancebusinessmag.com/us/news/technology/inside-marshs-ai-build-one-million-prompts-a-week-and-agents-586696.aspx), [Coverager on Q1 2026](https://coverager.com/marsh-expects-to-be-an-ai-winner/).

## 5. His KPIs: what he cares about, how he could do better, and where Reducto fits

The KPIs are **inferred** from his posts and MMA's stated measures. Confirm them in discovery.

| KPI (his words where possible) | Where it stands (his posts) | How he improves it | Reducto fit |
|---|---|---|---|
| **Cost per analysis**: "largest cost… in dollars" | LLM classification over hundreds of pages | Stop sending every page to a general LLM to find structure | **Split** finds the page ranges for declarations, forms schedule, each endorsement and so on from natural-language descriptions. It runs on parsed layout at a per-page price, so he doesn't pay to push an 800-page policy through an LLM |
| **Cycle time and tail latency**: "almost 10x the target time" | 13-stage pipeline; long documents drive the tail | Make the reading step predictable whatever the page count; run async and in parallel | Async Parse/Split/Extract with webhooks; documents up to 5GB through presigned upload. Benchmark p50/p95 on his 800-pagers |
| **Predictability**: "boringly predictable" | LLM output varies between runs | Stable, structured output for the deterministic DSL | Schema-typed Extract output with citations; Split returns page numbers, not prose |
| **Accuracy and human validation effort**: "humans validate what we've learned" | Manual validation step | Show every value next to its source so validation is quick | **Citations**: page, bounding box and source text for each value. **Deep Extract** checks its own work and re-extracts hard fields (limits, sublimits, retentions, form schedules) |
| **Coverage breadth**: Umbrella & Excess, more carriers, Quote Comparison | Each line or carrier needs new DSL and parsing work | Spend engineering hours on the domain model, not document plumbing | Same perception layer across lines and carriers; tables and schedules come back structured |
| **Producer adoption and sales velocity** (MMA business KPI) | Platform is new in production | Faster, more accurate gap reports that producers trust | Faster, cited outputs → higher producer trust → more usage |
| **Team capacity**: ~20 engineers | Building the platform and the roadmap together | Buy the commodity layer, build what's specific to MMA | Reducto is the reading component. MMA owns the architecture, DSL and IP |

## 6. What to present: Document Agents first, Atlas second

**Lead with Document Agents** (the API layer: Parse → Split → Extract / Deep Extract with citations, run as an agent pipeline under his system). That is the problem he has posted about publicly, and it respects his build-first stance. He already said it himself: "the classification layer should simply call a different model." Reducto can be that layer.

**Bring Atlas in as the next step, for the people downstream of his system,** not as a replacement for what he built:
- **Quote Comparison** (his next feature and the COO's priority #2): comparing several carrier quotes and binders, flagging differences with sources, and sending them to a person for review. That is an Atlas-shaped workflow: extract, aggregate by client, formula checks, review queue, export. He could ship it without pulling his team off the core platform.
- **Contract review** (COO priority #3) and the **human validation step** in his pipeline. Atlas's review queue, with cited sources and corrections recorded, could become that step.
- **Acquired-agency onboarding**: messy policy and document packets from new agencies.

Use this frame with him: *"Your team owns the architecture. Reducto is the perception layer under it. Atlas is for the business workflows you don't want to spend engineering sprints on."*

**Check before you promise:**
- "Document Agents" has no packaging definition in our repo. Confirm the current name, scope and pricing with product.
- Atlas native connectors as of October: Google Drive, Sheets, Slack. Microsoft 365, Box and Snowflake are not established. MMA runs on Applied Epic, so plan on webhook/API handoff.
- Atlas retains documents for review. The API offers deletion within 24 hours. Don't present API retention terms as Atlas terms.
- Confirm private deployment / VPC options with an SE before he asks. Marsh runs privately hosted models and on AWS.

## 7. Talk track (30 minutes)

**Opening, about 2 minutes.** Earn the right by referring to his own posts.
> "I've been following your posts on the coverage gap platform: 'the model is not the architecture,' the 800-page policies, the 13-stage pipeline. Most people building on policies just wrap an LLM around a PDF. You clearly haven't. I'd like to spend most of this time understanding where the reading step hurts, and show you one thing that may fit your classification layer. Does that work?"

**Discovery, about 12 minutes.** Get numbers you can benchmark.
1. "You said classification is your largest cost in dollars and time. Roughly what does a typical policy cost today, and what does an 800-page one cost?"
2. "What's your target time per analysis, and which stages drive the 10x tail? Is it page count, scans, or particular carriers?"
3. "How do you measure classification accuracy today? Is there a labeled set, and where does it fail: endorsements, form schedules, or mixed packets?"
4. "How did Jev / System One do in your tests? What would a replacement need to beat?"
5. "How long does it take to onboard a new carrier's DSL? How much of that is understanding document layout, and how much is domain logic?"
6. "What does validation look like? Who checks the output, and how long does it take per policy?"
7. "Quote Comparison and Umbrella & Excess are next. What's blocking them, and what has Luke asked for first?"
8. "How do you bring in an external component? Security review, data residency, private deployment?"

**Point of view, about 3 minutes.** Repeat his own architecture back to him.
> "What I'm hearing: your architecture is right, and the perception layer is the expensive, unpredictable part. Reducto exists to be that layer. We parse layout, tables and scans; Split finds the declarations, forms schedule and endorsements by page range; Extract returns typed fields with a citation for every value. Your DSL and domain model stay exactly as they are. You swap one layer and measure it."

**Show, about 8 minutes.**
- Run **Split** on a long sample commercial policy (use a public specimen or a demo file, never Marsh data). Show page ranges for declarations, the forms and endorsements schedule, and each endorsement.
- **Extract** the forms schedule and limits with **citations**. Click a value to show its location on the page.
- 60 seconds of Atlas: a quote-comparison layout (three quotes, differences flagged, review queue). Present it as "what Quote Comparison could look like without a sprint."

**Close, about 5 minutes.** Ask for the benchmark.
> "Here's a proposal. Give us 20 to 50 of your nastiest policies, including the 800-pagers. We'll run the classification step side by side against your current LLM and against Jev, using your baseline for cost per policy, p95 time and accuracy against your labels. Your engineers and ours, one working session to scope it, results in about two weeks. If we don't beat your baseline, you've lost nothing and you have a benchmark. Who on your team should be in the scoping session?"

Second-meeting success = a date on the calendar, the benchmark set agreed, the baseline metrics named and a security path identified.

## 8. Objections and answers

| He says | You say |
|---|---|
| "We build, we don't buy." | "Agreed, and Marsh says so publicly. You keep the architecture, the DSL and the IP. We replace one commodity layer behind an interface you already designed to be swappable." |
| "We're testing Jev already." | "Good. Put us in the same benchmark. Jev is a model; we're a perception layer (layout, tables, page-level sections, citations). Your data decides." |
| "We don't want to depend on one LLM vendor." | "Reducto doesn't tie you to any downstream LLM. What you get back is structured output, page ranges and citations, and you keep your models." |
| "Client policy data can't leave our environment." | Zero-retention API terms are documented. Confirm VPC / private deployment with the SE before committing. Offer to start the benchmark on redacted or specimen policies. |
| "Our accuracy is already fine; cost is the problem." | "Then the benchmark is about cost per policy and p95 time at equal accuracy. That's what you said is your largest cost." |
| "Atlas sounds like another platform." | "It's not for your team. It's for Quote Comparison and contract review, so the business gets those without taking your sprints." |

## 9. Don'ts

- Don't call his system an "LLM wrapper," and don't pitch replacing it.
- Don't quote savings or accuracy numbers before the benchmark (follow MMA's own pilot-first habit).
- Don't lead with Atlas. To an engineer it sounds like a competing platform until he has seen the component value.
- Don't show any Marsh or client documents in the demo.

## 10. Housekeeping before the meeting

- **Outreach status (checked Dec 2):** Insurance SDR '26 auto-finished on Nov 12 *because Clive replied on LinkedIn*. That reply is probably where this meeting came from, so check the thread before the call. The unsent Marsh Mid Level email was skipped on Dec 2. On Dec 7 the Marsh Mid Level enrollment was finished, so Clive has no open Nooks tasks. [Record](../sources/nooks/2026-12-02-clive-skip-email.json).
- **Account coordination:** the October records show two Marsh account records (yours on marshmclennan.com, Justin's on marsh.com). Confirm who owns MMA.
- **Routing after the meeting:** Luis Ticas (Marsh Data & AI product, first-degree connection) and Dipanjan Paul (agentic AI builder) are possible allies. Don't loop them in until Clive does.

## Source coverage

- Read in full: Clive's classification-cost post page with five more of his posts; the MMA Insurance Business article (Apr 15 2026); the Marsh AI build article (Aug 19 2026); Coverager on Q1 2026; the Q3 2026 earnings transcript and press release; Reducto docs (Split, Classify, Extract, Deep Extract, citations).
- Not available: Clive's full LinkedIn profile (HTTP 999), so career history and education are unverified. No calendar event, email thread or Gong call with Clive was found.
- Existing account research: [MARSH-DOSSIER.md](../MARSH-DOSSIER.md), contact #1.
