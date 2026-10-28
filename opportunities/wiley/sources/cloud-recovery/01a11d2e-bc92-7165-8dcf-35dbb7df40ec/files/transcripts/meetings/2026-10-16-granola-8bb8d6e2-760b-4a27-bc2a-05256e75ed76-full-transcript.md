---
provider: "Granola"
meeting_id: "8bb8d6e2-760b-4a27-bc2a-05256e75ed76"
source_url: "https://notes.granola.ai/d/8bb8d6e2-760b-4a27-bc2a-05256e75ed76"
title: "Wiley <> Reducto: Scientific document parsing review"
event_time: "2026-10-16T15:00:00.000-04:00"
event_timezone: "America/New_York"
exported_at: "2026-10-28T11:16:41-04:00"
record_type: "complete_transcript"
retrieved_at: "2026-10-28T11:11:48-04:00"
retrieved_at_utc: "2026-10-28T15:11:48Z"
coverage: "Complete available provider transcript; one returned page, offset 0, truncated false; all total_chars retained."
include_timestamps: true
timestamp_basis: "Provider relative time from earliest timed transcript block; not clock time."
provider_total_chars: 43368
provider_returned_chars: 43368
provider_truncated: false
provider_offset: 0
transcript_pages: 1
speaker_labels: "Provider channel and speaker labels retained. Microphone identifies an audio channel, not independently confirmed identity."
recorder: "Vinnie Vaswani"
media_coverage: "Text only; recording media and screen images were not downloaded."
---

# Wiley <> Reducto: Scientific document parsing review — full available transcript

[0:00] System audio: Hey.

[0:01] Microphone: Hello, Satyendu, how are you?

[0:03] System audio: Hey, hey.

[0:05] Microphone: Uh, how is everything? How was your week?

[0:09] System audio: Ah, yeah, I had a pretty busy week, uh, this week. I mean, we had a couple of, uh, releases, new product launches, and yeah.

[0:21] Microphone: Cool. You working on anything particularly interesting?

[0:25] System audio: A lot of things. I mean, Wiley, we had a demoed our newest product in Biotech X.

[0:35] System audio: In Europe in that conference. So one of our newest products. So we've been busy developing that and trying to figure out the infrastructure and everything. So yep.

[0:48] Microphone: All right, cool, cool.

[0:50] Microphone: Um, yeah, I'd love to learn a little bit more at some point. On this call, I invited my colleague Ryan Clymer. He's a solutions engineer that I work with on a variety of client engagements. So as far as an agenda is concerned, I was thinking, I know you sent over those papers, thank you. I'm gonna have Ryan kind of walk you through the parsed output. And the intention of that is to simply get a sense of like feedback, what exactly we parsed, how we parsed it, and then the second half of the call, just get a sense of like You know, how do these outputs align with some of the initiatives you're working on and general next steps? But Satyendu, anything specific you wanted to discuss while we're here?

[0:56] System audio: Hey.

[1:16] System audio: Mm-hmm.

[1:32] System audio (Sathindu Ganhala Arachchige): Um, No, I, from my end as well, I think you have shared a couple of, I don't know, kind of a workspace. Kind of thing

[1:42] System audio (Sathindu Ganhala Arachchige): to try out a couple

[1:44] System audio (Sathindu Ganhala Arachchige): of PDFs. So I have tried by myself. I only got today itself to try out, try out those, those PDFs. So the side-by-side output seems pretty nice, but I need to dig into the specifics like the validations

[2:00] System audio (Sathindu Ganhala Arachchige): of the— yeah.

[1:38] Microphone: Yeah.

[1:57] Microphone: Yeah, I think we could talk about what like an evaluation would look like on this call. That's also part of the intention, but I think it's best to showcase some of the outputs that we have with the examples you provided. I guess, Ryan, do you want to quickly showcase some of the things? Yeah, let me take over sharing here. Pleasure to meet you, Satyendu. So as I kind of take over sharing my screen and we kind of hop into Reducto Studio first, we'd love to hear Maybe briefly about, you know, why these 3 documents for these, you know, files that were held back during validation, or there's particular complexity you wanted to cover with us today. Like, why this 3-set of test files?

[2:02] System audio: And, uh, Mm-hmm.

[2:40] System audio: Uh, basically, okay, I mentioned this to Vinnie last time as well. I mean, the, uh, the complex part is getting the Equations and the scientific documents.

[2:56] System audio: Uh, in a correct way. Specifically, what we want is, um, for some of the equations, we need to get the latex type of equation representation, for example. I don't know whether you have— I mean, you're supporting to the markdown format and for the equation you're supporting for the latex or these kind of formattings. But yeah, the Basically trying to get into the inline equations, the block equations. And these are a couple of samples that I mentioned, like the, the, the, the pretty big equations or the spreaded equations kind of situation that we are a little bit behind passing on them. So yeah.

[3:39] Microphone: Okay.

[3:42] Microphone: So just to clarify, like, these examples are representative of some of the documents that you described in our last call that have the equations and some of the charts and figures that are preventing you from being able to successfully parse to ultimately, you know, deliver back to your customers. Is that correct?

[4:02] System audio: Yeah, these are only a couple of samples. I mean, we have many more, but there are licensing, AI licensing, and different kind of things there.

[4:12] Microphone: Got it. Right. All right. So, uh, first thing to just showcase here, and you'll be able to test this for yourself, Safindo, but, um, our unified full-page model R1 operates at a pretty high You know, latency, right? Like it returns results very quickly. So I just wanted to kind of showcase the speed here by running against this first document, right, live. And you can kind of just showcase on the right some of the information we're parsing, including some of those complex You know, scientific or mathematical essentially outputs, right? And if we were to like drill into any of these, like this particular section here, You mentioned LaTeX, right? Like this is just a visual representation, but if we were to hop into the output that you'd be able to ingest downstream, we will be tying conceptually this to LaTeX format, right? I don't know if you're able to parse this live, obviously, it's a little complex to read the content here, but for anything that we return to you without requiring setup or configuration, you will be able to get that in LaTeX format immediately.

[4:59] System audio: Mm-hmm.

[5:11] System audio: Okay, got it. And, uh, so maybe today what we can discuss, when you are trying to pass the document, there are different set of configuration that I, I, I can see in the side panel, I mean in the right-hand side if I'm not mistaken. So uh, that I came across. So maybe if you can give me a very quick introduction and whether we can do this in the API and the latencies when you are doing like maybe larger batch. I mean, I just want to have a very brief idea on like if you are going with pretty large batches, how you are processing it, like one by one or like You have the scalability to support the entire thing within couple of hours maybe. And the next thing I asked Vinnie last time, the pricing. So that's one of the other important thing, assuming, I mean, yes, initially we'll be We have many millions of documents, but for the purpose of this call, let's assume 2 million.

[6:17] System audio: Per month, that kind of volume spread across the month, maybe.

[6:21] Microphone: Yeah.

[6:23] Microphone: So to answer that first, and Vinnie, I'm sure you can layer in any gaps here, not at all concerned about that number. We have customers who process well in excess of like 100 million like documents, right? So like no major concerns about 2 million per month. After this call, we can maybe come back with some specific numbers or like recommendations around, you know, whether you should go with batch processing in some instances or the latency we would expect. One question I maybe have for you. I'm sure the file length varies, right? Like the test cases you gave us were like 1 to 16 pages, but I'd imagine like that there's a significant amount of variance there, Safinder. Like they could be like 100 pages in some instances, maybe up to like 1,000. Like, do you have any kind of like Ranges we should be operating with when we need to give you some estimates?

[7:06] System audio: Um, Are you asking for the price instance or just to get an understanding about our like that?

[7:13] Microphone: Yeah, purely on like what I can, you know, get back to you as a rough estimate on latency, right? Because it's very

[7:18] System audio: Okay, yeah, on rough estimate, uh, maybe let's take a 10-page document on average. I mean, yes, we have like, uh, documents more than 100 pages. Even we came across like, uh, around 500-600 range as well in some instances. But yeah, on average, let's say 10-15.

[7:40] Microphone: Okay, yep. That makes sense. And I'll run some numbers, right? And after this call, we can ship you like a rough estimate on what average latency would be. But no worries there. And in terms of like size, like we again have had customers test like 2,000-page documents, right? And there shouldn't be any issues with scalability here. I just want to make sure that we give you very accurate numbers to what your average use case will be.

[8:04] System audio: Okay, yeah, yeah, 10, 10, 10 would be fine. And, uh, yeah.

[8:10] System audio: Mainly what you're focusing on, not the PDF types of documents, I mean.

[8:18] System audio: Vinnie showed me last time the presentations, those kind of things. We are mainly focusing on scientific documents, so maybe research papers, sometimes books or journals. Those are like main, main focus here.

[8:31] Microphone: Yeah.

[8:34] Microphone: Yeah, you want to show them the charts? Yeah, yeah, absolutely. And a couple other things, we love, um, kind of providing, I guess, websites or example workspaces to our you know, prospective customers or folks who are using us here at Reducto. So we can turn this over to you if you're interested after this, Sifindu, but I created a page that kind of drills into maybe more complex examples in these documents, like gives you a walkthrough kind of step by step. And there's a couple interesting examples here, and I don't know how important this is to you, but we do have the ability to essentially recreate somewhat complex concepts like charts or tables, if that's useful. Is that like something you consider important, or are you just more worried about parsing maybe like complex tables reliably? Like, what, what's kind of the What's kind of your thought process there, Sifindu? Like, what do you need to be successful?

[9:23] System audio: Okay, so right now our main focus is like from the parsing standpoint, that table equations and the, uh, the, the document structure and the content. And when it comes, comes to the figure Uh, right now we only focusing on capturing the— I mean, extracting the image itself and having a kind of a generic description about the image itself, not, not, not any, any other expectations.

[9:50] Microphone: Okay.

[9:51] System audio: Right now.

[9:52] Microphone: Wait, see if I'm hearing you correctly. Just let's double-click on it. You want to extract— right now you're only giving a description of the image, but you want more detail from the image. Did I hear that correctly?

[10:00] System audio: Uh, no, no. Let's say if you have a figure or chart or any kind of thing, we need to capture the exact boundaries and capture the image itself and save it in the whatever, let's say S3, for example. So we have the image and, uh, A pretty basic description of, uh, image, what that image is representing. So kind of a— yeah, yeah.

[10:18] Microphone: Yep.

[10:23] Microphone: Okay, and today you don't have the bounding boxes?

[10:26] System audio: No, no, today we have, today we have the, the, the, the, that part. I mean, that's, that's the only, only, um, extraction or the, let's say, parsing part that we are focusing on right now.

[10:27] Microphone: Okay.

[10:38] System audio: We don't need to go any deep level into the, the image extraction. I, I don't know what are the other things that you have available.

[10:46] Microphone: I think what, yeah, Ryan's trying to ask is like, um, and he just wants to clarify some of the discussions we had. Like, is it really comes down to just equations and That's it. That's kind of the missing piece of the puzzle as far as parsing is concerned.

[11:03] System audio: Uh, yeah.

[11:05] System audio: Mostly yes.

[11:06] Microphone: Okay, so something like what he's showing right now.

[11:09] Microphone: Is something that your current in-house solution cannot parse successfully?

[11:14] System audio: Uh, I mean, yes, but the, the thing is what we— what the major issues that we are having right now is mainly When you have the equations, and for example, equation is in the— in this particular example, equation within the charts and the flow of the equations when we have the entire page full of equations. So those are the main, main things.

[11:38] Microphone: Got it. So I guess for the purposes of discussion, it might just make sense to just focus on equations and equations and charts.

[11:44] System audio: And yes, apart from that, I just want to— I mean, maybe let's focus on, since you mentioned about the new model, Uh, any benchmarking and the hallucination part that you have done any evaluations? I mean, we— what we have tried and what we have seen, if it is a VLM models and those kind of things, it tends to be hallucinated. I mean, it, it introduced things.

[12:12] Microphone: Yep.

[12:15] System audio: Which is not on the PDF document itself. So any benchmarking on performance?

[12:18] Microphone: 100%.

[12:20] Microphone: Yeah, so this is what I would propose, right? Part of like today's call is to showcase like, here's what we can parse, here's what the output would look like.

[12:30] System audio: Mm-hmm.

[12:33] Microphone: Um, what I would recommend, Satyendu, is actually running an evaluation because yes, as I think I told you in our last call, I can tell you that we're the best, we don't hallucinate, but at the end of the day, it's really important for you to feel confident with that and that would include just doing one of like 3 things, right? Like understanding like what accuracy and success criteria is really important for you to determine like this is a solution that can successfully parse these equations that you're describing that are very challenging for you. And B, how does that like relate to the ground truth that you're measuring against? And of course, right, in your case, hallucination. And, you know, you'd see very quickly that we do not hallucinate because the output is essentially read like a human would. Um, so in the past when you have tried other solutions, how did you run that evaluation and what things did you measure in the past?

[13:30] System audio: Um, So we have some kind of automated way of— with AI agents, we have a couple of automated ways of doing the evaluations and We have a set of ground truths that we already used a couple of human annotators to do the, the kind of creating gold dataset. So we, from our side, we have those data.

[13:55] System audio: So yeah.

[13:55] Microphone: So you have an evaluation, you have benchmarks you've built to determine whether or not a solution is satisfactory or not.

[13:56] System audio: Yep.

[14:01] System audio: Yes, kind of. Um, it is not a public dataset, but for, for our own purpose, we have— I mean, we did couple of evaluations.

[14:11] Microphone: Okay, got it. Now I recall in our last call, like, parsing the scientific literature is, um, essentially kind of like losing credibility for some of the customers, I guess. And I was doing some research. How does this pertain to like the spectral analysis API? Is this serving that initiative? I guess what is driving you to solve this problem today as far as it pertains to unique business initiatives at Wiley?

[14:38] System audio: So it is not a single product or business that is— I mean, and then the other thing I want to make a correction. It's losing credibility means we are not— we have validations and we are not putting anything in front of customer if we are not satisfied with the passing. And then if we don't have the level of confidence, we, we, we are not putting anything in our the vector database or any kind of thing. So that's one. And the other thing is, uh, it is not a single product. So that's one of our framework, internal framework that we are— I mean

[15:00] Microphone: Right.

[15:08] Microphone: Okay.

[15:18] System audio: So We have different deals. For example, we have deals with AI providers to sell these AI licensable content to train their models. That's one part. And the other thing is We are providing APIs to different, different companies.

[15:39] System audio: Like kind of doing vector search.

[15:42] System audio: To get there, get the I thought it looked okay.

[15:48] System audio: Even Microsoft and a lot of pharma companies, they're paying Wiley to get the peer-reviewed content.

[15:56] Microphone: Mm-hmm.

[15:57] System audio: They're not just— they're depending on the peer-reviewed content from Wiley for their agents to surface the Medical journals or the, the approaches, for example. So it is not a, not a one particular product at all. It's kind of a broad

[16:10] Microphone: Okay.

[16:13] Microphone: Right.

[16:15] Microphone: But the bottom line is if it can't be parsed, it's not given to the customer.

[16:19] System audio: Yeah.

[16:20] Microphone: Okay.

[16:22] Microphone: And when it does not get delivered to the customer, what downstream impact does that have, if any?

[16:33] System audio: So basically the limit, uh, it's, it's the content limitation that we have. So for example, if you can put all the content in, in there, that would be much beneficial for customers, and we have a broad collection of documents or the content.

[16:47] Microphone: Mm-hmm.

[16:48] System audio: So that's, that's just limiting our content.

[16:51] Microphone: Right. And does that, does that limitation content impact revenue at all? Like, are you charging like per journal or per piece of paper or literature, or is it kind of a

[16:51] System audio: As of right now.

[17:02] System audio: Not in a particular way. So we have like business-to-business, uh, kind of a subscription model.

[17:12] Microphone: Yep.

[17:13] System audio: So they subscribe, the customers are subscribed to our, uh, let's say domain-specific collections. For example, company can subscribe, subscribe to life science.

[17:26] Microphone: Mm-hmm.

[17:27] System audio: Oh, damn.

[17:29] System audio: I don't know, chemistry or engineering.

[17:31] Microphone: Yep.

[17:32] System audio: In that kind of, that kind of level. So I wouldn't say it is Like it is directly affecting our subscription. It is basically related to our content availability.

[17:46] Microphone: Understood. Okay. And that's very important to the leadership. If you meant— I think you recall that, if I recall correctly, you mentioned that on our last call.

[17:54] System audio: Yes, I mean, uh, if it is AI licensable, we are happy to put it into the— I mean, our vector databases and any of our content storages. So yeah.

[18:07] Microphone: Okay, understood. That makes sense. Okay.

[18:11] Microphone: I think I have a general sense of the problem and how it impacts the business in short, right? There's just a lot of content sitting idle, if you will, that is not being delivered to your customers, especially as it pertains to some of these AI initiatives, broadly speaking, across all of your customers. Am I correct? And did I hear that correctly? Okay, got it. So, Based on what you saw today, and Ryan's more than happy to show more, is there anything that you think we would— we have not covered today that you wanted to see specifically to the documents as far as the output is concerned?

[18:33] System audio: Mm-hmm.

[18:51] System audio: Um, Just a couple of introductions to the pipeline option. That's the one thing I was wondering about. Like, I haven't gone through the documentation of any of these things, but if you can very quickly, like, maybe I don't know, 2 minutes kind of introduction.

[18:57] Microphone: Yes.

[19:09] Microphone: Yeah, we have time.

[19:11] System audio: Yeah.

[19:12] Microphone: Yeah, just to confirm the question here, the ask is to kind of talk about our pipeline and how it's set up essentially. Is that fair, Satinder?

[19:20] System audio: Ah yeah, so if you click the parsing part in the— okay, let Okay, yeah, that would be my Twitter.

[19:25] Microphone: I can share my screen as well here.

[19:31] Microphone: Um, yeah, we're talking about like how our pipelines are set up, uh, right?

[19:35] System audio: Yeah, and the configuration part.

[19:40] Microphone: Yeah, okay, great. Um, so yeah, Reducto is set up so ideally you could make, if you wanted to, one API call, right? And then it could run through like our pipeline. There's multiple steps that you could have, right? Parse, from what I understand, is the bulk of your use case. So essentially you might Just have a pipeline with just parse, or you can just be calling our parse endpoint. If you have interest in some of Reducto's other capabilities, we also have the ability to set up things like schemas to extract particular answers or summarize sections of documents or pull out Maybe authors of papers, right? If you have documents that have potentially like one PDF file as an example that has multiple papers within it, or it has multiple documents within that one, you know, file itself, we could split those so you could run You know, extraction or parsing on like smaller subsections of documents, right? So again, not something that we necessarily heard you might need today, but that would be an option that you could set up inside of our pipeline. Does any of that sound of interest before I dig into like parse configuration?

[20:43] System audio: Um, not particularly at this moment. So we only, yeah, we only interested about parsing part.

[20:50] Microphone: Okay, great. All right, so if you look at configuration here, Safindu, and you could, you know, technically just call our API with these flags on or off, and we can send you our developer documentation if that's of interest after this call as well. R1 is our latest unified proprietary model. I don't see any reason why you wouldn't be using that, so that'll almost always be on here. As far as like features that maybe would be of interest for you, we do have agentic capabilities that can append on top of R1. For instance, if you find some of the figures that we're pulling from inside of your documents aren't performing exactly how you like, or you'd like to add additional prompting to make the response a little bit unique or distinct. And when I say figure, I don't necessarily mean like these formulas, right? I mean like an actual figure. I'm not sure if there's one that's talking ahead. Here we go, right? Like this would be a figure. You can see how that was categorized. If the description of that, like this result here, wasn't to your preference, that prompt could help with that.

[21:37] System audio: Mm-hmm.

[21:49] Microphone: The other thing we provide here that might be relevant to you is tables, right? If there's any issues with table extraction, although again, your results seemed good to me, you might flag that on, or Advanced Chart Agent. That's the one that we kind of said maybe isn't relevant to you today. That allows us to essentially recreate the data on these figures. It is more expensive because it's more compute intensive to try and break apart these conflicting lines. There's a lot of overlap here that can be complicated to produce. But if there's a subset of Wiley's documents where you feel that you want to parse, at a very granular level, these figures or these charts, that is also something that we can offer you.

[22:33] System audio: Okay, so just to understand, um, like these are a couple of features that it is, it is, let's say, disabled by default. But if you have, if you are, if we If it seems to like we have a problem in, in particular area, then, then we could go and enable these features, right? Is that the— okay.

[22:55] Microphone: Essentially, yes. And as far as what I have seen, at least testing these 3 files, I saw no reason to flag any of these necessarily on. But, you know, if there's ever anything that comes up, we do want to give some flexibility to potentially add additional prompting or suit, you know, your design better.

[23:14] Microphone: Yeah, and, um, I think that's part of like why I think doing like a structured eval and having, you know, Ryan and some other folks on the team just like work with you on creating these pipelines. So that when you're testing, you're testing on your hardest documents and we can configure these pipelines to ensure that despite what the document is, that you're getting the accurate output that you actually need. And yeah, so that's why we don't really typically recommend just letting customers run loose. We try to give you a bespoke white glove experience with this.

[23:47] System audio: Ah, got it.

[23:48] Microphone: This one, Safindu, might be relevant for you, right? When you're kind of converting the results into embeddings, you might want to have differentiated chunking depending on how you do that, right? So we do offer a few options here. You can kind of see on the screen, but that is something that's, that's pretty common depending on how our customers are ingesting this data.

[24:07] System audio: Okay.

[24:09] Microphone: So then do this problem regarding all this content sitting around just idle, um, I'm trying to remember from a previous call, it sounded like a pretty urgent problem.

[24:19] Microphone: Imagine that it's January 1st and you didn't solve this problem. What would happen? Is that even something of concern to you and the rest of the business?

[24:28] System audio: I mean, there's, uh, it is just about the coverage of our content, as I was saying. I mean, by January 1st, if we don't sort out this thing, there's no particular thing like, okay, we lose our business something like that, but it is just about our content coverage and yeah, trying to improve that part. So, so far I mean, so far we have all— I mean, we have pipelines and even for the extractions and parsing, and we have a Uh, different set of pipelines are there, but it is— this is about basically what that, that those pipelines cannot process, basically.

[24:50] Microphone: Understood.

[25:09] Microphone: So is this worth solving for in the short term? In your opinion?

[25:14] System audio: Yes, I mean, uh, so far, uh, we are trying to figure out, uh, I mean, that's why the one of the, one of the thing I, I'm repeatedly saying the cost is also important. So we have our own infrastructure and doing these things. So, and, uh, for the infrastructure and then, uh, you know, these days GPUs and everything, we, we are running it on a couple of models on the GPUs and then So there's a cost allocated for that particular thing. So

[25:27] Microphone: Yeah.

[25:44] Microphone: Just something sparked in my head.

[25:47] System audio: Mm-hmm.

[25:48] Microphone: I hear that there's a limited amount of GPU capacity.

[25:51] Microphone: And that's somewhat preventing you from processing this content as well.

[25:54] System audio: I'm not, not preventing, let's say. I mean, we could always, okay.

[26:00] System audio: Think about like spot capacities, on-demand capacities, those kind of things. So I mean, I'm just mentioning a couple of things related to the infrastructure.

[26:02] Microphone: Yep.

[26:09] Microphone: Ah, understood. Got it. So you got— okay.

[26:13] System audio: So with everything, what I'm trying to say is, okay.

[26:13] Microphone: Makes sense.

[26:17] System audio: Um, So there's a cost right now that we are spending, there's a, yeah, amount that we are spending right now and the quality and the level of performance that we are getting and what we are trying to do and I'm trying to do is understand your quality and accuracy and everything and the cost.

[26:39] System audio: Associated with that part and trying to do a kind of a cost-benefit analysis. So if it is Yeah, that's my target here. I mean, or the goal here.

[26:44] Microphone: Yep.

[26:50] Microphone: Okay.

[26:51] Microphone: So assuming that the output is 100%, like it is perfect and it meets everything that you would like to see as it pertains to your evaluation, right? Is there an allocated budget for this and how much did your team want to actually spend to solve this problem?

[27:09] System audio: Um, So talking about numbers in this call, I'm, maybe I'm not prepared or I'm not allowed to talk about these numbers yet. So that's maybe something we can talk about once.

[27:21] Microphone: Yeah.

[27:27] System audio: Uh, you give us some kind of an estimation so then we can take it from here and, you know, Yeah.

[27:31] Microphone: Yeah, I can come back with an estimation. That's not an issue at all. I also just don't want to embark on this evaluation and then come to a point where like this is not even like within the realms of your budget and Given that you had mentioned that this is a problem, but maybe not an urgent problem to solve for necessarily, and it's not really impacting anything else perhaps, and I'm just putting my shoes, myself in the shoes of your leadership. This would not be a worthwhile endeavor. That's why I'm asking these questions.

[27:59] System audio: Mm-hmm.

[28:04] System audio: Yes, that's, uh, yeah, I mean That's what I'm trying to figure out before talking with, with a larger audience, whether it is worth to pursue in this direction. And then, I mean, yes, of course we value the accuracy and the performance and everything but if it is going to cost us a fortune, so, so that's one thing. So yeah.

[28:09] Microphone: Yeah.

[28:16] Microphone: Mm-hmm.

[28:27] Microphone: Because what I, what I expect, because you mentioned to me, right, on our last call Right? Like it would be about a million pages per month, approximately at 10— sorry, a million documents per month, 10 pages per document. So that's 10 million pages per month. Which would roughly equate to around 120 million pages per year, if that's what I heard.

[28:48] System audio: Okay, so the numbers, what I'm trying to propose is just to set up a baseline like 2 million documents per month because right now in actual scenarios, Maybe even we are processing 50 million documents per month just because we are starting on different, different things here, right? Okay, okay, let's, let's say recently we are getting into the Health science or in that particular domain. So we have to process the initial batch of, uh, the documents and everything that Wiley has— I mean, Wiley has passed, maybe, I don't know. 200 years, even we are getting the documents from maybe

[28:53] Microphone: Yes.

[29:17] Microphone: Yep.

[29:31] System audio: 118. So like pretty old documents, I say. So for the first couple of, uh, months or the first maybe one first year, maybe it could be Many millions, but after that it could be lesser than that. So Yes, sir.

[29:35] Microphone: Yep.

[29:46] Microphone: Yeah, so you want like a baseline. So like ultimately there'd be a big— I think you mentioned that big batch and then like a monthly average, if you will.

[29:53] System audio: So yes, that's why I just want to get an estimation on the, on that, on that particular baseline, and then I can calculate, okay, for the same kind of processing, what are the numbers that we have to spend, and then we can compare on the, the, the cost from both sides and, and the accuracy levels and everything, and then we can decide to move on from there. So that's, that's what I'm trying to do here.

[30:02] Microphone: Yep.

[30:15] Microphone: Okay, got it. I can do that for you. I will do that for you. I will create that for you. I think in parallel we should run an evaluation. Is that something you're open to?

[30:25] System audio: Uh, yes, but from your side, the first thing I mean I need, uh, is some kind of— I mean, at least some kind of a vague estimation.

[30:37] Microphone: Yeah.

[30:38] System audio: For that numbers. And meanwhile, I'll, from my end, I will try to evaluate these documents. I mean, the Uh, if— and even maybe if you have the, uh, I haven't dig into the API part yet, but if I can work with the API, try to do a couple of more conversions and try to evaluate with our benchmarking and everything. So then we— I cannot have a kind of understanding on the accuracy levels and everything. So from my side, I will proceed with that one and then from your side, the, the cost estimation plus any— this particular R1 model, any open benchmarking or any, I don't know, white papers or anything that you have right now that would be helpful for me to understand the

[30:53] Microphone: Yeah.

[31:04] Microphone: Yeah.

[31:06] Microphone: So

[31:27] System audio: How the model is behaving.

[31:30] Microphone: Sure, I can even create a benchmark. That's fine.

[31:35] Microphone: Out of curiosity, this R1 benchmark, What would you want to see a benchmark against? Doc Intelligence, like another solution? I'm just curious.

[31:45] System audio: Only the parsing part. I mean, the parsing and I don't know what are the benchmarking, the metrics that you have right now. For example, okay, accuracy and the hallucinations and recall, maybe, I don't know. And, uh, for example, if you are If you— have you done any comparison with the open source or like publicly available benchmarking datasets? Like, let's say, PassBench or something like that? I think LLaMA Pass.

[32:17] Microphone: All right, yeah, we can do that. That's— I can easily

[32:20] System audio: I mean, I'm not pursuing you to do the benchmarking. I'm just asking what benchmark that you already have.

[32:26] Microphone: The reason I'm asking this is like if there's something— so when customers ask for benchmark, it's usually against something. So if there is like another solution or something you want to see a benchmark against, sure, right? But the best benchmark, right? If there is nothing we're benchmarking against, is something that you own, that's your content, your data, your documents, so that you can see how this pertains and how, you know, so how the accuracy and the outputs would actually yield.

[32:56] System audio: Mm-hmm.

[32:57] Microphone: So that's why I'm suggesting an eval, but happy to give you a benchmark against ParseBench and showcase what the output would be and a side-by-side comparison as it pertains to— yes, okay, we already have one.

[33:10] System audio: Okay, I just, uh, link in the chat as well. I mean, the, the thing I'm— I, I was referring. So yeah.

[33:14] Microphone: Yep.

[33:17] Microphone: Okay, got it.

[33:19] System audio: It doesn't need to be the exact same benchmarking. So I mean, I'm just asking just to get an idea about the— I mean, the output seems pretty good, but you know, it's better to always have some kind of numbers and then Yeah.

[33:33] Microphone: Is that what you're evaluating this against, ParseBench?

[33:36] System audio: Ah, no, no, no, we have— I mean, for our internal documents, we have our own datasets. I'm just pointing to the open benchmarks that I was— I came across.

[33:47] Microphone: Okay, understood. We can do that. And then, um, I can create pricing for you. And then is there any way you could share that eval so that Ryan here can create some pipelines for you?

[34:03] System audio: So that's one issue right now we have. I mean, our evals and the benchmarking datasets are like internal, and it contains a couple of proprietary datasets. So without the licensing With Wiley, I'm not sure that I am.

[34:13] Microphone: Okay.

[34:19] Microphone: So if I were to buy a Wiley license, I can get access to this?

[34:23] System audio: So I mean, so these are proprietary documents I'm talking about. So if you can, if you know that there are scientific documents There are open access documents as well as like the documents that are behind paywall. So there are a lot more documents behind the paywall. So that is the difficulty sharing the exact

[34:39] Microphone: Yeah.

[34:46] Microphone: Because you're effectively giving me free product if you share that with me, is what you're saying.

[34:50] System audio: Not a product, uh, the data itself. Data itself. I mean, I'm, I'm not sure that I'm allowed to do that, sharing that, those, uh, appropriately.

[34:54] Microphone: Yes.

[34:54] Microphone: Yeah.

[34:59] Microphone: Even if we have like an NDA in place?

[35:02] System audio: Uh, that I have to check with, um, maybe legal or someone else, but right now, I mean, yeah.

[35:08] Microphone: Okay.

[35:09] System audio: But the best thing I could do is maybe, uh, and what is your retention policy, data retention policy on the, the Yeah, data— I mean, the, the endpoint that you already created.

[35:16] Microphone: Zero data retention.

[35:24] Microphone: You mean like the API endpoint we just created?

[35:25] System audio: Yes, yes.

[35:27] Microphone: We can follow up with like our security documentation. There's also a few like deployment options we can talk through. I know like well over time, but I can kind of formulate a set of documents for you, Safindu. Okay, got it. All right, I know we're at time here. As far as next steps is concerned, did you want to kick off this evaluation sometime Tuesday or Wednesday?

[35:39] System audio: Okay, okay.

[35:41] System audio: Okay.

[35:44] System audio: Yeah.

[35:53] System audio: Let's say, I mean, before scheduling anything, Any, any other meeting I would suggest to— I mean, from my end I will do a couple of validations, and from your end Uh, let's, let's do this asynchronously, and then maybe after coming to some kind of conclusion, and then, then it would be better to schedule something, a meeting or something. Yeah, I guess.

[36:18] Microphone: I'm sorry, I didn't follow. Could you repeat that?

[36:19] System audio: Um, so for now, uh, if you're asking about what's the next step, and if you're asking about scheduling a meeting next week, For the evaluation, I would say let's hold on to that part and Asynchronously.

[36:27] Microphone: Yes.

[36:36] System audio: Uh, do— I mean, I don't know.

[36:39] System audio: You can provide the, the estimation, and from my end I will work on the evaluation part. And then once we have those 2 things, then maybe we could set up something.

[36:53] Microphone: Okay, so what you're saying is you don't want to embark on an evaluation without an understanding of what price would entail, correct?

[36:53] System audio: Uh, Yeah.

[37:00] System audio: Yeah, maybe.

[37:02] Microphone: Okay, uh, and that would be for what, 2 million or 1 million documents?

[37:06] System audio: Yeah, let's say 2 million.

[37:08] Microphone: Okay, and now in your opinion, what would be an absolute no-brainer?

[37:14] System audio: Ah, okay.

[37:18] System audio: Yeah, again, I'm not sure I'm allowed to talk the exact numbers right here, but I will try to talk to, uh, the leadership about that part, the exact number that we're running, because even right now Uh, we don't have a particular— I mean, we have some kind of idea about what we should spend, but since this is the initial stage, we are spending, uh, way more than that. So Um, Way more means like initially we are processing a lot more documents. So that's what I'm telling.

[37:48] Microphone: We're spending way more than that. I'm sorry.

[37:55] Microphone: Understood. So I guess, okay, here's a good question for you, right? Do you know how much it costs per page to currently process, parse a page with your existing solution? What is the cost per page?

[38:05] System audio: Uh, it's less than a cent point.

[38:10] Microphone: So if we were in the ballpark of that cost per page, would that be meaningful for you to consider proceeding with evaluation?

[38:21] System audio: Yes, so it is less than a cent. Let me try to quickly get

[38:23] Microphone: Okay.

[38:26] Microphone: If you can give me the exact number for— and I can give you an understanding of what 2 million docs, I think

[38:31] System audio: So you're, you're talking about, uh, a document or per page?

[38:35] Microphone: Per page.

[38:36] System audio: Per page. Okay.

[38:39] System audio: Because on top of my mind, the latest calculation we have done, uh, it was less than a cent from our end, less than a cent per document. But of course, we know that if you're going for external solution, we cannot expect the same numbers from the outside as well. So that's, that's, there's a space in there, but yeah.

[38:48] Microphone: Got it.

[38:50] Microphone: Yeah.

[39:04] System audio: Yeah, right now that is the number that we have. I mean,

[39:08] Microphone: Yeah, I guess the question, if, if we were less than a cent, would that be worthwhile for your leadership to consider an external provider? Because that— it sounds like that's where, where you guys want to land at, but I don't want to make assumptions here.

[39:19] System audio: Less than a cent.

[39:23] System audio: Okay, yeah, I'll try to— I mean, If it is less than a cent, then means, uh, again, let's say 10 cents per document. Okay.

[39:36] System audio: Again, it will be like maybe 10x.

[39:41] System audio: On what we are expending.

[39:47] System audio: But yeah, okay, I mean, just come up with your numbers right now. I don't have any particular good answer to give it to you. So I, uh, to be honest, I don't know what would be the leadership will be agreed to and what are the numbers that they will be Agreeing. So yeah, I don't have an answer for that one.

[40:04] Microphone: Okay, understood. So I will give you some pricing. I'm more than happy to send you a general, general price range for like what these pages would cost. And if we're in the ballpark, right then I'm thinking an evaluation makes sense sometime next week, and I can get you some numbers latest today, earliest Monday morning. Is that a fair timeline?

[40:27] System audio: Ah yeah, yeah, okay.

[40:30] Microphone: Okay, got it. Um, cool, great. And then we can reconnect over sometime next week and kick off this evaluation.

[40:40] System audio: Yes, uh, yeah, but for now let's not go ahead and schedule something in the next week. Once I get the, the, the numbers and once I do the, the, that particular comparison, let's go from there. So that's what I want to do.

[40:55] Microphone: The comparison, comparison to what exactly?

[40:57] System audio: Uh, from my end, from my end.

[41:00] Microphone: Oh, okay. And what are you comparing against?

[41:03] System audio: Our inter— I mean, the, our internal documents and the benchmarking. And I mean, I didn't got time to go through these passing and try to evaluate all the things. So there are a couple of specific points that we are looking. So once I do that, we can go ahead from there.

[41:04] Microphone: So I'm so sorry.

[41:18] Microphone: Okay.

[41:20] Microphone: Okay, sounds good. We could do that. I think we have some fair next steps. Um, anything else, Ryan, you wanted to add? No. Uh, I'll also come up with some rough latency estimates. I'll send you over the developer documentations, uh, through Vinnie's email, uh, Sifindo. Um, and I mean, if you're going to be testing around in Studio, if you have any like one-off questions, right, like we would dig in further during an actual, um, like proof of concept, but like feel free to send those, uh, to us via email. I'm happy to answer those ad hoc as well.

[41:23] System audio: Yeah.

[41:32] System audio: Mm-hmm.

[41:49] System audio: Okay, yeah, sure. Thanks for that.

[41:52] Microphone: Thank you very much. Have a good day.

[41:53] System audio: Okay, you too. Bye.

[41:57] Microphone: Dude, that guy is not a champion at all.
