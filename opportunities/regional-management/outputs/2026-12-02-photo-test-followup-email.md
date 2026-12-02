# Regional Management — photo-description test follow-up email (December 2, 2026)

Gmail draft created Dec 2, 2026 at Vinnie's request (to pverma@regionalmanagement.com, signature included, not sent): first draft (since deleted). Later replaced with the short note below. This replaces the email section of [2026-12-02-followup-email-and-call-script.md](2026-12-02-followup-email-and-call-script.md). The call script there is still useful.

**Context (user-reported, Dec 2):** Vinnie called Prabhash on Dec 2 and got no answer. Prabhash did pick up a call shortly before Thanksgiving (exact date not recorded; no Gong recording found). On that call he said he wants to test photos and see whether Reducto can describe them. They agreed this test can start while the NDA gets signed.

**Capability basis (docs.reducto.ai, checked Dec 2):**
- Parse returns an AI-generated description (`content`) for figure blocks, including photos ([Return Images](https://docs.reducto.ai/configs/parse/settings#return-images)).
- A figure-scoped custom prompt can tailor that description ([Customized Figure Processing](https://docs.reducto.ai/configs/parse/chart-extraction#customized-figure-processing)).
- Classify can use visual criteria ([Classify best practices](https://docs.reducto.ai/classify/best-practices#text-vs-image-based-classification)).
- JPG and PNG are supported input types.
- **Not verified:** how a full-frame phone photo, uploaded as its own file, is split into figure blocks. Ask Ryan to confirm the setup before the test.

## Current version (sent to Gmail draft, Dec 2)

Vinnie rejected the structured recap below: they had already spoken, so a formal "what we heard / how we can help" email read oddly. The Gmail draft was replaced with this short note. The in-place update dropped the Gmail signature, so a new draft with the signature was created and the unsigned one deleted at Vinnie's request: [current draft](https://mail.google.com/mail/?authuser=vinnie@reducto.ai#all?compose=thread-f:1883500156154606491%2Bmsg-a:r-4561672563223340053). The current draft ends "Thanks, Vinnie" followed by his Gmail signature.

**Subject:** Photo test

Hi Prabhash,

Tried you earlier today. Following up on our call before Thanksgiving: happy to start with the photo test while the NDA gets signed.

If you send over a handful of photos that are OK to share before the NDA, along with what you'd want described in each, Ryan and I will run them and walk you through the results. Would a quick call next week work for that?

And whenever the MNDA is ready, Mark (mark@reducto.ai) can sign it on our end.

Thanks,
Vinnie
[Gmail signature]

## Superseded version (not used)

---

**Subject:** Starting the photo test while the NDA wraps up

Hi Prabhash,

I tried you by phone today. Following up on our conversation before Thanksgiving: you wanted to see whether Reducto can describe the photos borrowers upload, and we agreed to start there while the NDA gets signed.

**What we heard**
- Borrowers send photos along with their documents, such as vehicle, odometer and VIN photos, and today someone has to review each one by hand.
- Before you settle the architecture, you want to see whether an automated description of each photo is reliable enough to help flag what's acceptable and what needs an underwriter's attention.
- You'd rather start testing now than wait for legal.

**How we can help**
- Reducto can generate a description of each photo, and we can tailor it with a prompt specific to your use case. For example: "Is the odometer reading legible, and what is the mileage?"
- Combined with Classify and Extract, those results can come back as structured JSON that feeds your decision engine.
- The test will show you, on your own examples, where the descriptions are good enough and where a person still needs to look.

**Next steps**
- Send us 10–20 photos that don't require the NDA (for example, a team member's car, odometer or VIN plate, or public sample images), plus a short note on what you'd want described for each.
- Ryan and I will run them and walk you through the results. Would 30 minutes on [day/time] next week work?
- In parallel, please send the MNDA to Mark Terwilliger (mark@reducto.ai) when it's ready, so we can move on to real documents.

Best,
Vinnie
