# Answers for Ryan — original delivered draft

Source: Codex chat 01a15f86-e32d-7137-b7c5-1391df25f0f6, completed 2026-10-21. Preserved verbatim; historical assessment, not updated deal status.

Here’s a draft you can send Ryan:

**1. Workflow and sample relevance:** On 10/14 they described construction project PDFs—scanned and searchable—with tables, room/building layouts, handwriting and signatures. Their production flow is **Landing parse → Markdown → attribute extraction**. The specific pain was preserving parent/child/subchild table relationships so they can flatten them correctly downstream.

Human content staff review the outputs today. They want reliable confidence scores **after extraction, before deciding whether a page needs human review**. We didn’t establish their current review rate or exact routing rules. [Call notes](https://notes.granola.ai/d/537313d0-ec14-4bcd-88f7-7fb6f56b01ab)

My assessment: the drawing sheets are relevant to their stated document mix, and the plumbing schedule is the strongest test of the hierarchy problem. The other sheets test broader parsing coverage. Bid tabs and spec books were examples I prepared; the call didn’t establish those as their actual workflows. We still need their target attributes/schema and expected answers to know whether the samples represent the full use case.

**2. “Value/token granularity” meant two separate asks:**

- **Bounding boxes per OCR token/word**, so they can highlight a specific word rather than an entire region.
- **Confidence for each exact extracted value or phrase.** Their example was: if the extracted page type is “Bill of Rights,” can we give confidence for that exact phrase? They explicitly distinguished this from parse confidence or bounding-box confidence. This is what they need for review routing; they currently use a custom confidence model as a workaround. [Call notes](https://notes.granola.ai/d/537313d0-ec14-4bcd-88f7-7fb6f56b01ab)

**3. Success criteria:** We got directional goals, **not agreed quantitative acceptance criteria**. They reported roughly **80–85% extraction accuracy**, varying by sample. They want better accuracy and confidence that reduces human-review workload. Cost matters, but they said breakeven was fine—and potentially a slight increase—if the overall accuracy/review economics improve.

We still need to agree on the representative test set, schema/ground truth, accuracy target, acceptable errors among automatically accepted results, review reduction and total cost. Those are the gaps to close Friday. The 90% routing threshold discussed was explicitly hypothetical. For context, the 10/14 call itself ended with a Tuesday follow-up; it didn’t establish a Friday criteria-setting commitment. [Call notes](https://notes.granola.ai/d/537313d0-ec14-4bcd-88f7-7fb6f56b01ab)

