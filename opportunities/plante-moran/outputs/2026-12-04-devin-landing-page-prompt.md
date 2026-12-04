# Prompt for Devin: Plante Moran landing page

Drafted Dec 4, 2026. Attach [devin-landing-handoff.md](dossier/devin-landing-handoff.md) and [landing-inputs.json](dossier/landing-inputs.json), or point Devin at them in `vinnie-reducto/reducto-sales-project` under `opportunities/plante-moran/outputs/dossier/`. Paste everything below the line.

---

Please build a landing page for Plante Moran, the way we normally build our prospect landing pages. Build and host it for my review only. Don't send it to anyone, and don't contact anyone at Plante Moran.

**Inputs:** the attached hand-off dossier (`devin-landing-handoff.md`) and `landing-inputs.json`. The hand-off is the source of truth for what the page may say. Follow its claim rules and its "Do not use" list exactly. If it conflicts with your usual template, the hand-off wins on content and your template wins on structure.

**Reader:** Fred De Letter, Head of Data, Analytics & AI. He built his own extraction harness and scores vendors against ground truth from his own experts. Assume he'll try to break any claim, and that he'll forward the page to his tax team, his CIO and security.

**What's different about this one:**

1. **Make it visual and interactive: a virtual showcase.** Show, don't tell, that Reducto is the best at document processing:
   - Render real crops of the Plante Moran public PDF pages listed in the hand-off. Show the Reducto output beside the original, with citation boxes the reader can click.
   - Include a synthetic tax packet (W-2, 1099s, 1098, K-1) going through Classify → Split → Extract. Show at least one reconciliation catch routed to review. Label it synthetic everywhere.
   - Use real runs only. Keep the API output with each demo so it can be checked. No mocked numbers.
2. **Prove our listed rate card.** Every price must match docs.reducto.ai/reference/credit-usage (effective Sept 1, 2026):
   - Re-check that page and reducto.ai/pricing on the day you build. If anything changed, tell me before publishing.
   - Give every run a receipt: pages processed, the usage the API reported, the endpoint and settings, and the list-price cost.
   - Add a simple cost calculator (pages × product mix × batch discount) with a "list prices, contracted rates may differ" footnote.
   - Compare against a frontier model's token cost only if you run the same pages yourself and record the real token counts and the provider's published price on that date. Otherwise, leave it out.
   - Don't quote Deep Classify. The docs and the pricing page disagree ($30 vs $15).
3. **Position Reducto as the document API inside his pipeline,** not an agent platform that competes with his harness. Order the page tax first, then financial statements.
4. **Keep the evidence honest:**
   - Date every public benchmark.
   - Keep the caveats listed in the hand-off.
   - Include one line on where we lose, based on your own runs.
   - No unmeasured "more accurate than X" claims.
5. **The CTA** is a 50-page side-by-side on documents they choose, scored against their own expected answers, with cost per accepted output at list price. Route it to me. No upload form.

**Send me back:**
- The preview link, and whether Fred could open it from where it's hosted.
- The list of runs, with their inputs, settings, page counts, reported usage and cost.
- Any rate-card discrepancy or claim you couldn't support.
- Anything you left out and why.
