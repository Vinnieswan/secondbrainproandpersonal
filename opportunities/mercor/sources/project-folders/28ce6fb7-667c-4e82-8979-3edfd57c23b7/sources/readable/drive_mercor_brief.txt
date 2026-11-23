# Mercor account briefing

Source: Codex chat 6afb3e39-ce04-8191-b971-c7f9f4e390c3. Preserved source synthesis; underlying systems not independently rechecked by persistence task. Mercor has no canonical account mapping; WPP project association does not establish ownership.

**Mercor is a large, growing customer with a fragile relationship—and you’ve joined while three separate commercial conversations are happening at once.** The immediate priorities are securing the December 4 renewal, qualifying a new anonymization opportunity, and understanding Mercor’s request for a reciprocal partnership.

I reviewed Slack, Salesforce, Attio, Gong, Circleback, Granola, Gmail, and Drive search results. Gong’s account tools worked and surfaced two renewal calls plus four recent emails; its newer search tools returned “feature not enabled.” The briefing below reflects evidence through November 16.

**What Mercor uses us for today**

Reducto powers document extraction inside Mercor’s Studio product and evaluation workflows, across spreadsheets, Word documents, PDFs, and CSVs. Usage includes benchmarks and large backfills, so it can be very spiky. Chris described this on the [October 5 and October 15 Gong calls](https://us02-20917.app.gong.io/call?id=6973404843265915372).

This is already a substantial account. A November 9 internal billing analysis reported:

- **75 million pages processed** between August 11 and November 9, entirely through Parse.
- **$413,215 billed**, with all three listed invoices paid.
- October billing of **$175,776**, equivalent to roughly **$2.1 million annually** if sustained.

Those figures come from an [internal analysis posted in Slack](https://reductoai.slack.com/archives/C0ACZKZMPUH/p1794253741576269), rather than a fresh billing-system query.

**The three conversations to keep straight**

| Conversation | Where it stands | Your involvement |
|---|---|---|
| **Existing Parse renewal** | December 4 renewal; $1.4M opportunity, Stage 3, Best Case | You own the account in Salesforce; Grace has led renewal negotiations |
| **New OCR / document anonymization workload** | Active technical evaluation against LlamaParse; pricing and volume unresolved | Separate opportunity assigned to you |
| **Reciprocal partnership** | Mercor wants Reducto to consider buying its evaluation and training-data services | Cross-functional discussion involving Grace, Elliot, and Raunak |

Adit explicitly instructed the team to keep the new workload separate from the renewal and ensure the MSA accommodates VPC deployment. [Internal direction](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1794512749801859)

**1. The renewal is about securing a commitment that reflects actual usage**

The current annual minimum is only **$29,750**, under legacy pricing, despite much higher consumption. Grace and Elliot presented:

| Proposed option | Annual minimum | Price per 1,000 pages | Additional pages |
|---|---:|---:|---:|
| Core | $1.4M | $4.25 | $4.00 |
| Growth | $2M | $3.50 | $3.25 |

Growth also included unused-commit rollover conditional on renewing at the same or higher level. These were **proposals**, with early-renewal pricing offered through October 31; continued availability needs confirmation. Grace’s November 6 handover says Chris submitted the proposal to procurement on October 19 without pushing back on the numbers, but approval had not followed. [Grace’s handover](https://reductoai.slack.com/archives/C0CFJSRLA93/p1794011142187619)

Salesforce currently shows **$1.4M against a $1.787M ARR baseline**, producing approximately **–$387K net new ARR**. That explains why this can represent a much larger contractual minimum while still appearing as contraction against the recorded revenue baseline. [Renewal opportunity](https://reducto.lightning.force.com/lightning/r/Opportunity/006an00000xHFYGAA4/view)

**The core relationship problem is trust and ownership.** Shared API keys and unexpected workloads caused major spending spikes. Reducto’s alerts failed, credits were issued, and Mercor leadership became concerned about unpredictable costs. There is also no strong champion or dedicated engineering owner for Reducto inside Mercor. Salesforce rates account health **Watch**.

**2. The new opportunity has encouraging technical evidence, but needs commercial qualification**

A different Mercor team uses **LlamaParse Agentic Plus for OCR within its anonymization pipeline**. Logan explicitly said they would consider replacing it if Reducto provides better cost and quality.

Their broader pipeline includes OCR, PII detection, identity resolution, and pseudonym generation. They described a **100GB company dataset as representative of a usual delivery**—but this does not establish annual page volume or purchase value. [Customer discussion](https://reductoai.slack.com/archives/C0936UZS21M/p1794256276922479)

The strongest evidence is customer-confirmed: on November 13, Drew reported that Reducto’s bounding-box accuracy improved substantially and won **128 of 148 evaluated crops versus 7 for LlamaParse** in their blind comparison. These are evaluation results, rather than production acceptance. [Drew’s feedback](https://reductoai.slack.com/archives/C0936UZS21M/p1794608576997979)

Open questions include:

- Annual volume and the proportion of expensive construction drawings.
- Final production configuration, throughput, and deployment responsibilities.
- Coverage of signatures, logos, stamps, handwriting, and faces.
- Whether they are buying OCR replacement alone or broader anonymization.
- Budget, economic buyer, and decision date.

Construction pages can take **1–5 minutes each**; the roughly 30-pages-per-second guidance was for other documents. Pricing therefore depends heavily on document mix. [Technical response](https://reductoai.slack.com/archives/C0936UZS21M/p1794616457385579)

Your [new opportunity](https://reducto.lightning.force.com/lightning/r/Opportunity/006an000011MTP5AAO/view) is **$25K, Discovery, closing March 31, 2027**. The amount and date are placeholders, not customer commitments. Its next step is for you to sync with Arth and the internal team by November 20.

**3. Mercor also wants to sell to Reducto**

Keya, who leads enterprise evaluations, approached Grace about providing realistic test sets, expert grading, and training data. Her email explicitly framed this as making vendor relationships reciprocal.

Grace added the outstanding renewal proposal to the meeting agenda. Internally, she later noted that Chris appeared unaware of Keya’s outreach, so coordination across Mercor’s teams is uncertain. There is **no evidence of an agreed reciprocal purchase**. [Email thread](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1c1690cbecbf64)

**The people who matter**

| Person | Role in the account |
|---|---|
| **Chris Setian, Mercor** | Main renewal contact; engineering manager overseeing platform teams |
| **Melissa Chin, Mercor** | Procurement lead; central to renewal approval |
| **Keya Varia, Mercor** | Enterprise evaluations lead; initiated reciprocal partnership discussion |
| **Logan Watchorn / Drew Kringel, Mercor** | New anonymization workload and technical evaluation contacts |
| **Grace Riley, Reducto** | Renewal history, proposals, and relationship context |
| **Joe Orlich, Reducto** | Official CSM |
| **Arth Bohra / Raunak, Reducto** | New-workload relationships and technical solution |
| **Elliot Goldwater, Reducto** | Commercial support |

**What I would focus on first**

1. **Align with Grace and Joe on renewal ownership**, the latest procurement response, and which proposal terms remain available.
2. **Get Arth to map the new buyer and decision process**, then establish volume, document mix, budget, and deployment scope before treating the opportunity amount as meaningful.
3. **Keep the three conversations explicit in customer meetings.** Each needs its own owner, decision, and next step.

Your calendar shows a **Mercor partnership sync today, November 16, at 1:00–1:30 p.m. Eastern**. The most useful outcome would be a clear procurement update on the renewal, the scope of the reciprocal partnership request, and named owners for the separate anonymization purchase. As of the latest internal update around 12:37 p.m., the technical team was still seeking follow-up from Mercor after the last evaluation loop. [Latest status](https://reductoai.slack.com/archives/C0C6FRF1G4B/p1794850661971619)
