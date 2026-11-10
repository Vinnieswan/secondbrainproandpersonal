# DHL technical-win assessment — November 9, 2026

Preserved from [the originating visible chat](../transcripts/codex/01a1c254-21cf-71fd-871e-8ccc691190e3.md). This is an attributed analysis, not formal customer acceptance. The original November 6 email and cited meeting sources were not independently retrieved by this sync; direct links are retained below.

**You have strong evidence of a technical advantage, especially for POD splitting, but I wouldn’t call the technical win formally secured yet.** DHL’s regional users are impressed, and they’re now specifying operational behavior. What’s missing is explicit acceptance of the final workflow, a representative test, and an economic case.

I compared [Filipe’s November 6 email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1b0337920df5f5) with the [November 3 call with Ryan, Alexandre and Filipe](https://notes.granola.ai/d/d0e2c529-314e-45ba-8c6c-531795982934), plus the earlier working session.

**What Filipe’s email actually tells you**

His opening—“Our regional team was quite impressed”—matters because this is feedback from the business, relayed through Filipe, rather than just his personal reaction.

| Feedback | What it means for the deal |
|---|---|
| **Repeated barcode: keep the PODs separate.** The same ID can appear on separate documents or later uploads. | A business-rule correction. Matching barcodes alone cannot determine whether documents should merge. |
| **Two delivery notes without a separator: your split was correct.** Operations forgot the separator. | Direct customer validation that Reducto handles a real operational mistake. |
| **Misfiled Reckitt page: notify someone to confirm the regrouping.** | DHL sees value in detecting errors, but wants human approval for exceptions. Detection and a review flag still need to become a usable review workflow. |
| **Different customers mixed in one scan: add customer control.** Their current solution doesn’t check this. | The strongest differentiation signal: Reducto exposed a control gap they hadn’t fully recognized. It also introduces another acceptance requirement. |

[Ryan’s response that afternoon](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1b2052d06d649f) says the duplicate-barcode handling was corrected, the confirmed split retained, and the misfiled page grouped and flagged. He also offered customer identification/mixing checks. **Those are seller-reported changes; the thread doesn’t show DHL accepting the updated behavior yet.**

**How the call changes the interpretation**

The November 3 call establishes three important boundaries:

- **Filipe needs operations involved.** He explicitly said he wasn’t close enough to the POD operation to answer the grouping questions himself. His November 6 email closes some of that gap, but the operations owner still matters for final acceptance.
- **The warehouse POC stops at extracted output.** Filipe agreed DHL would handle downstream WMS comparison. Don’t make a complete WMS integration a prerequisite for winning the agreed extraction scope.
- **The formal test was still being defined.** The call ended with agreement to structure the test, including document count and what would give DHL confidence to deploy. That is evidence of an active evaluation, not a completed acceptance process.

For warehouse delivery notes, the four mandatory fields are now clear: **order number, item code, description and quantity**. But open questions remained around output formatting, lots, units, and whether adding optional fields affects accuracy. The positive November 6 feedback primarily validates **POD behavior**, not both use cases equally.

**Where I’d place the deal**

My assessment is **technical validation with positive business feedback, moving toward operational testing**.

The commercial hurdle remains material. In the [October 27 working session](https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1), Filipe explained that existing vendors can already extract much of the data. The problem is making it economically viable when DHL pays to process many pages just to retrieve one delivery number. He cited an all-in incumbent range of **4–8 cents per page**, including IT services—not a directly comparable vendor API price.

That means accuracy alone won’t secure the deal. You need a credible **cost per completed POD or delivery note**, including splitting, extraction and exception review. I didn’t find agreed pricing, confirmed volumes, a purchase commitment or formal technical sign-off in the reviewed exchange.

**What would let you claim the technical win**

1. Have Filipe and the operations owner accept the revised POD rules, including customer mixing and human confirmation.
2. Have Alexandre validate the API output and exception workflow. Ryan’s email confirms schemas and EU endpoint details were shared; that establishes enablement, not completed integration testing.
3. Agree a representative test and pass criteria for each use case: grouping correctness, field accuracy, completeness and review rate.
4. Confirm who signs off and what successful acceptance triggers commercially.

The most useful next question is: **“If the updated workflow passes the agreed operations test and the economics work, is there any other technical requirement preventing you from selecting Reducto?”**

You’ve earned a credible conversation about closing technical validation. I’d describe the position internally as **“strong POD validation and emerging differentiation; formal technical acceptance and commercial qualification still open.”**
