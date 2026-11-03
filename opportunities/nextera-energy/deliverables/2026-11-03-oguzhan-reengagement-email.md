Subject: Revisiting NextEra’s geotechnical extraction project

Hi Oguzhan,

I wanted to reconnect because a couple of recent Reducto updates made me think of the challenges you outlined for NextEra’s estimating team.

You mentioned that even half-foot errors in boring-log depth ranges could affect engineering decisions, and verifying extracted data had become almost a full-time job for someone on your team. You’d made progress with your own boring-log scripts, but extending that across thermal/electrical resistivity curves and the rest of the geotechnical reports could mean another six months of development.

We’ve shipped two things since we last spoke that are relevant:

- **r-1, our new parsing model:** More accurate and faster on difficult documents, including dense tables, scans, watermarks and messy layouts, at a flat **1 cent per page for parsing**. For your project, the opportunity is cleaner, more consistent inputs from the full reports to support your RAG application. [More on r-1](https://reducto.ai/blog/parse-r-1-model).
- **Extract v4:** Our new default extraction model is more accurate, 2x faster and lower cost, with better citations and confidence scores. Those improvements are particularly relevant to tracing extracted values back to the source and helping your team prioritize what needs review.

I remember accuracy and cost mattered more to you than speed. The question worth revisiting is whether we can reduce that verification burden and save you the custom development work, while meeting the bar we outlined: every boring-log sample captured, with 95% fully accurate on depth ranges and values.

Would you be open to 20 minutes next week to compare where the project stands today and scope a focused retest on a few of the hardest examples?

Best,
Vinnie
