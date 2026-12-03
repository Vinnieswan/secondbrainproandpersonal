# Ascent Funding kickoff recap and extraction destination

Verified 2026-12-03 21:33:16 UTC. The customer kickoff was October 30, 2026 at 11:00 a.m. ET. The December 3 check-in was still listed as in progress when checked.

**Ascent plans to load the extracted fields into its own database and use them in underwriting calculations.** Reducto would return the fields as JSON via the API. Chris Boynton described that handoff at the October 30 kickoff. The exact database or table and where the underwriting logic would run were still open. Ascent discussed running the logic in its own stack or in Reducto Atlas. Garrett had floated S3 and Redshift in August. SharePoint was the interim handoff for sample documents. [October 30 kickoff](https://notes.granola.ai/d/not_qqb7t0km6hwjsy?utm_source=mcp) · [August 12 discovery, 12:49](https://us02-20917.app.gong.io/call?id=2388602532505101023)

**Kickoff recap.** Garrett wanted to start with API extraction and benchmark it against Ascent’s previously labeled transcripts. Transcript fields such as school, major, GPA, and credit hours support assessment of academic progress and expected post-graduation income. Income fields would feed a calculation Chris wants to use to replace the per-loan Excel workbook. The scope also included identity documents. Ascent later shared a representative sample through SharePoint. [Kickoff transcript](https://notes.granola.ai/d/not_qqb7t0km6hwjsy?utm_source=mcp) · [November 9 sample handoff](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1c118e246c346c)

The October 30 kickoff was the latest completed call I could verify. Granola showed the December 3 check-in in progress when I checked. [December 3 check-in](https://notes.granola.ai/d/not_432h3julf337ou?utm_source=mcp)

## Decisions and open implementation questions

- Garrett described API-based ingestion as the first implementation step and an existing human-labeled transcript dataset for comparison. Chris described the database-to-calculations handoff. Ascent’s database tables, write path, and the location of the transcript and income logic were open.
- Chris expected to get a walkthrough of the current transcript-to-underwriting flow on November 5 and then review with Garrett. Completion of that walkthrough was unverified at retrieval. Garrett asked for Pam Hughes to review Chris’s extraction-field list. Chris owned the representative sample handoff, which the November 9 email documents.
- Risk-based validation with Socure and exception routing were discussed. Chris wanted himself and Garrett to work through how those checks would fit. No final architecture choice or benchmark result was established on the kickoff.
- The November 19–24 email thread verifies that the teams arranged a December 3 check-in. It contains no database or table confirmation.

## Evidence

- [Circleback speaker-labeled transcript](../transcripts/meetings/circleback/2026-10-30-kickoff.md). At 00:09:01 Chris describes the database and calculations. At 00:26:33 Chris describes the walkthrough. At 00:38:08 Josh describes JSON and API extraction. At 00:42:28 Garrett describes the first API load and labeled comparison data.
- [Granola timestamped transcript](../transcripts/meetings/granola/2026-10-30-kickoff.md). Independent capture of the same call.
- [Gmail check-in follow-up](../sources/email/2026-11-24-check-in-scheduling.md). [November sample and additional scenarios](../sources/email/2026-11-16-sharepoint-transcript-scenarios.md).
