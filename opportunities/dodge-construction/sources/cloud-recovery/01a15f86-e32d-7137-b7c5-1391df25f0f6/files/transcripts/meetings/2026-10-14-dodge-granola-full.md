# Dodge Construction <> Reducto — full available transcript

Provider: Granola
Source ID: 537313d0-ec14-4bcd-88f7-7fb6f56b01ab
Source: https://notes.granola.ai/d/537313d0-ec14-4bcd-88f7-7fb6f56b01ab
Event: 2026-10-14 09:00 America/New_York
Retrieved: 2026-10-28T15:11:34.929Z

Coverage: full available provider transcript, offset=0, truncated=false, total_chars=37616. Original speech-to-text errors and source labels preserved. Microphone/System audio identify audio sources; recorder Vinnie Vaswani is not automatically the speaker.

Microphone: Good afternoon, Sujit. How are you?

System audio (sujit): Yeah, hey.

System audio (sujit): I'm good. How

System audio (sujit): are you?

Microphone: I'm Apologies for all these note-takers. I'm not the host.

Microphone: How's everything?

System audio (sujit): Good, good, going good.

System audio (sujit): So you, uh, you are part of Redactor?

Microphone: Yeah, yeah, I work with James. I'm on the go-to-market side as well as James. He's more on the business development side and I'm directly client-facing. So it looks like we have Satyavrat as well on the call. Hello, Satya, how are you?

System audio: Okay.

System audio: Hey, hey, all good, thanks. How are you?

Microphone: I am good. I'm good. So I know we have 30 minutes on the clock scheduled for today. So I think what would be a good use of time is to understand, you know, Some of the motivations that You know, led you to take this call. I'd kind of describe, you know, How we do things a little bit differently here at Reducto as far as document processing is concerned, with the objective, you know, to determine if it makes sense to, you know, proceed with next steps and any further discussions after this call. But Satya and Sujit, anything you wanted to talk about while we're here?

System audio (sujit): Uh, see,

System audio (sujit): in my opinion, it is just an exploratory call.

Microphone: Okay.

System audio (sujit): Right, so I, I

System audio (sujit): want to know what all you guys

System audio (sujit): offer in terms of document processing.

System audio (sujit): And obviously, I mean, we went through your documents, extraction of attributes, parsing, and scoring. So what are the features that you provide? From your API point, then obviously the pricing.

System audio (sujit): So if you can discuss over these points, that would be helpful to understand a bit.

Microphone: Yeah, absolutely. Happy to share some details about pricing. Also happy to kind of describe, you know, some of the features, if you will. I'm curious, James had mentioned you guys are using Landing AI. Is that correct?

System audio (sujit): Yeah, yeah.

Microphone: Okay, um, how's your experience been with Landing so far?

System audio (sujit): Going

System audio (sujit): good at that now?

Microphone: Okay, fair enough. Um, anything you would want to change? Is it our completely perfect solution today?

System audio (sujit): Everyone likes to cost cut, right? So if at all you are, if you are providing a cheaper solution and the better solution,

System audio (sujit): then definitely you will think.

Microphone: Fair enough.

Microphone: Okay.

Microphone: So that brings me to my next point, right? When customers are using another provider, they usually discuss, have discussions with Reducto to discuss Either accuracy, latency, cost, right? So of those 3, what is of the most important to you?

System audio (sujit): Cost

System audio (sujit): in terms of the monetary cost I was specifying,

System audio (sujit): right?

Microphone: Correct. Yeah. So would you say cost is the primary concern?

System audio (sujit): First,

System audio (sujit): see if at all you can provide me the same level of accuracy that landing is providing me, or even better, it's good.

System audio (sujit): Plus The lesser number of credits that we consume as of today with landing, right, it is directly proportional to the cost that we pay them.

Microphone: And with Landing, are you currently, uh, using, uh, are you parsing and extracting or just parsing? Tell me a little bit more about the use case. That would help kind of, you know, help understand, you know, where and if we could help with accuracy.

System audio: Yeah, both.

System audio (sujit): So

System audio (sujit): our company is all about construction domain,

System audio (sujit): right? And we

System audio (sujit): handle Project-related PDF pages, it will have sometimes scans or a proper searchable PDF many times, and we parse it using Landing, we get a Markdown string out of it.

Microphone: Yeah, I saw that.

Microphone: Yep.

System audio (sujit): And then

System audio (sujit): extract certain attributes

System audio (sujit): out of that Markdown.

Microphone: Got it. Okay.

Microphone: And your accuracy today with Landing AI, do you have a rough percentage of what that looks like?

System audio: Mm-hmm.

Microphone: From an extraction standpoint?

System audio (sujit): Uh, 80

System audio (sujit): to 85%, I can tell you, but it totally depends on many other factors as well. So, but roughly 80 to 85%. Okay.

Microphone: Many other factors. Tell me more.

System audio (sujit): Unlike sample light.

System audio (sujit): I cannot always say that the accuracy of landing is always 85%.

Microphone: Yeah.

System audio (sujit): Every

System audio (sujit): time, right? It totally

System audio (sujit): depends on what sample you choose. And right, so there are a couple of other factors as well. But in terms of Reducto, when I had a

System audio (sujit): discussion with James,

System audio (sujit): he said that You guys are better in terms of accuracy.

Microphone: Yeah.

Microphone: Yep.

System audio (sujit): For extractions,

System audio (sujit): plus there are a couple

System audio (sujit): of one features at least I would I would be interested in is confidence scoring.

Microphone: Yep.

System audio (sujit): For the

System audio (sujit): extraction attributes. So I would

System audio (sujit): be more interested in these 2 points plus the monetary benefit.

Microphone: Okay.

Microphone: For sure. Okay. Why don't I do this then? I have a couple of pipelines that I created that I think would be relevant to your use case. And if there's anything specific that you would like to see from a document perspective, like if you find that these documents are perhaps not specific to your use case, let me know. I have a bunch of other pipelines that I think would help, you know, illustrate how accurate we actually are.

Microphone: But I also want to, since you're, you're extracting some values from all documents, correct?

System audio (sujit): Yeah.

Microphone: Okay, so first thing I want to just show you here, because like I, I obviously can tell you I'm the best, right? Like, let's be honest, like I'm paid to tell you that I'm the best, right? Like, it's a bit disingenuous to say, you know, hey, like, you know, you should use my product, right? So I'm not going to do that, but I would— I— what I will like to share here is like an independent benchmark. Are you familiar with MicroOne by any chance?

System audio (sujit): Yeah,

System audio (sujit): yeah, I know that.

Microphone: MicroOne is like one of the leading research labs that provides training data to like OpenAI, Anthropic, et cetera, et cetera, right? They created an independent benchmark, understand, trying to test out the solutions in the market across 225 documents and ran the same test for extraction. And as you can see here, like We come out on top, and this was as of June 30th, 2026, right? Precision, recall, leaf accuracy. Like, I'll send this to you after the call, but like, and then secondly, like Again, I can show you the benchmark of some other provider. At the end of the day, if accuracy is of the utmost importance to you and how that pertains to, you know, processing each cost, I would urge you to run a quick evaluation with us to see if this serves your needs in the first place, right?

System audio: Yeah.

Microphone: Um, I'll give you a few examples that I think kind of like, do you see these are like, I guess firstly, would you say a project, you know, a capital improvement program or some of the documents you might see in your platform today? Something of his nature.

System audio (sujit): Yeah,

System audio (sujit): it has tables. It will have layouts of the rooms, buildings.

Microphone: Got it. All right.

System audio (sujit): And sometimes

System audio (sujit): handwritten

System audio (sujit): notes or the signature.

Microphone: So Yep.

System audio (sujit): That we have to identify.

Microphone: Okay, so let's do this. I'll, I'll show you a couple examples and I have a lot of other handwritten examples, but like, I think, you know, What makes Reducto specifically unique, right, is that, you know, we have a team of engineers who come from autonomous driving, right? And a lot of the principles that pertain to Object detection on the road and understanding the distance between you and the car in front of you or behind you and what's in your surroundings is very similar to determining like what is on a document, what is on a page, right? So Historically speaking, we've always decomposed the document into different regions. So understanding, is this a figure? Is this a text? Is this a table? Is this a chart? Et cetera, et cetera. And each of these regions would have been sent to a dedicated vision language model for that region type. Now, I don't know if you read about R1, but taking the outputs of the last 2 years, we've Created a unified model called R1, which is of course faster and cheaper. But I think what I want to emphasize here is that We've trained these models across 6 to 7 billion pages that we've processed over the last 2 years and are currently processing a billion pages. And precisely why, you know, the fastest growing AI native companies and the largest hedge funds and banks in the world today are using us. So like, I guess, Sujith, is there anything specific that you have found that Landing AI has missed or was unable to parse or extract. That way I can show you certain examples on how we would approach that.

System audio (sujit): In terms

System audio (sujit): of extraction, many times, like when we prompt for certain attributes, Sometimes

System audio (sujit): it deviates.

Microphone: Mm-hmm.

System audio (sujit): That is one of the problems. Then sometimes the pass results are not very great.

System audio (sujit): Right, like the table that you're showing in, uh, right now, it is a pretty straightforward table, but sometimes your table will be hierarchical, like parent, child, subchild, right?

Microphone: Okay.

Microphone: Yeah.

Microphone: Right.

Microphone: Yep.

System audio (sujit): So identifying the

System audio (sujit): relations and properly flattening those becomes difficult if the parsing results are not correct,

System audio (sujit): right?

Microphone: Correct.

Microphone: Um, it usually poor extraction.

Microphone: Is a downstream effect of poor parsing, right?

System audio (sujit): Mm-hmm.

Microphone: Like you can't have good extraction without parsing, right? So like there's a variety of examples on this capital planning intelligence page, but as you could see here, we can identify what's on the page describing the figures, right? Describing like here you could see it's a photo of a dump plow truck. There was one in particular that I thought was very interesting. I, I was looking through this pipeline today, um, here. Okay, look.

Microphone: So if I scroll into this page here, I can barely read this with my own eyes unless I zoom in.

Microphone: And it's able to tell you a regional map, a B2B trail corridor, and it's able to get the small towns, right, in this map of Boston, right? So what I'm trying to explain to you here is like our models are really, really intelligent enough to read the document like a human would. And I would go as far as to say even better than a human, because if I were to print that page out, on an 8 by 11.5 page, I would still have trouble looking at— I would have to closely look at what are these towns. But when it comes to tables and charts, yes, they're really difficult because models typically read from left to right and they're probabilistic. But they— we have you know, built these specific models for tables that takes a 3-pass approach, right? Rows, columns, and understanding merged cells. So, you know, even if there's like checkboxes, for example, or there are no, you know, grid lines, like we're still able to get the parsed output and you mentioned something about confidence scoring, right? Everything is measured from like 0 to 1. So the 1 Is of course like 100% confident. So here, of course, we give you confidence scoring. Now that being said, after the parse results, customers obviously want to extract. So I built a schema here that. is essentially, you know, extracting the document title, issuing agency, plan period, agency owner, etc., etc. And we're able to then also give you all of the extracted values across, you know, what that schema actually needs to a lot that aligns to the schema.

Microphone: So in conjunction with that, we would also give you a confidence scoring, right? So the extract confidence is 99.3, right? I guess I'll stop here. Any thoughts, questions, Sajith and Satya? I can show you more examples here.

System audio (sujit): Okay, so you have parsing level confidence as well?

Microphone: Correct.

System audio (sujit): And extraction

System audio (sujit): level confidence as well

System audio (sujit): for schema.

Microphone: Correct.

Microphone: Correct.

Microphone: Exactly. So I'm curious.

System audio: Yeah.

Microphone: Is there any, like, good

System audio (sujit): And, uh, And the bounding workflow that you're showing, uh, if it's, uh, The extract extracted grounding

System audio (sujit): box. Okay, so,

System audio (sujit): uh, okay.

Microphone: Yep.

Microphone: Correct.

System audio (sujit): During the parse step, you, you have a token-level bounding box, or how it is chunk-level, token-level? Like extract.

Microphone: Um, you could do chunking if you want. I'm curious, like, uh, what would be the rationale to chunk this particular— your documents today?

System audio (sujit): No, no, no, I'm

System audio (sujit): saying I'm interested in token-level bounding boxes, not the chunk-level.

Microphone: Uh, token-level bounding boxes. Could you elaborate that? Elaborate what you mean?

System audio (sujit): Let's

System audio (sujit): say a project detail sheet.

System audio (sujit): Right, and bracket

System audio (sujit): something is written, right?

Microphone: Mm-hmm.

System audio (sujit): Uh, yeah.

System audio (sujit): So how you have highlighted is with the help of the bounding box.

Microphone: Correct.

System audio (sujit): So do you

System audio (sujit): have, let's say if I just

System audio (sujit): want to highlight project.

Microphone: Yes.

System audio (sujit): Do you have the bounding box of project?

Microphone: Oh yes, yes, yes, yes. Oh yeah, uh, yes we do. You can do that. So basically you want like, uh, I got it, more like an annotated like citation about like what if you just wanted to like get a bounding box for project, correct?

System audio (sujit): Uh, yes, basically, ideally in parse step, whatever OCR you are doing for any of the PDFs You should

System audio (sujit): have the bounding

System audio (sujit): boxes per token.

Microphone: Yeah.

Microphone: Got it. You want— yeah, got it. Word-level or character-level bounding boxes.

System audio (sujit): Yes,

System audio (sujit): yeah, yes, yeah.

Microphone: Yeah, we could do that. Yes, yes, absolutely. This is more of just region-specific bounding boxes, but yes, you could do that.

System audio (sujit): Yeah, yeah.

Microphone: You want granular? Yeah, got it. I understand. Citation understood. Yep, we could do that. That's a common use case amongst, let's say, accounting customers, um, who have like AI accounting software that I've worked with in the past. Essentially what they wanted to do is be able to get Word-level bounding boxes, especially because when you have like specific numeric values, And an accountant is trying to, you know, of course, like complete a tax return. They have to understand exactly where on that document that specific value came from. And each, you know, digit is really important to, you know, understanding like whether or not the calculations are correct. So yes, we could do that.

System audio (sujit): Okay.

System audio: Yeah, yeah.

System audio (sujit): Yeah.

System audio (sujit): Okay,

System audio (sujit): so, uh, another question would be, this PDF looks searchable— searchable in the sense it's a pretty straightforward PDF. So do you have a pipeline where you process scanned PDFs?

Microphone: Yeah, absolutely. Um, yeah.

Microphone: Let me see, let me just stop sharing my screen. Let me just find one for you quickly. What do you mean by scan? You mean like poorly scanned, like something that's like coming out a bit, uh, fuzzy?

System audio (sujit): No,

System audio (sujit): let's say you have a paper, you write something on the paper.

Microphone: Uh-huh.

System audio (sujit): You scan it via mobile, convert it

System audio (sujit): to the PDF. So like

System audio (sujit): that.

Microphone: Got it. Yep.

Microphone: So something like here.

Microphone: Actually, this might be a good example.

Microphone: Something like this.

Microphone: Like this.

System audio (sujit): Yeah, yeah.

Microphone: Yeah, so this would parse, tells the whole thing, extract.

Microphone: Gives you the shipment number, right? Like, this is common for like shipping, right? So it's able to give you the numbers and also let's see the extraction confidence for this.

Microphone: Uh, let's see.

System audio (sujit): Terms and

System audio (sujit): conditions are not passed.

Microphone: I beg your pardon?

System audio (sujit): Uh, these

System audio (sujit): terms and conditions on the paper

System audio (sujit): that you are showing, is it parsed properly?

Microphone: No, it's parsed. This is extraction, right? The whole thing is. So, so I'm sorry, I should have highlighted what you're seeing is a visual representation of our API endpoints. Parsing is the first step. And then there's extraction, right? So the extraction is for, you know, pulling out key values.

System audio: Yeah.

Microphone: But yes, we are parsing the whole thing.

Microphone: All right, um, so here's another example. Like, I think this would be relevant here.

Microphone: So the Wi-Fi is really poor in here, right? Something like this.

System audio: Yep.

Microphone: Right, so again, the whole thing.

Microphone: Understanding it's a table, it's a key-value with handwriting, it'll tell you there's a signature, right? Own vest, like, yes. And then of course extracting the whole thing for whatever this specific schema would need. I'm curious, you said that Landing AI is getting you about 80 to 85% accuracy today. Did I hear that correctly?

System audio (sujit): Yep,

System audio (sujit): yep.

Microphone: So now, is there a motivation today? Uh, to get to, let's say, 95% and 99%, or is that not of a priority today? It's just simply cost and 85% sufficient.

System audio (sujit): Well, tell me why not everything. Any— anyone will want to get to 90 or 95+ percent of accuracy,

System audio (sujit): right?

Microphone: What? You'd be surprised at how many people say, I don't care about accuracy, 85% is good. I don't know why, I don't know how they're running their business, but the guy who's going to compete with them to get 99% will probably Uh, win more business. So yeah, I don't know, you tell me. I'm guessing what is the impact of, you know, not getting to 99%, right? Leaving 15% on the table.

System audio: Yeah.

System audio (sujit): No, so

System audio (sujit): I definitely want as much as we can, right?

Microphone: All right.

System audio (sujit): Uh, if you, if you are claiming

System audio (sujit): that you could get me 99%, I'll be more than happy.

Microphone: Yeah.

System audio (sujit): Right, but

System audio (sujit): with all these 95%, we should

System audio (sujit): also take care of the trade-offs between the cost and the

System audio (sujit): accuracy, right? So both of the

System audio (sujit): things should be taken care of, right? So, and in terms of cost, how do you measure yourself?

Microphone: Understood.

Microphone: Okay.

Microphone: So We charge per page. So would every page need to be extracted, Sujith?

System audio (sujit): Yep.

Microphone: Okay, so extraction is at starting is 2 cents per page.

Microphone: Now, of course, right, the more volume you intend to process with us on a monthly basis, the cost per page goes down. So approximately how many pages are you currently processing with Landing AI?

System audio (sujit): Per

System audio (sujit): month we have a volume of around $500K.

Microphone: 500K. So about $6 million. Okay, got it. A year, give or take.

System audio (sujit): Mm-hmm.

Microphone: Okay, yeah. That would put you in the ballpark of the ability to, you know, get some volume discounts. How much? I don't know, but I would have to go back and check. We have some, you know, pricing information that I need to speak with my finance team. They have a calculator, but currently how much are you spending with Landing AI per page.

System audio (sujit): Uh,

System audio (sujit): per page.

System audio (sujit): Per parse.

System audio (sujit): Um, the model that we were using and that is in production right now, we're using 3 credits.

Microphone: Yep.

System audio (sujit): So it's like

System audio (sujit): they have a credit system and credit is,

System audio (sujit): uh, they relate it with the cents. So I remember the credits, at least for parse, 3 credits and 1 credit for extract. You can check their documentation if you want the more details.

Microphone: So basically 4 credits per page because you need to extract everything. You need to parse and extract.

System audio (sujit): Yeah, yeah, yeah.

Microphone: Okay, and what's the cost per credit?

System audio (sujit): And if I don't— that's a custom

System audio (sujit): enterprise plan. I mean, we are not sure about the exact things. It's— there was a, like you said, it was a volume negotiated rate,

System audio (sujit): right? So yeah, we get like about 500,000 credits every quarter

System audio (sujit): or something like that.

Microphone: Understood. Okay, so at what point would it make sense for you to entertain, like, you know, uh, an evaluation of a reducto, assuming we can get 99%, like, right? Like, I don't want to create a situation where we, you know, create, you know, are conducting an eval, right? You recognize it as accurate, but it's not fitting in within the company's budget. So I'm curious, is like, is there, you know, a break-even point where this would make sense and where it wouldn't?

System audio: Uh, it's honestly, it's Yes, there are budgets.

System audio: We are okay to extend the budget slightly if it does give better accuracy, but for us it is a combination of accuracy and the point around the confidence bit, right? So the point around here is that we've got human content folks kind of taking a look at this stuff as well.

Microphone: Okay.

System audio: If we can reduce their workload heavily by being very confident about which documents they need to look at, which documents they don't need to look at, that's a bigger one for us. So to Sujit's point, uh, If you give us 100% accuracy and you guarantee us 100% accuracy, well, it's done and dusted. Like, there's nothing else for us to do here. But if Given that there is a margin of error and the margin of error needs to be measured per page, So that we can decide whether we can route it to the right folks. That's kind of what's more important to us. So what we do is, uh, we built a custom confidence scoring model which is a combination of what Blanding gives us and our own kind of understanding of how this works. But the problem is that the extract-level confidence scoring is not great, and that's kind of what Sujit's point was, which is the token-level confidence, which is I've extracted, say, Bill of Rights as the page type.

Microphone: Got it.

Microphone: Yeah.

Microphone: Right.

Microphone: Yep.

Microphone: Okay.

Microphone: Okay.

Microphone: Yep.

Microphone: Yep.

System audio: And, uh, can you give me the confidence score for the phrase Bill of Rights, right? For the tokens that I've extracted, not for the bounding box, not for the parse, for that exact phrase.

Microphone: Okay.

System audio: Because otherwise we are just building a guessing confidence model after a point by using features that may be the right ones.

Microphone: Okay, understood. Okay, so you have like an internal eval you've already have built with benchmarks that you're trying to hit for parse, but it's the extraction piece that you're having trouble understanding how to measure. Accuracy and performance relative to landing and what else is in the market, if I'm hearing you correctly.

System audio: Yeah, yeah.

Microphone: Okay, understood.

System audio: The costing is like, if we hit breakeven, that's more than fine, right? It's not like I'm looking to heavily reduce the budgets right now, but it is, uh, we don't want to reduce the budgets and then have to add 5 more people. Then we've not really hit the budget.

Microphone: Yeah. And like you made it.

Microphone: No, because that, that's where most of the cost is going to go anyways, right? Either using capacity of humans there they could do other things versus in conjunction with adding more humans to look at something. So what brings me to my next question is like, what percentage of The documents that you find that Landing AI is insufficiently extracting where you actually have to, you know, have a human manually review them?

System audio: All right.

System audio: You're talking about 100 minus accuracy there then, right? That's sorry, just to be clear.

Microphone: I'm sorry?

System audio: Uh, that would be 100 minus our accuracy rate. Is that what you're asking?

Microphone: Yeah, like you mentioned, like there are situations where you actually have to have humans manually review documents. Did I hear that correctly?

System audio: Yeah, yeah.

Microphone: Okay, so let's say in a given week, right, what percentage of the time do you actually have to have a human come in and say, you know, Landing AI can't extract these values, can you look at this document?

System audio: Oh no, so the point isn't it's not able to extract these values.

Microphone: Yeah.

System audio: Because it's a vision model underlying, at the end of the day, it's going to give you a value.

Microphone: Correct.

System audio: It's on we need the confidence to say that whether is this value correct or not in an automated way.

System audio: Before a human, before deciding whether a human should take it.

Microphone: Oh, understood. Got it, got it. So, okay, so it asks, okay, if there's like, let's say, less than 90% confidence, just using arbitrary numbers, then route to a human. If it's greater than 90%, let's— okay, understood. So you don't have that insight and ability to determine whether or not, like, if it should be routed to a human in the first place. So one could argue

System audio (sujit): Yeah.

System audio (sujit): Yes. Yeah.

System audio: Yeah.

System audio: Yeah.

System audio (sujit): Yeah, that is why we

System audio (sujit): have, that is why we have built our own confidence scoring model.

Microphone: Understood. Okay, now

System audio (sujit): Yeah, that was Sajid's point about the token-level confidence, which is for the exact kind of attributes that we've extracted from that page using the extract step.

Microphone: Okay.

Microphone: Ah.

System audio: Can we get a confidence score for those exact values? Because otherwise, again, we're just going back to building a confidence scoring model.

Microphone: Yeah, yeah, yeah. You want— okay, got it. You want— okay, okay, we could definitely do that. Let me— so I guess the question first, any last remaining questions? You have 4 minutes left. And is there anything I should have addressed that I did not address on today's call?

System audio: Uh, just one small thing which we need to kind of ask anytime, kind of when there's this thing, which what is, uh, the roadmap? Because the R1 model is super impressive. We've read the benchmarks and we've kind of tried it out. So it's super cool. It works really well and the latency is super quick compared to landing because of the difference between the way the model works versus the agentic flows, right? So that's super cool. But one thing that we do need to ask is, A, I know you folks are in a growth stage, so is the pricing going to change over the years?

Microphone: Please.

Microphone: Yep.

Microphone: Yep.

System audio: Is there a plan for that? Because we do need to lock in a certain level of pricing, or is that something you can guarantee? Or while it might not be a 3-year lock-in on a contract, could it be a 3-year lock-in on pricing? That's one. Secondly, what's kind of the roadmap like? Because We don't want to start using a super impressive model and then suddenly find out that model's not going to be there.

System audio: So those 2 things mostly which we have to ask when checking a vendor, right?

Microphone: Uh, the pricing bit. So you're asking, could we guarantee the price for 3 years? Is that what you're suggesting?

System audio: I mean, not 3 years is just an arbitrary number, right? Can you guarantee the pricing for the near future? Because we've seen it a lot where we get into a super Interesting kind of rate card, and then that pricing changes because, you know, info is going to get expensive, models are going to get heavier stuff.

Microphone: Oh God, is your concern, will it get more expensive over time versus did I sign up for a bad deal and it's cheaper in 6 months?

System audio: Yeah, yeah, yeah.

Microphone: Oh no, in fact the opposite happened. Like our prices were more expensive and because of creating R1, We're in that unified model again, being more accurate, but also cheaper. We reduced our prices in the last like 3 months significantly, almost by 40%.

System audio (sujit): Okay, nice.

Microphone: So if anything, it's going to get cheaper. I thought you were concerned, like, man, I signed up for 2 cents a page and now they're selling it for half a cent. No, no.

Microphone: Now, if anything, it'll get cheaper. We invest in infrastructure pretty heavily, and as a result, we're able to pass on the savings on margins down to the customers. Yeah, we can actually— more than happy to have like a product discussion with my team. There's a lot of cool stuff.

System audio (sujit): So, uh, or Yeah.

Microphone: And like, we move very quickly, and I'd love to kind of showcase what would be most relevant to you.

Microphone: And next week you're going to see a big launch. I don't want to spoil the surprise, but a big launch for some new features actually.

System audio (sujit): Okay,

System audio (sujit): uh, I mean, I don't know how your model, business model works, but will you be able to lend us some trial credits so that we try on our domain

System audio (sujit): pages?

Microphone: This is what I was actually going to suggest.

Microphone: Why don't you send me a few examples? Of the hardest document types that you'd want to test.

Microphone: And then a solutions engineer and I can, you know, work with you on an evaluation process documenting, A, what we're trying to measure.

Microphone: B, the timeline, and then see like what would, you know, the success criteria need to be to help you feel confident that this could even be a solution for your extraction needs. And then in that process, we would issue you, you know, sufficient number of credits for you to actually run the eval. I just need to understand like how many documents or pages you intend to process. Is that something you're open to, Sujith?

System audio (sujit): I'm, uh, I

System audio (sujit): would be open to the second point first, where if you give us the trial credits, we have the pipeline all anyway ready, right? So we can use your API key to test.

Microphone: Yeah.

System audio (sujit): Bunch of pages and then we can have a next set of discussions.

System audio (sujit): Like what accuracy we are getting using your API, and it will be a proper apple-to-apple comparison with Reducto versus Landing, right? So

Microphone: Yeah, that's totally fine. I'm more than happy to do that. It's just that I think for me to issue credits and to get approval, I would need to have some sort of like documented eval process.

System audio: Okay.

Microphone: Right. So yes, we can do that. And that would require, of course, just working together on schemas because ultimately, right, like part of that service and eval process is to ensure you have the schemas built in such a way where you're getting the values consistently extracted with very high confidence, right? So if you're open to that, yes, we can, we can absolutely give you the credits needed for you to run the test after the pipelines are created. Of course, and I know it takes like 30 minutes to an hour. To just get this sorted. And then yes, we'll give you the credits and the API tokens to run as many documents as you need.

Microphone: Regarding this particular problem that you've discussed, is there, um, I guess, is it fair to assume you want to solve this by end of year, or is this not an urgent problem to solve for in the first place?

System audio (sujit): It is

System audio (sujit): sort of urgent.

Microphone: Okay.

System audio (sujit): Because we have system, 2 systems deployed in production which uses landing.

Microphone: Yes.

System audio (sujit): And we will

System audio (sujit): definitely

System audio (sujit): want to improve.

System audio (sujit): Those systems, right? Whatever numbers, metrics, business success metrics that we have right now, we will definitely want to improve them. So based on whatever evaluations we will run eventually with Reducto, I'll— first step I'll have to do is I'll have to propose this to my seniors, right? Like CTO or the

System audio (sujit): other

System audio (sujit): stakeholders that This is what landing is giving and this is what Reducto is giving. And then there will be definitely a second step of discussion. Now what?

Microphone: Okay.

Microphone: Now what? Like, okay, like what's the price? Like why change? Right. So building a business case, which I can help you with that. That's not an issue at all. Um, what would be most important to senior leaders? What would they wanna see besides higher accuracy?

System audio: Yeah.

System audio: Yeah.

System audio (sujit): Cost.

System audio (sujit): Business leaders always prefer cost, right? And we as the data scientists

System audio (sujit): always prefer

System audio (sujit): accuracy. So that's why trade-off between both of them have to be mitigated properly.

Microphone: I know, man.

Microphone: Yeah, I get it. I totally understand. Um, okay.

Microphone: Uh, okay, let's do this then.

Microphone: Let's, uh, do you wanna reconnect, let's say Friday or Monday of next week and we can kick off with Nival and you can send me those documents and I can then issue out credits?

System audio (sujit): Works.

Microphone: Okay, what works better, Friday or Monday?

System audio (sujit): Monday should

System audio (sujit): be fine, Satya. Yeah, Monday works.

Microphone: Okay, uh, what time? You guys are where in India are you guys based? Mamigan?

System audio (sujit): Bangla.

Microphone: Bangalore. Okay, so it's 9 and a half hours my time. Do you— what time do you work till? I don't want to take up your evening.

System audio (sujit): Yeah.

System audio (sujit): Uh, Monday we can

Microphone: Like, does Like, yeah, you, I have 11 AM ET, um, but I also could do Tuesday at like 9 AM my time, which would be the same time we met. Is that okay?

System audio (sujit): Yeah,

System audio (sujit): Tuesday should be fine then.

Microphone: All right, I'm gonna put a hold there.

Microphone: Do you guys use Slack?

System audio (sujit): We

System audio (sujit): use, but Teams is preferable.

Microphone: Okay, let me, uh, we can even get a shared Teams channel going. Let me see how I can get that started for you so that we can, you know, start streamlining communication.

System audio (sujit): But I'm not sure

System audio (sujit): whether we can get it because Landing also tried it and because of security reasons our team has blocked them.

Microphone: Okay, all right.

System audio (sujit): So neither

System audio (sujit): Slack nor Teams, we cannot get a

System audio (sujit): No.

Microphone: Okay, neither Slack or Teams. Okay, got it. Because like, I hate— I'm sure you hate email as much as the next guy, man.

Microphone: Okay, all right, maybe a WhatsApp group chat. I don't know.

System audio (sujit): Yeah, yeah.

Microphone: Um, cool. So yeah, if you want to send those documents, I'll send those invites, uh, over, uh, create those pipelines for you, and then we could start measuring like what we want and then give you API tokens. Sound good?

System audio (sujit): Okay, fine.

Microphone: Sajid, Satya, anything else you guys wanted to discuss?

System audio: No, I think I'm good for now.

Microphone: That was good. Okay. I hope today's conversation was valuable and I look forward to reconnecting on Tuesday. I'm really excited about this project.

System audio (sujit): Yeah,

System audio (sujit): thank you. Bye.

Microphone: All right, thank you. Have a good day.

System audio (sujit): Thank you. Bye.

