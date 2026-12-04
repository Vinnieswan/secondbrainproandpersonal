# Where peer tax and accounting teams found friction: 5 checks for your tax team

Draft for Fred De Letter, Plante Moran. Prepared Dec 3, 2026. Not sent.

Fred, as promised, here's what peer tax and accounting teams have told us. All quotes are verbatim customer statements from our calls. Each section ends with a yes/no question your tax team can check against what you already run. If a section gets a "yes," that's where a side-by-side test on your own ground truth would be worthwhile.

---

## 1. Global accounting firm, tax practice: very large K-1 packets, form changes every year, and exception review

**Friction**
- Hundreds of thousands of documents a year across private-client and mobility returns.
- Complex K-1 packets run to thousands of pages, and documents arrive in French, Korean and Japanese.
- Two big worries: reliability at that volume, and having to rework extraction logic every time a tax form changes.
- Reviewers need to jump straight to the source when a value has low confidence.

**Tried first:** Azure Document Intelligence, plus an in-house ground-truth and business-rule framework.

**Where they are:** evaluating Reducto on these requirements now. There are no results to share yet.

**In their words**
- "...the private, you know, taxes predominantly have the K ones and they can run into like 2,500 pages to be the complicated ones."
- "If there are tax forms changing next year, that's automatically taken care of. We don't have to like, you know, work our way backwards on that."
- "...for exception cases, if you want to really quickly look at the citations... maybe the score is low, in which case a human in the loop wants to take a look at that."

**Question for your tax team:** On your largest K-1 packets, and after an annual form change, does extraction still hold up without someone reworking prompts, skills or templates? When a value is low-confidence, can a reviewer jump straight to its exact location on the source page?

---

## 2. Top-10 US CPA firm: 90–100-page combined returns and messy financial workpapers

**Friction**
- Single PDFs of 90–100 pages that combine several tax forms.
- Client-supplied trial balances, general ledgers and sales-by-state sheets, many in Excel with no standard structure, merged cells and multiple column sections.

**Tried first:** Azure Document Intelligence and Microsoft Content Understanding, inside an in-house pipeline.

**What changed:** in their head-to-head schema extraction test on complex documents, Reducto came out "much better." They now run Reducto in production on their first workflows and are expanding.

**In their words**
- "...we'll also be having like really complicated combined tax forms, just in a single PDF itself like that might span across like, you know, 90 or 100 pages, just one single document."
- "...we were trying to make a comparison of the two, you know, with respect to schema extraction... from all these complicated documents. And I found Reducto to be doing much better."

**Question for your tax team:** When one PDF bundles 90+ pages of combined returns, or a client sends an unstructured Excel trial balance, do you get every field back correctly in one pass? Or does someone have to split, chunk or re-key it?

---

## 3. AI tax-preparation platform: replaced frontier-model parsing in production

**Friction**
- They parsed tax documents with a frontier model (Claude Opus) into Markdown for an agent that fills tax workpapers. Parsing was the costly, slow step.
- The agent couldn't show which page and location each value came from.

**Tried first:** frontier LLMs (Opus and OpenAI models) for parsing.

**What changed:** they moved parsing to Reducto, including citations that tie each value to its spot on the page without a per-form schema, and went live in production in October.

**In their words**
- "...really the thing that is expensive and time consuming is parsing."
- "We want to be able to, to really trace each value. That data doesn't exist."
- "We got the OpenAI spend down quite massively because of this added capability."
- "It seems the accuracy is higher, It's a more straightforward solution and the cost is lower."
- "...we went to production today... the parsing is an improvement from what we had before."

**Question for your tax team:** What do you spend on frontier-model tokens just to parse source documents before any reasoning happens? Can a reviewer click from a workpaper value to its exact location on the page, without a schema built for that form?

---

## 4. AI accounting platform: handwritten documents and tracing values back to the source

**Friction**
- Two bottlenecks: reading difficult handwritten client documents, and drawing accurate boxes around each value so reviewers can see where it came from.

**Tried first:** they evaluated several parsing vendors and an in-house approach that drew the source boxes itself.

**What changed:** Reducto stayed their primary production parser. In their evaluation it led on difficult handwriting.

**In their words**
- "...problem one is actually the OCR. Piece two is that we have to go back and draw bounding boxes around a bunch of the values to be like, this is where this number came from."
- "You guys were better at handwritten more difficult handwritten aspects..."

**Question for your tax team:** On handwritten or phone-photographed client documents, how often do exceptions come back? When they do, does a reviewer have to search the PDF by hand to verify the value?

---

## 5. Wealth-management platform for RIAs: mixed client packets without rewriting schemas

This one comes from a published case study, so it can be named.

**Friction**
- Thousands of mixed client packets: tax returns, trust and estate documents, brokerage statements and private-market documents.
- A three-person engineering team was handling them.

**What changed:** in production in under a week, using splitting, extraction and agent-in-the-loop review. Results:
- 5 hours saved per client per month
- 50% less manual data entry
- 3x more documents processed from Q1 to Q3

**In their words**
- "The split processing, agent-in-the-loop feature, and ongoing model improvements from Reducto expand our capabilities without forcing us to refactor our extraction schema."

**Question for your tax team:** When client packets arrive as one mixed PDF and their formats drift, how much engineering time goes into splitting rules and maintaining extraction schemas?

---

## If any of these is a "yes"

Take one hard sample set where you already have SME ground truth. Keep the same schema and expected answers, change only the document-processing step, and compare:
- critical-field accuracy
- whether each value is traced to its source
- reviewer effort
- total cost per accepted output

Happy to get on a call with whoever owns that workflow.

---

### Internal notes (remove before sending)

- **Who's who:**
  1. EY, evaluation stage. Gong call 6864329402471215100 at 21:54, 23:47 and 20:18.
  2. Baker Tilly. Gong calls 8032451043864611214 at 10:19 and 6274726355561273696 at 03:30. The testing took place in January 2026, against Content Understanding.
  3. Instead. Gong calls 4215862547850288674 at 09:28 and 11:58, 8795136913928731260 at 00:20 and 02:53, and 1222352567107009603 at 01:53.
  4. Basis. Gong calls 9200585897813121527 at 08:51 and 5219674988104537855 at 02:55.
  5. LEA, public case study at reducto.ai/blog/lea-reducto-case-study. It's anonymized above at Vinnie's request but can be named.
- **Quote check:** Claude compared every Gong quote above with the transcript on Dec 3, 2026. The LEA quote and metrics come from the published case study and weren't checked against the live page.
- **Not verified in Gong:**
  - Baker Tilly being "in production, expanding" comes from Devin's research and Salesforce.
  - The tax-prep platform also "tried OpenAI models" is inferred from the customer's OpenAI-spend comment.
- **Left out on purpose:**
  - EY's exact return counts and document volumes, which could identify them.
  - The Basis caveat that another vendor beat Reducto on long multi-page tables. Make no claim about multi-page tables.
  - Instead's remaining checkbox-mapping issues.
  - All ARR, deal stages, page-volume telemetry and Salesforce fields.
- **Before sending:** EY is a direct competitor and a current prospect, and its discovery details are confidential. Even anonymized, have the EY owner sign off.
