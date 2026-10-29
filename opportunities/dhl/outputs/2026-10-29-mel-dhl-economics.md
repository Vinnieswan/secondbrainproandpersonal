# DHL economics and win criteria — draft for Mel

Date: October 29, 2026 (America/New_York).

Original assistant draft and later wording revision preserved verbatim. No delivery to Mel verified. The 4–8 cents per-page range is a customer-reported cross-vendor range inclusive of an IT-services component, not a verified UiPath-only rate; currency, cost breakdown, volumes, savings and total program support cost remain unconfirmed. Supporting records linked separately.

[Full conversation](../transcripts/codex/01a1884d-5aaf-71a7-ba69-cbffd5a030d3.md) · [Source coverage](../sources/2026-10-29-economics-evidence.json)

## Original response

Mel — **the opportunity is to make document processing economical and reliable enough to roll out across DHL Supply Chain. We have a clear problem and an indicative cost baseline, but haven’t yet proven the savings.**

1. **What makes this a win?**
   Two outcomes: reliably split proof-of-delivery packets and extract their identifiers at an attractive cost per transaction; and extract warehouse delivery-note tables completely, including repeated rows and annotations, for matching against the warehouse management system. Filipe says UiPath generally handles the basic POD extraction—the issue is economics. For warehouse documents, missing rows and continual prompt tweaking are genuine capability gaps. He wants a reusable capability across Supply Chain regions, which gives us expansion potential. [October 27 call](https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1)

2. **What do we know about UiPath’s unit economics?**
   Filipe quoted **4–8 cents per page across UiPath, ABBYY and Microsoft AI Builder, including DHL’s IT-services service model**. He did not disclose UiPath’s standalone rate; currency and the exact cost breakdown remain unconfirmed. The problem is paying for every page when only one identifier is needed: a 15-page packet would imply **60–120 cents** at that range. Costs ultimately flow through to customers, so affordability affects adoption. Filipe cautioned against assuming savings translate directly into higher DHL margins. [Cost discussion, 18:37–32:21](https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1)

3. **What about the cost of supporting the UiPath program?**
   **We don’t yet have a quantified program-cost breakdown.** We know the quoted page price includes an IT-services component, but haven’t isolated licensing, implementation, maintenance, support staffing or human-review costs—or established which costs Reducto would actually eliminate. Monthly volumes and typical page counts were requested in the October 28 follow-up. We need those plus the support breakdown to build a defensible total-cost comparison. [Latest follow-up](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a183b383bf9f02d)

4. **What other solutions are they looking at?**
   The confirmed alternatives in use or explored are **UiPath IXP, ABBYY and Microsoft AI Builder**, alongside internally built **free OCR + Python/regex + LLM/agent workflows**. Those internal approaches have struggled with reliability. APAC also explicitly asked us to compare against **Image2PDF and XBU Document AI**, and Malaysia already has a split/combine solution. These are the competitive alternatives we know about; we haven’t established a formal vendor shortlist. [Customer’s comparison request](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a15f52d6ee6f876) · [Vendor/build discussion](https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1)

## Later wording revision

DHL already uses a broad range of solutions, with some deployed regionally and others standardized globally.

## Later Azure clarification

**He said Azure isn’t a focus for these use cases, but didn’t explain why.** His exact wording was:

> “We’re not exploring so much Azure tools for those type of use cases, especially on the automation scope.”

They do use **Microsoft AI Builder**, so this wasn’t a broader objection to Microsoft. I wouldn’t attribute it to cost, complexity or security without confirming.

Safe wording for Mel: **“DHL isn’t actively exploring Azure tools for these automation workflows; we haven’t yet established the reason.”**

[October 27 call, around 19:29](https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1)
