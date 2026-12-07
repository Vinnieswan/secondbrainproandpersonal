# Atlas POC kickoff prep with Josh (Hexaware, Ascent) — Oct 12, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_eubaxynv5iu1vr) · ID `not_eubaxynv5iu1vr` · retrieved 2026-12-07 · coverage: notes
- **Attendees:** Vinnie Vaswani (AE), Josh Rosenblum (SE) (ad-hoc; no calendar invite)

## Summary
- Prep for the Hexaware POC kickoff (Oct 13, 6 AM). Santhosh is the key stakeholder; the other two attendees are execution-level.
- Short deck: agenda, discovery (what are we measuring and why; what they do today), ideal outcomes, then success criteria.
- Two accuracy dimensions: parsing/extraction, and final output against business rules. The poorly scanned sample docs (several same-name applicants) are a useful demo asset to show extraction with citations.
- Discovery to drive: what 90% accuracy unlocks; where data goes after business rules; who uses the output; packet volume; how rules are applied today; integration target (Snowflake, internal UI, other). Business rules are customer-defined because Hexaware white-labels to mortgage underwriters and credit unions.
- Ideal trajectory: agree business impact, success criteria and technical steps on the call; give access and get docs run by end of week; next call reviews V0 gaps to V1; then fixes, retest, close.
- Ascent call later in the week: transcripts behave like tables; show API endpoints plus a tailored Atlas workflow; test whether 1,000 transcripts produce the right output. No business logic from Ascent yet; mock simple student-loan underwriting logic (income/GPA thresholds). They need hand-holding on how to test.

## Asks and commitments
- Josh → Vinnie: recruit an FDE (Andy Liu, Alina, Abhi or Rishi) for the Hexaware call · due 2026-10-13, latest the following call
- Vinnie → (own work): build a short Hexaware POC kickoff deck · due 2026-10-13
- Vinnie → (own work): prep mock student-loan underwriting logic for the Ascent call · due before the Ascent call (Oct 14)
- Vinnie → Josh: confirm the Ascent call plan · due 2026-10-13
- Josh → Vinnie: review the prior Ascent call for any business logic shared · due before the Ascent call
