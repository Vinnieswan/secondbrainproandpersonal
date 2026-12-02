# Regional Management — photo-description test follow-up email (December 2, 2026)

Gmail draft created Dec 2, 2026 at Vinnie's request (to pverma@regionalmanagement.com, signature included, not sent): first draft (since deleted). Later replaced with the short note below. This replaces the email section of [2026-12-02-followup-email-and-call-script.md](2026-12-02-followup-email-and-call-script.md). The call script there is still useful.

**Context (user-reported, Dec 2):** Vinnie called Prabhash on Dec 2 and got no answer. Prabhash did pick up a call shortly before Thanksgiving (exact date not recorded; no Gong recording found). On that call he said he wants to test photos and see whether Reducto can describe them. They agreed this test can start while the NDA gets signed.

**Capability basis (docs.reducto.ai, checked Dec 2):**
- Parse returns an AI-generated description (`content`) for figure blocks, including photos ([Return Images](https://docs.reducto.ai/configs/parse/settings#return-images)).
- A figure-scoped custom prompt can tailor that description ([Customized Figure Processing](https://docs.reducto.ai/configs/parse/chart-extraction#customized-figure-processing)).
- Classify can use visual criteria ([Classify best practices](https://docs.reducto.ai/classify/best-practices#text-vs-image-based-classification)).
- JPG and PNG are supported input types.
- **Not verified:** how a full-frame phone photo, uploaded as its own file, is split into figure blocks. Ask Ryan to confirm the setup before the test.

## Current version (Gmail draft, updated Dec 2)

Vinnie asked for a version that references the year-end deadline, says how we can help, asks for a call this week or early next, and pushes things along. The signature HTML was carried over so the draft keeps it. [Open draft](https://mail.google.com/mail/?authuser=vinnie@reducto.ai#all?compose=thread-f:1883500156154606491%2Bmsg-a:r-4561672563223340053). Not sent.

The proposed times were open on Vinnie's calendar when checked Dec 2: Thu 12/3 10:00–15:45, Fri 12/4 10:00–16:30, Mon 12/7 14:30–17:00 ET. Ryan's availability was not checked. "Real documents by mid-December" is a seller proposal, not a customer commitment.

**Subject:** Photo test ahead of your year-end decision

Hi Prabhash,

Tried you earlier today. Following up on our call before Thanksgiving: you want the architecture and vendor list finalized by the end of the year, which gives us about four weeks. I want to make sure you've fully evaluated Reducto well before then.

How we can help:
- **Photo descriptions:** Reducto can describe each photo borrowers upload, tailored to what matters to you, like whether an odometer reading is legible and what it says.
- **Classification and extraction:** we sort uploads into your document types, flag the ones that don't belong, and return the key fields as structured data for your decision engine.
- **Hands-on setup:** Ryan and I run the tests with you, so you see where results hold up and where a person should still review.

To stay on track for year-end, here's what I'd suggest:
- **Kickoff call this week or early next (30 min).** Do any of these work: Thursday 12/3 at 2pm ET, Friday 12/4 at 11am ET, or Monday 12/7 at 3pm ET?
- **Before the call:** send a handful of photos that are OK to share before the NDA, plus what you'd want described in each, and we'll have results ready to walk through.
- **In parallel:** send the MNDA to Mark (mark@reducto.ai) so we can move to your real documents by mid-December and leave time to test before your decision.

Thanks,
Vinnie
[Gmail signature]

## Earlier short version (superseded)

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
