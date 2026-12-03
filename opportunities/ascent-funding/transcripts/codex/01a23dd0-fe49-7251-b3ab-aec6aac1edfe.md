# Recap Ascent Funding call

Thread ID: `01a23dd0-fe49-7251-b3ab-aec6aac1edfe`. Retrieved 2026-12-03 21:33:16 UTC. All returned user-facing messages at capture plus the prepared answer. The turn was active, so the final delivery and its sync receipt are outside this capture.

## User

can you recap the last call with Ascent funding? Where will these extracted fields go?

## Assistant

I’ll check the latest Ascent Funding call and account notes for what they said about where the extracted fields will go.

## Assistant

The October 30 kickoff is the latest completed call I found. The December 3 check-in is marked in progress. I found the kickoff discussion about the database handoff and am checking what Ascent left open.

## Prepared answer

**Ascent plans to load the extracted fields into its own database and use them in underwriting calculations.** Reducto would return the fields as JSON via the API. Chris Boynton described that handoff at the October 30 kickoff. The exact database or table and where the underwriting logic would run were still open. Ascent discussed running the logic in its own stack or in Reducto Atlas. Garrett had floated S3 and Redshift in August. SharePoint was the interim handoff for sample documents. [October 30 kickoff](https://notes.granola.ai/d/not_qqb7t0km6hwjsy?utm_source=mcp) · [August 12 discovery, 12:49](https://us02-20917.app.gong.io/call?id=2388602532505101023)

**Kickoff recap.** Garrett wanted to start with API extraction and benchmark it against Ascent’s previously labeled transcripts. Transcript fields such as school, major, GPA, and credit hours support assessment of academic progress and expected post-graduation income. Income fields would feed a calculation Chris wants to use to replace the per-loan Excel workbook. The scope also included identity documents. Ascent later shared a representative sample through SharePoint. [Kickoff transcript](https://notes.granola.ai/d/not_qqb7t0km6hwjsy?utm_source=mcp) · [November 9 sample handoff](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1c118e246c346c)

The October 30 kickoff was the latest completed call I could verify. Granola showed the December 3 check-in in progress when I checked. [December 3 check-in](https://notes.granola.ai/d/not_432h3julf337ou?utm_source=mcp)

## Updates captured 2026-12-03T21:55:34.463Z

Coverage: All available visible user and assistant messages captured; pagination exhausted. Source claims remain attributed to this conversation.

### Assistant — final_answer

**Ascent plans to load the extracted fields into its own database and use them in underwriting calculations.** Reducto would return the fields as JSON via the API. Chris Boynton described that handoff on the October 30 kickoff. The exact database and tables were still open, as was whether the calculations would run in Ascent’s stack or in Reducto Atlas. Garrett had mentioned S3 and Redshift during discovery. SharePoint was used to share sample documents. [October 30 kickoff](https://notes.granola.ai/d/not_qqb7t0km6hwjsy?utm_source=mcp) · [August 12 discovery](https://us02-20917.app.gong.io/call?id=2388602532505101023)

**What they agreed to start with.** Garrett wanted to start with API extraction and compare the results against Ascent’s human-labeled transcripts. Fields such as school, major, GPA, and credit hours would support underwriting estimates of graduation likelihood and expected post-graduation income. Income fields would feed the calculation Chris wants to replace the per-loan Excel workbook with. Identity documents were also in scope. Ascent later shared a representative sample. [Kickoff transcript](https://notes.granola.ai/d/not_qqb7t0km6hwjsy?utm_source=mcp) · [November 9 sample handoff](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1c118e246c346c)

October 30 was the latest completed call I could verify. Granola showed the December 3 check-in in progress when I checked. I saved the recap and both kickoff transcripts in the private account repo. [December 3 check-in](https://notes.granola.ai/d/not_432h3julf337ou?utm_source=mcp) · [Verified GitHub commit](https://github.com/vinnie-reducto/reducto-sales-project/commit/9918de59cd41b0f4b87091d7f957ca3abbb52e85)
