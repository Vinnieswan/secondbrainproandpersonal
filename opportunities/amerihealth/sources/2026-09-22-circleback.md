# AmeriHealth <> Reducto — September 22, 2026

Retrieved September 24, 2026 from Circleback. Meeting ID: vlI9Dbcl47qeiDQsF45Ce.
Created: 2026-09-22T18:01:31.504Z. Duration: 1684.6 seconds.
Scheduled: 2:00–2:30 p.m. America/New_York.
[Circleback notes email](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a0ca6a20394bd19)

The notes below are AI-generated source material; they are not all independently verified facts. The transcript is preserved as returned, including speech-recognition and speaker-attribution errors. Resolve ambiguities explicitly rather than silently upgrading summary claims to confirmed facts. Signed recording URLs are intentionally omitted.

## Attendees listed by Circleback

- Vinnie Vaswani — vinnie@reducto.ai
- James Gashi — james@reducto.ai
- Liu Lin — luckyliulin2022@gmail.com
- Reducto

## Source action items

- Schedule follow-up with Lin in 1–2 weeks — Vinnie Vaswani; PENDING; ID 27927594.
  Agreed to reconnect in a week or two to review pipeline results and continue the evaluation conversation.
- Send Lin the micro1 benchmark report — Vinnie Vaswani; PENDING; ID 27927596.
  Lin asked for benchmark data on accuracy. Vinnie referenced the micro1.ai LongExtractionBench report and said he'd send it over.
- Talk to director about sharing documents with Reducto — Liu Lin; PENDING; ID 27927597.
  To get her director's sign-off on sharing documents (or redacted versions) and learn her perspective before moving forward.
- Share sample documents with Vinnie for a Reducto pipeline test — Liu Lin; PENDING; ID 27927598.
  To run a proof-of-concept comparison against her current Azure Doc Intelligence pipeline. Vinnie offered to build example Studio pipelines if she can share sample documents.

## Circleback notes

#### Overview
* Lin is an AI solutions developer at AmeriHealth evaluating document processing tools to improve accuracy across multiple internal pipelines — currently using Azure Document Intelligence
* Handwritten content is the primary pain point; accuracy ranges from **85%** to **95%** depending on the document type, and the target is **95%+** across all lines of business
* Vinnie demoed Reducto's Studio on medical forms with handwritten wound data, showing structured extraction with high parse confidence
* Lin can't share real documents without director approval, so next step is a follow-up in a week or two — Lin will talk to her director about sharing samples or redacted docs
* Pricing is $0.01/page to parse, $0.02/page to extract, with volume discounts at scale (Lin processes more than **1M** documents/month)

#### AmeriHealth's current pipeline and pain points
* Lin delivers AI solutions across multiple teams at AmeriHealth, each with their own document templates and standards — more than **10** lines of business
* Current pipeline uses Azure Document Intelligence for OCR; accuracy is solid on clean docs but drops on handwritten content
* Accuracy ranges from **85%** to **95%** depending on the document type, with a target of **95%+** across the board
* Lin is actively evaluating tools and has a project in progress, though it's not an emergency

#### How Reducto works
* Reducto parses documents by rasterizing them and applying dedicated vision language models per region (tables, figures, handwritten text, headers) — now consolidated into a single model called r-1
* The cross-industry training data (6B+ pages processed) is what makes it resilient on edge cases, not just clean, templated documents
* Vinnie positioned this as the key gap vs. Azure Doc Intelligence: Azure handles the easy **80%**, Reducto is built for the long tail

#### Live demo: medical forms and document parsing
* Vinnie walked through a health automation pipeline in Reducto Studio showing extraction from Pivotal Med Supply patient order forms with handwritten wound data
* Reducto correctly pulled wound location, dimensions (e.g. **8x8x0.2 cm**), ICD-10 codes, and checkbox states — fields Lin flagged as problematic in Azure
* Vinnie also showed a poorly scanned **1896** City of Cleveland cemetery certificate to illustrate handling of old documents with unusual fonts, noise, and handwritten script
* Extraction confidence on the medical demo was **99.2%** parse confidence with a score of **1.0** on parsing

#### Hallucinations in other tools
* Lin tested other tools and found one that fabricated content — information that didn't exist in the original document appeared in the output, at the beginning, end, or middle
* Vinnie identified this as hallucination from models that can't handle long-tail edge cases and cut corners on difficult layouts

#### Benchmarks and accuracy
* Vinnie shared an independent benchmark from micro1 (a research lab that sells training data to Anthropic and OpenAI) run across **225** long, content-rich documents averaging **358** pages
* Reducto Deep Extract scored **99.6%** recall — highest across all systems tested, including Extend MAX (**92.7%**), LlamaExtract (**77.5%**), Claude Opus 4.8 (**70.7%**), GPT-5.5 (**52.7%**), and Gemini 3.1 Pro (**48.6%**)
* Reducto also completed **225/225** documents (100% coverage) vs. competitors ranging from **49.8%** to **93.3%**
* Vinnie suggested Lin's own documents are the best benchmark and offered to build sample pipelines for comparison

#### Pricing
* Parse is **$0.01/page**, extract is **$0.02/page**
* Volume discounts apply at scale — Lin processes more than **1M** documents/month, so unit economics would improve
* Lin didn't know AmeriHealth's current per-page cost with Azure and needs to check

## Full transcript

**00:00 — Vinnie Vaswani:** Hello, Lin.

**00:03 — Lin:** Hey, how are you?

**00:04 — Vinnie Vaswani:** Uh I'm good. How are you, Lynn?

**00:07 — Lin:** Uh good, good.

**00:09 — Vinnie Vaswani:** Uh will it just be you today or anybody else joining?

**00:13 — Lin:** Oh, I think I'm the only people, yeah.

**00:15 — Vinnie Vaswani:** Uh okay, cool. Well, thank you so much for uh taking the time. I know we have uh 30 seconds, sorry, 30 minutes on the clock here. So I do want to be mindful of the time that we have. And I know my colleague James reached out to you. Um so as far as agenda is concerned, I figured, you know, kind of give you a sense of like what Reducto is, what do we do? Um more specifically, I'd love to also learn, you know, how this aligns with some of the things you're working on in AmeriHealth Health. And then kind of showcase some you know examples that I think would be relevant to your use case. And then yeah, we can decide at the end of the call if it makes sense to proceed with further discussions. But Lin, is there anything specific you wanted to talk about while we're here?

**00:57 — Lin:** Yeah, sounds good. Yeah.

**00:59 — Vinnie Vaswani:** Yeah. Uh so yeah, I guess anything specific Lynn you wanted to address or is that a fair agenda?

**01:05 — Lin:** Uh probably you you can start your deck. You know, I just want to learn more about uh you know the products and uh to see if or something I can use for my current pipeline

**01:16 — Vinnie Vaswani:** Yeah absolutely and um just so that I have a kind of understanding of where you are today, um you know there's kind of three reasons three kind of situations why customers work with us. you know they're either in education mode, right? They just want to simply learn. Or do they have like a really big problem that needed to be solved for six months ago, uh specifically as it pertains to like you know their pipelines and document processing today.

**01:41 — Lin:** Or

**01:41 — Vinnie Vaswani:** do you have a problem but it's not really urgent. So I'm curious, Lynn, where do you kind of fit within um those three

**01:48 — Lin:** urgent, you know, but you know if it's there's some new function or some good features probably, you know, I can think about you know adopted it into my you know my products. Yeah.

**01:57 — Vinnie Vaswani:** Absolutely. And you mentioned something really interesting to me. I'm like it was uh if this could fit in your pipeline today. Do you mind just telling me a little bit more about what that pipeline looks like, you know, what types of you know documents you're processing and and where did these where does the unstructured data ultimately end up downstream?

**02:17 — Lin:** So my data is in PDF format. So there's a lot of data from different uh different year and uh for the data it covers you know different form I mean different types you know like a table or image all those kind of stuff you know I I was trying I I was trying to see you know if we you guys have some solution. I mean probably you can show your you know products and I can get a general idea what you what you guys are doing and you know what kind of features you you you guys have you know.

**02:46 — Vinnie Vaswani:** Yeah absolutely and when you when as a uh when you are processing your PDFs today uh are you using any OCR solutions or any sort of document processing solutions today?

**03:00 — Lin:** Oh yes, I do. I I do use the OCR.

**03:03 — Vinnie Vaswani:** Okay, yeah. Out of curiosity, which ones are you using or what products are you using today?

**03:07 — Lin:** So the one from Azure, you know, the document documentary intelligence.

**03:11 — Vinnie Vaswani:** Mm-hmm. Okay. Got it. And you know what I speak with a lot of Azure, the document intelligent customers who were adopting were using Azure Doc Intelligence prior, but then ultimately use Reducto today. They focused on three things they wanted to, you know, ultimately solve for. It was either accuracy, latency, or cost. So I'm curious. curious. Is there anything in particular you're trying to solve for today? Is it accuracy, latency, or cost?

**03:45 — Lin:** Yeah.

**03:56 — Vinnie Vaswani:** Well, that's fair. And in your opinion, right, what do you what is um like where do you feel as if Azure Doc intelligence is missing the mark as it pertains to accuracy?

**04:07 — Lin:** I mean, that's what depends. Sometimes it's what depends on the documents. You know, for the, you know,

**04:12 — Vinnie Vaswani:** if

**04:13 — Lin:** the data is clean, I mean the occurrence is good. But if the data is dirty, I mean it's not it's a lot of loyalty or something, you know. The you know probably you know the resource output were not that good. So yeah.

**04:26 — Vinnie Vaswani:** Uh what is dirty data exactly?

**04:30 — Lin:** In

**04:30 — Vinnie Vaswani:** real world.

**04:31 — Lin:** Dirty

**04:32 — Vinnie Vaswani:** means a lot of things. I'm curious, what does dirty mean to you, then?

**04:35 — Lin:** I mean, there's a lot of you know hardwriting stuff, you know, sometimes, you know, those kind of stuff.

**04:40 — Vinnie Vaswani:** Uh uh what was that? The handwritten stuff?

**04:43 — Lin:** Yeah, handwriting, yeah.

**04:44 — Vinnie Vaswani:** Okay. Got it. Uh and is that what you're ex is that some of the I guess is that some of the challenges you're experiencing today. Oh, that's right.

**04:51 — Lin:** Yeah, yeah, yeah, yeah.

**04:52 — Vinnie Vaswani:** Okay. And what percentage of your documents today that are coming into your pipeline are handwritten?

**04:59 — Lin:** You mean the daily or something?

**05:01 — Vinnie Vaswani:** Yeah, yeah, like daily or monthly. I guess if you were to take all the documents that you're processing with Azure Doc Intelligence today, what percentage of those documents are actually handwritten notes where they tend to miss the mark?

**05:14 — Lin:** So that's what depends. You know, different market had different uh different areas, you know. Uh yeah. I I I would say that's what that's what totally depends on different market, you know. In my comp companies have to have more than 10 of line of business. You know, each line of business has its uh its uh template and its study. So it's it's not it doesn't know, you know, it doesn't know standing answer for each we each line of business.

**05:42 — Vinnie Vaswani:** Okay. So each business unit has their own uh template. and it essentially all of the documents coming from every BU is coming towards coming on your plate towards your pipeline, if I'm hearing you correctly. That's

**05:54 — Lin:** right. Yeah.

**05:55 — Vinnie Vaswani:** Okay, cool. So why don't I go ahead and share my screen? We'll make this more collaborative. I think I have a general sense of some of the challenges you're experiencing. And then we could take it from there. Let me just see window. Can you see my screen here?

**06:12 — Lin:** Yes, I

**06:14 — Vinnie Vaswani:** okay. So yeah, uh, I won't bore you with too many slides. I'd rather just dive into the uh demonstration. But in short, right, uh Lin, we are an agentic document platform, right? And we have built a platform. platform that allows any team of any size with any industry to essentially take any unstructured data from any document type without having to train models, without having to retool or reconfigure anything, and take all the unstructured data, even if it's handwritten, and create it in a structured format to support any downstream applications. And of course, we're working with some of the largest hedge funds in the world, as well as the fastest growing AI native companies in the world, and lots and lots of healthcare companies today leveraging our solutions. And I think it's just kind of worth noting like what are some of the fundamental problems that we're dealing with, right? And it's not that like Azure Doc intelligence is bad. bad, right? And it's not that it doesn't serve the use cases for let's say 80% of the documents. It's really the long tail. So I'll pass through these slides here because they're not even relevant to the story here. And that's where we differ fundamentally, right? We support not only the easier documents that Azure Doc Intelligence can, you know, parse and extract data points from, but it's um it's able to support the long tail, right? The handwritten, messy documents that are simply not uh that's simply not allowing Azure Doc Intelligence to successfully parse and extract. Um and and and how do we do that, right? We parse the documents the same way humans do, right? We look at the document and we look at the nuance of every single document, understand its respective regions, and I'll showcase this in a demonstration. But essentially, I've taken vision language models and uh that are dedicated for each region, whether that's handwritten text, that's a table, or

**08:15 — Lin:** a

**08:15 — Vinnie Vaswani:** figure, and essentially deploy those regions to those individual models. And over time I've created larger singular models such as R1 that allows you to parse the documents accurately. But in short, that is what we're doing, right? Parsing the documents the same way humans do. Um and again, why we're different is that we're not specific to any industry. industry. We are we are uh heterogenous in the customer types we support. And that's to your benefit because the question isn't can we read healthcare documents? Can we read handwritten notes? So can we support an insurance company and all the companies in the insurance industries? The question is can we read documents successfully at scale despite what it looks like? Um so I guess, you know, uh at a at a high level, Lynn, what are your thoughts and does that, you know, make sense?

**09:09 — Lin:** So how could you could you sh I mean could you go through some some of the examples so I can get a genuine idea how you d how you can look at the back.

**09:17 — Vinnie Vaswani:** Yeah, yeah. Uh hold on one second. Uh stop presenting. I will just pull this up window again.

**09:23 — Lin:** Yeah.

**09:24 — Vinnie Vaswani:** Window. All right. Let's see. Here can you see this screen here? Uh sorry. Right here.

**09:32 — Lin:** Yeah.

**09:32 — Vinnie Vaswani:** Slack. Is it showing you Slack?

**09:34 — Lin:** Mm-hmm. Yeah.

**09:35 — Vinnie Vaswani:** Okay, this is the wrong window. Oh my god. I'm so sorry. It happens, right? Okay, here you go.

**09:44 — Lin:** Oh yeah.

**09:45 — Vinnie Vaswani:** Cool. So here is an example of a medical form that you might see that comes your way. Does this look familiar in some capacity?

**09:57 — Lin:** Yep.

**09:57 — Vinnie Vaswani:** Okay. So the first thing historically, Lynn, I want to be clear. Historically, what we have always done is taken the document and Reducto would decompose the document to understand is this a header, is this a figure, is this a table, is this another table. And each of these regions would have gotten a dedicated vision. It would have been orchestrated and sent to a dedicated vision language model for that region. So there was a table model, there was a model for headers and footers. And now more recently, we've taken the outputs over the last year and a half, two years, and of course, like processing more than six billion pages, and have taken all those outputs and created a singular model, right? And what that does for you is aside from being a lot more accurate, right? It's a lot faster and cheaper. cheaper. So as you can see here, right, we're able to parse this document and keep all the handwritten text. Sorry, what the hell is going on here? Uh uh see this here.

**11:00 — Lin:** Yeah.

**11:00 — Vinnie Vaswani:** Let me just move this here so it's not out of my way. So we can see, as you can see here, right, we're able to parse this handwritten text successfully. Right. So yes, and you and I can read this document pretty quickly, but this is where I find that Azure Doc Intelligence tends to miss the mark, especially when it comes to like check boxes.

**11:19 — Lin:** So

**11:19 — Vinnie Vaswani:** as you can see here, right, we have planter, heel, wound, location, X, right, length is 0.7, 0.5 centimeters. it keeps everything intact, right? And what I want to also highlight here is that this is one pipeline for one document type. So as you can see, we have different document types, sorry, the same document type, similar document types, right, but uh in different formats and structures, right? And in different um contents of it and different handwriting. And we're still able to pick up all of this information and keep the semantic context uh intact with high fidelity, right? So here's actually a great example here. If I look at this checkbox and location, we've also kept the entire table intact with its respective uh check boxes. checkboxes and the contest like look this is eight by eight like there's no way that I think another legacy OCR solution would pick up as an eight or a point two. Um I'm curious Lin, are you just parsing the documents for like a RAG application or are you trying to extract results um after they get parsed?

**12:32 — Lin:** Uh I mean that that would be depending on the use case. You know some use cases for the you know uh get the data for the you know for the RAC and some data some data some use case you know I need to get the you know specific information from you know from the documents  then put them into a table. Yeah.

**12:50 — Vinnie Vaswani:** And Lin, I'm sorry I should have asked earlier in the call um your your in America Health today, are you kind of like a uh is your department and your business unit supporting the rest of the business with um data processing and document processing today?

**13:09 — Lin:** Uh so my current role, you know, you know, I I I deliver with the AI solution for different different team. So basically, you know, when I deliver with those projects, I first I need to hand uh you know hands the data, you know, those raw data or those kinds of stuff. And uh I need a you know I need to find uh you know uh a tool with the you know best uh currency, you know.

**13:31 — Vinnie Vaswani:** Best

**13:32 — Lin:** to process those data, you know. Yeah.

**13:34 — Vinnie Vaswani:** Okay, got it. And are you currently evaluating solutions today?

**13:39 — Lin:** Uh yeah.

**13:41 — Vinnie Vaswani:** Okay, and for what particular use case are you trying to uh solve for in the short term?

**13:46 — Lin:** Uh I have multiple use cases, you know, the different use case, different data formats. And uh I saw, you know, actually, you know, you show you some of the data, you know. Basically, you know, sorry, yeah. Basically, you know, uh, I do have some of the similar documents, you know, those are medical records or something, you know.

**14:04 — Vinnie Vaswani:** Yeah.

**14:05 — Lin:** And uh and for you for here, you know, I I mean, actually, you know, when I uh choose some tool, I mean I do have some consideration. I mean, the first is uh accuracy, and the second is the cost, you know. And probably in your situation, would you mind share? some benchmark or some metrics? I mean the benchmark performance about those tools or something, you know. Let's say you know we get you know 95% or 90% of you know. Uh

**14:32 — Vinnie Vaswani:** that's a good question. Lin. Currently, what is your current accuracy rate today and where are you trying to uh ultimately end up at?

**14:41 — Lin:** Uh so so I mean that's what depends on the data, you know. For my use case, you know, we are hinding the patient information and we are trying to achieve the you know uh over ninety-five percent or something at least, you know.

**14:55 — Vinnie Vaswani:** At least, and where are you at today?

**14:57 — Lin:** Uh ninety-five percent or something, yeah.

**14:59 — Vinnie Vaswani:** You see, you are at ninety-five percent?

**15:02 — Lin:** Uh my current solution, I mean my current pack. pipeline is you know, uh can uh I mean depends on different data, you know. Some of them can uh uh I mean I chose the ninety-five percent, and some of the the I mean some of the data I mean is uh uh eighty-five percent, you know, something you know. That's what total depends on the data, you know.

**15:22 — Vinnie Vaswani:** So is it is it fair for me to assume you're trying to take all of the documents and all of the work use cases to 95% today?

**15:31 — Lin:** I mean it's a higher better, you know.

**15:34 — Vinnie Vaswani:** Yeah, higher the better, of course, right? Okay, so now curious, you know, it's America Health is such a big business, right? There's they're you know making tons of money today. I have to ask, right, Lynn, like eighty-five percent for for a lot of those specific use cases have been serving the business well. So I'm curious, like what is compelling you and your anybody in the organization to change today.

**16:08 — Lin:** I mean for those operation team, the I mean different teams have different standards. But you know, we are trying to I mean trying to catch, you know, catch over 95% or something. You know, that's that's the I mean the give us some general idea. But you know, sometimes as we know, even the humor, read those documents can make a mistake, right?

**16:30 — Vinnie Vaswani:** Of course, right. So let me show you another use case. I'm gonna show you some benchmarks.

**16:34 — Lin:** Yeah.

**16:34 — Vinnie Vaswani:** And I want to show you another very unique case here. One second, because I have something that I think would be really interesting for you to see that I like to show in these situations. One second. This is actually a good one. Where did it go? Reducto AI. Cemetery. Hold on, one second. One second. I have something perfect for you. Uh purchase. uh I'm trying to find this very old document from 1880. Okay. And this is it was it was really interesting because I I set up this pipeline not long ago.

**17:31 — Lin:** Uh-huh.

**17:32 — Vinnie Vaswani:** Uh and it was perfect. Oh, here it is. Got it. Got it, got it, got it, got it.

**17:37 — Lin:** Yeah.

**17:38 — Vinnie Vaswani:** Uh hold on. Is this it? Yeah. Did it keep the results? Yes. Okay, perfect. Okay, so let me share this with you. So I cannot read this document. This is a standard purchase from I believe 1886. Okay. 1896. Yeah. So this is also poorly scanned, and it has a lot of new. It looks like a simple document, but if you think about it, there's a lot of like figures, there's noise, there's a header, there's like you know, weird font, right? But what's interesting is it's able to pick up the handwritten text that's in weird script and tells you that hell mode filcuser has purchased lot 16. And interestingly enough, it is able to pick up that there's a red circular official impression of the city of Cleveland. So if I you know it literally is picking up the font and writing on this old figure or stamp.

**18:34 — Lin:** And

**18:34 — Vinnie Vaswani:** it also says it's in testimony of the signature of Howard Burgess. And now if you want to send this anywhere again, I should have mentioned everything is you know uh can be created in a JSON uh and sent to wherever you need to. But in conjunction with that, let me show you another yeah situation here. Stop share this tab instead. I go back to some of the medical documents. You also get a specific uh user extraction results, like parse confidence from zero to one, right? So in this scenario, this is like the extraction confidence is 99.2% and the parsing is one. So that's why I asked, are you extracting data and not just parsing? Because we have a parse endpoint that allows you to, and I'm assuming you have schemas. schemas built already. Yeah. So the schemas here can be uploaded or optimized via natural language. But in this case, you would upload it via JSON. And then here we're able to extract all of the information here. Of course, right, keeping everything intact. And as far as benchmarks are concerned, I will show you something really quickly. Are you familiar with Micro One?

**19:50 — Lin:** Uh not no.

**19:54 — Vinnie Vaswani:** Okay. Anyways, Myra  it's like a multi billion dollar research lab. They essentially sell data to let's say Claude and sorry, Anthropic and OpenAI. they did an independent study that wanted that essentially takes 225 documents and it it it evaluates on the extraction, right? Parsing is good, but you can only have good extraction if you have good parsing. Right. Can we agree on

**20:22 — Lin:** that? Yep.

**20:23 — Vinnie Vaswani:** Right. So they they evaluated the extraction capabilities across these models in conjunction with some of our competitors here. And this again, this is independent. This is not like us creating this benchmark. Because if I create the benchmark, I obviously gonna tell you I'm the best person, right? I'm the best at my jobs. So I'll send this to you. But in short, it basically said, where did it go? Oh my god, dude. It basically says that from precision. recall, and leaf accuracy, you know, we scored the highest. Um, but I always say, Lin, the best benchmark is you know your benchmark, right? What is your ground truth? What are the artist documents you have, the difficulty extracting and parsing? And you know, run a very quick test. We can create pipelines for you and give you a sense of what the output would look like and how it compares with you know some of the results you are uh hoping to achieve and what you're missing where the mark is being missed. Um, but I I'm curious, I know I've discussed quite a bit, Lynn. Anything else you wanted to talk about? And how does this compare with how you're doing things today?

**21:31 — Lin:** Uh So I was curious, you know, how much uh how much would it cost a full one documents if we process you know use your tools?

**21:40 — Vinnie Vaswani:** Yeah, yeah. So it's simple maths, right? It's one cent to parse uh per page and two cents to extract. Um, but the more documents you start to process with those, the of course the unit economics get better in your favor. Approximately how many documents are you processing today with Azure Doc Intelligence?

**22:02 — Lin:** Uh that's a lot, you know.

**22:04 — Vinnie Vaswani:** Like is it would you say it's more than like a million documents a month? Yeah. So at that level of scale in, you would obviously see greater volume discounts. I'm curious. curious, you know, currently what is the approximate cost to process a document with Azure Doc Intelligence? What's what's the unit cost?

**22:23 — Lin:** I mean I forgot it's enough, but I need to go back to check it, you know. But

**22:27 — Vinnie Vaswani:** yeah,

**22:28 — Lin:** yeah, yeah.

**22:29 — Vinnie Vaswani:** Uh but it sounds like right now handwritten notes are the correct me if I'm wrong if I heard you correctly, right? That are handwritten notes are the the short term problem you're trying to solve for. Is that correct?

**22:40 — Lin:** Oh that's right, yeah.

**22:42 — Vinnie Vaswani:** Okay. Um so I'm curious, would you be opposed to the idea of you know sending over some examples and I can create some example of studio pipelines for you and we can just see the results together?

**22:54 — Lin:** Uh probably I kind of share those those those those documents. you know, those are specific contracts we sign with the providers and I can't share those those stuff. Yeah.

**23:05 — Vinnie Vaswani:** That's fair. That's fair. Would an NDA suffice? Or would you be able to redact the information?

**23:16 — Lin:** Uh let me talk with my director and probably, you know, I I can share some of you know those features with my director and I can you know uh get some of her points, you know.

**23:27 — Vinnie Vaswani:** Okay, got it. Uh is this also a problem your director is trying to solve for

**23:32 — Lin:** uh I mean we are trying we are trying to deliver this project and uh just curious you know since James you know uh messaged me and uh sh uh suggest uh some some kind of tools you know and i'm interested because you know I also had the you know had some challenge during the process process. And uh you know uh to be honest uh I mean uh on the market I think you know there's similar tools as the you as the one you just uh sh uh demoed. And uh I did a text some other tools but you know I found some issue is you know when use when I use other tools sometimes you know it won't make up some information. I mean

**24:13 — Vinnie Vaswani:** make up information?

**24:14 — Lin:** Yes.

**24:15 — Vinnie Vaswani:** I'm sorry I don't follow it would just it would just it it just made up information. I'm sorry.

**24:21 — Lin:** Okay, so here's the story. So let's say you know I have one one document.

**24:25 — Vinnie Vaswani:** Yes.

**24:26 — Lin:** I mean I I I got that document online, you know, just public data, you know, public uh data, you know, where I stole those data into the you know into the tools, the output were showing up some, you know, something not existing on the document.

**24:43 — Vinnie Vaswani:** Okay. So it it it it just showed you something completely different.

**24:47 — Lin:** Yeah. Just you know, I mean the major major test, I mean major content is is is is is good. But you know at the end or at the beginning or some middle, you know, it will make up some information. You know some some some some information not exist on the orange file. So that's that's that's something you know actually, I'm interested in, you know, uh why why it's hyphen, you know. Yeah.

**25:13 — Vinnie Vaswani:** Why why this happened? It just made up information. Yeah, it sounds like a hallucination, right? Yeah,

**25:18 — Lin:** yeah, yeah, yeah, yeah.

**25:19 — Vinnie Vaswani:** Um, and you know it's funny, you bring up something that's important because yes, there are a lot of solutions out there. And I don't think people realize, other than yourself and of course me, right? Like how hard this actually is. Right. This is it's really hard. Handwritten notes, and it it's because like no document looks the same. Like it's there's so many different document styles, right? And formats, and and and you're ex and they're human artifacts, right? They're made by humans, and humans are inconsistent.

**25:50 — Lin:** and

**25:50 — Vinnie Vaswani:** they're flawed, right? Unfortunately. And I think the reason why that happened is because when you think about the long tail, like the 95 to 99 percentile, or sorry, the 1% of documents, it's the models are not most people aren't incapable of building models to support those edge cases. And one thing I'd like to just leave you with is that you know, we have a team of engineers that come from autonomous driving, right? And if you think about autonomous driving, it's almost identical to document parsing and extraction, right? It's understanding what is on the document. Is this a footer or versus is this a person on the road?

**26:33 — Lin:** Or

**26:33 — Vinnie Vaswani:** is this a car or cyclist? Is this a table? What's on the table? Is it handwritten? Is it a checkbox? Right. And we've developed these models over the last year and a half to allow to support any edge case. So a great example, right, would be today with some of our insurance customers. It's not that I can't look at like an insurance form. It's really the different formats of handwritten notes plus police reports, right? If I'm trying to claim insurance for like a car accident, right? The police report from Los Angeles to New York looks completely different. And historically, people have just templatized that, right? And templates are are good but they don't service they don't serve the use cases if it looks outside of the scope of the template and that's why I said earlier right we built these models to read documents at scale not just any industry document um so I hope that kind of contextualizes why this might happen right people just underestimate how hard this problem is when it comes to long tail edge cases.

**27:40 — Lin:** I I I mean sounds good so probably I need a job off I need to draw on other car.

**27:45 — Vinnie Vaswani:** Oh you gotta go? Yeah

**27:46 — Lin:** yeah yeah yeah I mean sound

**27:48 — Vinnie Vaswani:** okay so why don't I do this why don't we reconnect sometime like in a week or two um and you know if you can send me some public examples that would be helpful um to see you know how we can move forward the conversation. Sounded good.

**28:01 — Lin:** Sounded good. Yeah.

**28:02 — Vinnie Vaswani:** Excellent. Thank you for your time.

**28:03 — Lin:** Yeah, thank you. Yeah.

