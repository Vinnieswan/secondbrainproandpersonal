# H&R Block: all 46 revised emails (December 7, 2026)

Assembled with the live sequence template: subject "question on H&R Block documents", "Hi {first name}," then the three Salesforce fields, then "Open to connecting for 15 minutes next week?" and the signature. These are assembled previews from verified Salesforce values, not Nooks-rendered previews. The greeting uses the Salesforce first name as stored.

## 1. Mark White (Senior Data Scientist)

Hi Mark,

Your write-up on markhw.com comparing ModernBERT and GPT for text classification was a useful read.

When a model misreads a tax document, how often is the real cause the text it was given, like a broken table or a scanned page?

Reducto turns PDFs and scans into clean text and tables that keep their layout, with each value tied to its page and position. You can check the input before blaming the model, which makes error analysis much more direct.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your published text-classification and LLM tool-use experiments explore how models turn text into useful decisions.
- Pain: When a classifier works on document text, how do you inspect whether a mistake came from the label choice or the way the page was prepared?
- Solution: Reducto’s parsing API preserves document structure and table content so the input can be inspected before classification. Atlas can organize documents by type and collect the exceptions for review, giving you a clearer separation between preparation errors and model errors when investigating a mislabeled record.

</details>

## 2. Bernard Jansen (Manager, Innovations - Reimagining Assistance)

Hi Bernard,

Saw your comment on Kevin Kelley's post about the Reimagining Assistance proof of concept and the test-and-learn approach behind it.

In those tests, how much of a tax pro's appointment still went to sorting through the client's documents?

Reducto reads the W-2s, 1099s and brokerage statements a client brings, pulls the key figures with page citations and lists anything missing or inconsistent. Your next test could start each consultation with the paperwork already in order.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your comment on Kevin Kelley’s Reimagining Assistance work describes the test-and-learn effort behind the proof of concept.
- Pain: As a new preparation process reaches more offices, how do you keep the document checks consistent while allowing staff to handle unusual cases?
- Solution: An agreed preparation checklist can run in Reducto Atlas, separating exceptions from the records that meet it, with source evidence available for review. The program team gets a repeatable starting point for each office, while the unusual cases remain visible for staff to resolve and feed back into the process.

</details>

## 3. Bruce Daise (Vice President, Deputy General Counsel & Chief Privacy Officer)

Hi Bruce,

Your post about the opening on your team put privacy, data security and AI into a single role.

When a team proposes AI on client tax documents, how much back and forth does it take to see exactly what data the tool reads and keeps?

Reducto returns only the fields a workflow asks for, each linked to the page it came from, so a reviewer can see exactly what was read and produced. Your team gets a concrete record to assess, and we can walk through retention and deployment options in detail.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your legal-team hiring post brings privacy, data security and AI into the same role.
- Pain: When reviewing a document-AI use case, how do you trace a proposed output back to the personal information and source passages it actually uses?
- Solution: Reducto can prepare structured facts with source references, and Atlas can apply explicit checks before a person reviews the result. That gives a privacy reviewer concrete inputs and outputs to examine when setting the permitted use, with Atlas-specific access and retention requirements assessed against the chosen workflow.

</details>

## 4. Nathan Hyde (Group Product Manager)

Hi Nathan,

You lead Guidance and Insights in Assisted Tax, which depends on the numbers coming out of each client's documents.

How often does an insight wait on a tax pro checking a figure from a brokerage statement or K-1 by hand?

Reducto reads those documents, including long consolidated 1099s and K-1s, and returns each figure with a citation to its page. Your insights can point the tax pro straight to the source line instead of sending them to hunt for it.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: You describe your Assisted Tax product work as Guidance and Insights for tax professionals.
- Pain: How does a tax pro distinguish a document-backed insight from a conflicting figure that still needs checking before the client conversation?
- Solution: Atlas can prepare the relevant packet facts, compare the figures you specify and attach the source evidence to each discrepancy. Reducto gives the product team a clearer factual handoff for guidance, while the professional decides what the evidence means for the client’s tax situation.

</details>

## 5. Gina Donnici (Group Product Manager)

Hi Gina,

Your DIY team owns state regulatory requirements, where every state form and instruction change has to land in the product.

When states publish updated forms before filing season, how much of the review is someone reading old and new versions side by side?

Reducto reads both versions of a form or instruction set, lines up the fields and tables, and lists what changed with page citations. Your team starts from a list of differences rather than two PDFs.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your recruitment post for the DIY State Regulatory team connects product work with state-specific requirements.
- Pain: When a state updates a form or instruction, how are the changed inputs and open questions prepared for product and tax experts to review?
- Solution: A comparison workflow in Reducto Atlas can extract selected requirements from the old and new documents and assemble them with source references. The product team receives a focused change list and open questions to review with tax experts before deciding what to update in the DIY journey.

</details>

## 6. Mark Darling (Chief Retail Officer)

Hi Mark,

Filing season is a few weeks out for your company and franchise offices.

How much appointment time still goes to tax pros sorting client paperwork or calling clients back for a missing form?

Reducto reads the W-2s, 1099s and brokerage statements a client uploads or brings in, pulls the key figures with page citations and flags missing or conflicting items before the appointment. Your tax pros spend that time advising the client instead of sorting paper.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your retail remit spans company and franchise offices, where preparation has to support the client consultation.
- Pain: After the collection and entry work already automated, which document checks still interrupt an appointment or send a professional back to the client?
- Solution: Reducto Atlas can prepare a packet against agreed office standards and put missing records or conflicting figures into a focused review list. Professionals get the exceptions to resolve before the conversation, giving operations a repeatable preparation step across offices while leaving tax judgment with the tax pro.

</details>

## 7. Kevin Kelley (Virtual Senior Analyst, Global Retail Operations)

Hi Kevin,

Congrats on the new role. Your Reimagining Assistance post on turning frontline insights into the consultation roadmap stood out.

From what you've seen in offices, how often does a consultation stall because a document is missing or a number doesn't match?

Reducto reads the client's uploaded forms, pulls the figures with page citations and lists what is missing or inconsistent before the tax pro sits down. The consultation can start with the client's questions instead of a document hunt.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your Reimagining Assistance post connects frontline observations with the consultation roadmap and work across training, product and operations.
- Pain: At the start of a consultation, what document uncertainty still forces a professional to stop and ask the client for clarification?
- Solution: The uploaded packet can become a preparation sheet in Reducto Atlas, with cited facts, conflicting amounts and missing items against an agreed list. The professional receives specific questions to resolve before the appointment, giving frontline teams a practical way to improve the transition from preparation to consultation.

</details>

## 8. Aubrey Holden (VP, Corporate Tax)

Hi Aubrey,

Congrats on taking on Finance Forward alongside Corporate Tax, with AI enablement built into the remit.

In corporate tax, how much time goes into tying return figures back to schedules, invoices and statements by hand?

Reducto reads the supporting PDFs and spreadsheets, pulls the figures your team specifies and links each one to its page, so differences stand out. Your reviewers check the exceptions instead of rebuilding the support for every number.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your Finance Forward announcement adds finance transformation and AI enablement to your Corporate Tax leadership.
- Pain: For a tax review package, how do reviewers separate figures supported by the underlying schedules from differences that still need an explanation?
- Solution: For Corporate Tax, Reducto Atlas can assemble source-linked figures across the supporting files, compare agreed totals and flag unexplained differences for review. The reviewer receives a reconciliation package with the evidence behind each item, keeping the supporting amounts close to the tax position and approval they need to consider.

</details>

## 9. Ian Campbell (VP, Assisted Tax Products)

Hi Ian,

Your Assisted Tax products sit between the documents a client uploads and the tax pro who prepares the return.

Which client documents still take tax pros the most time to read and key in: brokerage statements, K-1s or something else?

Reducto reads those documents, including 100-page consolidated 1099s, and returns the figures as structured data with page citations. Tax pros confirm numbers instead of typing them, and your product decides where they show up.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: H&R Block’s leadership announcement connected your product remit to the tools tax-office associates and their clients use.
- Pain: Between document upload and an appointment, how do those tools show a tax pro what is ready and what still needs attention?
- Solution: A Reducto Atlas workflow can organize the packet, check it against an agreed document list and prepare the exceptions for professional review. The output is a readiness checklist with supporting evidence, giving the product owner something concrete to use when improving that upload-to-appointment handoff.

</details>

## 10. Vijay Velusamy (Vice President, Chief Architect and Platform Engineering)

Hi Vijay,

Your post on joining H&R Block talked about building platform-first, specification-driven engineering.

How many teams at H&R Block maintain their own document parsing today, and do they produce the same output?

Reducto is one API that turns any tax form, statement or scan into structured JSON against a schema you define, with page citations on every field. Teams consume one contract instead of each maintaining their own parser.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your description of platform-first, specification-driven engineering makes the contract around a document capability especially relevant.
- Pain: What must a document output include before another team can use it without reconstructing the source or guessing what still needs review?
- Solution: Reducto’s APIs return structured fields and source references; Atlas can add configured packet checks and explicit exception output. Platform teams can define the required facts, provenance and unresolved items in the application contract, giving consuming teams a common understanding of what the document capability supplies.

</details>

## 11. Andy Phillips (VP, The Tax Institute)

Hi Andy,

The Tax Institute's research sits behind both H&R Block's tax pros and the AI tools launched this year.

When a client's documents conflict, how often does a question reach your team that turns out to be a document mixup rather than a tax issue?

Reducto reads the client's forms, pulls the figures with page citations and flags conflicts between documents before anyone escalates. Your experts get the real tax questions, with the source pages attached.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: H&R Block describes The Tax Institute as supporting tax professionals and the technology they use.
- Pain: How do you distinguish a factual discrepancy to surface from a tax question needing expert interpretation when the packet contains conflicting information?
- Solution: Using the fields your experts specify, Atlas can extract the stated facts and gather conflicting passages for review. Reducto prepares an evidence brief with the unresolved tax questions kept explicit, giving the Institute’s team the relevant passages to consider when guiding the professional on tax treatment.

</details>

## 12. David Longnecker (Director, Small Business Products)

Hi David,

Your posts about building AI-powered advisory for small businesses keep the human relationship at the center.

Before an advisor meets a small-business client, how long does it take to get through their bank statements, receipts and prior returns?

Reducto reads those records, pulls the figures and dates into a structured summary and cites the page behind each number. Advisors walk in knowing the client's numbers, and the meeting goes to advice.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your posts about AI-powered small-business advisory emphasize useful insights alongside the human client relationship.
- Pain: Before an advisor meets a client, how are the supporting records turned into a brief that distinguishes facts from questions to explore?
- Solution: A Reducto Atlas document agent can prepare a draft client brief from the supplied records, with extracted evidence and unresolved discrepancies alongside it. The advisor gets a starting point for the conversation and a focused follow-up list, while keeping interpretation and recommendations in the human relationship.

</details>

## 13. John Rajan (Enterprise Data/AI Leader)

Hi John,

Your Kansas City Fabric user group session on data integration and AI caught my eye.

When document data lands in the platform, how often does someone have to go back to the PDF to explain where a number came from?

Reducto turns PDFs and scans into structured data with a citation to the page and location of each value. Downstream teams can trace any number to its source without coming back to your team.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your Fabric community work and enterprise-data focus connect integration, analytics and AI around a shared data foundation.
- Pain: As document facts enter that foundation, how do consumers see which records belong together and where a disputed number came from?
- Solution: Grouping the documents by an agreed business key in Atlas produces a reconciliation table with source-linked figures. Reducto gives the data team a clear record of the related evidence and exceptions to map into the platform, so a consumer can inspect which records contributed to a disputed number.

</details>

## 14. Dara Redler (Chief Legal & Administrative Officer)

Hi Dara,

Your remit covers legal, risk, information security and The Tax Institute, and all four weigh in when AI touches client documents.

When a team brings you an AI use case on client tax documents, what slows the review most: data handling, or knowing how a result was produced?

Reducto ties every extracted value to the exact page and location it came from, so each output can be traced and audited. Your teams can approve a use case on evidence rather than on a vendor's description.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your official remit brings legal, risk, information security and The Tax Institute together.
- Pain: When document automation surfaces a discrepancy, how do those teams define the boundary between preparing the evidence and making the professional decision?
- Solution: With the comparisons your experts specify, Reducto Atlas can assemble cited facts and leave unresolved items for human review. The operating team receives an evidence package with the open questions explicit, giving legal and tax leaders a concrete workflow in which to define responsibility and approval boundaries.

</details>

## 15. Maggie Griffith (Director, Finance Forward)

Hi Maggie,

Congrats on stepping up to lead Finance Transformation and AI Enablement in Finance Forward.

Which finance process still has people reading invoices, statements or contracts to key numbers into a spreadsheet?

Reducto reads those documents, scanned or digital, and returns the numbers you need as structured data with a citation to the page. That makes it a practical first AI project, because every figure can be checked.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Aubrey’s Finance Forward announcement names you as the director leading Finance Transformation and AI Enablement.
- Pain: For a recurring finance review, which supporting-document checks do colleagues still repeat before a schedule is ready for approval?
- Solution: In Reducto Atlas, you can build those preparation checks around the supporting files and group the results into a review schedule. Reviewers see the source-backed figures and unresolved differences together, giving Finance Forward a consistent preparation standard that colleagues can follow and refine.

</details>

## 16. Vinayak Kamat (Principal Architect)

Hi Vinayak,

Your .NET Conf talk on lessons from building H&R Block's GenAI assistants on Azure is why I'm writing.

As those assistants work from clients' own documents, how much of the effort goes into getting clean text and tables out of PDFs and scans?

Reducto is an API that turns tax forms, statements and scans into structured output with page citations, ready for retrieval or tool calls. Your team keeps its models and orchestration and stops maintaining the parsing layer.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your Microsoft session described deploying GenAI assistants for H&R Block associates and customers on .NET and Azure.
- Pain: What preparation does a client document need before its facts become a usable tool response for an assistant?
- Solution: Reducto’s APIs turn the document into structured fields with source references that your application can use. Where the task spans several documents, Atlas adds configured comparisons and exception review, so the assistant can receive prepared evidence while your team keeps control of the application and orchestration.

</details>

## 17. Janae Nicholson (Manager Data Science)

Hi Janae,

Your hiring posts describe a team that takes AI and ML into production systems, not just prototypes.

When a model depends on data from client documents, how much of your team's time goes into cleaning up what comes out of the PDFs?

Reducto turns PDFs, scans and tables into structured data with page citations, so features come from clean inputs you can audit. Your data scientists spend their time on models rather than on parsing.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your hiring posts describe a team developing and deploying AI and ML in production systems.
- Pain: Which document-derived inputs need human review before production use, and how does your team make that call consistently?
- Solution: Your team’s preparation checks can be configured in Reducto Atlas, with flagged records separated for review and the underlying evidence attached. Engineers and reviewers work from the same defined checks, making it clearer which facts are ready for the production handoff and which cases still need attention.

</details>

## 18. John Towle (Director, Global Retail Operations)

Hi John,

You were part of September's Fund Her Future launch, which pairs grants with bookkeeping, payroll and tax support.

When a small-business client starts with H&R Block, how long does it take to sort their statements and receipts before the real work begins?

Reducto reads bank statements, receipts and prior returns, organizes them by month and category, and cites the page behind each figure. Your teams start the engagement with the client's numbers already in order.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: The Fund Her Future announcement connects your work with small-business support across tax, bookkeeping, payroll and compliance.
- Pain: Who checks that the records cover the right periods and the outstanding requests are clear before a small-business client moves between services?
- Solution: For the service handoff, Reducto Atlas can organize the supplied records by client and period, check an agreed checklist and prepare the outstanding items for review. The receiving team gets a readiness sheet with the records and open requests together, helping operations make that transition more consistent.

</details>

## 19. Christopher Linderwell (VP, Consumer Tax Products)

Hi Christopher,

Your team built AI Tax Assist, and in February you launched the Creator Suite for self-employed creators.

When an online customer uploads a messy consolidated 1099 or K-1, how often does it end in manual entry or a handoff to Tax Pro Review?

Reducto reads those documents, including long brokerage statements and scans, and returns the figures as structured data with page citations. More uploads can flow straight into the return, and the ones that go to a tax pro arrive with the source lines marked.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your published portfolio includes AI Tax Assist, Online and Tax Pro Review, where self-service can lead into expert help.
- Pain: What context has to be assembled before a tax expert can review a complex upload handed over from a digital customer?
- Solution: Reducto can prepare the document facts and source references through its APIs, with Atlas available for packet-level checks and exception preparation. The expert handoff can contain the relevant evidence and unresolved items together, helping the product team carry useful context from self-service into review.

</details>

## 20. Benjamin Kite (AI & ML Leader)

Hi Benjamin,

Your AI and ML team works with some of the hardest documents there are: consolidated 1099s, K-1s and phone photos of W-2s.

How much of your team's effort goes into getting reliable data out of those documents before a model can use it?

Reducto handles that layer, turning forms, tables and scans into structured output with page citations through one API. Your team can put its time into the models and products instead.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your AI and ML solutions remit brings the quality of prepared inputs into the same conversation as model behavior.
- Pain: When an AI solution uses figures from several documents, what does a reviewer need to see before accepting the assembled result?
- Solution: For that acceptance step, Reducto Atlas can gather the stated figures, compare the relationships you specify and present a source-linked reconciliation table. The reviewer sees the supporting values and unresolved differences alongside the assembled result, giving your team concrete evidence for deciding whether the output is ready for use.

</details>

## 21. Piritta van Rijn (Chief Product Officer)

Hi Piritta,

Your post about co-creating products with tax professionals and the retail team stood out.

When you sit with tax pros, how much of their time do they say goes to reading and keying client documents?

Reducto reads W-2s, 1099s, brokerage statements and K-1s and returns the figures as structured data with page citations. Tax pros confirm numbers instead of typing them, which gives them more of the appointment with the client.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your post about co-creating with tax professionals connects product decisions directly to the work they do with clients.
- Pain: In co-design with tax pros, which parts of document preparation help them most before a client conversation?
- Solution: With Reducto Atlas, a product team can configure a packet’s preparation checks and give tax pros the source evidence, discrepancies and follow-up items together. That makes the proposed change tangible for co-design: professionals can show which parts help them prepare and which still create unnecessary review.

</details>

## 22. Mike Halvorsen (VP, Customer Experience)

Hi Mike,

In your People of Product interview, you talked about where AI fits and when a client needs a human expert.

When a client's question is about their own documents, how often does the expert have to ask them to resend or explain something?

Reducto reads the client's uploaded forms and pulls the relevant figures with page citations, so the expert sees what the client sees. The conversation starts from the client's actual documents instead of a recap.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: In your People of Product interview, you discussed trust in AI and routing complex interactions to a human expert.
- Pain: When a document question reaches that expert, what context needs to come with it so the client does not have to start over?
- Solution: For the specialist handoff, Reducto Atlas can prepare the relevant source facts, conflicting information and unanswered questions into a brief. The human receives the evidence behind the handoff, giving the customer-experience team a concrete way to preserve context while keeping the expert visible and responsible for the advice.

</details>

## 23. Tiffany Mason (Chief Financial Officer)

Hi Tiffany,

Finance Forward is bringing AI into H&R Block's finance work, and most of that work still starts with documents.

How many people in finance still spend part of each close reading invoices, contracts and statements to key in numbers?

Reducto reads them, scanned or digital, and returns the figures as structured data with a citation to each page. Your team reviews exceptions instead of retyping, and every number has a source an auditor can check.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Aubrey Holden credited your support for Finance Forward’s transformation and AI-enablement work.
- Pain: Across finance review packages, how do leaders see which have the required support and which still have unexplained differences before approval?
- Solution: For that overview, Reducto Atlas can group the supporting records by package and show the results of agreed completeness and reconciliation checks. Finance receives a consistent view of ready packages and outstanding evidence, helping leaders direct follow-up to the items that need attention while reviewers retain approval responsibility.

</details>

## 24. Brian Bustos (Director of Design – Experience Strategy and DesignOps)

Hi Brian,

Your portfolio shows the assisted-tax and MyBlock experiences your team designed for clients and tax pros.

When a tax pro doubts a number pulled from a client's form, how many clicks does it take them to see the original?

Reducto returns every extracted value with the page and position it came from, so your interface can show the source next to the number. The tax pro checks it at a glance and moves on.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your portfolio describes assisted-tax workflows, MyBlock foundations and tools connecting clients with tax professionals.
- Pain: When a tax pro encounters a questionable figure, how does the experience help them see its source and understand what needs correcting?
- Solution: Reducto’s APIs can supply structured fields and source locations for an application’s review experience; Atlas adds configured packet checks where useful. The design team gets a specific evidence-and-exception handoff to work with, so the correction flow can put the questionable value, source passage and required reviewer action together.

</details>

## 25. Nathan Rigney (Director of Product Management)

Hi Nathan,

Your HomeLight interview on the paperwork behind a home sale was a good reminder of how many documents land on one return.

When a client uploads closing statements and 1099-S forms, how much of that is still read and keyed by a tax pro?

Reducto reads closing statements, 1099-S and brokerage forms and returns the dates and amounts as structured data with page citations. Your upload flow can show the tax pro what was found and what is still missing.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your HomeLight interview walked through the paperwork behind home-sale taxes, including records clients may need to gather.
- Pain: How does the upload experience help a professional spot a missing home-sale record or a figure needing clarification?
- Solution: For home-sale paperwork, Reducto Atlas can sort the uploaded records, extract the relevant dates and amounts, and compare the packet with an agreed checklist. A professional receives a source-linked preparation sheet and specific follow-up items, putting the gaps and their supporting documents together before the client conversation.

</details>

## 26. Cheyanne Swarthout (Director, Operations Excellence & AI Workforce Transformation)

Hi Cheyanne,

Your team is bringing AI into how H&R Block associates actually do their work.

Which everyday task do associates most want AI to take off their plate: reading client documents, keying data, or something else?

Reducto reads tax forms, statements and scans and returns the figures as structured data with page citations, so associates check numbers instead of retyping them. It gives your adoption work a practical example associates see in their own appointments.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Colleagues’ accounts of your AI Democratization and Operational Excellence work connect associate adoption with how the work gets done.
- Pain: How do colleagues learn a common set of document-preparation checks and recognize when an exception needs review as they adopt AI?
- Solution: Atlas lets a team build its preparation rules into the document workflow and show the evidence behind flagged items. Reducto gives colleagues a common checklist and review process to follow, making the operating standard concrete enough to demonstrate during training and reinforce when an unusual case comes up.

</details>

## 27. Jason Lenhart (Chief Technology Officer)

Hi Jason,

Your engineering teams build H&R Block's consumer and small-business products, and every one of them takes in client documents.

How much engineering time goes into maintaining document parsing across those products each season?

Reducto turns tax forms, statements and scans into structured data with page citations through one API. Your engineers build on a shared document layer instead of keeping separate parsers alive.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: H&R Block’s leadership announcement described your engineering remit across scalable consumer and small-business products.
- Pain: Which document capabilities do those product teams maintain separately beyond extraction, such as packet checks or preparation for human review?
- Solution: Reducto Atlas combines document classification, configured comparisons and exception review in one workflow your teams can inspect. Engineering gets a defined preparation process and structured result to build around, making the reusable work clearer when deciding which parts belong in your applications and which do not need rebuilding.

</details>

## 28. Melissa Alger (Group Product Manager)

Hi Melissa,

You test the tax-pro experience as someone who has prepared returns yourself.

In a typical appointment, how much time does a tax pro spend keying numbers from a client's brokerage statement or K-1?

Reducto reads those documents and returns each figure with a link to its page, so the tax pro confirms numbers rather than typing them. It's a change you could test with a few tax pros in a single session.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your post about testing the tax-professional experience brings a practitioner’s perspective to product decisions.
- Pain: Which checks does a tax pro repeat before they feel comfortable using the prepared facts in an apparently ready packet?
- Solution: Those preparation checks can sit next to the extracted facts and their source pages in Reducto Atlas, with discrepancies gathered for review. A tax pro can inspect and correct the handoff in one review workspace, giving you a concrete way to judge whether the preparation is useful in an actual appointment.

</details>

## 29. Lauren Fallon (Senior Product Manager, DIY, Global Consumer Tax)

Hi Lauren,

In DIY, every document a customer can't import turns into manual entry for them.

Which uploads do DIY customers struggle with most: brokerage statements, K-1s, or photos of paper forms?

Reducto reads those documents, including phone photos and 100-page consolidated 1099s, and returns the figures as structured data with page citations. More customers can import instead of typing, and they can see where each number came from.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your product work sits in H&R Block’s DIY consumer-tax portfolio, where customers prepare and check their own information.
- Pain: If an uploaded document needs clarification, how does the customer learn which information was found and what they still need to provide?
- Solution: Reducto’s APIs can prepare structured fields and source references for an application’s upload experience; Atlas can add packet checks when a review workflow is needed. The product team gets concrete found, missing and uncertain items to design around, making the next request for information more specific to what the customer uploaded.

</details>

## 30. Kyle Donaldson (Chief Technology Officer, Software Engineering and Infrastructure)

Hi None,

You spoke on the Enterprise AI panel in Kansas City in May as CTO for US Tax.

Across retail, DIY and the data platform, how many separate document parsing pipelines do your teams run today?

Reducto turns tax forms, statements and scans into structured data with page citations through one API that both DIY and assisted flows can call. That gives US Tax one document layer to maintain instead of several.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your US Tax technology role and Enterprise AI panel participation span the systems behind different tax experiences.
- Pain: Where do assisted and DIY applications need different handling when the same document produces an uncertain or conflicting result?
- Solution: Reducto’s APIs provide structured document facts for application-controlled flows; Atlas adds packet comparisons and a review workspace where that extra preparation is useful. That gives the architecture team two distinct ways to handle the evidence, with the preparation and review path chosen to suit each experience.

</details>

## 31. Helen Robb (Director of Product Management)

Hi Helen,

You lead product for Spruce, H&R Block's mobile banking app.

Does Spruce ever need customers to send documents like pay stubs or statements, and who reads them today?

Reducto reads pay stubs, bank statements and similar documents and returns the details as structured data with page citations. If documents slow down an onboarding or support step, that is the work it takes off a person's desk.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your published Spruce product work focuses on financial wellbeing through the mobile banking experience.
- Pain: Where support does need a statement or other client document, how is the relevant evidence prepared before a specialist reviews the case?
- Solution: For that kind of support workflow, Reducto Atlas can organize the supplied files and prepare selected dates, amounts and unresolved inconsistencies with their sources. A specialist receives a focused evidence sheet for the conversation, while your team defines whether the process is useful and keeps every account decision in its existing controls.

</details>

## 32. Maria Clarissa Fionalita (Machine Learning Engineer)

Hi Maria,

Machine learning at H&R Block depends on the data pulled from client tax forms, which you know from the accounting side too.

How much of your time goes into cleaning up text and tables from PDFs before a model ever sees them?

Reducto turns PDFs, scans and tables into structured output with page citations through one API. You start from clean, traceable inputs and can check any value against its page.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your background combines accounting and taxation with LLM work on generating reports from evidence.
- Pain: When an AI-written preparation summary combines several documents, how do you catch an omitted fact or a statement the sources do not support?
- Solution: In Reducto Atlas, a document agent can work from extracted facts and the source files to draft a structured preparation summary. Pairing it with explicit missing-item and consistency checks gives a reviewer the supporting evidence and open questions, so they can assess the narrative before it becomes part of a client handoff.

</details>

## 33. Bob Crawford (Technology Manager)

Hi Bob,

When we paused in September, you mentioned wanting to pick this back up once the team had room.

With filing season close, are mixed brokerage statements still the documents your Azure setup handles worst?

Reducto reads those consolidated statements, splits them into their 1099-B, DIV and INT sections and returns each figure with a page citation. Your team gets structured data to map into H&R Block's systems, and checks across documents become a simple comparison.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: In June, you described Azure handling W-2s well, with mixed brokerage packets and cross-document checks still worth exploring.
- Pain: After the current extraction and tax-law checks, which brokerage discrepancies still require a professional to reopen the source documents?
- Solution: For the brokerage packet, Reducto Atlas can group related forms, compare agreed fields and prepare a source-linked discrepancy list for review. Your team gets structured facts and flagged differences that it can map into H&R Block’s systems, with the document evidence ready for the professional to inspect.

</details>

## 34. Andrew Bussone (Director, Accounts Payable at H&R Block)

Hi Andrew,

Your posts about Coupa and digitizing AP show how far H&R Block's payables process has already moved.

Which invoices still end up with someone reading the PDF and keying it in, even with Coupa in place?

Reducto reads invoices, statements and receipts, including scans and odd layouts, and returns the header and line items as structured data with page citations. Your team gets those exceptions as clean data instead of retyping them.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your posts about Coupa, digitization and process improvement overlap with the cross-functional Finance Forward work Aubrey described.
- Pain: Around the purchasing tools already in place, which invoice-support differences still need someone to gather files and explain the mismatch?
- Solution: Around that purchasing workflow, Reducto Atlas can compare the specified invoice and supporting-order fields and prepare a source-linked variance schedule. Finance or procurement receives the differences and supporting evidence together for review, with the approval and subsequent action remaining in its existing purchasing process.

</details>

## 35. Scott Manuel (Chief Strategy & Operations Officer)

Hi Scott,

Your remit spans AI, operations and customer care, three areas that all run on client documents.

Which document-heavy process would you most like AI to take on before filing season: intake, review or client follow-up?

Reducto reads tax forms, statements and scans and returns the figures as structured data with page citations, so people check numbers instead of retyping them. It gives your teams one document layer to build AI on across products and operations.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your published remit brings AI, product engineering, operations and data science into the same operating agenda.
- Pain: When those teams automate document work, how do they agree what is ready for use and who owns the remaining exceptions?
- Solution: Atlas makes the preparation sequence explicit: organize the records, apply agreed checks and present unresolved items for human review. Reducto gives operations and engineering a shared view of the evidence and remaining work, making accountability at the handoff clearer before the output moves into a business process.

</details>

## 36. Alison Flores (Director, The Tax Institute)

Hi Alison,

Your guidance in the 2026 tax season quotesheet walked filers through the new and changed forms.

With 1099-DA forms now coming from crypto brokers, how much of your team's review is reading new form versions line by line?

Reducto reads both versions of a form or instruction set, lines up the fields and lists what changed with page citations. Your team starts from the differences, and tax interpretation stays with the Institute's experts.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your guidance in H&R Block’s 2026 quotesheet explains changing tax forms and what filers need to understand.
- Pain: When a form changes, how does the content team compare the new wording with the prior version and find the passages needing expert review?
- Solution: A Reducto Atlas workflow can extract selected sections from both versions, compare the specified fields and prepare a source-linked change table. Your team gets the wording and differences together before updating guidance, with tax interpretation and publication approval staying with the content experts.

</details>

## 37. Sameer Agarwal (no title in Salesforce)

Hi Sameer,

You've talked publicly about automating H&R Block's tax documents on Azure.

Which documents still fall out of that pipeline to a person: consolidated brokerage statements, K-1s, or scans?

Reducto handles those layouts, splits multi-form packets and returns each value with a page citation through one API. It can sit behind the current pipeline for the documents it struggles with, so nothing gets ripped out.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: H&R Block’s published Azure Form Recognizer work and your Adobe platform session both connect document data with existing enterprise applications.
- Pain: After classification and extraction, where does checking consistency across documents still fall between the platform and the application teams?
- Solution: Atlas can group the extracted packet, run agreed comparisons and prepare the mismatches with links to the supporting pages. Reducto makes that checking step explicit, so the platform and application owners can work from the same facts and exceptions without treating extraction as the end of the process.

</details>

## 38. Liji Thomas (Director, Technology)

Hi Liji,

Your WomenTech talk on evaluating agent workflows for completeness and safety is why I'm reaching out.

When an agent gets a tax answer wrong, how often does the problem trace back to what it read from the client's documents?

Reducto turns tax forms and statements into structured output with a page citation on every value, so an agent's inputs can be checked. Your evaluations can then separate document errors from reasoning errors.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your WomenTech session connects agent quality with orchestration, completeness and safety across the workflow.
- Pain: When a document-backed agent reaches a confident answer, how does your team see which supporting facts are missing or contradictory?
- Solution: With Reducto Atlas, a document workflow can gather cited facts, check an agreed evidence list and flag unresolved conflicts before an agent uses them. The reviewer receives the supporting evidence and open questions together, with the intermediate checks available to inspect when an evidence-dependent step fails.

</details>

## 39. Monika Mehrotra (SVP, Operations & Technology)

Hi Monika,

Your portfolio covers financial-products operations, fraud prevention and global systems, all of which run on documents.

Where do your operations teams still read documents by hand to approve or verify something?

Reducto reads statements, forms and scans and returns the key details as structured data with page citations. Your teams review the flagged items instead of reading every document.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: H&R Block’s leadership announcement connects your operations and technology work with financial products, infrastructure and global systems.
- Pain: When an operations case needs supporting documents, how does it reach the right specialist with the relevant evidence already organized?
- Solution: A Reducto Atlas workflow can classify the supplied records, prepare the selected facts and route flagged items into review. The operations team gets a consistent evidence package for the specialist handoff, making the preparation work explicit across teams before it is connected to any existing case system.

</details>

## 40. Julia Starchevsky (Group Product Manager, Digital Customer Experience)

Hi Julia,

Your Retail Systems hiring post focused on the digital tools that clients and associates both use.

When a client uploads documents before an appointment, how often does the associate still have to call them for something missing?

Reducto reads the uploads, identifies each form and checks it against the list your process requires, then lists any gaps with page citations. Clients get one clear request, and associates start the appointment with a complete file.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your Retail Systems hiring post connects digital client experiences with support for the people delivering the service.
- Pain: When an uploaded packet needs clarification, how do the client and the associate get the same specific list of what is missing?
- Solution: After classifying the uploads, Reducto Atlas can compare them with the record list your process requires and prepare the gaps for an associate to review. The resulting checklist gives the product team a concrete handoff to design around, with the missing item and available document evidence behind each follow-up request.

</details>

## 41. Subin Krishna C (Software Engineer - AI/ML)

Hi Subin,

Document AI is your stated focus, so you've likely fought consolidated 1099 tables firsthand.

How much of your week goes into fixing table extraction on brokerage statements and multi-page forms?

Reducto parses those tables with their structure intact and returns every value with its page and position. You debug the agent's logic, not the parser.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your profile explicitly calls out Document AI, NLP and generative AI as areas of specialization.
- Pain: When a table extraction looks wrong, how much work does it take to separate a layout error from a field-selection error?
- Solution: Reducto’s APIs preserve table structure and return extracted fields with source locations, giving you the row and page behind a suspect value. Atlas can then apply the packet checks and collect exceptions for review, so you can debug document preparation separately from the downstream agent’s response.

</details>

## 42. Van Cline (Head of Product, Small Business)

Hi Van,

You lead accounting, payroll, invoicing, payments and advisory for H&R Block small business.

When a new client starts, how much of onboarding is someone sorting their bank statements and receipts?

Reducto reads statements, receipts and invoices and returns dates, amounts and vendors as structured data with page citations. Clients get set up from their own records instead of a manual catch-up.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your small-business portfolio brings accounting, payroll, invoicing, payments and advisory products together.
- Pain: Beyond the bank feeds and capture tools already in place, what has to happen before scattered client records are ready for an advisor?
- Solution: For small-business readiness, Atlas can organize receipts and statements by client and period, compare agreed totals and prepare an exception schedule for review. Reducto gives the accounting or advisory team the outstanding records and differences together, helping the product team improve the transition between the services in your portfolio.

</details>

## 43. Aditya Ajith (AI/ML Engineer)

Hi Aditya,

Your posts on AutoGen and where human feedback fits in agent workflows were a good read.

When one of your agents reads a PDF, how often do the errors come from the parsing rather than the agent?

Reducto turns PDFs and scans into clean structured output with page citations, through an API your agents can call as a tool. Bad inputs stop hiding inside agent failures.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your posts about AutoGen and human feedback discuss how agents work together and where people should intervene.
- Pain: What should a downstream agent receive from a document tool when the evidence conflicts and a person’s judgment is still needed?
- Solution: Before the next agent handoff, Atlas can prepare source-linked facts, apply explicit comparisons and collect unresolved items for human review. Reducto gives the developer distinct evidence, check results and open questions to pass forward, so the document tool can expose the uncertainty that the next step needs to handle.

</details>

## 44. Nicole Chang (Director, AI Biz Ops) — final Dec 7 version: familiar tone, bulleted updates, reconnect ask

Hi Nicole,

Hope you've had a good year. It's been about twelve months since you got the NDA done and pulled Nathan and Bob together, so I wanted to pick the thread back up.

We got a lot further with Bob's team over the summer, including a working draft-return workflow on mixed client packets, before things got busy on their side in September. Heading into filing season, is getting brokerage statements and K-1s into clean data still a priority for you?

A few updates since we last spoke:

- Document Agents: they read a client's whole packet, compare figures across forms, flag what's missing or doesn't match, and write a summary with the page behind every number for a tax pro to review.

- r-1 mini: our parsing at $1 per 1,000 pages, which matters at DIY volume.

- a16z intros: a global logistics company went from first call to its own proof-of-concept criteria in two months.

With the NDA already in place, it feels like a good time to pick up where we left off.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Third Dec 7 version (replaced)</summary>

- Solution: A couple of updates since we last spoke. r-1 mini brings our parsing to $1 per 1,000 pages, and our packet workflows now flag missing or conflicting forms with the page behind every figure. One of our other a16z intros, a global logistics company, went from first call to its own proof-of-concept criteria in two months. With the NDA already in place, we could start small with one document type.

</details>

<details><summary>Second Dec 7 version (replaced: read as if she didn't know us)</summary>

- Hook: a16z first connected H&R Block and Reducto last fall, and you helped get the NDA done and brought Nathan and Bob in with sample documents.
- Pain: Since then, we built Bob's team a working draft-return workflow on mixed client packets in July, before their bandwidth ran out in September. With filing season close, is turning brokerage statements and K-1s into clean, reviewable data still on your list for 2027?
- Solution: A few things are new on our side. r-1 mini brings high-quality parsing to $1 per 1,000 pages, which matters at DIY volume, and our packet workflows now flag missing or conflicting forms and cite the page behind every figure. Other a16z introductions have moved quickly too: a global logistics company went from an a16z event intro to its own written proof-of-concept criteria in two months. With the NDA already in place, a restart could start small, with one document type and your success criteria.

</details>

<details><summary>First Dec 7 version (rejected)</summary>

- Hook: You helped set up our evaluation with Nathan and Bob last December, from the NDA to the sample documents.
- Pain: A year on, is turning client documents into usable data still on the AI team's list for this season?
- Solution: Reducto now checks a full client packet as well as single documents, flagging missing or conflicting forms and citing the page behind each figure. A restart could be much lighter than last time, starting from one document type.

</details>

<details><summary>Previous copy (Nov 17)</summary>

- Hook: You coordinated the NDA, requirements and examples with Nathan and Bob during our earlier Reducto discussions.
- Pain: For a document workflow crossing product, engineering and operations, how do you make the required checks and final reviewer clear to everyone?
- Solution: In Atlas, the team can configure the agreed preparation steps: organize the packet, run explicit checks and present unresolved items for review. Reducto gives the participants a concrete output and a visible review step to agree on, making the requirements easier to discuss with the people responsible for the handoff.

</details>

## 45. Ian Thompson (Senior Data Scientist)

Hi Ian,

Your NLP and graph projects deal with relationships between facts, which is where tax documents get hard.

When two documents in a client's file show different numbers, how do you tell a real conflict from two different accounts or years?

Reducto extracts each value with its account, period and page citation, so related facts can be matched before they are compared. You get clean inputs for relationship checks instead of raw text.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your public NLP and graph-project background focuses on relationships that are harder to capture in a flat text response.
- Pain: When facts span several documents, how do you distinguish a real contradiction from two values referring to different entities or periods?
- Solution: Atlas can group records by the identifiers and periods you define, then compare the relevant fields with source references attached. Reducto gives the reviewer a structured set of related facts and specific differences to investigate, keeping unrelated records out of the same comparison when the matching rules distinguish them.

</details>

## 46. Phillip Miller (VP and Chief Information Security Officer)

Hi Phillip,

Your session on governing agentic AI applications focused on the controls around the model, not the model itself.

When a team wants an AI tool to read client tax documents, what does your review most need to see first?

Reducto links every extracted value to the exact page and position it came from, so what the system read and produced can be audited. We can share our security documentation and deployment options up front, so your review starts with evidence.

Open to connecting for 15 minutes next week?

Best,  
Vinnie

<details><summary>Previous copy (Nov 17)</summary>

- Hook: Your agent-security webinar listing focuses on governance of agentic applications, beyond the model itself.
- Pain: For a document-backed agent, what evidence does your review team need to understand the input, the configured checks and the human handoff?
- Solution: Reducto Atlas makes those preparation steps inspectable and presents extracted facts with source references and flagged exceptions. Security reviewers can examine a concrete document workflow and its outputs while assessing the access, retention and deployment controls required for the complete application.

</details>
