# Gong MCP troubleshoot (with Gong support) — Oct 15, 2026
- **Source:** [Granola](https://notes.granola.ai/d/not_wewpc6j6qvi1wr) · ID `not_wewpc6j6qvi1wr` · retrieved 2026-12-07 · coverage: notes
- **Attendees:** Vinnie Vaswani (AE), Jenny (RevOps), Nikhil Kumar (SE), Chase Hindmarsh (Gong; vendor support, not a customer)

## Summary
- Errors seen: "feature not enabled for your account" (most common, hit by Vinnie and Nikhil); "CRM entity not found" (Gong not reading CRM data properly, not an MCP bug); "unknown tool" (likely resolved).
- Gong's MCP did not support call transcripts (no ETA) or forecast updates; it covers higher-level deal, contact and status overviews only.
- The Gong API can pull full transcripts: Nikhil confirmed by retrieving a 38-minute call as ~5.4K words of Markdown.
- For future MCP errors, open a ticket with Gong; error meanings vary by type.
- Context: the workspace now collects transcripts through the separate `gong_reducto_mcp` archive connection (see migration/GONG-TRANSCRIPTS.md), not Gong's MCP.

## Asks and commitments
- Jenny → team: use the Gong API rather than the MCP for call transcripts · due none stated
- Chase (Gong) → Nikhil: share Gong API documentation · due none stated
- No commitments by or to Vinnie.
