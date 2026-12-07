# Dodge, Servus and Revantage POC call prep (internal) — Oct 22, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_mdv66ces0t6pp0) · ID `not_mdv66ces0t6pp0` · retrieved 2026-12-07 · coverage: notes + full transcript reviewed
- **Attendees:** Vinnie Vaswani (AE) and a Reducto solutions engineer (not named in the recording; likely Ryan Clymer, the SE on Revantage). The notes call Servus "Service".

## Summary
- Dodge Construction feedback call plan: first 15 minutes on what works and what doesn't in the current outputs (their descriptions were too vague); commit to fixes within 48 hours; next 30 minutes on the criteria that would justify a purchase; then grant API access so they run their own documents.
- Dodge risk: an async POC (share link plus credits) gives no visibility into what they run or why it fails. They implied their Databricks integration and file ordering were figured out; the read was that they were not. Framing: customers succeed by validating outputs; their Databricks design is theirs to own. Success bar: 95% accurate extraction, reliably and repeatedly.
- The SE hadn't met the Dodge team (Vinnie's earlier Dodge call was unrecorded); worth an intro and tag-team discovery. Arth not needed on the Dodge call.
- Servus: go through the deck again with Boyan and Raja; the test is whether extraction is accurate enough to remove the human step. Servus is not an Atlas account, so the Atlas-only evals feature doesn't apply.
- Revantage: competing against the status quo (Azure OpenAI plus LLM-as-judge, about 10% substandard), not other vendors; a "why change" conversation where same-or-better results at lower cost is the value. Challenges: long utility bills, varied layouts, Danish/Dutch documents; engineers want less extraction maintenance. Key question: what does the 10% substandard rate cost them? 14-day window; schema revisions need their collaboration. Mel joins for title match and so a Q4 miss isn't a solo call. Prepare demo material (utility bills, energy statements) since the team hasn't been met.
- The evals product was judged too rough to demo; "Atlas Lite" (evals tied to Studio use cases) may help once released.
- Shared goal for all three: agree what is measured and why, gather feedback, and return a production-ready revision. Target: evaluations wrapped by early-to-mid November.
- Logistics: Vinnie in San Francisco early the following week for an in-person Toyota meeting with Jason at the Reducto office. Vinnie's account prep site (demo links, agenda, top questions, history) needs its agenda updated.
- (Personnel remarks omitted.)

## Asks and commitments
- Vinnie → SE: find and share the Granola notes from the unrecorded Dodge call · due before the Dodge feedback call
- Vinnie → Dodge team: introduce the SE before the feedback call · due before the Dodge feedback call
- Vinnie/SE → (own work): prepare Revantage demo material (utility bills, energy statements) · due 2026-10-23
- Vinnie → (own work): update the account prep site agenda · due none stated
- Reducto → Dodge: turn around output fixes within 48 hours of the feedback call (planned offer) · due 48 hours after that call
