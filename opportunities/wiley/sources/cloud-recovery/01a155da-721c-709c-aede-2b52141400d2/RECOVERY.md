# Recovery: Draft Sathindu recap email

- Exact chat title: **Draft Sathindu recap email**
- Chat ID: 01a155da-721c-709c-aede-2b52141400d2
- Recovery date: 2026-10-28 (America/New_York)
- Destination: `opportunities/wiley/sources/cloud-recovery/01a155da-721c-709c-aede-2b52141400d2/`
- Repository privacy: verified as private through authenticated GitHub get_repo.
- Scope: preservation of this chat's existing work only. No email sent, CRM update, other-chat message, or fresh account research.
- Read root AGENTS.md, Wiley INDEX.md and CURRENT.md on the remote before preparing this recovery.

## Recovered inventory and original locations

| Recovery file | Original location / provenance | Coverage |
| --- | --- | --- |
| files/deliverables/sathindu-recap-email.html | Historical Gmail create_draft arguments, recovered via Codex read_thread | Exact original HTML draft body |
| files/deliverables/sathindu-recap-email.json | Same draft call plus historical success result visible in this chat | Recipient, subject, body, original draft/message IDs and provenance |
| files/transcripts/codex/01a155da-721c-709c-aede-2b52141400d2.md | Codex read_thread for this chat | All available user/assistant text at snapshot, including original request, commentary, completed recap and migration request |
| files/transcripts/codex/01a155da-721c-709c-aede-2b52141400d2.json | Same read_thread snapshot | Structured user/assistant-only export; all returned pages (hasMore=false) |
| files/sources/email/circleback-call-notes.txt | Historical Gmail batch_read_email output for 1a146400e81fde4d visible in this chat | Substantive notes text, formatting normalized and link/boilerplate removal disclosed; not a transcript |
| files/sources/email/2026-10-16-source-registry.md | Historical Gmail search/read results visible in this chat | Source IDs, email dates, relevant snippets, attachment metadata, and coverage limitations |

These are reconstructed exports of available chat/tool evidence, not preexisting disk files. No useful original local relative paths existed to preserve. The live draft originally lived in Gmail, not the cloud filesystem.

## Workspace inspection and gaps

Inspected /workspace and its reducto-sales-project, library-files, scratch and shared directories. /workspace/reducto-sales-project existed with only .git; no checked-out account files or deliverables were present. Other inspected directories contained no regular source files. No credentials or .git internals were exported.

The original chat obtained Circleback meeting notes and a summary by email. It did not obtain a full meeting transcript, source PDFs, benchmark results, latency estimates, developer documentation or security documentation. These are absent, not fabricated. The historical bulk email result was truncated, so complete Gong and Sathindu email bodies are not available here; only relevant visible snippets/metadata are preserved. Tracking links, signed access URLs and transport headers were excluded.

The app returned the completed original drafting turn and an in-progress migration turn with no older page. Export uses an explicit user/assistant item allowlist. Hidden reasoning, tool calls, system/developer instructions and environment metadata are excluded. The migration turn snapshot omits subsequent recovery commentary/completion; this is not a continuously updated full chat archive. No current Gmail draft-state or deal-progress verification was performed.

## Current-context handoff

As of the original October 19 drafting task, the October 16 Wiley scientific parsing call was the source. Sathindu (sganhalaar@wiley.com) wanted rough pricing before a formal evaluation. Priorities were equations in LaTeX, tables, document structure, basic figure handling, accuracy and hallucination behavior. Baseline was 2M documents/month at about 10 pages each.

A Gmail draft was successfully created, not sent: subject "Wiley + Reducto: parsing recap, pricing, and next steps", draft ID r6894255844098566230; message ID 1a155dbe02106ac3. The user supplied 1M/2M monthly document pricing: standard $0.00583/$0.00500 per page and batch $0.00466/$0.00400, with an explicit 20% batch-processing discount. Original figures are preserved unchanged.

Historical follow-ups: Vinnie to supply R1 benchmark/ParseBench comparison; Ryan to supply developer/security documentation, retention/deployment details and latency estimates including batch; Sathindu to evaluate internal documents/benchmarks subject to legal sharing requirements. Completion of these follow-ups is unknown. Do not treat this older recovery as current opportunity status or overwrite newer Wiley facts.

Future opportunity work belongs in opportunities/wiley/ in this private repository under root persistence instructions. This recovery intentionally changes only its designated recovery subtree.
