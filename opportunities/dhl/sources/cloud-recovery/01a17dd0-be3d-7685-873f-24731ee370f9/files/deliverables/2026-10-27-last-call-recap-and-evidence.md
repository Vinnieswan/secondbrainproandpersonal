# DHL last-call recap and evidence

Historical assistant deliverable from October 27, 2026. Preserve as originally delivered; recommendations are not customer commitments. The second deliverable clarifies the first. This is not an October 28 status refresh.

Yes. **My earlier answer combined your follow-up emails and today’s agenda with my recommendations.** I should have made that distinction clearer. The October 20 recording was stopped almost immediately, so there isn’t a substantive recorded recap. I’ve now found the [post-call brief you shared that evening](https://reductoai.slack.com/archives/C08U6KF4AGM/p1792548876440549), which adds useful detail.

The last customer call was **October 20: DHL Evaluation Planning**. Based on that brief and the follow-up Filipe confirmed, the discussion centered on:

- **Two versions of the document problem.** For basic POD storage/indexing, DHL may need only correct splitting/grouping and one or two identifiers. For detailed delivery notes, they need complete line-item extraction, including handwritten amendments.
- **Detecting incomplete results.** Filipe’s concrete example was a document containing **10 line items where the system returns eight and treats the result as complete**. Correctly reading those eight isn’t sufficient. DHL wants to understand how missing information is detected and flagged. Human review is acceptable; silently accepting incomplete results is the concern.
- **Alexandre’s ability to configure it.** Kristin wanted to know whether Alexandre could configure the platform himself for different customers and document variations.
- **The economics of the whole transaction.** They care about total cost per completed POD, including review effort—not just page pricing.

Your [October 21 follow-up](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a15cb4e86902739) captured splitting/extraction, quality/completeness, review flags and transaction cost. It also assigned DHL the work of collecting regional samples and clarifying legal requirements, with Ryan leading the next working session.

Filipe then [explicitly confirmed](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1605da123488e8): **“Your understanding is correct. Proof of delivery and Delivery notes (invoices).”**

Here is how that evidence led to the outcomes I recommended:

| Recommended outcome | Evidence and rationale |
|---|---|
| **Commit to samples and expected outputs** | DHL was gathering samples, and your follow-up said acceptance criteria would follow representative samples and expected outputs. Asking for owners and delivery dates was my recommendation to make that dependency actionable. |
| **Confirm precise scope** | The two document use cases were confirmed. Your [later October 21 email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a16144f0c4645c0) explicitly limited the test to composable APIs. Clarifying downstream responsibilities follows from that boundary. |
| **Define measurable success** | Completeness, splitting reliability, review handling and transaction cost were explicit concerns. Turning those into a benchmark and pass/fail thresholds was my recommendation; I did not find agreed numerical targets. |
| **Have Ryan and Alexandre work through configuration** | This directly addresses Kristin’s question about Alexandre configuring different customer cases, and today’s invite explicitly includes setup and customer-specific configuration. |
| **Resolve approvals and agree the next checkpoint** | You sent the security questionnaire and [POC redlines on October 22](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a164c522a5c7efe). Confirming acceptance, assigning remaining work and booking a results review were recommended next steps. |

Two details in my earlier answer came from **after the call**: the Taiwan/Malaysia/Australia candidates and Justin’s questions about existing tools and broader workflow scope. The question about who approves moving forward was also **my sales recommendation**, not a documented DHL commitment.

**I’d sharpen today’s technical objective around two questions: “Can we detect the 10-items-versus-eight failure?” and “Can Alexandre configure this himself?”** Those are the most specific unresolved customer questions in the post-call brief.

