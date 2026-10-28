# Dodge × Reducto — evaluation priorities and October 20 kickoff

Provider: Gmail
Message ID: 1a13d6d1ab2c9fa6
Thread ID: 1a13d6a85a2ef935
Source URL: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a13d6d1ab2c9fa6
Sent: 2026-10-14T22:38:42-04:00
From: Vinnie Vaswani <vinnie@reducto.ai>
To: Sujit Kumar <sujit.kumar@construction.com>; Satyavrat Bondre <satyavrat.bondre@construction.com>
Original retrieval: 2026-10-27; exact retrieval time unavailable
Recovery: 2026-10-28
Coverage: Complete text/plain body recovered from the prior visible Gmail batch_read_email result. MIME headers and duplicate HTML body are omitted. Line wrapping normalized. No new mailbox research was performed.

--- BEGIN EMAIL BODY ---

Hi Sujit and Satyavrat,

Thank you for walking me through Dodge’s current workflow. My takeaway is that improving extraction accuracy matters alongside having reliable confidence for individual extracted values, reducing human review, and managing total cost across approximately 500,000 pages per month.

For the evaluation, I suggest we focus on three areas:

   - *Hierarchical tables and varied PDFs:* Use Reducto’s layout-aware parsing <https://reducto.ai/parse> and schema-based extraction to test preservation of parent/child relationships and consistent attribute extraction across searchable PDFs and scans.
   - *Confidence and review decisions:* Reducto’s Extract capabilities <https://reducto.ai/extract> include field citations and confidence information. Our SE will walk through the exact output and validate the value/token granularity and bounding-box requirements you raised. We should measure whether those signals improve your existing confidence model and reduce unnecessary review.
   - *Operating economics:* Compare processing costs and human review effort together, using your current workflow as the baseline.

For our *Tuesday, October 20 session at 9:00 a.m. ET*, we’ll work through schema setup with our SE, agree on the test scope and success criteria, and then provision the credits needed to run the comparison through your existing pipeline.

A few questions I’d like us to cover:

   1. Which attributes and document types matter most, and how are you measuring the current 80–85% accuracy?
   2. What share of pages goes to human review today, how long does review take, and what level of errors escaping review is acceptable?
   3. What is your effective processing cost, and are there existing contract commitments that affect switching?
   4. What results would your CTO and other stakeholders need to approve a change, and what decision timeline are you targeting?

Ahead of Tuesday, please send a few representative PDFs—including the hardest hierarchical tables and scans—along with the expected attributes, known errors, and approximate evaluation page count, using your approved sharing method.

I’ll also follow up on volume pricing and your questions about pricing predictability and model continuity. We should leave the kickoff with an agreed test plan and a date to review results together.

Best,
Vinnie

--- END EMAIL BODY ---

