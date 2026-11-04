# Reducto <> Blue Cross Blue Shield — full Granola transcript

Source: https://notes.granola.ai/d/173bc7d3-8685-4038-8f9f-bd5670593f18
Meeting: November 3, 2026, 4:00 p.m. EST. Retrieved: 2026-11-04T02:30:42.927Z.
Coverage: full available transcript; truncated=false; total_chars=52563. Audio-source labels are retained and do not independently identify speakers.

System audio: Hey, good afternoon.

System audio: Is that Vinnie? Good, how are you?

Microphone: Hey Steve, how you doing? Good, good. Thanks for taking the time to connect. Is now still a good time?

System audio: It is, yeah.

Microphone: Absolutely. Well, yeah, I know my colleague James reached out, and as far as an agenda is concerned, I know we have like about 28 minutes left allocated, so I was thinking we could spend the time to understand, you know, your specific use cases, then I can discuss or kind of showcase some relevant data pipelines or document pipelines that I've created and give you a sense of what Reducto is and then what the objective to understand at the end of the call if it's, you know, worth for us to proceed with further conversations. But I'm curious, Steve, anything specific you wanted to address on today's call?

System audio (Steve Fernandes): Mm-hmm.

System audio (Steve Fernandes): Uh, not

System audio (Steve Fernandes): really. I haven't heard of Reducto before. I'm curious.

System audio (Steve Fernandes): And, um, let's learn more about it, I guess.

Microphone: Okay, cool.

System audio (Steve Fernandes): Yeah, I don't

System audio (Steve Fernandes): have any

System audio (Steve Fernandes): questions.

Microphone: Um, so I'm sorry.

System audio (Steve Fernandes): I said I didn't have any questions,

System audio (Steve Fernandes): but, uh,

Microphone: Okay, got it.

Microphone: Yeah, absolutely. So do you mind if I ask you just a few questions to contextualize this a bit for you and make sure— okay. So typically when customers or prospective customers engage with us, it's usually centered around improving, you know, accuracy, cost, or latency as it pertains to document processing. I'm curious, does any of that resonate or is this more of a conversation just to learn and understand what Reducto can do for you?

System audio: Sure.

System audio (Steve Fernandes): Well, I

System audio (Steve Fernandes): do use— we do work with UiPath and we do IDP, but so we've had IDP solutions for a few years, so we've been— that is one

System audio (Steve Fernandes): of, one of a few that we

System audio (Steve Fernandes): work with, so, um,

Microphone: Mm-hmm.

Microphone: Okay.

Microphone: So you— I heard IDP, I started like UiPath, IDP. What was the last thing you said?

System audio (Steve Fernandes): Well, it's one of a few. So I mean, my team has worked with, um, there's a product called Datum Rapid Capture several years ago, and then we've got some AWS Textract solutions as well as, like I said, UiPaths. offerings.

Microphone: Yep.

Microphone: Okay, got it. Interesting. And your primary use cases today as it pertains to document processing, are these agents? Is it, you know, document workflows or, you know, just simple RAG?

System audio (Steve Fernandes): Um, they are a

System audio (Steve Fernandes): combination, so I would say a lot of them are, um, we are working on ingesting documents, and there could be a variety of documents with PHI in them, so trying to understand what the document is and we're extracting metadata. We've not been into much classification, so we've been trying to figure out what to do from a classification perspective because we get quite a complex stack of documents sometimes. 1,000-page fax that we might receive and we need, and it's not a single thing, it's many components within it. So what's the most efficient way to figure out what's in there before we start?

System audio (Steve Fernandes): Right, yeah.

Microphone: Mm-hmm.

Microphone: Got it.

Microphone: So if I'm hearing you correctly, like for that specific issue is you get a packet of documents and within that document there are essentially like different parts of that document you want to split.

Microphone: And then take key values that need to be extracted from this large 1,000-page document that you just referenced, correct?

System audio (Steve Fernandes): Yeah, and it's

System audio (Steve Fernandes): not— there's some pages like fax cover sheet or a form which might have key-value pairs that might make sense, but I don't know if you're familiar with the healthcare space, but we're dealing with medical records, you know, looking at a ton of Um, Medical information that is unstructured. It's not, not in a single

System audio (Steve Fernandes): key-value pair, so

Microphone: Yes.

Microphone: Yeah.

Microphone: Of course.

Microphone: Understood. So what is the primary workflow that you are engaged with, Steve? The reason I ask this question is I can take this conversation a few different ways, but it would help me understand, you know, where, what workflows are you working on particularly on a day-to-day basis?

System audio (Steve Fernandes): A lot of

System audio (Steve Fernandes): them, like I said, are with medical records that we may receive from providers.

System audio (Steve Fernandes): or our stakeholders. So it all depends on the specific use cases that our business comes to us with.

Microphone: Got it.

Microphone: And is it primarily to support claims? Is that a fair assumption?

System audio (Steve Fernandes): It's one of the

System audio (Steve Fernandes): many things. Yeah, claims is a huge portion of that.

Microphone: Okay, got it. So now it sounds like you have a lot of tooling in place today. I'm curious to understand, you know, What do you love about those solutions and what would you want to change?

System audio (Steve Fernandes): Um, They're getting better over time, so there's a lot we can do with those solutions. Um, they're, you know, more out of the box, uh, they're getting better with that, so the onboarding time to implement solutions is much quicker.

Microphone: Mm-hmm.

Microphone: Okay.

System audio (Steve Fernandes): But, um, I think, uh, I guess.

System audio (Steve Fernandes): Over time, many of the pain points are being addressed. So I think they are— and I'm speaking specifically to UiPath, but they are, um, definitely getting better with capabilities. So

Microphone: Yeah, and you said pain points. What pain points have you recognized with those solutions? I guess specifically UiPath.

System audio (Steve Fernandes): No specific

System audio (Steve Fernandes): ones I can call out. I mean, I think it's just like I said, capabilities or the time it takes to implement.

System audio (Steve Fernandes): With the latest versions, you can implement things pretty quickly. It's just defining the best way to apply the capabilities to business need.

Microphone: Right, refining.

Microphone: Um, do you— can you elaborate?

System audio (Steve Fernandes): With—

System audio (Steve Fernandes): for refining.

Microphone: Yes.

System audio (Steve Fernandes): Well, I mean, they're just getting better in terms of like the latest,

System audio (Steve Fernandes): uh,

Microphone: Oh, understood. UiPath is refining, not necessarily you have to refine. Okay.

System audio (Steve Fernandes): Yeah, UiPath is Yeah.

Microphone: You said the time to implement, um, I'm curious to understand that a little bit more, right? Are you suggesting that when you receive like a new document type or something that's like an edge case, perhaps you have to go back and reconfigure the UiPath?

System audio (Steve Fernandes): Yeah, it

System audio (Steve Fernandes): depends if it's structured or unstructured and if it's either— I guess it's not so new, but their capability for called IXP.

System audio (Steve Fernandes): capability, you just use prompts

System audio (Steve Fernandes): to define your templates compared to their previous, I think it was called document understanding, where you had to define the structure and it took a lot more time to define the documents.

Microphone: Mm-hmm.

Microphone: Right.

System audio (Steve Fernandes): It's an implementation

System audio (Steve Fernandes): of a new template is— could be hours instead of days and weeks.

System audio (Steve Fernandes): So

Microphone: Okay.

Microphone: Yeah.

Microphone: Okay, great. That is helpful to understand. So it sounds like UiPath is your primary IDP solution today.

System audio (Steve Fernandes): Fair,

System audio (Steve Fernandes): yeah, that's fair, yeah.

Microphone: And again, would you say it encompasses like 80% of like your document footprint?

System audio (Steve Fernandes): Well, not everything. There's a lot of manual today, so it is. But as far as whatever is automated, I would say yeah, it's a good piece.

Microphone: Mm-hmm.

Microphone: Okay, manual. Okay, manual. So when customers I speak with, a lot of them also want— so they want to like solve Cuff for 2 primary fundamental challenges, right? And I'd be interested to understand, like, if any of these apply to you, Steve. The first one is like, I have a solution in place, but the accuracy is not meeting my standards and as I continue to, you know, ingest more documents, I just find the accuracy starts to deteriorate, especially as it pertains to, let's say, edge cases or the long tail of documents. So think like in your world, really messy handwritten notes.

System audio (Steve Fernandes): Yeah.

Microphone: Or the second piece is like, you know, there's parts of the workflow that are manual and they need to be, and it's being manually reviewed by a human.

Microphone: And I want to at least decrease by some percentage, right, the amount of time it takes for humans to actually review these documents.

Microphone: I'm curious, Steve, are you trying to solve for any of those challenges today at Blue Cross Blue Shield?

System audio (Steve Fernandes): Yeah, I

System audio (Steve Fernandes): think it's the amount of time, the quality, the detail you can cover with the tools, the complexity. So it's combination of all of those, yeah.

Microphone: Yeah.

Microphone: Hey.

Microphone: Okay, so the time it takes to review the document, correct?

System audio (Steve Fernandes): Okay.

Microphone: All right, approximately, like, you know, we don't have to go into the details too much, but do you have a general sense of like how much time it takes today for some human to review these documents?

System audio (Steve Fernandes): Yeah.

System audio (Steve Fernandes): It depends

System audio (Steve Fernandes): on the document, I guess. If it's simple documents, could be minutes saved. Large documents could be hours. Like, it all depends on the specific use cases.

Microphone: Right, and, and

System audio (Steve Fernandes): Not sharing

System audio (Steve Fernandes): much information. Yeah, it

System audio (Steve Fernandes): depends on the process and the type of document and the process behind it. So

Microphone: Right, so essentially some documents are harder to read, some documents are easy to read, but in short, right, there's a Manual review process. And I guess in an ideal world, right, do you want to eliminate the human process or decrease it by a certain amount?

System audio (Steve Fernandes): Yeah, I want to make it more value-added, human process versus the focus on the decision-making and takes like a lot of the grunt work.

System audio (Steve Fernandes): Out. So, um,

System audio (Steve Fernandes): rely on

System audio (Steve Fernandes): automations to catch more of the details that the humans can miss. So

Microphone: Right.

Microphone: And is there anything specific that's causing you to want to like think about automation today? Like, is there anything going on in the business that's compelling you to look at a solution in the first place?

System audio (Steve Fernandes): Well, it's like automation, just cost savings, efficiencies, um, just across the board. It's everyone's going through that right now, so

Microphone: Mm-hmm.

Microphone: Okay, so is there like

System audio (Steve Fernandes): Nothing ordinary.

Microphone: Okay, yeah, that's fair. I hear you. So this is like an initiative that's coming from top down to be more efficient and essentially reduce costs across the board, which would of course include perhaps reducing the number of human hours, if I'm hearing you correctly.

System audio (Steve Fernandes): Yeah, fair.

Microphone: Okay, cool. Why don't I do this? I'll kind of share like what we do, and I want to make this much more collaborative and just make this, you know, a bidirectional discussion.

Microphone: So I'll kind of share a few slides and just kind of dive deeper into exactly like what Reducto is. But before I do so, I just want to make sure anything from a technical perspective you wanted for— wanted me to address today on this call?

System audio (Steve Fernandes): Not

System audio (Steve Fernandes): specifically, not yet at least.

Microphone: Okay, cool. So at a very high level, Steve, you know, we are in essence like the platform from document work, right? And I can, you know, take this conversation in a few different ways, but I'll keep this very High level for you as far as like what, you know, our document processing capabilities are concerned, what they entail and how they can improve some of the things you're discussing. Because I heard classification, I heard, you know, manual review time, I heard you know, getting better results, right? The complexity of documents sometimes is really difficult to read. And this is why, you know, companies of the largest, some of the largest hedge funds and financial institutions in conjunction with you know, the largest and fastest growing AI native companies leverage us for a lot of their document processing and document related work, right? And I think, you know, you know, there's a lot of solutions out there historically, right? Like UiPath.

Microphone: Legacy OCR has been in the industry for almost 30, 40 years now, and whilst they have served like a need for what I think is really good for like homogeneous set of documents, I find that when you start to introduce complexity, you start to introduce some level of variance, whether that's a handwritten note or a table or a unique layout or an obscure footer, for example.

Microphone: You know, you might find that it doesn't support, right, that those specific edge cases.

Microphone: And what I find is that, you know, customers like yourself will typically opt for reviewing documents manually or go back and try to re-templatize their OCR solution, right? And to support that edge case only for them to take a reactive approach. And then the other facet of this is a lot of customers are reviewing this or looking at this from like the lens of LLMs. Could I throw LLMs at the problem? Right. Aside from being incredibly costly, Right. When you're paying input and output tokens, it's LLMs were purposely built to be really intelligent reasoning engines, but inherently, right, are probabilistic. And when you and I are looking at a document, or any human for that matter, we are looking out, we are looking for deterministic value, right? We understand that. You know, a patient submitted this particular medical record with this particular diagnosis and, you know, this specific medication needs to be administered, you know, X number of times throughout the week, right? So LLMs aren't necessarily the best solution either, right? Because bad inputs ultimately lead to bad outputs. So we have spent the last 3 years across every single industry, right? Training models specifically to read documents like a human would, right? And serving every edge case and training these models with the most unique set of document types that allows customers, like I mentioned in my first slide, to get the greatest accuracy without having to reconfigure or retrain any of their pipelines to support any document type.

Microphone: Right. And, you know, of course, I can tell you we are the best. Right. This is an independent study that's been Benchmark, sorry, that's been done that compares our models in relation to some of the frontier labs. So we offer like a variety of different products. For today's discussion, I'll keep it more API focused, which is, you know, the foundation of our products that powers other things like, you know, document agents and Atlas is to think of end-to-end workflows. But for today's discussion, I'll focus on document APIs. But at a high level, Steve, does this resonate at all? And is there anything you want me to double-click on before I dive deeper into like a demonstration of like our platform? You're on mute, Steve. Sorry.

System audio (Steve Fernandes): I was saying

System audio (Steve Fernandes): I'm not specifically— I said I'm familiar with most of these terms, all of these terms,

System audio (Steve Fernandes): and with IDP. So, um,

Microphone: Yes.

Microphone: Got it. So like, let's take this, right? Like, this is a pipeline dedicated just for handwritten notes.

Microphone: I specifically created this for this particular call just to illustrate a point. And what I want to emphasize here is that our customers typically have pipelines for any document type. It's not specific to handwritten, but I also just want to just highlight, like, despite every one of these documents looking different, like, right, I'll show you the parsed and extracted outputs with very unique edge cases right.

Microphone: What's happening right here is immediately the document Right. Historically has always been— has always taken the entire document and decomposed it by regions. Right. Is it text? Is it— is it a value? Is it a table? And then historically, right, because, you know, we've been in this business for 3 years, we've used to orchestrate each of these regions to a specific dedicated vision language model. Now, more recently, like the last 2 months, we created something called R1 that takes this, these outputs for the last 2 to 3 years. And create a unified model that can give you, of course, better accuracy. And I'll showcase how much faster this is. And as you can see here, right, we have the parsed output, right? We can read the document with high fidelity and regardless of like what, you know, how this, you know, the, this, uh, The text is written.

Microphone: Right. And if it comes in, you know, unique formats, right, or just, you know, barely legible for a human, we can pick this up, right? So I want to emphasize here is like we can also give you like diagrams.

Microphone: Keeping the tables intact.

Microphone: Right. We can also give you like key-value pairs, but I want to emphasize here is that like it's very important when you try to reduce the manual intervention. That you have a solution that can support these unique edge cases, especially when it— as it pertains to like, you know, insurance where you have to be very precise with whether a claim can be approved or denied. What we're looking at here, Steve, is simply a visual representation of our API endpoints. This is Studio. So Studio allows you to go test, it can, you know, give you an understanding of what's happening behind the scenes. And what we're looking at is Parse. Now, this is where extraction comes into play. But before I dive deeper, thoughts, questions on your end, Steve? I have other pipelines to show as well, but any questions?

System audio (Steve Fernandes): No, so

System audio (Steve Fernandes): parse is more on the layout, right?

Microphone: Right. It's parsing is simply trying to understand like, okay, what is on the document? All right. What exactly am I looking at and can I be able to And like just identify what is on it. Like what exactly a layout model, right? Taking a layout model and then reading the document like a human would, right?

System audio (Steve Fernandes): They're looking at the

Microphone: Now extraction is what I think what you're ultimately seeking to resolve, right, is where, okay, when I parse this document and we are of the mindset like to have really good extraction, We need to have really, really good parsed outputs. But extraction, of course, comes into play where it's like, okay, I have the parsed output. Now what are the key values that I need to extract and what are the— what is the context or context or content on this document that I could simply ignore? Curious, Steve, do you have any sort of schemas built already to extract values?

System audio (Steve Fernandes): We have a

System audio (Steve Fernandes): few, I mean, basic metadata.

System audio (Steve Fernandes): Some of the documents here.

Microphone: Okay.

Microphone: Cool. So any schemas you already have, you can of course like upload via JSON. You can create one using natural language, but as you can see here, we have built schemas that want to extract document type, record date, patient details, finding, diagnosis, drug name, and we're able to do that with incredibly high fidelity across every one of these documents. And for anything that's missing, right? So put this in the perspective of like claims, we want to deny a claim and certain values aren't met. We can actually identify that there's no data, right? It says null for that matter, right? So this is a pipeline dedicated to like handwritten notes.

Microphone: And if you have something more complex, right? So like difficult medical records, just, you know, of course, this is actually a very interesting case because these are just generic medical records that are identifying what the problems are. And of course, like you have very simplistic ones in freeform text, right? They can still give you the outputs.

Microphone: But then you also have something unique where this is from like the 1880s from the Civil War. Sorry, it's a bit slow, my Wi-Fi here.

Microphone: One second.

Microphone: And we could still parse this entire thing, read the entire document, and extract the values across this old medical record that I think encompasses 20 pages, right? So we can tell you this is a gunshot wound to the face. With citations back to the original source on that document with bounding boxes.

Microphone: Right.

Microphone: And of course, keeping the schemas and the relevant schemas you would need intact in tablative format if you need some sort of like, you know, tablet table. For these types of values. Now what you're seeing is a visual format, but then you can of course send this JSON. So I'm curious, like, where do these values typically end up? Does it end up in like a data warehouse? Does it go through some like claims a review engine? Tell me a little bit more downstream what happens.

System audio (Steve Fernandes): Well, it's a

System audio (Steve Fernandes): combination of those. We send it down to our downstream systems and continue some of the automation. So they may get posted or just used by the next automation in line.

Microphone: Okay, so what happens, Steve, curious, like if the value or the extracted value gets sent downstream and it's, you know, it's, uh, It was a poor extraction, or like somebody looked at the document and sent the wrong value downstream. What actually happens?

System audio (Steve Fernandes): Well, it

System audio (Steve Fernandes): depends, I guess, if we've got the human review part of the flow and it can be edited before it's sent downstream.

System audio (Steve Fernandes): But if it's— if the validation is separate, then, then of course once it's left our OCR and the extraction side, then we have to build something separate. But again, UiPath has the human review components in there. So the— it's important to keep the human review close to the extraction as well.

Microphone: Mm-hmm.

System audio (Steve Fernandes): But

System audio (Steve Fernandes): at some point it breaks, I guess. I

System audio (Steve Fernandes): don't know if your platform addresses that, but once you've modified it and it's gone much further downstream to another system, then you can't— at some point you can't come back to the document, right? So, oh.

Microphone: Right. Has that ever happened?

System audio (Steve Fernandes): I guess, yeah,

System audio (Steve Fernandes): there's— it depends on how we design the overall end-to-end, but as with most companies, we probably have a bunch of systems, so it's— you can't build everything into one system. So having it, um, some of it has just been created with how things flow through each component.

Microphone: Okay.

System audio (Steve Fernandes): Yeah.

Microphone: Interesting.

Microphone: So

System audio (Steve Fernandes): So I'm looking at

System audio (Steve Fernandes): your overall architecture. I guess you've got parse, extract, split.

Microphone: Yep.

System audio (Steve Fernandes): Classify.

Microphone: Yep.

Microphone: Correct. Classify. You mentioned classify support.

System audio (Steve Fernandes): Yeah,

System audio (Steve Fernandes): so this split and classify, is that in the right— is that the sequence you normally go through?

Microphone: Yeah, so we have— so parse, extract, classify, split. So when you told me about the use case where you had a packet of pages of documents and essentially you wanted to get key values from specific pages in this 1,000-page document, yes, that would be more appropriate for splitting, right? Because it sounds like— and correct me if I'm wrong, Steve. Where you want to, you know what to look for and what page that might be on, but you want to Essentially automate, right, the review of that 1,000-page document, correct?

System audio (Steve Fernandes): Right.

Microphone: Okay.

System audio (Steve Fernandes): But do you— yeah, I'm just curious if you extract and then classify and then split, like what is the sequence of those operations?

Microphone: Yeah, I'll show you right now here.

Microphone: So for the use case you're talking about, it's more of a split use case, right? So Here, let me just show you a Split medical.

Microphone: Uh, This might be a good use case here. So similar but not quite, but this is more of like a loan underwriting. So first it would parse the entire document, right? As I mentioned, like the foundation for everything is good parsed outputs, right? Like what is it? What kind of like content is on this document? Right? What regions and values are on this exact document? And then from there it would split the whole thing. So this is like, imagine like you're trying to get a loan underwritten, like is it a photo ID? Is it a pay stub? Is it a W-2 tax form? Right?

System audio: Mm-hmm.

Microphone: And then after it gets split, each particular split item would get its own dedicated extraction schema.

System audio: Okay.

System audio (Steve Fernandes): That

System audio (Steve Fernandes): makes sense. Yeah.

Microphone: Right. So this is a sequence of operations.

Microphone: I'm curious, like when you have those long documents, like are your systems able to handle the splitting of a document and send it to like the appropriate pipelines?

System audio (Steve Fernandes): Yeah, we're

System audio (Steve Fernandes): working through that. We are implementing a few different approaches to split.

System audio (Steve Fernandes): Um, so, but we are right, or currently

System audio (Steve Fernandes): we do more extraction than

System audio (Steve Fernandes): splitting, but we're looking at what— and I was looking at the way you had split like on your Side, but the split normally would come before— split and classify comes before extraction for the most part.

Microphone: Okay.

Microphone: Yes.

System audio (Steve Fernandes): I guess extraction could

System audio (Steve Fernandes): be— you may have to

System audio (Steve Fernandes): cycle through that a couple of times, but, um, It threw me off.

Microphone: Yeah, we typically parse first and then split because it's like for me to be able to split something, I would need to know what's on in the document file anyways, right?

System audio (Steve Fernandes): That

System audio (Steve Fernandes): after.

System audio (Steve Fernandes): Yeah,

System audio (Steve Fernandes): parsing. Yeah.

Microphone: Imagine if you're reading it, right? It's like, okay, there's like 50 pages.

Microphone: But what's on those 50 pages and what do I want from those 50 pages?

System audio (Steve Fernandes): Right.

Microphone: So you mentioned split is something you guys are trying to solve for. Did I hear that correctly?

System audio (Steve Fernandes): Yeah, in some ways we're trying to figure out what does splitting mean.

Microphone: Okay.

System audio (Steve Fernandes): Like

System audio (Steve Fernandes): There's

System audio (Steve Fernandes): different ways to interpret that. And yeah, obviously I don't know how you have the confidence of the split, right? How certain is it that it's found the photo ID versus the, like, is it, is that communicated as part of the API?

Microphone: Yeah, we have confidence scoring for, we have confidence scoring for the extraction parsed outputs.

System audio (Steve Fernandes): Mm-hmm.

Microphone: Um, So as I mentioned, right, like we can identify the document type in the parsed and we can tell you like the conf— the parsed confidence scoring and then also give you an extraction, uh, confidence scoring. But for splitting, right, I don't believe we provide you with a confidence score, but if you think about it, it's like, is the parsed output even Valuable. So if you look at here, for example, let me pull— it's in the JSON here.

Microphone: Uh, let's get another one here, for example.

Microphone: Where is the parsed confidence score? There's a lot of content on here.

Microphone: It— we would give you a value from 0 to 1. Sorry, it's on the end of this JSON.

System audio (Steve Fernandes): That's fine.

System audio (Steve Fernandes): I can imagine what that looks like. So that parse gives

System audio (Steve Fernandes): you that

System audio (Steve Fernandes): information. What about your— so does your— I'm assuming that's all configurable in Studio.

Microphone: Yeah.

Microphone: Correct.

Microphone: What is configurable?

System audio (Steve Fernandes): Like your— how

System audio (Steve Fernandes): do you define

System audio (Steve Fernandes): what a photo ID is? Do you— are you able to fine-tune it or train it, or what's based off of

Microphone: Mm-hmm.

Microphone: Yeah.

Microphone: So yeah, and perhaps I didn't do a good job of explaining Reducto. Essentially, there is no training, right? Like, this is zero-shot. This is precisely why customers work with us because you're obviously familiar with OCR, right? It's— we can spend a lot of iterations figuring out like how to get extracted values out of a document, right? I can give you templates, we could sit here and train the model for like, you know, months and months only for us to not support an edge case. We have spent the last 3 years already training these models to read documents like a human would, right? And I think what's valuable for you and any customer of this size to work with us is understanding we don't really specialize in one industry.

Microphone: We specialize in the consumption and reading of documents. So like it could be a financial document, but a table is a table, right? If the document comes in poorly scanned and if it comes in sideways or backwards, right? The intention is here is like, what is on this document and can I infer the values that would need to be extracted? And that's how we treat document. As, you know, document processing and ingestion as a whole, not can we, should we be training it, should we be fine-tuning it? That's, that would, that would be a very, in my opinion, right, not a valuable way of spending a customer's time having them train models.

System audio (Steve Fernandes): You notice, how do

System audio (Steve Fernandes): you— you have to conf— you have to Yeah, like

System audio (Steve Fernandes): describe what,

System audio (Steve Fernandes): whether you configure or put a prompt in, you gotta describe what is specific to the industry, right?

Microphone: Here.

Microphone: So as you can see, I have nothing here, right? Like zero, like not a single thing on this pipeline, right?

System audio (Steve Fernandes): Mm-hmm.

Microphone: I'm going to just throw this document. This is JFK's autopsy report.

System audio: Mm-hmm.

Microphone: I'm going to press run.

Microphone: And it will automatically parse this thing.

Microphone: Without ever seeing this document ever.

System audio (Steve Fernandes): Right.

Microphone: So my point being is like now we can tell you very— so

System audio (Steve Fernandes): Yeah.

System audio (Steve Fernandes): So if you put

System audio (Steve Fernandes): the split one here, how does it know what is the confidence that it knows what each page is on the split? How is that parsing again?

Microphone: So this is where you would have to, right? You would have to identify, you have to add the section, right? So you could put in like a medical record, right?

System audio (Steve Fernandes): Yeah.

System audio (Steve Fernandes): Okay, so that's the

System audio (Steve Fernandes): part I was curious about, like how you do

System audio (Steve Fernandes): have to describe what is

System audio (Steve Fernandes): specific to your inbound documents.

Microphone: Yeah, sorry, perhaps I didn't clarify.

Microphone: Yes.

Microphone: Correct.

System audio (Steve Fernandes): Um,

System audio (Steve Fernandes): Right, okay.

Microphone: Right.

Microphone: But how does it identify that it's like, all right, this is a medical record, or I guess in this case, an autopsy report, right?

System audio: Right.

Microphone: I know we're at time here, Steve. Any other thoughts, questions? And I guess, yeah, tell me in this conversation— Good.

System audio (Steve Fernandes): I'm just curious.

System audio (Steve Fernandes): Yes, like I said, I mean, to make— to introduce a new tool, make it compelling enough. Again, the first time I heard about Reducto was when somebody had reached out and it's I'm just curious, like, how do— what is your, like, pricing model? And to say, if we wanted to harness just your split capability, could we do just that? Or I guess you would have to do parse and split, I guess, to be able to harness split, right?

Microphone: Mm-hmm.

Microphone: Yeah.

Microphone: Yeah, we charge per page.

System audio (Steve Fernandes): Okay, it's per

System audio (Steve Fernandes): page. Okay.

Microphone: Approximately how many pages are you processing today on a monthly basis?

System audio (Steve Fernandes): We are

System audio (Steve Fernandes): increasing that, but you could— documents, a single document could be 1,000 pages, right? So what is the— to me, a lot of it comes down to the cost model for large documents, and it depends on what are we doing with it. If it's just to split the document, is it worth 1,000 units? Process 1,000

System audio (Steve Fernandes): pages? And if I just

System audio (Steve Fernandes): want to see what member this is or what's the claim ID, what's the— so I think that's the usual question I would have is like, how do we cost-effectively process.

Microphone: Yeah.

System audio (Steve Fernandes): A one-pager or a 1,000-page document? Effectively and not Have the— that's if you go back, like, what is the biggest challenge is trying to Tune the cost model with the requirements, and just because it's a thousand-page document, it shouldn't cost a thousand units if you're not pulling. Truly pulling in all that information out of the document. I just need a claim ID. It may be on page 77, but I don't know that.

Microphone: Yeah.

Microphone: This sounds very similar to another customer I'm working with in the logistics industry. It sounds like what you're describing to me, and just please correct me if I'm wrong, where you're paying for You're paying UiPath essentially.

System audio (Steve Fernandes): Right.

Microphone: The, you're paying them to pay, you're paying them to process all of it, right? Essentially extract everything. But in reality of, let's say, let's say 20 pages, you only really want One of those pages extracted with one value. Is that a fair assumption here?

System audio (Steve Fernandes): Yeah,

System audio (Steve Fernandes): and exactly. So Even if you remove

System audio (Steve Fernandes): UiPath, whatever, if you have a tool that is

System audio (Steve Fernandes): just saying per page and we have to go through all the pages, how do I get— how do I find that needle in the haystack without paying for the haystack?

Microphone: Right.

Microphone: Yes.

Microphone: Yes.

Microphone: Right.

Microphone: Correct. Understood. Okay, so now I think we're getting somewhere here, and I appreciate that. So it sounds like— okay, now do you know the approximate cost per page? Or document, if you will? To get, you know, the values you need out of any of these documents you're describing?

System audio (Steve Fernandes): It depends on— I

System audio (Steve Fernandes): mean, it depends on the tool. I don't have the exact cost, but I know like if you use Amazon Textract, it'll be a lot cheaper than if

System audio (Steve Fernandes): we use something that's going— we're

System audio (Steve Fernandes): using prompts and generative AI. So it all depends on the tools that we use. end up implementing.

Microphone: Yeah.

Microphone: Yeah.

Microphone: Yeah.

Microphone: So I'll just tell you, like, just very transparently, right? Our pricing is pretty aggressive. It's, it's, uh, 1 cent per page to parse and then 2 cents per page to split.

Microphone: Right. And then If you want to just parse, split, and extract, and the extraction comes with the parse, so it'd be about, you know, that's 2 cents for extraction, so it'd be 4 cents a page.

Microphone: To be clear, like, as you, you know, have larger volumes, I'm thinking like in the millions, for example, we can provide you some volume discounts. And then additionally, right, there could be a situation where if you have, let's say, a situation where you have a packet of documents, you split the document, and then you only want to route a certain document for extraction, then of course that would be much more cost effective because now you're eliminating like, all right, I don't need all this extracted, I only need a few things extracted.

System audio (Steve Fernandes): All

System audio (Steve Fernandes): right.

System audio: Yeah.

Microphone: Right. So you can also do that as well. That, that is another path you can take.

Microphone: Essentially solving what you just described is like, I don't want to pay to process everything. I just want to, you know, process certain— some things. I just need to know what to process in the first place.

System audio (Steve Fernandes): Yeah, that's the

System audio (Steve Fernandes): biggest thing I'm trying to— when tools, it's just trying

System audio (Steve Fernandes): to find the most

System audio (Steve Fernandes): cost-effective way when you're dealing with Maybe a smaller

System audio (Steve Fernandes): amount of information from a

System audio (Steve Fernandes): large document, and how do you not tip the scales from an ROI? Because

Microphone: Yeah.

Microphone: Mm-hmm.

Microphone: So in your opinion, what would be a cost-effective— like, what would be like, yeah.

Microphone: A price or A cost per page? Like, how are you thinking about like cost efficiency?

System audio (Steve Fernandes): Well, from the

System audio (Steve Fernandes): business, I guess the business, if you, for any automation, it's like, okay, look to see how, what does it take a human to do it versus an auto. And

System audio (Steve Fernandes): if it takes a human 2

System audio (Steve Fernandes): minutes to look at a document, you have to be better than that, right? So what is the cost of that? Cost of

System audio (Steve Fernandes): a bot or an automation. So if

System audio (Steve Fernandes): the automation takes $5 and the human can do it for less than that, then it's not cost-effective.

Microphone: Mm-hmm.

Microphone: Right.

Microphone: So the cost comparison is like really like how many man hours does it take to review documents versus an automation, right?

System audio (Steve Fernandes): So that's

System audio (Steve Fernandes): All the

System audio (Steve Fernandes): specific— yeah, if, um, yeah, so that's the,

System audio (Steve Fernandes): I guess, the million-dollar

System audio (Steve Fernandes): question is trying to figure out the— yes, you can

System audio (Steve Fernandes): use the tool, but, and it's

System audio (Steve Fernandes): cool, but is it the right Uh, you know, it makes

System audio (Steve Fernandes): sense.

Microphone: Okay.

Microphone: Yeah.

Microphone: Yeah.

Microphone: Yeah. At a penny a page.

System audio (Steve Fernandes): I mean,

System audio (Steve Fernandes): especially when you scale it out, right?

Microphone: At a penny a page.

System audio (Steve Fernandes): Otherwise it's going

System audio (Steve Fernandes): to be millions of dollars to process a new

System audio (Steve Fernandes): page. Can— yeah, that can add up depending on what you're trying to do, right?

Microphone: Of course.

Microphone: Yeah, of course. Right. And I suspect with Blue Cross Blue Shield, you're thinking of like millions of millions of— oh my God. Ah, dude.

Microphone: Yes.

System audio: Recording in progress.

Microphone: Hold on.

Microphone: I've never seen that.

Microphone: That's probably All right, give me the guy's number, please.

Microphone: Uh, you mind giving me the guy's number? All right, and here, let me just get you the enterprise thing.

Microphone: Oh, hey Steve.

System audio: Hey, Ebony.

Microphone: Hey, sorry about that. It appears the Zoom link ended a bit early. I apologize. Did not mean to cut you off.

System audio (Steve Fernandes): No worries.

System audio (Steve Fernandes): Yeah, I do have to drop in a minute though, but we can, yeah.

Microphone: Yes.

Microphone: Yeah, so let's do this.

Microphone: I can bring in a solutions engineer on another call to describe, like, to further discuss at a technical level, like, what, you know, you're trying to hope to achieve in the split/extract endpoints. And if you can, I'm more than happy to create some pipelines with documents that you think would be hedge cases, unless the ones I showed you were satisfactory. You tell me, and then we can, you know, discuss what like testing would look like on your set of documents. Is that something you might be open to?

System audio (Steve Fernandes): Uh, let me do some more research on Redacto. I mean, I mean, like I said, I don't want to set the wrong expectation. We already have several pieces in place, uh, right now with our current solutions, and I'm I wanna see how that might fit in with what we have. So I'm not questioning the capabilities. I think I can probably, I was looking at your site to get more information about your overall product and how it's structured, but Uh, if you can send me some more information, um, I can do a little bit more research and then reach back out, um, to you, and then we can see how that would fit in. Um, because I guess we've got Whole bunch of initiatives already in flight, and I don't want to— I don't have enough capacity to kind of add one more to the plate right now. Um, I, so I want to kind of do my research before we kind of move anywhere further with that. So I would just treat that as a discovery for right now and then see if, um, what else we might be able to, um, uh,

Microphone: Okay.

System audio (Steve Fernandes): Maybe augment what we have today.

System audio (Steve Fernandes): Let's see what gaps there are. So, um, Does that work for you?

Microphone: Yeah.

System audio (Steve Fernandes): We can reach out.

Microphone: Yeah, absolutely. More than happy to. I'm just curious so I know what to send. I'd be interested to understand, like, is there any part of this conversation perhaps I missed the mark so that I can help, you know, Fill that gap for you whilst you do more research.

System audio (Steve Fernandes): I mean, I wouldn't say miss the mark. It's just that I think we've— how does it fit into our suite that we already have, right? All the capabilities we already have, and I don't want to add more. Options if, unless the options are compelling enough to like, based on what we have today and if they're filling the gaps. Like I said, the tools are advancing and after a point it's like, do, do we have something that shifts the needle um, in a different, uh, like, what's the differentiator?

Microphone: Yeah.

Microphone: Absolutely.

Microphone: Totally. Yeah. Yeah.

System audio (Steve Fernandes): So I'm trying to catch the differentiator more than anything else. I don't think you missed them. It's like, it's— I see the capabilities, I see it in many tools. So I've seen, uh, your— so I'm trying to see what is the key differentiator that the others, other products or other offerings are not, not capable of or not looking at. So I think the I haven't seen bars in some of the other products. It's like a— I've seen the classifier and extraction. I haven't seen the bars. And split is handled differently depending on the tools, so What I wanna see, compare. So maybe like even a comparison of your, or highlighting of your differentiators compared to some of the other products out there.

Microphone: Yes.

Microphone: Got it.

Microphone: Yes.

Microphone: Yeah, yeah.

Microphone: Okay.

Microphone: Yeah.

Microphone: Okay.

Microphone: If I'm hearing you correctly, it sounds like you're trying to understand how we compare with your existing solutions that you already have.

System audio (Steve Fernandes): Mm-hmm. Yeah.

Microphone: Okay. And the ones you're using today are AWS Textract.

Microphone: UiPath, anything else?

System audio (Steve Fernandes): I would stick with, yeah, those are the 2. AWS Textract and UiPath are the biggest footprint. So how do you compare? And of course you have difference, right? AWS Textract is also API-based. So you have a visual, representation of the API, but I get that. But curious how it compares with UiPath.

Microphone: Okay.

Microphone: One last thing, Steve. Um, when you think about document ingestion and processing, right?

System audio (Steve Fernandes): And maybe Yep.

Microphone: Downstream, it sounds like primarily.

Microphone: You are trying to automate the claims review. Is that like a fair assumption?

System audio (Steve Fernandes): It's one of many things I would say. Yeah, claims review, it's all the insurance, health insurance related processes. So it could be claims review is a common one. Yeah.

Microphone: Okay.

Microphone: Do you mind if I show you one last thing before we part ways here?

System audio (Steve Fernandes): Sure.

Microphone: Yeah.

Microphone: So I'm going to just show you, for example, So let's see if I could find a claims thing here.

Microphone: Because like, and that's why I wanted to emphasize today that I was going to focus on the API endpoints, but we have something like this, and I'm going to just illustrate this with like loan underwriting. Again, I know it's not like in your industry.

Microphone: But just imagine this is a claims underwriting process, right? We've been working with customers for a very, very long time. And the question is like, okay, I have all this unstructured data and I'm able to extract it and get it in a structured format to send it somewhere downstream. And the question was always like, well, can you compare this person's name with this application, or could you compare, you know, Understand like the values and calculate the values and understand like, okay, should I approve or disapprove someone based on XYZ determinism, right? So we've created something called workflows.

Microphone: Which essentially takes the outputs, right, that you would have from your documents that you can ingest, like split.

Microphone: The whole document, classify the whole loan packet, or I guess in your place, in your world, claims packet, send it to the relevant extraction schemas, and then downstream.

Microphone: Calculate, or in your case, determine like what would be an approved claim and why that's important is because in this mock example of loans, right, You'd be able to aggregate and reconcile all of the values to like a given patient, for example, cite back to the original source, right? And then have it so that you can actually give you an output on whether or not this person should be approved, disapproved, you know, needs more review, and actually give you a memo written as to why something actually.

Microphone: You know, was approved or not approved based on the business logic, right? Our underwriting logic, claims review process here.

Microphone: So I just want to leave you with that, right? It's not just extraction, it's not just splitting, it's not just API endpoints. It really is being able to enable and augment the document work. So it sounds like You know, if you're trying to remove the human element out of this altogether, I'd love to have a conversation of what this might look like for you.

System audio (Steve Fernandes): Yeah, so agreed. I think the workflow is the other piece and there's a few things we can dive into with like the workflow, like you mentioned, is part of it too. And the other challenges with any tool is like How do we introduce capabilities without introducing yet another tool that the users have to deal with?

Microphone: Yeah.

Microphone: Understood.

System audio (Steve Fernandes): Right.

Microphone: Yeah, and, and, and I just also want— I should have emphasized, like, the output could be sent via webhook to whatever downstream, like, portal you have, which I suspect you probably have something, right? You don't want another UI someone looking at, right?

System audio (Steve Fernandes): Yeah, right.

Microphone: So we've essentially taken the intelligence that we have from our document APIs, allow customers to do work with it and send that final output to whatever end destination that may be. I'm more than happy to send some information. I'd love to, you know, continue the conversation and talk about workflows. We can have a technical resource as well whilst you review that information. I always recommend, like, if you really want to understand, like, the differences is just seeing how this compares with your existing solutions through like a small, like, just like test. Like we can run the pipelines for you and what are the accuracy, what's the extraction. Because forget about the workflows and downstream, if the accuracy is not meeting your needs, then it's probably not even worth entertaining a conversation, right, further. And if so, then that might open up, you know, a different set of conversations about what downstream work would look like.

System audio (Steve Fernandes): All right.

System audio (Steve Fernandes): Mm-hmm.

Microphone: So I'll send that information, but is that something you might be open to just connecting sometime next week?

System audio (Steve Fernandes): Yeah, I would set it out a little bit. I'm trying— I wouldn't maybe push it out a couple of weeks, um, not next week. I just got back from a few days out last week.

Microphone: Oh yeah, that's fair.

System audio (Steve Fernandes): To treat myself. So, um, about a couple of weeks we can reconnect, um, and then

Microphone: Yeah.

Microphone: Yeah, you want to shoot for like the 18th of November?

System audio (Steve Fernandes): How about the 19th at 3, maybe? I think they've got a packed meeting, packed day of meetings.

Microphone: Yeah.

Microphone: Are you based in North Carolina? Okay, you want to do 3 PM ET on the 19th? All right, all right, cool. And I'll send you some collateral and some information to review how we compare with UiPath and Textract. And yeah, I'm sorry I didn't disclose more information about the workflows. I can definitely send you some more information over there. Sound good?

System audio (Steve Fernandes): I am.

System audio (Steve Fernandes): Mm-hmm.

System audio (Steve Fernandes): That works. Yeah.

System audio (Steve Fernandes): Okay.

Microphone: Excellent. Thank you. This is a very valuable discussion. I look forward to reconvening sometime on the 19th. Take care. Bye-bye.

System audio (Steve Fernandes): Cool. Thank you so much.

System audio (Steve Fernandes): Definitely. Thank you.

Microphone: Give you that.

Microphone: He was a very weird dude.
