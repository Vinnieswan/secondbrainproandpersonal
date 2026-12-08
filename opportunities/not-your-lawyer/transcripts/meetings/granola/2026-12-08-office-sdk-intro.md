# Reducto <> Simon - Office SDK Intro — Dec 8, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_3yijy1els7n3hv) · ID `not_3yijy1els7n3hv` · transcript version `4:9618ec5c4c320235dd8154a5aaedcb40` · retrieved 2026-12-08 4:45 PM ET · coverage: **notes + transcript excerpts** (recording ~33 min, 1:59–2:32 PM ET; first ~2 min is internal Reducto chatter before the customer joined, not stored). The full transcript stays in Granola.
- **Attendees:** Simon Chowdhury (business side; signed the existing agreement), Sam (developer), Jibraan Siddiqi (software development; joined in October with an ownership role) — Not Your Lawyer; Vinnie Vaswani, Ryan Clymer (Reducto SE). Ishita Arora was not on the invite.

## Summary
- Launch/MVP delayed about 3 weeks by a Neon Postgres outage; migrating to GCP "very soon". Prototyping on Vercel; few clients and little document volume yet. HIPAA secured with OpenAI models.
- End state: personal-injury case files → parsed and extracted → demand letter → on toward litigation support (paralegal and legal-assistant work).
- Sam: parse, extract and classify/tag is about 90% of their need. Interest in reading handwritten notes, X-rays and imaging in case files.
- Demand letters go back and forth with insurers 2–3 times; editing one can take up to a week. A usable draft would significantly cut attorney time. Attorneys are very particular about fidelity.
- Redaction interest: two copies per document (fully redacted and intact) to keep closed-case data for improving their agents. Not a productized endpoint; Reducto would combine extract, PII detection and output edits.
- BAA/ZDR: Simon asked whether a BAA covers the backend models; Vinnie said the agreement Simon signed already has a BAA and zero data retention, including this. (Verify in writing before relying on it.)
- Office SDK demo: headless Office for agents; 11.5-second edit vs an XML/DOCX approach still running; mass template updates; self-checking; autofill with flagged unanswerable fields; in-browser editor, track changes, comments, human/agent co-editing. Docs are agent-friendly.
- Simon's team is now using Slack and wants a shared channel.

## Transcript excerpts (verbatim)
- [14:15:14] Not Your Lawyer: "That's like the 90% of what we need."
- [14:20:07] Not Your Lawyer: "editing those demand letters sometimes does take up to a week."
- [14:20:12] Not Your Lawyer: "if we could have a draft already, usable, then it would significantly cut the time that the attorney would need"
- [14:27:47] Vinnie: "give me till end of day and I can get that information to you, Simon."

## Asks and commitments
- Vinnie → Simon: Office SDK pricing sheet and a copy of the existing agreement (for accounting) · due 2026-12-08 EOD · → C-0096
- Vinnie → Sam: email the meeting notes to his Not Your Lawyer address · due 2026-12-08 (asked at end of call) · → C-0097
- Simon → Vinnie: Slack details; Vinnie connects the shared Slack channel · no date · → C-0098
- Sam → Reducto: audit which API features they use vs what is available; Ryan → Simon: optimization ideas from comparable legal-tech customers · no date · → C-0099
