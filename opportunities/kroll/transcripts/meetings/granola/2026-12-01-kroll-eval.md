# Kroll <> Reducto evaluation discussion

- Provider: Granola, note `not_owyda6x4inycp5`; [source](https://notes.granola.ai/d/not_owyda6x4inycp5).
- Scheduled December 1, 2026, 4:00–4:30 p.m. America/New_York; transcript coverage 3:59:45–4:30:28 p.m. ET.
- Retrieved December 1, 2026, at 2026-12-01T21:39:31.574Z; complete available provider text, not an independent transcription. Audio-source labels are preserved and do not identify every speaker.

[15:59:45] System audio (Vinnie's Notetaker): Recording in progress.

[15:59:48] Microphone: Overall.

[15:59:50] Microphone: Zero.

[16:00:10] Microphone: When these little silent booths I was, uh, up a ton in fantasy football last night, and then the guy I was playing had Bucky Irving and Chuba Hubbard, who combined for 74 points. Get out of here. Yeah.

[16:01:59] Microphone: Yeah, football's funny, man.

[16:02:03] Microphone: Football's like— the season is so— what's the word, uh, Nerve-wracking. So high variance. Like, that's the thing. Yeah, like, I had Jahmyr Gibbs, he went off for 48, but I also had Josh Allen, who's typically reliable. Yeah, 20-plus points every single week like clockwork. He had 5.5 that's crazy. I win this week still even with those 2 players going off, but Josh Allen had a decent game.

[16:02:29] Microphone: But like 5.5, what are we doing? I hope they go to the Super Bowl. Uh, Bells. Yeah.

[16:02:38] Microphone: They're gonna need to put up more than 13 points. Yeah.

[16:02:43] Microphone: It's just an embarrassment. I know Kansas City's defense is okay, but come on, guys.

[16:02:47] Microphone: What's he got? I think the Niners are probably gonna go to the Super Bowl as well.

[16:02:53] Microphone: Yeah, it's wild that Brock Purdy's as good as he is. Hey, Vero, how are you, man?

[16:02:58] System audio (veeral.shah): Hey, how's it going?

[16:03:00] System audio (veeral.shah): Sorry about that.

[16:03:00] Microphone: It's been a while. How's life?

[16:03:02] System audio (veeral.shah): Yeah.

[16:03:03] System audio (veeral.shah): I am good. How about yourself?

[16:03:05] Microphone: Not too bad. Happy Thanksgiving, happy Diwali. It's been many weeks.

[16:03:07] System audio (veeral.shah): Thanks,

[16:03:08] System audio (veeral.shah): Derek.

[16:03:09] System audio (veeral.shah): Oh yeah, happy, happy, happy holidays.

[16:03:12] Microphone: Yeah, um, yeah, thank you for reaching out. I, I brought in my colleague, uh, Ryan Clymer. He's a solutions engineer that I work with on a number of engagements. Um, so I think, you know, you wanted to discuss an evaluation and the reason I brought him in is, you know, if we proceed with an evaluation, he'd be of course a technical point of contact. Um, but I think, you know, to kick things off, right, I think it's best to understand, you know, what compelled you to consider an eval and how you're thinking about things, and we could take it from there. Sound good?

[16:03:42] System audio (veeral.shah): Yeah, sure. Yeah,

[16:03:43] System audio (veeral.shah): that's great, Ryan. Great to meet you. Well, I guess just super brief background on me. I lead like AI transformation at Kroll. Before that, I spent a couple of years while at Kroll before taking on this role. Building a private capital markets platform to value private credit and private equity in our platform. We're the biggest valuer of private credit and equity and venture. And so we, we, you know, for endowments and so on, they need an objective mark on those valuations. And we, we lived in a big sea of Excel, as you guys know, private markets grow and grow and grow. And so like, The speed, the frequency of that valuation grew. And so we built a platform-based approach for it. Most of our business, though, is what you would consider typical advisory, meaning like people do work on engagements for clients and we tend to try to be the leader in all the segments where we operate. Before this, I worked— I was at Bloomberg for 3 years. I

[16:03:45] Microphone: Yes.

[16:04:42] System audio (veeral.shah): Almost all of my products were at a huge data capture element to them. So one was aggregating and normalizing, standardizing like KPIs and deeper estimates from sell-side models and so forth. I went to Visible Alpha, which was bought by CapIQ, which does kind of the same thing. We built the deepest, like, industry data. But like, so basically as a product guy, I've always been a data product guy. And so building products for data capture, whether, you know, understanding spanning rows and columns or, you know, like, like parent-child relationships, all that stuff, contending with it. You know, we, we built

[16:05:18] System audio (veeral.shah): out versions of data capture

[16:05:20] System audio (veeral.shah): here, never amazing or scaled, I think. And, and so I think in the entire financial advisory business, which is about a little, a little under $1 billion of our $2 billion in revenue, we still Live in Ctrl+F, Ctrl+C, Ctrl+V, and

[16:05:17] Microphone: Yep.

[16:05:36] System audio (veeral.shah): But what we're, I think, probably like all services companies is realizing like our client footprint, our data insights are like our moat. And so What's happening in the last, I call it 7 weeks, our private equity sponsor StonePoint has worked with like the key service lines that we've decided are like key candidates for AI transformation initially, we're basically saying, let's transform these lines and let's build whatever we need from an AI factory standpoint in terms of all the infrastructure we need around it to be able to evolve those businesses into more of an AI-native state. And around that, one of the groups is that private asset valuation business I talked about where we built a platform, but then the advisory business is the vast majority of the revenue there. And so think about capturing data items from Credit agreements, like equity, you know, like articles of incorporation, but also in ABF land, like all the collateral reports and so forth, asset reports and so forth. And so We built the private capital markets platform. Of course, you know, we built like, you know, a schema ERD for all the data that we need to go capture or that we need as inputs into the valuation. But in other parts of the business like ABF, we, you know, like haven't platformized that yet.

[16:06:51] System audio (veeral.shah): And so what I— here's the I mean, the million-dollar question I have is, and the reason I'm reaching out to you guys is because I think of data capture, like there's been a lot of people who've like wrote, you know, Hebbia and so on who went after these problems with like a fuller platform with other capabilities, but I feel like the world is moving to using you guys and Extend and whoever as— and that this is becoming more of a solved problem. And so I wanted to, and we've got, you know, oceans of content that we want to go capture, but there's very specific things that we want to be able to do, and I wanted to understand. If I knew what the UI should be, like in terms of like the human-operated, human-in-the-loop, like review approver workflow for capturing data items, and we knew what roughly what the data model should be under the hood. And we had a corpus of content we wanted to go analyze and validate, like how well we can use Reducto to be able to capture all the data, then

[16:07:51] System audio (veeral.shah): what

[16:07:49] Microphone: Mm-hmm.

[16:07:52] System audio (veeral.shah): Like, I

[16:07:53] System audio (veeral.shah): guess.

[16:07:54] System audio (veeral.shah): I want to try it out basically, and I want to, I want to do it properly and know that I've got the right people around me to make sure that we can action this use case and then say, great, let's, let's scale this up. So I, you know, we've got engineers, we've got, yeah, just very, it's very tactical, but it's sort of like, could I, you know, do we, you know, do we do M&A and like get an API key or how does it work? Maybe take me through

[16:08:24] System audio (veeral.shah): like the journey of like how

[16:08:26] System audio (veeral.shah): someone might validate Reducto.

[16:08:23] Microphone: Yeah.

[16:08:27] Microphone: Yeah, did you want to talk about that? I mean, makes sense to me, and it's kind of nice in this age of LLMs, you can kind of spin up a mock UI pretty quickly if that's your intent to like test around and deploy around understand a little bit of your Like what you're evaluating against first. Like, I'm sure client confidentiality is a major factor in your world, right? So what is that test corpus that you're going to be evaluating against? Um, what are the— like the schema of the data model you referenced, right? Like what exactly, are you going to hill climb to try and get like the best possible output? What scale are you potentially looking at as well? Like some of our prospective clients want to test Latency and throughput to some extent as well to try and model against some future outcome that they're driving towards. But understanding maybe a little bit more of the background of what is your test set, right? What is your criteria? Do you have a bar you're trying to reach? Usually those are good to index around.

[16:09:30] System audio (veeral.shah): Like an F1

[16:09:31] System audio (veeral.shah): score or like a— okay.

[16:09:31] Microphone: Uh, Yeah, yeah. Like, is it a certain F1 score that you're kind of like— what are your internal criteria, right? It sounds like you mentioned expand, right? Are we being comped against like other competitors in the space, that kind of thing?

[16:09:37] System audio: Yep.

[16:09:44] System audio (veeral.shah): Okay. Yeah.

[16:09:45] System audio (veeral.shah): I mean, We, we built something with like Azure OpenAI and like other libraries with, and we have like preprocessed document preprocessing, be able to do credit agreement extraction, but like, I feel like we're like not cooking with gas. So, and if I want to do, like, if we want to extend it across a much broader corpus of content where, where we'll have, like, you know, a data owner that understands the metadata we need to extract and, and also we've got the right you know, corpus of content to analyze it against that we can, to your point, like we should probably, I can, you know, put in like a A score, like a, you know, a target score against it, I think.

[16:10:25] Microphone: Yeah.

[16:10:28] System audio (veeral.shah): I mean, I think even starting with something that's AI-assisted is huge because what we imagine is because everything's got to be as auditable, transparent, supportable inputs into evaluations, then that like you know, having a human on the loop is going to be important, like, you know, a reviewer, approver potentially also. So

[16:10:38] Microphone: Mm-hmm.

[16:10:50] Microphone: Quick question for you, like, with this particular use case, like, what is like the ideal state look like to you? Like, what is like the terminal state, right? And this, because I'm trying to understand the workflow a little bit.

[16:10:59] System audio (veeral.shah): Okay.

[16:11:01] System audio (veeral.shah): Yeah, sure, sure, sure. Great question. So Let's take the valuation platform today in that if I want to value loans for Apollo, I've, we've got teams of people increasingly in like You know, other in lower cost geographies and so on that know what are the like cash flow driving features of this loan that I need to be able to capture.

[16:11:20] Microphone: Mm-hmm.

[16:11:29] System audio (veeral.shah): And we have an input

[16:11:30] System audio (veeral.shah): screen inside the PCM platform

[16:11:32] System audio (veeral.shah): where you can input, you know, what's the day count convention? What's the, you know, does it have a pick? How does the pick, you know, toggle all that stuff? So Today, but so, but the input process today is Some, some of our clients, like they can do an upload of like we have a template for uploading data if you have it in a different system of record. But a lot of people are just keying that stuff in. Like I said, Ctrl+F, Ctrl+C, Ctrl+V. And so it's largely unaddressed, I would say. But like in that, in that workflow, like for private credit, for private equity, and eventually for ABF, the lifecycle will be that I can, you know, I can load a bunch of loans, I can have, I can validate the from the, you know, the inputs from the source data, like all the financials, all the credit, credit terms and conditions, all the equity terms and conditions and so forth. And then I can— what we did build, we built a bunch of compute engines like a leveraged loan model. Like a market approach for valuing equity, things like that. And so I don't, I don't want us to build all the other data capture anymore. Like, I'd, like, I'd rather us work with someone like you to do that. And, and so, and then by the way, just to finish

[16:12:11] Microphone: Yep.

[16:12:43] System audio (veeral.shah): Round that out. The way the world works is like a client asset manager says, "Hey, here's we need to value these seventy. You know, Kroll, go value these seventy loans for

[16:12:53] System audio (veeral.shah): us." We go. You know, we can. The

[16:12:55] System audio (veeral.shah): the dream state is we can capture all the you know like have a very compressed process for being able to capture all the data, then be able to run the valuations. We then create outputs. Those outputs then live in either, you know, PDFs or in data deliverables to clients. And so that's like the end-to-end process that valuation is in. But by the way, that the— I made like a heat map of like how everyone does their work here, and it's like it's red everywhere. So this is one service line of $200 million out of our $2 billion, but there's Bunch of others like our banking teams, our transaction advisory teams, our, you know,

[16:12:52] Microphone: Mm-hmm.

[16:13:23] Microphone: Yep.

[16:13:28] Microphone: Sharing its opinions, a bunch of stuff. Yep.

[16:13:30] System audio (veeral.shah): Exactly.

[16:13:31] Microphone: Got it. All right, so just to kind of recap what you said, right? Client will load up information, upload information asking you to, you know, value these loans. In the ideal world is like All the relevant fields that you would need to even understand how to value the loans goes into these models. Those models are then, you know, of course calculating based on whatever logic that you've embedded into this model, and then out put outputted, or I guess what gets spit out is like essentially like a memo of sorts that you can give back to the client that says your 70 loans are valued X, Y, and Z dollars essentially.

[16:14:07] System audio (veeral.shah): And here's the rationale

[16:14:08] System audio (veeral.shah): and here's these other exhibits and all this. Yeah. And, and I mean, our platform

[16:14:12] System audio (veeral.shah): is a little bit more like it, there's, you

[16:14:14] System audio (veeral.shah): know, draft review material. There's like, you know, workflow stages and things in it, but you've, you have the basic idea is our job is to value assets and we want to make that data capture effort much more for 2 reasons. So first, to evolve the platform because we also sell the platform to clients who want to do their own valuation, but then,

[16:14:34] System audio (veeral.shah): and that's a smaller outcome.

[16:14:36] System audio (veeral.shah): Transforming the service, the business means like our people, if somebody emails us 100 loans or puts it in Box or something, right, being able to go capture all the data in them. And we can start with an approach where practitioner teams do it, but like we want to eventually build centers of excellence like we had at Bloomberg where One team's responsible for creating companies, another team's responsible for creating financials, stuff like that.

[16:14:09] Microphone: Yes.

[16:14:10] Microphone: Right.

[16:14:22] Microphone: Okay.

[16:14:38] Microphone: Yep.

[16:14:57] Microphone: Completely understand. So now this memo you're describing and this PDF that you can give back to the client that gives a rationale as to why loans are valued in whatever amount they're valued at, is that ideally done automatically, or is that in your world, or is that going to still be reviewed by a human and they're writing this up?

[16:15:19] System audio (veeral.shah): Well, so

[16:15:19] System audio (veeral.shah): there, when I got here a few years back, like we lived in Excel and then we would, the Excel would be like with print areas and stuff so you could export to PDF, but then we would concatenate. You take those PDFs, you might value the loans, but then you want to talk about the portfolio. We like basically publish it all in a giant PDF or, and then maybe if the client has their own BI experience, we might also give them the data or we might build, you know, BI experience for them on it. So what's evolved since is now that we have the private capital markets platform that we built, like we can run

[16:15:51] System audio (veeral.shah): those valuations much more efficiently, but we

[16:15:53] System audio (veeral.shah): haven't added any efficiency to the data capture effort. And then to your question you just asked, like we want eventually people won't— I don't think people will be using platforms in the future. They'll probably use an MCP to interact with.

[16:16:05] System audio (veeral.shah): And so like having, you know, we're sort

[16:16:08] System audio (veeral.shah): of building MCP connectors into the platform to, so interact

[16:16:11] System audio (veeral.shah): with AI.

[16:16:04] Microphone: Yeah.

[16:16:09] Microphone: Yep. So people can just access your platform headlessly, essentially.

[16:16:13] System audio (veeral.shah): Yeah,

[16:16:14] System audio (veeral.shah): yeah.

[16:16:14] Microphone: Okay. And the reason I'm asking these questions, Veeral, is like, since we've engaged, there's tons of things we release that some of which we haven't even publicly released, but we're still offering to clients. Like, and I, the way I'm thinking about this is like, You have the data capture piece. That's like extraction, right? That's something like we can obviously do very successfully and we'll work with you to get you to a point where we're getting you the accuracy you need. But then the second piece is like, all right, downstream, like how much of that work do you want automated? And like we have something called document agents, which is, you know, essentially able to create these memos based on deterministic and non-deterministic, you know, uh, metrics and variables. That would be able to give you, like, your customers the rationale that you would typically provide automatically. So when you think about, like, you know, the stack, if you will, like, are you trying to tackle everything end to end or just focus on the data capture and then perhaps in subsequent, you know,

[16:17:09] System audio (veeral.shah): I think the way I think

[16:17:10] System audio (veeral.shah): about you guys at least is like, let's make sure we can do the data capture. And then if you have other agents, great. There are other experiences we probably want to also enable in our AI acceleration plan for this group. Like, Data capture, call that use case 1. Use case 2 is like we want to land in with other AI transformation firms like an AI SDLC to, you know, basically make the software development process like a software factory by, you know, adding a coding harness, adding a defense harness. So as vulnerabilities grow and stuff, we can automatically update and so on. Call that use case 2 in that, in that the main goal of that is to build more models on our platform

[16:17:48] System audio (veeral.shah): because we value so many things. We value

[16:17:50] System audio (veeral.shah): crypto, we value, you know, like all kinds of stuff. Like you said, fairness opinions, we do real estate, we do, but like we want to accelerate. And then the use case 3 is

[16:17:11] Microphone: Got it.

[16:17:14] Microphone: Yeah.

[16:17:19] Microphone: Mm-hmm.

[16:17:25] Microphone: Right.

[16:17:46] Microphone: Right.

[16:17:49] Microphone: Right.

[16:18:00] System audio (veeral.shah): A knowledge graph, which we didn't talk about, but actually there's a data capture need there too, which is right now when I'm valuing, let's say I'm valuing Reducto for first round capital and they, you know, there's an evolution of your revenue, EBITDA, whatever that's in your CFO's recent financials. And then I've got to apply some multiple

[16:18:22] System audio (veeral.shah): to it. And there's I guess there's a lot of

[16:18:25] System audio (veeral.shah): prior work on companies like Reducto. There's also all the work we've done on Reducto in prior quarters for first round, and I want to be able to leverage that intelligence at the time at which I'm in the platform. Every time I'm making a judgment call like, oh, this should be trading at 30 times EBITDA, but like it should maybe suggest to me it should trade at 29 times based on prior, you know, the evolution of the, you know, revenue growth or the multiple or a transaction, um, or

[16:18:51] System audio (veeral.shah): also like, hey, you should consider I don't

[16:18:53] System audio (veeral.shah): know.

[16:18:10] Microphone: Mm-hmm.

[16:18:21] Microphone: Yep.

[16:18:50] Microphone: Yeah.

[16:18:54] System audio (veeral.shah): This other company is a comp. I don't know who's a good comp for you guys that's public, but, um, there's, uh, you know, so, so basically like that call that the knowledge group, like the expert intelligence embedded into the platform as well as into Claude ChatGPT. So are people going to be smart when they talk to clients about what we're seeing and hearing across the business? And then the last use case is MCPs, which is That's how we're thinking about collapsing the effort around generating reports.

[16:19:10] Microphone: Right.

[16:19:20] Microphone: Right. And putting the taste and judgment into this MCP for customers to leverage and they can use services.

[16:19:26] System audio (veeral.shah): Yeah.

[16:19:27] System audio (veeral.shah): Because even though we have this valuation platform today, like the way that which we still produce our reports is we have an Excel add-in. That where I've built it, like I built my Bloomberg add-in or the CapIQ add-in where you type equals, in this case, Kroll data equals KDP, like Kroll data point, and then like company identifier, the line item, the date, that stuff. And then, but they output that, but then they're then they take that and it's set up as like, you know, print-ready exhibits. But then we export it to PDF, you know, generate the portfolio commentary, all this other stuff, and then produce the deliverable. So I'm sure you guys, it sounds like you guys have things on that end of the world too, but if we can land this, then we can start looking a lot of other

[16:20:06] System audio (veeral.shah): good stuff.

[16:19:28] Microphone: Around the clock.

[16:19:43] Microphone: Yep.

[16:20:01] Microphone: Yeah.

[16:20:04] Microphone: Okay.

[16:20:06] Microphone: Completely understood. Yeah, I'm getting— I'm seeing the vision for Kroll. Uh, very exciting stuff actually. So I, I think let's focus on use case 1. Um, so what I would recommend, right, is like, as Ryan mentioned, like getting an understanding of like what success looks like to you from both a quantitative and qualitative perspective. Of course, I can come with suggested metrics that I think would be relevant because what you're describing also seems very similar to— we're working on a project with a big credit union. Not valuation necessarily, but they have to obviously capture regulatory requirements for the treasury team. And of course, when they're issuing out loans, like What is the, you know, the assets that encompass or is collateralized against these loans? It's a very, very similar type of use case that I'm currently working on. So what I'd recommend is we can Is there somebody on your team that would run point on this from a technical standpoint?

[16:21:05] System audio (veeral.shah): Yeah. What do

[16:21:06] System audio (veeral.shah): you need? Like, I've got data engineers in Hyderabad and in New York, and we've got, um, it's sort of like, I like to kind of get a feel for like what, who's driving what to make this happen. Like if I, if we get the, I think high— we want high recall, like where we can just validate false.

[16:21:24] Microphone: Yeah.

[16:21:25] System audio (veeral.shah): Positives, whatever,

[16:21:26] System audio (veeral.shah): that's great because, because

[16:21:27] System audio (veeral.shah): this is a human-assisted workflow and we're going to save a lot of time and effort. Also want to understand like what— I want to have a breadth of documents. I want to ask you actually, you mentioned, you know, security and all that.

[16:21:39] System audio (veeral.shah): What

[16:21:39] System audio (veeral.shah): have you seen people do around

[16:21:41] System audio (veeral.shah): synthetic data generation with like some, like building documents that anonymize or, or Basically mask all the IP of our client-provided documents, but are still a good eval. Have you seen people do anything like that? I always want to do that and

[16:21:56] Microphone: Yeah, I've seen it. I think it can be fairly productive, especially on the newer models, like your, I don't know, like Opus 5.5s of the world. But there's sometimes issues if you're trying to recreate scanned documents. I don't think artifacting is quite at the same level, right, as like a real scanned file that recreates a certain DPI, but they're generally reasonably good at getting a starting point. As far as redaction, I think internally we're working on like some redaction tooling even for some of our larger customers in like the data space. So it's probably less of a utility for like getting a, like a test set in place for like— Yeah. Internal use case, but could be.

[16:22:16] System audio (veeral.shah): Yeah,

[16:22:17] System audio (veeral.shah): okay, yeah, true.

[16:22:21] System audio (veeral.shah): Okay.

[16:22:41] Microphone: Potentially explored maybe, but

[16:22:41] System audio (veeral.shah): Here's

[16:22:42] System audio (veeral.shah): why.

[16:22:43] System audio (veeral.shah): I, you know, like, I hate involving IT and infosec.

[16:22:48] System audio (veeral.shah): Like where, and I'm sure you guys are, might be, I think you're SOC 2 compliant and so forth, but like it just creates so much extra, like if we can do it on high, high quality, realistic simulated documents, it just saves a world of effort.

[16:23:01] Microphone: Yeah, we can enable zero data retention for you. That's not a problem at all if that helps the case a bit.

[16:23:02] System audio (veeral.shah): Um,

[16:23:08] System audio (veeral.shah): It might, it might help quite a

[16:23:10] System audio (veeral.shah): bit. Yeah.

[16:23:10] Microphone: Okay, but I think tactfully, right, I think what we Probably should do is engage with somebody who like would, I'm sure, of course, let's say we're successful. Like there's this technical stakeholder that I think you would probably want to consult with to see if this is even a good fit. So whomever that person might be on your team, I would love to engage with them. We run like, you know, 2 to 3 week eval based off of ground truths, a set of documents that would identify that this is actually something that could fit, you know, your platform. And then from there, right, of course, right, like discuss like what implementation would look like. But the ideal outcome, of course, is like getting accuracy, getting latency, and if this meets like, you know, your cost constraints or anything you had budgeted for this in the first place.

[16:23:30] System audio (veeral.shah): Okay.

[16:23:55] System audio (veeral.shah): Yeah. How

[16:23:55] System audio (veeral.shah): technical do you have to be?

[16:23:58] Microphone: Uh, you mean to like own the schemas to set this up? Like what? Like that's a pretty

[16:24:02] System audio (veeral.shah): Let's say I've got

[16:24:04] System audio (veeral.shah): help for the schemas, ERD, the— and we have a practitioner that has— is, you know, fastidious about knowing the meta, you know, the metadata needed for each data point and also we have the, we also solved like getting a broad swath of representative documents of the, of each type that we want to validate.

[16:24:25] System audio (veeral.shah): Um, I'm just curious if you could, like, if, like, I'm a wannabe engineer, so I don't know if that's a good, like, but, you know, I can find somebody. I've got a lot of people I can

[16:24:40] System audio (veeral.shah): talk to.

[16:24:40] Microphone: Yeah, I don't think you need to be technical to own this schema or the hill climbing or validating that there's not regressions around extraction quality. Normally the nuance around technicality would be how it embeds into your product specifically, right? And making sure that's done in a secure way.

[16:24:58] Microphone: Fashion as far as prototyping goes or long-term maintenance maybe of like The like properties that you need output from, you know, a subset of your documents or how you're classifying them, that's less technical if you own things in our pipelines because we provide tooling that kind of surrounds the schema itself that helps increment on that. And you can do that via MCP as well. So if y'all have used like Codex internally or Claude Code, technically you could have a stakeholder mostly engage via that. But you usually do want to think about like guardrails with that as well, right?

[16:25:22] System audio: Yeah.

[16:25:30] System audio (veeral.shah): Yep. Yeah,

[16:25:31] System audio (veeral.shah): I'm sure we'll have to— I just want to make that the Conversation with like risk and with, and also just figure out the resourcing requirement from the data engineer standpoint, um, to, so that we can rock and roll.

[16:25:45] Microphone: Yeah.

[16:25:46] Microphone: And like, I'm here as a resource as well. Part of why I was kind of framing up like the success criteria is that when we go into this, usually we pick like a use case or multiple if that's, you know, important as well. We define like how many documents you want to test and like the data model that you're going for, maybe with some rough examples of like variables that may come into play, like different shapes of documents or edge cases, or we still people see people spill coffee on like a subset of documents. Maybe we test some oddities out, right? If they're synthetic, right, we'll have to play around with that and like make sure that's in the fixed sample set right. And then we'll provide you the starting point and then you can iterate from there. Right. Trying to save you some time. Right. And hit the boundaries or metrics you're trying to evaluate against.

[16:26:25] System audio (veeral.shah): Okay.

[16:26:31] System audio (veeral.shah): Yep. Okay.

[16:26:34] System audio (veeral.shah): Very good.

[16:26:37] System audio (veeral.shah): Let me get my side organized, I think. And if you give me feedback on what I provide you, like in terms of like, this is a shitty eval or

[16:26:46] System audio (veeral.shah): whatever the case is.

[16:26:45] Microphone: Yeah, 100%. Would it be helpful if I send over like just best practices maybe even that you can take internally and you could play with it, right? Like it's not a requirement, but what we see.

[16:26:48] System audio (veeral.shah): Yeah, it would be.

[16:26:55] System audio (veeral.shah): Amazing.

[16:26:56] System audio (veeral.shah): Yeah.

[16:26:57] Microphone: Yeah, and this transformation initiative, like, is there a general timeline on when you wanted to finish this data capture project?

[16:27:06] System audio (veeral.shah): I mean, if I could get

[16:27:07] System audio (veeral.shah): run— I mean, there's a dumb answer that everyone says, oh, if I could get running today,

[16:27:13] System audio (veeral.shah): it'd be amazing. Like, or yesterday.

[16:27:11] Microphone: Yeah.

[16:27:14] Microphone: Or better question, if you didn't solve this problem by February, what would happen?

[16:27:18] System audio (veeral.shah): Well, I'll say this. So

[16:27:19] System audio (veeral.shah): we just finished 7 weeks of like working with the AI partner at our private equity firm around Owning the vision of the future state of the business. What are the use cases? Like, what is the value creation opportunity? And we got approved funding. So it's a good time

[16:27:34] System audio (veeral.shah): in terms of like the— like it's like we know we have

[16:27:36] System audio (veeral.shah): articulated that this is Part of the value capture opportunity and that we've gotten approval to fund it. So that's all.

[16:27:43] Microphone: Yeah.

[16:27:44] System audio (veeral.shah): Good. And what I would just say is that the data engineers I know and what they're tasked against today, that's like sort of like wrangling some involvement from the right people around this and without there's a little bit of not invented here for, because we've built this out, you know, already in a previous state of the world, like with, with Azure OpenAI APIs and a whole bunch of other stuff, document preprocessing pipelines and things. And so I'm just— what I would like to value, I think that they're— I think we're missing a trick or 2. And so that's really part of this evaluation is that You know, really saying that, great, let's also, let's look at a fit-for-purpose document ingestion API to do this job because we now, we don't, we won't have the luxury to do, we want to be able to do a This broader swath of documents quite quickly, and not just in private assets, but then Like I said, that this is, this is true in every business. It's like, it is, it doesn't take up the most of our billable time, like dollar weighted time, but it takes up a shitload of our time. 30% across, you know, financial advisory is like

[16:28:34] Microphone: Yep.

[16:28:51] System audio (veeral.shah): Bunch of data capture, which is insane.

[16:28:51] Microphone: Yeah, it's crazy.

[16:28:53] System audio (veeral.shah): So.

[16:28:55] System audio (veeral.shah): Does that help? Yeah,

[16:28:56] System audio (veeral.shah): it's just like we're ready to go and I, people

[16:28:55] Microphone: Okay.

[16:28:58] Microphone: Yeah, we got the money, let's use the money. We got the funding, let's make it happen.

[16:29:01] System audio (veeral.shah): And yeah, and then I guess the other

[16:29:03] System audio (veeral.shah): question is, do you ever have forward deploy like an FDE type model where like you can land with us to go put, you know, get the thing up and running? Since we got

[16:29:14] System audio (veeral.shah): the money, we don't have the people, so might

[16:29:16] System audio (veeral.shah): be a good way to try to solve for this. If I can be very specific around the outcomes and the, you know, and then

[16:29:22] System audio (veeral.shah): arrange all those other pieces

[16:29:24] System audio (veeral.shah): that in previous projects we just, I, I've done this enough to know that like what, what the things we need are. So, all right.

[16:29:10] Microphone: Yeah.

[16:29:12] Microphone: 100%.

[16:29:15] Microphone: Yeah.

[16:29:31] Microphone: Cool.

[16:29:31] System audio (veeral.shah): Awesome.

[16:29:32] Microphone: So I'll send you an email and then if you could introduce me to the right folks, we can kick this off as soon as possible.

[16:29:37] System audio (veeral.shah): Okay.

[16:29:38] System audio (veeral.shah): And then do we need an M&A or I forget if we have one or

[16:29:43] Microphone: Uh, I don't know. Do we? I do we? I think we do. Let me double-check. If not, um, did you want me to send ours or did you want to send yours?

[16:29:46] System audio: Okay.

[16:29:48] System audio: Not that.

[16:29:49] System audio (veeral.shah): Can we use ours?

[16:29:50] System audio (veeral.shah): It's pretty super standard, but, um,

[16:29:51] Microphone: Okay, um, let me double-check. I'm pretty sure we do, but don't quote me on that. Um, I'll look that up right now.

[16:29:55] System audio: Okay.

[16:29:57] System audio (veeral.shah): And then if you have

[16:29:58] System audio (veeral.shah): something about like the deployment environments, everything from, you know,

[16:30:02] System audio (veeral.shah): like options, everything from on-prem to like what

[16:30:05] System audio (veeral.shah): clouds you work well with and whatever that be, or containers or whatever. Yeah.

[16:30:01] Microphone: Mm-hmm.

[16:30:09] Microphone: I'll put together something that has both best practices and then a separate section on deployment options and where we typically see similar customers, you know, choose certain options for whatever reason.

[16:30:14] System audio (veeral.shah): Okay.

[16:30:19] System audio (veeral.shah): Yep.

[16:30:21] System audio (veeral.shah): All

[16:30:21] System audio (veeral.shah): right, very good.

[16:30:23] System audio (veeral.shah): I will gather the troops and, uh, yeah,

[16:30:25] System audio (veeral.shah): thank you. I'm glad we grabbed jumping on this.

[16:30:27] System audio (veeral.shah): All right, take care.

[16:30:28] Microphone: Thank you.
