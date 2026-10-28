# Reducto <> DHL Supply Chain — POD POC Working Session

Provider: Granola
Source: https://notes.granola.ai/d/3bed5fc3-ff28-4868-8e47-0b2d36453cb1
Event: October 27, 2026, 11:00 AM America/New_York (2026-10-27T15:00:00.000Z)
Retrieved: 2026-10-28T15:15:14.426Z
Coverage: full available transcript; provider offset=0, truncated=false, total_chars=51240. This is transcript text, not a recording. Audio channel labels do not alone establish speaker identity; original labels and recognition errors retained. The recorder account is Vinnie Vaswani; microphone sharing is unknown.

[0:00] System audio (Ryan Clymer): Oh,

[0:00] System audio (Ryan Clymer): you know, in, uh, in the Bay, I think my hotel room's haunted.

[0:05] System audio (Ryan Clymer): Life is good.

[0:07] System audio (Ryan Clymer): I'm kidding. It's a very, it's a very old hotel, very creaky at night, you know.

[0:11] Microphone: Yeah, well, I've been in that position. Philippe, my friend, good afternoon. How are you?

[0:15] System audio: No.

[0:17] System audio (Filipe Macias Franco): All right, all

[0:19] System audio (Filipe Macias Franco): right, yourselves.

[0:21] Microphone: Yes, we are. I am good. I'm good. Um, how was your weekend?

[0:27] System audio (Filipe Macias Franco): Good. My mom

[0:29] System audio (Filipe Macias Franco): just came from Brazil to stay with us for, for some weeks, so

[0:34] Microphone: Nice.

[0:35] Microphone: So you're based out of Brazil or Germany?

[0:38] System audio (Filipe Macias Franco): Germany, so, but I'm originally from Brazil, so

[0:41] Microphone: Nice.

[0:43] Microphone: Nice. We're in Brazil, Rio, or, um, Yes, very nice.

[0:47] System audio (Filipe Macias Franco): São Paulo, São Paulo, yeah.

[0:51] Microphone: I'm overdue for a trip to Brazil. I worked with a number of clients in previous roles who are from Brazil, Nubank specifically.

[0:59] System audio (Filipe Macias Franco): Okay,

[1:01] System audio (Filipe Macias Franco): okay.

[1:02] System audio (Filipe Macias Franco): Nice, nice.

[1:02] Microphone: Uh, Yes, Nubank is a wonderful story. I love, I love how everybody uses Nubank.

[1:09] System audio (Filipe Macias Franco): Crazy

[1:10] System audio (Filipe Macias Franco): story, but it kind of reflects how Brazil works.

[1:14] Microphone: Exactly. All right, easy, everything on WhatsApp. It's, it's, it's similar to India's UPI. It's, it's, it's, it gives access to banking solutions and credit that I think is was desperately needed for obscure parts of Brazil. So it's a fantastic story, Brian. If you never learned about Nubank, you must. It's, it's, it's, uh, It's a financial miracle.

[1:40] System audio (Ryan Clymer): I will put

[1:41] System audio (Ryan Clymer): that on my to-do list.

[1:43] Microphone: Yes. Hello, Alexandra, how are you? Good. So I know we have some time here, uh, Philippe. I know, uh, we're still waiting for that agreement to get signed.

[1:48] System audio: Hey, Ron.

[1:57] Microphone: Um, correct.

[1:58] System audio (Filipe Macias Franco): Yeah, but we still have the

[2:01] System audio (Filipe Macias Franco): NDA, so I don't think it's going to take much longer for the agreement to be signed. So I sent also to, yeah, so to our legal team, so to review your comments. But I think we can start, so I wouldn't delay that with the

[2:18] System audio (Filipe Macias Franco): NDA.

[2:12] Microphone: Mm-hmm.

[2:16] Microphone: Okay.

[2:18] Microphone: Got it. So I think, um, what would be a good use of time today as a working session is, um, now that we have the NDA signed, I'd love to just get a sense of like, you know, these POD packets you get. And then the intention here is to understand like the what exactly needs to be extracted so that at the end of the call, Ryan and I have an understanding of how to build a schema, what schema, what that schema should entail so that the fields are there and it's configured in such a way where you're able to reliably Inconsistently take.

[2:50] Microphone: Uh, really, sorry, extract those values.

[2:53] Microphone: Um, and of course I just think like timeline and from testing, I'm going to assume that we'll get the agreement done by this week.

[2:59] Microphone: Um, and of course, like we talked about the things we're testing as success criteria, I just want to recap that at some point in the conversation. But Philippe, anything specific you wanted to address on today's call?

[3:10] System audio (Filipe Macias Franco): No, I think,

[3:11] System audio (Filipe Macias Franco): yeah, I agree, I agree with your suggestion. So just for information, I got one more sample unfortunately only yet from one of the businesses I'm getting agreement with different units but the big corp

[3:28] System audio (Filipe Macias Franco): moves

[3:29] System audio (Filipe Macias Franco): slow.

[3:29] Microphone: No, I understand.

[3:30] System audio (Filipe Macias Franco): They're stakeholders. So yeah, so

[3:34] Microphone: And when you say business units, like, are you trying to just basically collect different samples?

[3:35] System audio (Filipe Macias Franco): Just let you

[3:36] System audio (Filipe Macias Franco): know.

[3:42] Microphone: Of proof of delivery from different, you know, organizations with the business, like whether it's from Spain or Germany or Italy. Is that correct?

[3:50] System audio (Filipe Macias Franco): That's right, that's

[3:52] System audio (Filipe Macias Franco): right.

[3:52] Microphone: Okay, and correct me if I'm wrong, DHL is structured in a way where every country, it's like its own separate subsidiary or entity, is that correct?

[4:02] System audio (Filipe Macias Franco): We

[4:02] System audio (Filipe Macias Franco): organize as, if I structure, yeah, so global, then we have regions, so we are distributed on Noram, Latam. Now we split Europe and MEA, so Middle East and Africa, UKI, APAC, and then within those regions, then you would have the clusters some of them are just straightforward. So Noram, Latam, they are single, just straight to the countries, right? So Noram with US, Canada, Latam with all the countries, but then we have some cluster like PAC, so which is Peru, Chile, and Argentina. Then Europe would have all of that as well. So pretty much like

[4:54] System audio (Filipe Macias Franco): that.

[4:48] Microphone: Got it.

[4:54] Microphone: Now, when— so now when you, let's say, want to suggest a solution or improve a process, is that specific to a unit you're working within, or is that going to ideally be rolled out across all of these regions you just described?

[5:10] System audio (Filipe Macias Franco): Ideally

[5:11] System audio (Filipe Macias Franco): rolled out as a business capability to the whole company.

[5:18] Microphone: Okay, got it.

[5:19] System audio (Filipe Macias Franco): So I'm addressing, so essentially I'm addressing each lead, so AI and data analytics lead in their regions, also stakeholders that we know better. So also directly with the business in some cases on their use cases for us to export the use case.

[5:40] Microphone: Okay, understood. Got it. All right, that helps. Um, I guess, do you have like a sample we could look at, uh, while we are on this call today?

[5:48] System audio: Yep.

[5:49] Microphone: Yeah, it's equal.

[5:50] System audio: Yeah.

[5:51] System audio (Filipe Macias Franco): Let me

[5:52] System audio (Filipe Macias Franco): share my screen.

[5:54] System audio (Filipe Macias Franco): Frame here.

[5:59] System audio (Filipe Macias Franco): Select their screen.

[6:04] System audio (Filipe Macias Franco): So I split between Case 1 and Case 2. So Case 1 being the split, right? So please let me know if you can see

[6:14] System audio (Filipe Macias Franco): my screen. Yep, that's it.

[6:17] System audio (Filipe Macias Franco): Yeah, so both of them, it's very similar to what we had before. So that I showed you before.

[6:13] Microphone: It's here. Yep.

[6:23] Microphone: Mm-hmm.

[6:24] System audio (Filipe Macias Franco): It

[6:25] System audio (Filipe Macias Franco): still does

[6:26] System audio (Filipe Macias Franco): not address the most stressful scenarios. But this is what I'm following up with her as well. So to kind of get those details. What you see here is a proof of delivery, so what also commonly called the delivery note as well, where then he can differ according to the customer. It can differ according to the carrier providing some more information and so on. Some validation in this case. What is that? Pallet control notes. So for some specifics, and then in this case they are doing a page separator.

[7:16] System audio (Filipe Macias Franco): So which is not necessarily true in every single use case, which I mostly would not expect this separator page. Yeah, to happen. So even if you could train it without considering that page separator to evaluate how it works, it might be even better. Because this is something that essentially then if you go to the next one, you're going to see, okay, again, delivery note. Kellogg's again, and then there is something else. Yeah, original tax invoice, and then the separator again, delivery note. This case it's just the delivery note, as you can see.

[7:56] Microphone: So the customer's paying for a separator just to separate the document?

[8:01] System audio (Filipe Macias Franco): No,

[8:01] System audio (Filipe Macias Franco): essentially you think of a carrier. Yeah, the carrier goes and then drives delivering all this stuff, but then They need the documents to prove that, okay, I got a signature that this was delivered with all the documents. And so the customer or whoever is receiving it, so the driver drives back to the warehouse and dumps a pile of paper. Yeah, here we go. Then what the business does, takes all that pile of paper, puts into a scanner.

[8:17] Microphone: Mm-hmm.

[8:37] System audio (Filipe Macias Franco): And then it scans everything.

[8:40] System audio (Filipe Macias Franco): So they will not separate document by document, scan and then name it and then place it. It would be very time-consuming or even worse, right?

[8:51] Microphone: Oh, got it.

[8:53] Microphone: Right.

[8:53] System audio (Filipe Macias Franco): So they get that huge pile of paper, they put it into the scanner. In this case, they are even putting in this separator page because they have this pile of separator pages spread out and then put it in between. But again, I don't expect this to always be the case. And then they just put it to the scanner and then it's just scanning everything.

[9:05] Microphone: Yeah.

[9:15] Microphone: Understood. So the separator is like a rudimentary way of splitting the packet, if you will.

[9:16] System audio (Filipe Macias Franco): The,

[9:17] System audio (Filipe Macias Franco): uh,

[9:20] System audio (Filipe Macias Franco): Correct, correct. But

[9:22] System audio (Filipe Macias Franco): again, it's not everywhere. And then you can see also the deviations of what you can actually face here again. So the delivery note, but then in this case they have a lot more documents. Yeah.

[9:21] Microphone: Yeah.

[9:35] Microphone: Yeah.

[9:36] System audio (Filipe Macias Franco): As, as we think

[9:38] System audio (Ryan Clymer): about Split here, would you want it split along the lines of what we're seeing here with the separator or more categorized by type of document? Like, and for the separator, what is actually being split? I see some like kind of duplicates or like the same type of document in different separated sections? Like, how are those being chunked? Like, what are those organized by?

[10:00] System audio (Filipe Macias Franco): Correct. So they are separated by the deliveries that the specific deliveries. Yeah, exactly. So this is what I meant by, okay, the driver goes and delivers in different locations and then they get collect signatures. Then once it's back, then it brings all those papers all together we need to separate by the deliveries, so by the delivery notes, because this is what the customer would like to see in case they would They need to find evidence. So if they need to validate the audits, so this is what they would just— okay, I have this delivery, let me open the document so that this has been

[10:45] System audio (Ryan Clymer): delivered and

[10:46] System audio (Filipe Macias Franco): you can see it. Okay.

[10:49] System audio (Filipe Macias Franco): The—

[10:49] System audio (Ryan Clymer): sorry, go ahead.

[10:51] System audio (Ryan Clymer): How much information

[10:54] System audio (Filipe Macias Franco): of the document? It's not necessarily that we need to do too much around the classification of every single document type. At least I would not try to address that as a major problem right now.

[11:13] System audio (Filipe Macias Franco): Because this can vary a lot. Yeah, I don't know even if they would have a classification of every single type of documents that they would expect. There are some other challenges that maybe Along the road we can discuss about, but this is the main challenge right now. So slicing the documents. As you can see more explicitly by the deliveries. So with the separator and extract the delivery note number or the proof of delivery number that then we can name the document and then you store it somewhere. Okay, and just to confirm, these all

[11:53] System audio (Ryan Clymer): regardless of regions should have some kind of node number or something that's like a unique identifier for the delivery, or does that vary sometimes as well? Naming

[12:04] System audio (Filipe Macias Franco): convention can change, document structure also might change, but there could be, yes. I would expect some structure on the name convention, Istio, even though it's not

[11:44] Microphone: Sorry, I'm gonna just— yeah.

[12:21] System audio (Filipe Macias Franco): We could have some variation.

[12:25] System audio (Filipe Macias Franco): But we should still be able to understand what we're dealing with.

[12:33] System audio (Filipe Macias Franco): Yep, understood. I'm thinking

[12:34] System audio (Ryan Clymer): more for the scenario where there's not a separator page, right? Like what's the commonality we build our kind of rule around, right? Like what can we kind of tell the model to make sure that it's pulling out or separating? Those specific areas. If there's some unique ID, that's great. That seems relatively easy. If it's more you need to like infer potentially that it's the same delivery, that adds a little more nuance to it, right? Yeah, yeah, I

[12:58] System audio (Filipe Macias Franco): agree, I agree. For instance, this one in between, which then it's kind of okay. It doesn't feel— it does not explicitly say, okay, delivery note or anything like that. Let me rotate.

[13:09] Microphone: Yeah, thank you. Oh my God, that's so much better.

[13:10] System audio (Filipe Macias Franco): Yeah.

[13:11] System audio (Filipe Macias Franco): Yeah, sorry, sorry, sorry.

[13:14] System audio (Filipe Macias Franco): But this one,

[13:16] System audio (Filipe Macias Franco): so I would

[13:16] System audio (Filipe Macias Franco): assume, yeah, so it doesn't explicitly say delivery note, but then it has a barcode number. But yeah,

[13:25] System audio (Filipe Macias Franco): it's a little

[13:27] System audio (Filipe Macias Franco): bit tricky.

[13:29] System audio (Filipe Macias Franco): Yep, and

[13:30] System audio (Ryan Clymer): one other follow-up question here. I noticed this one's in English. Would you expect multi-language as well? Are you going to have any samples in that case?

[13:39] System audio (Ryan Clymer): I'll try

[13:40] System audio (Filipe Macias Franco): to get it as soon as possible. Also for all the more challenging scenarios as well. So you can see that this one is even low quality of the scanner. But for sure, yeah, language variation would be there. So especially cross borders, especially in Europe, would happen quite often. Also I got suggested from 4 different use cases in APAC, one in Japan, one in Taiwan.

[14:21] System audio (Filipe Macias Franco): And the other 2 in Singapore, if I— from the original office, if I'm not mistaken, or one in Malaysia, but I don't know.

[14:32] System audio (Filipe Macias Franco): Japan for sure would be in Japanese. There are some others, so I need to get more details of those ones, but different languages

[14:43] System audio (Ryan Clymer): would come

[14:44] System audio (Filipe Macias Franco): across.

[14:45] System audio (Filipe Macias Franco): Yeah, it

[14:45] System audio (Ryan Clymer): makes sense. I'm speaking to a company in Japan right now and like there's even nuance around how like vertical Japanese is read, like right to left versus like typical kanji. So definitely get it. It's something we

[14:59] System audio (Filipe Macias Franco): can address.

[15:00] System audio (Filipe Macias Franco): Great. So for

[15:01] System audio (Ryan Clymer): what we need to pull out of the— I know you mentioned like naming convention for the files as well, and we talked about specific like node numbers or like particular kind of details that might be commonalities. What, what would we want to extract from maybe these particular sections like these split, you know, delivery documents?

[15:23] System audio (Ryan Clymer): Yeah, so

[15:24] System audio (Filipe Macias Franco): this is what I need to challenge a little bit more for them to provide me this detail. I would assume that then it comes to the delivery number. Yeah, so yeah. I don't know if this matches with the barcode in here. This is something that we would have to validate. So if I go all the way up in a better quality one.

[15:33] Microphone: Right.

[15:50] System audio (Filipe Macias Franco): It could be that it's most probably the delivery number in this case. Yeah. Okay, so I think we can

[15:58] System audio (Ryan Clymer): assume right now it will likely be the delivery number, but possibly some other details, and you're doing some digging to validate that with the business units. Is that fair?

[16:09] System audio (Filipe Macias Franco): enough. And again, just to reinforce the challenge that we have, right? So it's not that We have not explored these functionalities with other vendors. For instance, we also work with UiPath IXP. For this type of problem, they kind of can get the extraction right. Yeah. So also if, yeah, with the taxonomy and so on, the challenges or for this problem is really about, okay, so how do I actually make it efficient that I'm not having to Even if I'm paying for every single page, but then it's still commercially attractive because On other vendors pricing schema, it's all about price per page. Which then the business comes back and say, hey, no, but come on, you see, I have a document that has 7 pages in this case, and then I just need to extract, you know, this naming file that is always on the first page or whatever. So that makes it more difficult to justify. So we're trying to find a way to make it commercially viable for them.

[17:35] System audio (Filipe Macias Franco): Yeah, that's new.

[17:36] Microphone: So if I'm hearing you correctly, UiPath is able to extract the values successfully for the most part.

[17:43] System audio (Filipe Macias Franco): Yeah, I would

[17:44] System audio (Filipe Macias Franco): say so, yes.

[17:44] Microphone: And so the question is like, is there a way to ignore irrelevant documents and only extract what is needed?

[17:56] System audio (Filipe Macias Franco): Ignore irrelevant documents.

[18:01] System audio (Filipe Macias Franco): In the matter of, yeah, correct, correct. So somehow classify where then classification doesn't cost as much

[18:12] System audio (Filipe Macias Franco): as

[18:12] System audio (Filipe Macias Franco): extraction. Yeah, so in a way.

[18:14] Microphone: That's correct.

[18:15] System audio (Filipe Macias Franco): Yeah.

[18:16] System audio (Ryan Clymer): Or to

[18:16] System audio (Ryan Clymer): read this back, it's really a cost-benefit analysis, right? Like if a vendor was able to read everything and it was still so cost-effective that You know, there was no concern by the business, that would be okay as well, right? It's purely what is the value proposition here, right? That's correct. That's correct. Yeah.

[18:34] Microphone: Approximately.

[18:35] System audio (Ryan Clymer): Okay.

[18:37] Microphone: To solve this problem, how much or what's the cost per page that UiPath is charging you?

[18:45] System audio (Filipe Macias Franco): I don't

[18:45] System audio (Filipe Macias Franco): know if I can actually disclose that. Yeah. So that also because it does not come only with The charge per page that UiPath is charging us, but on the service model that's already introduced from the IT services.

[19:04] System audio (Filipe Macias Franco): So which already builds up to that price, but let's say that we are in the range between 4 to 8 cents. Yeah. So with all vendors that we have per page, and we're not talking only about UiPath, we're talking about UiPath, ABBYY. We're talking about AI Builder.

[19:29] Microphone: Mm-hmm.

[19:29] System audio (Filipe Macias Franco): So from Microsoft, we didn't throw that into document understanding because we're not exploring so much Azure tools for those type of use cases, especially on the automation scope.

[19:44] Microphone: Okay.

[19:45] Microphone: All right, so 48 cents. And I forgot to ask, and maybe I did, so I apologize.

[19:51] Microphone: But where is this information going downstream? Like, is it going to a database or some sort of workflow?

[19:57] System audio (Filipe Macias Franco): Correct. I mean, we have our portal which is called My Supply Chain Track and Trace, where then our customers would go exactly and track what their shipments are and what the status is and where the information that they need, where they can directly pull. So this is where then this would go to a document management system, right? So the document needs to sit

[20:27] System audio (Ryan Clymer): somewhere, but then

[20:29] System audio (Filipe Macias Franco): it's pulled directly from the system when the user needs to or when the customer needs to access that data.

[20:36] Microphone: Okay, got it. So it's going to a portal for the customer and they can see where the shipments are, where did it get delivered, who delivered it, when, whom, what, all the relevant details the customer would want to know on the status of their shipments essentially.

[20:39] System audio: Yep.

[20:49] System audio (Filipe Macias Franco): That's right,

[20:51] System audio (Filipe Macias Franco): that's right.

[20:51] Microphone: Okay.

[20:52] Microphone: Understood. So this is structured. Okay, Ryan, quick question for you.

[20:57] Microphone: Right.

[20:59] Microphone: Would this require a classify or split or a combination of both?

[21:04] System audio (Ryan Clymer): We would want

[21:06] System audio (Ryan Clymer): to use split today.

[21:09] Microphone: Okay.

[21:11] Microphone: Interesting. Okay, um, and as far as fields need to be extracted, Philippe, it is delivery number— or sorry, yeah, deliver order number and perhaps the barcode if it's separate from the actual delivery number.

[21:25] Microphone: Correct.

[21:27] System audio (Filipe Macias Franco): No, I think it's

[21:29] System audio (Filipe Macias Franco): majorly the delivery number. So the barcode value.

[21:34] System audio (Filipe Macias Franco): It's not necessarily Relevant.

[21:39] System audio (Filipe Macias Franco): In the cases, this is where I need to challenge back the business who provided me this sample so that I can understand exactly what is the information that they need. You can see this is the other sample that I shared the other day.

[21:54] System audio (Filipe Macias Franco): I need to validate what is a must-have for the document because again, here I have a delivery number with a naming convention followed by RRO or whatever but I don't know also if this is even a pattern or R0. So I need to double-check.

[22:18] Microphone: Okay.

[22:20] Microphone: Understood.

[22:20] System audio (Filipe Macias Franco): Yeah, I know.

[22:22] System audio (Filipe Macias Franco): Yeah, and

[22:22] System audio (Ryan Clymer): that's totally fine. There's also like questions around like these are just numbers, we just pull these out, right? But like if there's other fields that we should normalize in some way or like infer based on some details, right? That's all just part of setting up the schema. Right now it sounds quite simple, right? Like just delivery number. Let's find a name for the file or the, you know, the chunk, the delivery itself. But like there can be a little more nuance if we want to dig into that further fully.

[22:48] System audio (Filipe Macias Franco): Exactly,

[22:50] System audio (Filipe Macias Franco): exactly. So These for now, that's exactly my expectation. The challenge is How we make it cost effective. Yeah, so Obviously then we didn't explore with all the possible scenarios, all possible qualities without the separator page.

[23:11] System audio (Filipe Macias Franco): Yeah, we need to solve that problem.

[23:15] System audio (Filipe Macias Franco): Yeah, is it, uh,

[23:17] System audio (Ryan Clymer): No, I was going to say, is it fair to

[23:19] System audio (Ryan Clymer): say you've like ran a similar like proof of concept with UiPath then and some of these other vendors and like got reasonably okay results, but like just could not make the price?

[23:15] Microphone: Curious.

[23:17] Microphone: Good.

[23:28] System audio (Ryan Clymer): Like work for DHL?

[23:32] System audio (Filipe Macias Franco): Well, yeah, essentially what— it's not that we ran by them, so we discussed with them. So essentially they said, okay, I know, but you need to still know what is in the page, so you need to go on a page basis. So we cannot do much about it. Yeah, so if you have one-page document, yeah, you know your price. If you have 15-page document, you need to pay for 15 pages even though you just want a delivery number.

[24:05] System audio (Filipe Macias Franco): Yeah.

[24:05] Microphone: Right.

[24:06] System audio (Filipe Macias Franco): Number on the first

[24:07] System audio (Filipe Macias Franco): page.

[24:07] System audio (Filipe Macias Franco): And this is actually the criticism. And this is where, okay, yeah, let's see how we can actually try to figure this out. And I started to throw Into agents. Yeah. So to see how the outcome could actually work. Because essentially, okay, with agents I don't pay per paper, per page. Yeah, I pay for their reasoning and then the limits of pages. And so then that an agent can actually take so that then I started to see, okay, this kind of works, but it worked with a good quality document and I didn't stress too much. So this is where then we heard from Reducto and then, okay, let's see if the approach can be differently done and what is going to be the outcome. But other than that, what we were proposing is, okay, we can try it out, but to keep the prices low.

[25:07] System audio (Ryan Clymer): We would

[25:09] System audio (Filipe Macias Franco): use free OCR models.

[25:14] System audio (Filipe Macias Franco): Where then we just try to search for anchors for this specific use case. Okay, for this one, again, it's a good quality read separator. off you go, you know, okay, got it, 4 separators, yeah, then you can rely that at least if it identifies 2 times separator, it is separator, yeah, so and then you split it or go for the word proof of delivery and then you try to match the number that you find it in there based on specific anchors. But then again, it's really

[25:21] Microphone: Yep.

[25:55] System audio (Filipe Macias Franco): Not reliable.

[25:57] Microphone: Yeah.

[25:58] System audio (Filipe Macias Franco): Yeah.

[25:59] System audio (Filipe Macias Franco): And that was

[26:00] Microphone: Right.

[26:03] System audio (Filipe Macias Franco): That was like

[26:03] System audio (Ryan Clymer): regex kind of like style statements. You were just looking at the OCR output and kind of breaking them up. Is that reasonable to say, or were you using LLMs there as well for like the analysis? Well, no, yeah,

[26:16] System audio (Filipe Macias Franco): that's just whenever he would go with both. We actually tested with both. So regex would be easier whenever then regex would not be reliable enough, then we could throw it to the LLM, which would still be cheap. alone, right? But then, okay, we make an assumption that this is where we split the document and then we try to again use the more expensive. So the per page model again in the new page. Just see if then we find a new document, but it's not something that we can rely on, right? So it's— yeah, yeah, the OCR is like a foundation

[26:53] System audio (Ryan Clymer): too. If that's bad or like not correct, right, like that's going to throw off either path, right? Like the foundation of what's extracted, that initial structure is kind of fundamental. Exactly, exactly.

[27:05] System audio (Ryan Clymer): Okay, clear. Danny, I think you had a question.

[27:09] Microphone: That I was gonna ask, like, so we What is causing you and Kristen and the rest of the team to reconsider cost? At this moment versus, let's say, 6 months or 12 months ago?

[27:23] System audio (Filipe Macias Franco): It,

[27:24] System audio (Filipe Macias Franco): it was never disconsidered. So the problem is that we didn't have a solution for that. And that's where I started to look into agents to see if we could still bring the cost down. Yeah.

[27:43] Microphone: Right.

[27:45] System audio (Filipe Macias Franco): So we just didn't, we didn't have a solution for it. Some teams started to throw Python script. Yeah. So trying to again rely on regex and then some other LLM models or whatever so that they are pretty local. Some other teams are looking to even other solutions. So there's very because the organization is driven on the business more on the regional basis.

[28:18] System audio (Filipe Macias Franco): Then a

[28:18] System audio (Filipe Macias Franco): lot of the local teams actually are trying to solve the problem by themselves, and we are trying to then identify as much as possible and then try to bring those business capabilities but we never found a complete solution which

[28:38] System audio (Filipe Macias Franco): was

[28:39] System audio (Filipe Macias Franco): 100% clean.

[28:15] Microphone: Yeah.

[28:36] Microphone: Understood.

[28:40] System audio (Filipe Macias Franco): For this statement, even if I would come with the agent, it's not 100% clean, right? So because I don't have Or I didn't evolve enough to say, okay, so here is confidence level, here is yada yada, so that I can kind of break it down more precisely how to make it sustainable and reliable.

[29:05] Microphone: Got it. So it sounds like, if I'm hearing you correctly, teams and local teams are doing their best effort to solve this problem, right? And I heard like Abby, I heard UiPath, and I heard DocAI. So it's not like people aren't trying to solve this problem, but it seems like this is a growing problem and a problem present across the entire business down to the local level. And what you're trying to do is figure out a situation where you can get accuracy but also keep it economically viable so that you know, a team in Malaysia or a team in South America could use this solution and ensure they're A, getting the best results, but also B, at a price point that completely makes sense for the entire business, correct?

[29:46] System audio (Filipe Macias Franco): That's right, that's

[29:48] System audio (Filipe Macias Franco): right.

[29:47] Microphone: All right, and who eats those costs? Is it DHL, like the parent organization, or do they ultimately get charged back to these individual business units?

[29:57] System audio (Filipe Macias Franco): That would

[29:58] System audio (Filipe Macias Franco): ultimately get charged back to the customer.

[30:02] Microphone: Right, okay.

[30:03] System audio (Filipe Macias Franco): This

[30:03] System audio (Filipe Macias Franco): is where then

[30:05] System audio (Filipe Macias Franco): some of those needs to be funded by the customers themselves.

[30:11] Microphone: Wait, the customer pays for this extraction piece to then get the info on mysupplychain.com, if I heard that correctly?

[30:22] System audio (Filipe Macias Franco): Correct, correct. In some cases they would also, they would, because in some cases, so for you to have an idea, right? So it could be that they get it scanned, but then the documents themselves would be stored In a warehouse in a huge pallet. Yeah, so because it's, it's cheaper to print paper and then store in a pallet.

[30:46] System audio (Filipe Macias Franco): Yeah, then doing the whole extraction and storage.

[30:52] Microphone: Oh, understood. So this is like an added service, giving this information online to the customer that they pay for?

[31:00] System audio (Filipe Macias Franco): Correct. I mean, well, it depends on how you would see it, if it's an added service or it's an expected service, because the more and more they are expecting digitalization, right? So coming as by default.

[31:19] Microphone: So the— is it fair for me to assume that, or infer that, like, if the costs are attractive enough, that would result in better margins for DHL Supply Chain because this is ultimately a service you're providing to your customers? Thanks.

[31:43] System audio (Filipe Macias Franco): Not necessarily.

[31:46] System audio (Filipe Macias Franco): I wouldn't position Well,

[31:56] System audio (Filipe Macias Franco): It would be a shared

[31:57] System audio (Filipe Macias Franco): margin. Yeah, it would be a win-win, customer and DHL. So it would also depend on what you would see us and how the feature looks like, right? So because If it becomes a commodity eventually, it's not how we are making a margin, it's how we are actually delivering something that's already expected,

[32:20] System audio (Filipe Macias Franco): right?

[32:21] System audio (Filipe Macias Franco): So it's tricky. It's tricky to say it would allow us to have a better margin.

[32:18] Microphone: Yeah.

[32:24] Microphone: Right, it becomes less of a variable cost than just like a fixed cost that you have to provide to your customer. That makes sense. Okay, understood. So going back to the kind of the technical piece, like we still need to confirm like what values need to be extracted, but at a bare minimum we understand delivery number is definitely something that would need to be extracted from these docs, correct?

[32:30] System audio: Yep.

[32:31] System audio: Yeah.

[32:44] System audio (Filipe Macias Franco): Correct,

[32:46] System audio (Filipe Macias Franco): correct.

[32:45] Microphone: And was there another use case you wanted to share with us?

[32:47] System audio (Filipe Macias Franco): Yeah.

[32:48] System audio (Filipe Macias Franco): Yep,

[32:49] System audio (Filipe Macias Franco): that's the one with complex extraction. It's not that we are not able to extract with the UiPath as mentioned, but then there are some improvements, I would say, that we need to manage.

[33:04] Microphone: Okay.

[33:10] System audio (Filipe Macias Franco): Which we didn't stress enough, but I would like also to evaluate with you. These are also deliveries, but then it's a different story. So it's warehouse operations and not transportation operations anymore. Where in warehouse operations you can imagine, okay, I get a package, so I get a box, I have DHL box in here, but Inside of the box, I open it, I would have, or can be a pallet.

[33:16] Microphone: Okay.

[33:35] Microphone: Yes.

[33:45] System audio (Filipe Macias Franco): I have some delivery notes from who is actually delivering that, and I need to take that with the expected amount that I would— everything that I would expect from that specific order that I should receive.

[34:05] System audio (Filipe Macias Franco): All right, so essentially this is why you see so many annotations as well from the guys in the warehouse, because I can have any number of variants of this document with different annotations. In this case, where essentially they would say, okay, I'm getting 10 boxes of these and so on and so forth, right? So they are just checking if everything is matching and in order to eventually then get that extracted value. And they need to cross-verify with the order that is in WMS, so in our warehouse management system, to confirm that everything is correct.

[35:00] System audio (Filipe Macias Franco): All right, because they need to match.

[35:03] System audio (Filipe Macias Franco): Right, so because it's a 3-way match, so, or 2-way match, let's say, right? So I looked into the paper, I looked into the goods.

[35:12] System audio (Filipe Macias Franco): All right,

[35:12] System audio (Ryan Clymer): so what the

[35:13] System audio (Filipe Macias Franco): paper says, it should be what the goods look like, especially also if I have any damage. Yeah, so if I'm going to take something that's not damaged, partial part of the delivery. And then it needs to take that and then say, okay, what I have actually in my system that I was expecting to receive.

[35:35] Microphone: Okay.

[35:35] System audio (Filipe Macias Franco): Okay.

[35:37] System audio (Filipe Macias Franco): And for

[35:38] System audio (Filipe Macias Franco): this

[35:38] System audio (Filipe Macias Franco): particular case, and, but this is something that it's a kind of general, but this is this particular case, it's more challenging because the format And the suppliers that are delivering it, it's quite big. So because it's retail, so we have too many SKUs or units. So reference units that are stored in the warehouse, but also that are delivered by too many different companies. Right. So you can see this one, you can see that one that I showed those are just examples. And then

[36:23] Microphone: Mm-hmm.

[36:32] System audio (Filipe Macias Franco): It just keeps changing, right? Yeah,

[36:36] System audio (Ryan Clymer): from the Data side, would the problem be that because these tables have different columns and so many different variants that you're not able to match those up to like a data structure that aligns with your, your WMS? Or like, what, what's the, what's the like actual Yeah, we

[36:51] System audio (Filipe Macias Franco): didn't get to compare with WMS, but one of the points Was accuracy on the reliability of everything that was extracting. So on one hand, there were some scenarios where it was not extracting all the rows.

[36:32] Microphone: Okay.

[37:11] Microphone: Yeah.

[37:12] System audio (Filipe Macias Franco): So even from that, because we're talking about the type of goods, it could be that they would have Tomato sauce. Yeah. So, but then they would have 3 lines for the tomato sauce stuff, right? And it's not coming as a sum. So they are individual lines, but then the models that we're using, they were just kind of getting one line, assuming that everything else is kind of a given. So it's just a repetition and then it's excluding them, jumping to the next one, which then

[37:27] Microphone: Yep.

[37:52] System audio (Filipe Macias Franco): creates the problem, right?

[37:56] System audio (Filipe Macias Franco): Yep.

[37:57] System audio (Ryan Clymer): So this would almost be like in

[37:59] System audio (Ryan Clymer): that example you were showing, like you need to almost capture those line items with the like nested lot numbers specifically. Is that what I was seeing there correctly? And like this could vary you know, document to document.

[37:57] Microphone: Okay.

[38:14] System audio (Ryan Clymer): I mean, in

[38:15] System audio (Filipe Macias Franco): the end, it's about extracting everything.

[38:20] Microphone: Yeah.

[38:21] System audio (Filipe Macias Franco): Consider the variance of the document column or the document structure. Yeah. So because some of them can come with quantities and we already have some of those answers as well, so that then we can use this information to then look into our WMS. This is something that we didn't push forward to validate.

[38:49] System audio (Filipe Macias Franco): How the information is in our WMS, I would assume that for that level of matching, we might need an agent. Because the information does not— it's not necessarily matching with Unit ID, yeah, so that you would matching both systems. So some stuff would come from the company here.

[39:19] System audio (Filipe Macias Franco): Yeah, from the supplier, which not necessarily is matching exactly how it's written, 50 finger food pizza. Yeah, so in our system, which might be slightly differently written.

[39:33] System audio (Filipe Macias Franco): Yeah.

[39:34] System audio (Filipe Macias Franco): Yeah.

[39:34] Microphone: So good, right?

[39:36] System audio (Ryan Clymer): I was just

[39:36] System audio (Ryan Clymer): going to

[39:37] System audio (Ryan Clymer): say, like, the baseline, typically what we'll want to do to make sure, like, this extraction use case is successful is understand, like, Specifically the shape of data that you want out, Philippe, right? Like the actual schema that we end up producing. Like how should the data be presented back after we run the extraction essentially, as well as ideally some like ground truth examples from these files. Like if you could label at least for a couple of these files, and I know they're in different languages, but like, hey, this ties to this output we're trying to get to. Usually we can work backwards from that like ground truth or like that, you know, answer key more or less to build like a repeatable robust schema, like with a high accuracy clip. But I know we're kind of light on time here, but it's usually the process of making sure that we, we know how this data is shaped so we can repeat that as much as possible and not overfit either.

[40:28] Microphone: And

[40:29] System audio (Ryan Clymer): Yep.

[40:31] Microphone: Go ahead, Philippe. I had a comment, but go ahead.

[40:35] Microphone: Did you have something to say?

[40:38] System audio (Filipe Macias Franco): No,

[40:39] System audio (Filipe Macias Franco): no, I, I just agree. Yeah. So for this one, I need to follow up with the business. So it's been a while since we touched this one. I thought you would actually come through. So we, but I still understand that they have this demand. And it's not only particular to this business case. So for this unit, it's another. Locations as well, but I agree. I mean, this is more tailored, so for the use cases specifically, so how to, how and what to extract.

[41:16] System audio (Filipe Macias Franco): In comparison to the other ones where then we want to see and evaluate what we can deliver based on the document types that the business needs to slice it up.

[41:32] Microphone: So the first use case, it sounds like the values are static, right? The second use case, if I'm looking at— so it's like a— is— would you call this a packing list?

[41:33] System audio (Filipe Macias Franco): Mm-hmm.

[41:42] Microphone: Essentially.

[41:43] Microphone: Is that the right terminology for this? Or an inventory list or purchase order?

[41:49] System audio (Filipe Macias Franco): Yeah, it's kind of a

[41:51] System audio (Filipe Macias Franco): purchase order, but it's a delivery note in the end, a delivery note which matches a purchase order, an invoice. You could compare it with an invoice. Yeah.

[41:54] Microphone: Right.

[42:03] Microphone: I've done a lot of shipping in my time. It's been a while, but I used to import a lot of candles from China. Nevertheless, I used to see a lot of these documents. So I recognize this. I understand the complexity of this. So is it fair to assume that like you simply just want to understand the item, the quantity, and the SKU number.

[42:25] Microphone: Correct. And the respective value, perhaps like associated, like dollar amount or euro amount. Correct.

[42:30] System audio (Filipe Macias Franco): Correct, correct. There are

[42:32] System audio (Filipe Macias Franco): some— I will try to recollect the emails where we discussed this one. There are some good-to-have and then some must-have that we discussed with them as well because You will see. So they use different terminologies and different scenarios. CT could be boxes. In some cases they refer with kilograms.

[42:31] Microphone: Okay.

[42:58] System audio (Filipe Macias Franco): It kind of really varies. Yeah. So it is kind of tricky to know exactly what they are looking for. Usually then we follow more on the unit of delivery, not on the unit of measure that they are using. So like boxes and so on. It's more on the unit of delivery, which has been discussed on the other email. But I can share the sample files of the previous communication with you as well so that we Thank

[43:33] System audio (Filipe Macias Franco): you.

[42:58] Microphone: Right.

[43:30] Microphone: Yeah, that would be really awful. But like, I guess in short, is it fair for me to assume you want everything on the table extracted?

[43:40] System audio (Filipe Macias Franco): If

[43:40] System audio (Filipe Macias Franco): possible, yes.

[43:41] Microphone: Okay, because then, then I'm good. I'm thinking out loud here, like perhaps the schema doesn't need to be so rigid.

[43:49] Microphone: It could be pretty broad-based because effectively what we're doing is extracting the table. Like, we can parse this successfully, I have no doubt in my mind we could do that, but then setting the schema to say like take all values from table and extract that.

[44:04] Microphone: That could be one, because if, if it's not specific to like— if there's a— it's not a specific field in the table and you just want the whole thing. That to me sounds pretty simplistic. Correct me if I'm wrong, Ryan.

[44:15] System audio (Filipe Macias Franco): Yes and no. So I would like— so the business would like to have everything, but then they would like to have everything in a way that they would be able to compare. So again, remember that we need to compare with

[44:33] System audio (Filipe Macias Franco): our

[44:33] System audio (Filipe Macias Franco): WMS, right in order for us to be able to do the matches.

[44:36] Microphone: Okay.

[44:38] System audio (Filipe Macias Franco): So they still have some fields that are mandatory for them, and those are the must-haves that we have

[44:46] System audio (Filipe Macias Franco): discussed before.

[44:44] Microphone: Got it.

[44:46] Microphone: All right, I think we're at time here, but let's do this. If you could share those docs, let's get started on a pipeline, Ryan, and, um, I'll take a first stab at the first use case.

[44:57] Microphone: And then until you provide me with some intel from the business units on what exactly needs to be extracted, we can configure that as such.

[45:05] Microphone: Um, yeah, this sounds like a really exciting project, honestly. I, uh, I'm curious with this Packing list purchase order use case. Are you guys using UiPath for this as well?

[45:14] System audio (Filipe Macias Franco): We did

[45:15] System audio (Filipe Macias Franco): explore, but this is where I don't know where, where, let me stop.

[45:22] System audio (Filipe Macias Franco): Presenting. So how do I stop presenting? It

[45:26] System audio (Ryan Clymer): looks like it's

[45:27] System audio (Filipe Macias Franco): blocked. There you go. Yeah, just for me to come back in here. We explored, we sent them to the pipeline, but I don't know where they are at this stage. But this is still something that I know that the business need is there.

[45:45] System audio (Filipe Macias Franco): We just never implemented. And I know that there was those capability gaps which concerned me. Because of those scenarios where I highlighted to you. So it's something that, okay, I would like to do. prompt extraction, but then, okay, I understand that I cannot rely 100% on the prompt extraction, but I still have the situation where what if, what if the extraction does not extract everything? And it's not a matter of if you're extracting it right or wrong, it's just a matter that you, you didn't extract.

[46:26] System audio (Filipe Macias Franco): Yeah.

[46:30] System audio (Filipe Macias Franco): And I don't have an answer for that. And the answer is, okay, you can change your prompt.

[46:37] System audio (Filipe Macias Franco): I don't want to keep tweaking with my prompt all the time, kind of

[46:41] System audio (Filipe Macias Franco): which I

[46:42] System audio (Filipe Macias Franco): get it. Yeah. So you need to change and adjust the prompt so that it kind of can try to grasp everything. But you know, this challenge is of You're booking up a prompt and then you're kind of getting even worse results. And then you kind of, this difference between larger prompts, shorter prompts, and Yeah, so which is, it's still a challenge where then I would like to explore someone that with, yeah, always someone that can provide possibly a different approach, or even if it bets the approach, but then it's in a more structured way that can result into the right outcomes.

[47:14] Microphone: Yeah.

[47:22] Microphone: Okay, that's really helpful. Yeah, we could definitely address that on a follow-up call.

[47:26] Microphone: Um, anything else, Ron, you wanted to chat about?

[47:30] System audio: No, I think that makes sense to me. Yeah, we'll take a look at the documents together. If you get more detail on the shape of those extractions for the second use case, feel free to ship those over as well, Philippe kick off the trial, I think it'll be good to kind of speak through our approach to split and like the results and go back and forth a little on pricing. I'm sure it's important for you as well, but look forward to that.

[47:54] Microphone: Yeah.

[47:55] Microphone: And the sooner you send those docs, we can get something turned around in like another day or 2 and then connect sometime later this week if that works for you guys.

[48:04] System audio (Filipe Macias Franco): Very good. No, that, that's

[48:05] System audio (Filipe Macias Franco): helpful, especially because it's one of the questions from the business. Okay.

[48:10] System audio (Filipe Macias Franco): What is the difference then on the price? Yeah, so that they are very eager to understand that a little bit better. I see some information on your website, but I don't think, yeah, we, I can Cannot drive based on those use cases necessarily the final conclusion. For the second one, possibly, but the first one, I think we need to further analyze and even for the second one, it's important that we discuss. Yep.

[48:41] Microphone: Oh, we can definitely talk about numbers as we continue with the process.

[48:47] System audio (Filipe Macias Franco): Very good. Very

[48:49] System audio (Filipe Macias Franco): good.

[48:48] Microphone: Excellent. Thank you so much for your time.

[48:50] System audio (Filipe Macias Franco): Oops.

[48:51] System audio (Filipe Macias Franco): Likewise. Speak soon. Bye.

[48:51] Microphone: Take care.
