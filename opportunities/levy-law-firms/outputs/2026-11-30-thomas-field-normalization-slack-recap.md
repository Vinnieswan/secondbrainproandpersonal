# Corrected Slack recap — Thomas call

Source: [Later Granola call](https://notes.granola.ai/d/7d569794-f360-42bd-aa47-389d67aafa9e). Supersedes the earlier Nabyl-call recap for the user’s request. Both calls remain valid separate evidence.

Levy Law needs field-level value normalization within its extraction workflow. For court appearance notices (~10K pages/month), Reducto extracts eight fields, including event type, date, court, and file number. The event type is extracted correctly, but the wording varies across notices. They need it mapped to one exact value from their predefined list of ~30 court appearance types and returned in the JSON response.

That structured output feeds Thomas’s existing attorney scheduling app to create court-appearance records. Zendesk already handles document-level classification/routing; the gap is translating an extracted field into their internal vocabulary.

Preferred solution: supply the allowed values in the Extract schema and normalize within the same call. A lightweight second step is also acceptable. Thomas said >80% mapping accuracy would be acceptable initially, and latency is flexible. I’ll check the best approach with Joseph/the team and report back.
