# Mo / Vinnie sync — Oct 26, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_wa7tr1s39d0omg) · ID `not_wa7tr1s39d0omg` · retrieved 2026-12-07 · coverage: notes
- **Attendees:** Vinnie Vaswani (AE), Mohammed Husein (AE)

## Summary
- (Personal catch-up omitted.)
- Debrief of a recent customer call: level-setting with new stakeholders matters but must be fast; a long intro lost the room while the champion was impatient. (Comments on colleagues' individual call performance omitted.)
- Tesseract, Docling and MinerU are free; never imply customers pay for them. Customers who mention Tesseract/Textract routing are blending open source with a hyperscaler model.
- Counter to "we'll build our own router": Reducto's metadata parser decides behind the scenes whether a document needs full R1 or a lighter path, so the customer doesn't build and maintain a router. R1 Mini should make this argument largely moot.
- LLM-as-judge came up for sampling and output evaluation, not routing; Reducto's own eval tooling does the same and is better with ground truth.
- Ground-truth objection: customers fear Reducto will "cheat the test." Counter: the schema is built to get the right answers, not memorize them, and ground truth enables continued schema tuning in production. Ask for a small labeled set (10–100 docs) and run the rest blind.
- Lesson from a lost deal (OneSource): handing over the keys and losing contact led to silence and falling API usage. Always hold a recurring calendar placeholder through the eval.

## Asks and commitments
- Mohammed → Vinnie: send two recent Gong calls where the customer described their testing process in detail · due none stated
