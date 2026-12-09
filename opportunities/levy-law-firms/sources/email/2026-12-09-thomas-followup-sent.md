# Sent email — "LevyLaw<>Reducto Followup" (December 9, 2026)

- Provider: Gmail. Message `1a25bb5f974583da`, thread `1a25bb5f662f05a3`.
- Label: SENT. Sent 2026-12-09T16:49:40Z (11:49 AM ET).
- From: Vinnie Vaswani. To: Thomas Michael. Cc: Erica Penrod, Ryan Clymer.
- Retrieved 2026-12-09T19:40:00Z. Full plain-text body of this message. One attachment, not stored here: `levylaw_extract_request.json` (application/json, 14,543 bytes). No reply in this thread as of retrieval.
- Coverage: the body below is the full plain text, with the signature omitted. The schema and prompts in the message are ellipses, not the attachment.

## Original text (signature omitted)

> Hi Thomas,
>
> Good news on your credit request: we've approved crediting you for the extra Parse charges that came from how we set up your Studio pipeline. Billing is finalizing the amount now, and I'll send you the exact figure as soon as I have it. Thanks for your patience while we sorted this out.
>
> To stop the extra charges, switch from the pipeline to a single /extract call. The pipeline we built runs Parse and then Deep Extract as two billed steps, while /extract includes parsing at no extra cost. The pipeline is still adding Parse charges this month, so the sooner the better. Ryan built a request that mirrors your current pipeline: same five redaction fields, system prompt, parsing prompts and Deep Extract settings. The full file is attached (levylaw_extract_request.json), and the shape is:
>
> POST /extract
> {
>   "input": "reducto://<uploaded-file-id>.pdf",
>   "instructions": {
>     "schema": { ...your five redaction fields, unchanged (full text in the attachment)... },
>     "system_prompt": "...unchanged..."
>   },
>   "parsing": {
>     "enhance": { "agentic": [ ...your text and table prompts... ], "summarize_figures": true },
>     "formatting": { "table_output_format": "html" },
>     "retrieval": { "chunking": { "chunk_mode": "disabled" } },
>     "settings": { "timeout": 900 }
>   },
>   "settings": {
>     "deep_extract": true,
>     "include_images": true,
>     "citations": { "enabled": true, "numerical_confidence": true, "parent_block": "full" }
>   }
> }
>
> Two things to know: swap "input" for each document's file ID or URL, and the response returns the extracted values and citation bounding boxes directly, with no separate result.parse, so your redaction engine just needs to read from the new path. I'd run a small batch side by side with the pipeline before moving all traffic over. Ryan is happy to help check it.
>
> Once the credit is applied, could you help us get the remaining open invoices paid this month? That gets the account current before we kick off the January expansion.
>
> Last thing: have you and Nabyl had a chance to put together the Zendesk volume forecast? If so, let's grab 20 minutes next week to size the January package. Would Monday 12/14 at 11 AM ET or Wednesday 12/16 at 11 AM ET work? Happy to include Nabyl.
>
> Best,
> Vinnie
