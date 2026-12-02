# Source: Copy of How to work with Adit

Provider: Google Drive · Document ID: 1OW-RV8qFGVQvknGEmaf1KWiaw8aiz5Eod1i49K-79MY

[Original](https://docs.google.com/document/d/1OW-RV8qFGVQvknGEmaf1KWiaw8aiz5Eod1i49K-79MY/edit). Retrieved 2026-12-02T03:15:53.827Z; last modified 2026-12-02T03:06:47.698Z.

Coverage: Full readable text returned by Google Drive fetch, including unrelated illustrative account example. Evidence only; the user explicitly directed selective adaptation and no pipeline/demo requirement. Original file unmodified.

﻿Want to run-through a deck or presentation with Adit? Here are some helpful tips to make it as efficient of a meeting as possible
Adit’s working style
* Async is preferred and usually most meetings can be async 
   * If you think he can give you feedback through comments or slack, rethink that meeting time 
* Prereads are great prior to a meeting so Adit can come prepared with feedback
* Adit is good on the fly and can naturally pick up wherever you need him to 


Before setting a prep meeting:
1. Make sure Cherrica is aware of the meeting with the external party and also knows you want to meet with Adit to go over your pitch or meeting
2. Do your research on the company, the people, the use case ahead of time and make sure it is shared with everyone 
3. Send out an internal calendar invite to Adit at the same time as your external meeting. In that calendar invite, include all necessary information
4. Put a slide deck together and demo pipelines 
5. Put in some time for a prep meeting if you feel like you still need it after getting async feedback or just need to talk through some things 
   1. Would do this if you want him to own certain slides or part of the presentation


Context in calendar invites 
Very brief : concise bullets 
* Who, any history with Reducto, who’s friendly 
* Pain points with solutions 
* What are they using currently 
* Business process we’re tied into (product, workflow)


Flag where Adit needs to jump in 
Put together slide deck and demo pipelines and note exactly where Adit needs to jump in
* Do you need him to give history, add color to specific points, get them excited?
**Adit is good at naturally jumping in where you need help both in the prep and in the actual meeting


More tips:
* Reach out to Melanie and/or senior AEs for guidance and advice 
* Don’t use actual meeting time to reiterate everything he already knows from the prep you’ve done
   * Use it to either ask questions or go over his slides and the flow of the presentation
Example - Context in cal invite 
  

People - all friendlies 
* Grace Taylor: engineer 
* Sam Cohn: software engineer
* Jivika Desai-Tsuruta: VP AI; controls the budget.
* Logan Farmer: deal professional; judges memo quality.


USE CASE
-  (BETA) Archie: their internal deal-intelligence platform for the Direct Lending/SLX desk
- Box data room > Reducto (parse, classify, extract) > Snowflake > 


End state (for now)
1. Posting memo - short PPT on what the deal is and why it fits; decides whether to staff it (our POC target: Revionics)
2. Pre-screen memo - PPT plus Excel screenshots; must update both the slides and the Excel model
3. Quick look memo - next stage of review
4. IC memo - full memo for investment committee approval


- How we're used today: parse every doc into a data layer; summary per doc so an LLM knows which docs to pull; standardize income statement / balance sheet / cash flow for Excel models
- Impact: faster, cheaper underwriting so analysts see more deals; every number traceable for MDs; one doc service for the whole firm


WHERE WE ARE
- Signed June: ~$41K; in production since July
- early Renewal / expansion: ~$110K/yr at $0.03/page 
- Backfill: 2 of 3 done, ~994K pages at 2.46c/page (under the 3c projected); 3rd waiting on Grace's cost check
- Upside: SLX backfill of ~60M pages plus 2 more business areas; they need a lower price to do all of it


PAIN POINTS BEFORE REDUCTO
- Sent pages one at a time to OpenAI Vision: didn't scale, broke on Excel
- Had to split pages manually and cap what users could upload
- Prompt-based extraction failed on big spreadsheets (dozens of sheets, cross-sheet formulas)
- Messy in-house parsing code, duplicated by another team
- Financial numbers they extracted had unknown accuracy; they want that to be our responsibility
- 73 Strings (portfolio monitoring) is slow and hard to use


WHAT THEY CARE ABOUT NOW
- Every number traceable to its source
- Output in their own template
- Our agent called from inside Archie or PowerPoint/Excel, not a new tool
- Predictable cost at backfill scale
