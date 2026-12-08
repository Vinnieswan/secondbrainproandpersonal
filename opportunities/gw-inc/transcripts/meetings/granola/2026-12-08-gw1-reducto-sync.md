# GW1<>Reducto Sync — Dec 8, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_88b0hr57jgfuqp) · ID `not_88b0hr57jgfuqp` · transcript version `4:78f76126a6ee7b91aa0368bc9db50f4d` · retrieved 2026-12-08 4:45 PM ET · coverage: **notes + transcript excerpts** (recording ~7 min, 2:32–2:40 PM ET). The full transcript stays in Granola; excerpts below are verbatim.
- **Attendees:** Guy Burstein (GW), Aram Moghaddassi (GW; invited, did not speak on the recording), Vinnie Vaswani, Ryan Clymer (Reducto SE)

## Summary
- Guy had not tested the revised schemas directly; GW found similar issues and adjusted on their side.
- GW chose a lightly fine-tuned open-weights model because Reducto's per-page cost on the models they evaluated was too high.
- Use case is extraction only: they care about the extracted values; page numbers/citations help verification. Large document universe, so unit economics drive the decision.
- Current cost about **$0.36 per 1,000 pages**; Guy calls it "cost-adjusted" accuracy, on the cost/accuracy frontier for its price; open to paying more for a substantial accuracy gain.
- Volume: about **1M pages a year** go-forward (higher now because of backfills). Latency is not a concern (3 minutes is fine).
- Vinnie positioned **Extract v4c** at about 2 cents/page with accuracy close to Deep Extract (99.6%), slower today; said volume discounts were being discussed internally (he floated 1.5–1.75 cents). No price committed.
- Guy: at 1 cent/page "we're probably going to be too far apart". Under 1 cent is the bar for him and Aram to consider it.
- Guy would consider a premium only on a **subset of harder PDFs**, not the full dataset.
- Agreed next steps: Vinnie checks internally and replies "later today, latest tomorrow morning"; then a head-to-head eval on the harder documents.

## Transcript excerpts (verbatim)
- [14:33:18] Guy: "the cost per page, at least of the original models that we were looking at with Reducto, was just a little too high."
- [14:35:08] Guy: "Something like $0.35, $0.36 per 1,000 pages."
- [14:38:12] Guy: "if the cost per page we're looking at is $0.01, then it's probably not— we're probably going to be too far apart"
- [14:38:43] Guy: "We would probably be prepared to consider it, but I would probably not on like the full [dataset]"
- [14:39:42] Vinnie: "let me get back to you later today, latest tomorrow morning"

## Asks and commitments
- Vinnie → Guy: internal pricing answer (sub-1-cent or a targeted offer for the harder PDFs) · due 2026-12-09 morning · → C-0095
- Vinnie + Ryan → GW: head-to-head eval of Reducto vs the in-house model on the harder PDFs · after the pricing reply · → C-0095
