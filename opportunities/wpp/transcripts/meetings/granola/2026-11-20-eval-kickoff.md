# WPP / Reducto evaluation kickoff

- Provider: Granola, full available timestamped transcript, ID 305e975a-0ef9-49e1-a85e-42ec56bdc6b7; [source](https://notes.granola.ai/d/305e975a-0ef9-49e1-a85e-42ec56bdc6b7).
- Calendar event `5h5ohdekuf8sc0rjov2msm22e3`; Nov 20, 2026, 9:00–9:45 a.m. Eastern scheduled. Transcript spans 09:00:52–09:50:53 Eastern; note finalized 09:51:40 Eastern.
- Retrieved in two pages, exhausted by 2026-11-20T15:01:44.139Z; 58,135 characters. Provider speaker labels are preserved and can combine speakers. Use verbal introductions and context to establish identities.

[09:00:52] Microphone: Hey Ahmad, hey Lokesh.

[09:00:56] System audio: Yeah, hi Vinnie, hi Ryan.

[09:00:59] Microphone: Sure.

[09:01:01] System audio: Hi everyone.

[09:01:05] Microphone: Will Shubhadeep be joining us or will it just be you and Lokesh today, Hamad?

[09:01:14] System audio: Uh, let's wait for some time. I think Shuvo should be here.

[09:01:17] Microphone: Okay, no worries.

[09:01:19] Microphone: Thank you for taking the call late on a Friday. I know the weekend's starting, so I hope we won't need the whole time.

[09:01:33] System audio: No problem.

[09:02:03] Microphone: Hey Shubhadeep, how are you?

[09:02:11] System audio (Shubhodeep Mukherjee): Oops, was speaking on mute. Hi Vinnie,

[09:02:14] System audio (Shubhodeep Mukherjee): I'm good. How are you?

[09:02:15] Microphone: Good. How's everything?

[09:02:16] System audio (Shubhodeep Mukherjee): Good, good. Nice to meet you.

[09:02:18] Microphone: Pleasure to meet you. I'm not sure if Tom had kind of let you know who I am, but I've been working with Tom on this project for document ingestion and processing. Um, so he had mentioned that it might be best for, you know, the 3 of us to connect since it seems like you, Hemant, and Lokesh are doing a lot of the technical evaluation of Reducto and how that compares to Azure Doc Understanding. Um, but I guess quickly I'll just

[09:02:27] System audio (Shubhodeep Mukherjee): Mm-hmm.

[09:02:30] System audio (Shubhodeep Mukherjee): Okay.

[09:02:47] System audio (Shubhodeep Mukherjee): Azure Content Understanding.

[09:02:50] Microphone: Sorry, excuse me, Azure Content Understanding. Yep.

[09:02:51] System audio (Shubhodeep Mukherjee): Yep.

[09:02:53] Microphone: Uh, so I guess why don't I just quickly introduce myself, have Ryan introduce himself, and then you guys can do the same and we can kick things off. Sound good?

[09:03:01] System audio (Shubhodeep Mukherjee): Sounds good.

[09:03:02] System audio (Shubhodeep Mukherjee): Yep.

[09:03:01] Microphone: Yes. So Vinnie, on the go-to-market side, I've been working at Reducto for almost 6, 7 months now and I've been in the cloud infrastructure space for about 7 years. And yeah, very, uh, Aware about this project and excited to kind of learn a little bit more about how you guys are thinking about the evaluation. I guess, Ryan, you want to say hello? Yeah, I'm Ryan Clymer. I'm a solutions engineer. I've been at Reducto about 2 months. Before that, I was in the legal tech space helping Mostly in-house lawyers get data out of documents, right? Unstructured files, not dissimilar to invoices, right? They're like, how do we understand what is in our contracts? And felt that this was, uh, exciting space to be in, so I moved my way over to Reducto to help find folks like yourselves.

[09:03:45] System audio (Shubhodeep Mukherjee): Nice to

[09:03:46] System audio (Shubhodeep Mukherjee): meet you, Ryan. Right, I'll go next. Shubhodeep Mukherjee, hi Shubho, you can call me. I'm a global director for automation media on automation team. So the way we are structured is Tom takes care of the enterprise automation and AI team and I take care of the media automation. We are heavily focused on the media business for WPP. I am co-led by Matt, who is not in this call today, but he leads our product space. So That's the mix of it. I lead the engineering and the AOC global teams, and we have— I will hand it over to Lokesh.

[09:04:30] System audio (Shubhodeep Mukherjee): Hi everyone.

[09:04:32] System audio (Lokesh.Palaparthi): Yeah, so I've been with WPP/GroupM for the last 5 years. I've joined as a business analyst into finance space especially, and yeah, so I've been working on multiple finance processes for automation and IDP or the accounts payable and receivable process are my full strength, and that's where we are trying to improve a lot in the company at a global level, and that's where the IDP project is also from. Yeah, that's thanks, Lokesh.

[09:05:07] System audio (Shubhodeep Mukherjee): So just about a bit of a bit about Lokesh. He's our product manager for the finance stack. That means. Accounts payable, the IDP that he's referring to, we term it as intelligent document processing. So that heavily focuses on our central and media finance. So it's the vendor invoices that we came— that comes in, and that's where we put the IDP first. So Lokesh has a ton of knowledge backed by his experience within WPP and working across different markets. So he is really key to this.

[09:05:39] System audio (Shubhodeep Mukherjee): Evaluation, and because he understands the nuances of different markets, invoices, and all of that, right? Over to our governance. I think Suresh— Suresh is there.

[09:05:51] System audio (Shubhodeep Mukherjee): Hi.

[09:05:45] Microphone: Got it.

[09:05:52] System audio (Shubhodeep Mukherjee): Yeah, hi everyone, this is Suresh here.

[09:05:54] System audio: I am taking care of the operations and delivery for the automation team.

[09:05:58] System audio: And I come up with a background of engineering as well as delivery from previous industries, predominantly Across AI from 2018. So that's my profile.

[09:06:11] System audio (Shubhodeep Mukherjee): So Suresh is our

[09:06:12] System audio (Shubhodeep Mukherjee): governance. Thanks, Suresh, for that. So Suresh takes care of our governance. He keeps really the entire team on the track, on the money, like any deliveries, sprints, everything is governed and directed by Suresh. And he's also the one responsible for giving us resources. So if I go to, if I want a resource to be evaluated, I go to Suresh. And if Suresh says no, I say, okay, fine, we don't have a resource. So he's an important guy as well in this. Moving on to Hemant. I know that you guys have met, but Hemant, would you like to introduce yourself again for the sake of this? Yeah, yeah, thank

[09:06:50] System audio (Shubhodeep Mukherjee): you so much, Subodip. Yes, hello everyone, I'm Hemant Singh. Working as a project manager here, so I was like, I'm— my background initially was from hospitality industry. There also I was working as a project manager and developing lots of products related to the hospitality industry. I'm working with WPP since last 1 year with Subodip, Tom, and Lokesh to automate some of the IDP and finance-related processes.

[09:07:20] System audio (Shubhodeep Mukherjee): That's all from

[09:07:21] System audio (Shubhodeep Mukherjee): my side. Thanks, Hemant. So Hemant is part of our extended team that we work out of Cybege in Pune, India. And Hemant has been with us for more than a year and he brings in extensive project management and he's the glue between Tom's segregation and my segregation. So he's the glue in between. So I believe that's a good introduction for us to help start with. Just, I want to start so that we set the expectation of what we are looking. I know Tom has been speaking to you, right?

[09:07:37] Microphone: Yes.

[09:07:49] Microphone: Sure.

[09:07:53] System audio (Shubhodeep Mukherjee): The IDP or the intelligent document processing, we started with an accounts payable process

[09:08:01] System audio (Shubhodeep Mukherjee): in US 5 years back, right?

[09:08:03] System audio (Shubhodeep Mukherjee): Where we started with first using document intelligence.

[09:07:59] Microphone: Yep.

[09:08:08] System audio (Shubhodeep Mukherjee): Back then it was document intelligence, right,

[09:08:12] System audio (Shubhodeep Mukherjee): where we started off

[09:08:13] System audio (Shubhodeep Mukherjee): building a custom classifier model, which is custom neural model, and then we started training the machine over different sets of invoices and templates.

[09:08:25] System audio (Shubhodeep Mukherjee): As it grew, we had a mechanism in our application where we were able to use multiple models at multiple amount of time, or we were able to mark a model deprecated after invoice training, and you have the application force use a model that we have trained recently. So rather than switching a model, we actually put a database backend in between. So the application used to talk get the model details through the database, and we used to store all our trained models in this database. So whichever we want to use, we used to make that one active, and that's how we grew from

[09:09:00] Microphone: Got it.

[09:09:07] System audio (Shubhodeep Mukherjee): US, and then over the years we have evolved. We have improved this tool to be into a model-driven app and Dataverse in the Power Platform, enriching the Microsoft tech stack. Then came the document intelligence. We— it improved a bit, and then we also used AI Builder here and there for interpreting few things which document intelligence could not, right?

[09:09:31] Microphone: Right.

[09:09:33] System audio (Shubhodeep Mukherjee): And now for the last

[09:09:35] System audio (Shubhodeep Mukherjee): 6 months, we have started using Azure Content

[09:09:40] System audio (Shubhodeep Mukherjee): Understanding and

[09:09:42] System audio (Shubhodeep Mukherjee): with a GPT-5 model, if I'm not wrong, under the hood that just helps us get the JSON of the template right. Like in

[09:09:53] System audio (Shubhodeep Mukherjee): the document intelligence, we never used to

[09:09:56] System audio (Shubhodeep Mukherjee): have— we used to train label by label. We used to classify each text and labels, but in content understanding, now we have got this functionality of getting a JSON out of it, the schema, and then uploading it and then almost getting it trained automatically. So that's where we are in our journey. And just

[09:09:38] Microphone: Yeah.

[09:10:13] System audio (Shubhodeep Mukherjee): Document intelligence or the way of extraction is a flexible module. So we can plug and play document intelligence. Now we have plugged in content understanding. Tomorrow, if we want to plug in Reducto, yes, we can. So we have a data source. Which, and we have an extracted source, right?

[09:10:30] System audio (Shubhodeep Mukherjee): So that's where we are. And

[09:10:31] System audio (Shubhodeep Mukherjee): remember, we also have volumes. That means we are running currently IDP over 5 markets, 5 countries, and there are 15 more countries online. So volume is a key factor.

[09:10:28] Microphone: Got it.

[09:10:41] Microphone: Right.

[09:10:43] Microphone: Yep.

[09:10:43] System audio (Shubhodeep Mukherjee): We are looking at per page.

[09:10:46] System audio (Shubhodeep Mukherjee): Economics, like it has to be economical per page. We cannot be spending

[09:10:51] System audio (Shubhodeep Mukherjee): too much per page and we cannot be

[09:10:53] System audio (Shubhodeep Mukherjee): also compromising on the quality because this is finance data. Hope

[09:10:58] System audio (Shubhodeep Mukherjee): that helps in setting up the context.

[09:10:49] Microphone: Yeah.

[09:10:56] Microphone: 100%.

[09:10:59] Microphone: Yeah, absolutely. I have some questions. I'm sure you have some questions, Ryan. Why don't you ask? And we might be asking the same thing. That's why I think my wheels are turning here. Fair enough. Yeah. So Shubhadeep, thank you so much for that introduction and that understanding of where you are today. I guess you mentioned quickly that you, the last 6 months, you have been experimenting with Azure Content Understanding. I'm curious to understand How's your experience been the last 6 months? What's working and what's not?

[09:11:31] System audio (Shubhodeep Mukherjee): I'll have Lokesh

[09:11:33] System audio (Shubhodeep Mukherjee): answer that. He is more to the ground than I am. Lokesh?

[09:11:33] Microphone: Yeah.

[09:11:36] Microphone: Yeah.

[09:11:38] System audio (Shubhodeep Mukherjee): Yeah, thank you, Gaurav. So we need to answer your question. We are currently getting good percentage of accuracies. When compared to the previous models that we have used, the AI Builder or FormRec, including the latest GPT-5 model which we are currently using in Azure Content Understanding. So in short, I can say that we are expecting what, you know, so basically let's say if we give an invoice which is kind of untrained, to that particular model, Azure Content Understanding, we are at least receiving 85 to 90% of accurate responses from that particular model, which is

[09:12:26] System audio: Kind of built and customized by us.

[09:12:28] System audio (Shubhodeep Mukherjee): And we were also trying to improve, since this is mostly finance data, we need to achieve at least 99 to 100% accurate data extraction. That's what we are aiming to do from ACU yeah, that's what we have experienced till now since the last 6 months.

[09:12:47] System audio (Shubhodeep Mukherjee): Yeah, and in addition, I would say that we are working on a newer version of an IDP, which is a V4, which is more of a newer tech stack with TypeScript and React and all of that with Power Platform on top of it. So there we have aim, and we have dreams to have a extraction engine.

[09:13:07] System audio (Shubhodeep Mukherjee): That lets us also manage heuristics through a normal language.

[09:13:13] System audio (Shubhodeep Mukherjee): Like if my machine sees an invoice for the first time, I don't know it, a new template, I extract it using the engine. I present it in a human-in-the-loop interface. My finance people says, okay, invoice number right, date right, amount right. This doesn't seem right.

[09:13:30] Microphone: Yeah.

[09:13:31] System audio (Shubhodeep Mukherjee): Rather than today,

[09:13:32] System audio (Shubhodeep Mukherjee): they are fixing it and we are training

[09:13:34] System audio (Shubhodeep Mukherjee): the model, our team is training the model, I would want an interface, I envision this as, can I write to my extraction engine saying, hey, This is where your extraction is wrong. It should be extracted like this. This is the plain English language, and then this gets converted into a machine-instructable for the heuristics feedback loop.

[09:13:56] System audio (Shubhodeep Mukherjee): For the model, and next time your model automatically then takes that into account.

[09:14:02] System audio (Shubhodeep Mukherjee): Is what we are also planning to do with Azure Content Understanding.

[09:14:05] Microphone: Yeah. Okay. Yeah. One follow-up question, Lokesh. I think you mentioned with content understanding being able to ingest from any region and it going through one model. Just for my own clarity, does that mean that you have one schema for all regions, or are you breaking these apart where you have one schema per, per market, um, and you're just classifying and running through different schemas per market? What does that look like?

[09:14:34] System audio: It differs.

[09:14:36] System audio: Yeah, it differs basically based on the language that we are, you know, or the market that we are going to extract the data from.

[09:14:44] System audio: Vendor invoices will not stay constant in all the markets. So that's one. And secondly, we need to also manage different languages to understand and then extract the data from. So yes, it's not a standard schema that we are following, but we will do some tweaks. Maybe let's say 70 to 80% of the schema will be same and the rest of the 30% is with respect to the market nuances.

[09:15:11] Microphone: Okay, that makes sense. Um, and your current pipeline, do you know, uh, I know you mentioned classification earlier, Shubho. Are you having to classify these into a particular market, or is that known by the time it reaches content understanding? Um, it basically— I'm trying to say, is it like one giant inbound pipe that you have to classify and break these apart, or is it

[09:15:40] System audio (Shubhodeep Mukherjee): No, so yeah,

[09:15:41] System audio (Shubhodeep Mukherjee): so region to region, good question. That's one part of one of the part that Lokesh does. So Lokesh helps us align the business priorities with our toolset, right? And he being the product manager, so he understands the nuances and the structure that the market is expecting. Having said that, for invoices, we have a bare minimum skeleton of critical data elements like

[09:16:10] System audio (Shubhodeep Mukherjee): We know invoice number, invoice

[09:16:13] System audio (Shubhodeep Mukherjee): date, invoice amount, order number. These are always important irrespective of what market

[09:16:19] System audio (Shubhodeep Mukherjee): it is, but there can be markets like

[09:16:21] System audio (Shubhodeep Mukherjee): France where you have additional tax. line item, right? You may have UK where there is an additional VAT or in US a different line item. Those are the things that gets captured by Lokesh and those are trained per country or the market.

[09:16:23] Microphone: Right.

[09:16:36] Microphone: Yeah, for sure. I'm mostly asking for clarity if you need to know, like if you look at the document up front, you classify and say, oh, this is French language, so it's got to run through the French schema. Or if, uh, you know, maybe there's like the ingestion pipeline itself, because it's coming from those markets, you just know, oh, it's the French market. Like, if you like, you know, more deterministically, right? Um, I don't know if that's clear enough.

[09:16:49] System audio (Shubhodeep Mukherjee): Yep.

[09:17:01] System audio (Shubhodeep Mukherjee): Yeah, so, so are you saying

[09:17:04] System audio (Shubhodeep Mukherjee): that if— do we do that automatically or do we do it today differently? So right now my answer is like Right now we are working for Malaysia. rollouts, India rollouts, but India is mainly English. Malaysia is where we are expecting non-English as well. And we have Philippines on the line and we have Korea up, down. So we know that we are getting into non-English languages now. Lokesh, just keep me on this. In France and Spain, we haven't come across non-English invoices, right? Or there was not a requirement, correct? No, we are extracting non-English

[09:17:40] System audio (Shubhodeep Mukherjee): invoices for France, Netherlands, and Spain. We are,

[09:17:43] System audio (Shubhodeep Mukherjee): right? We are, we are.

[09:17:44] System audio (Shubhodeep Mukherjee): And we have a deterministic model for that, like extracting separated.

[09:17:50] System audio (Shubhodeep Mukherjee): Yeah. Yeah. So Ryan, does

[09:17:52] System audio (Shubhodeep Mukherjee): that answer your question?

[09:17:53] Microphone: It does to an extent, and we can, we can follow up on this, but I mostly just wanted to make sure that you didn't have like one, uh, you know, ingestion pipeline for all markets versus Okay, so

[09:18:05] System audio (Shubhodeep Mukherjee): Yeah, we have one

[09:18:07] System audio (Shubhodeep Mukherjee): only. There's no different. So

[09:18:09] System audio (Shubhodeep Mukherjee): our ingestion pipeline is

[09:18:12] System audio (Shubhodeep Mukherjee): based on a mailbox. So every vendor sends their invoices to a mailbox.

[09:18:17] Microphone: Right.

[09:18:18] System audio (Shubhodeep Mukherjee): And our process

[09:18:19] System audio (Shubhodeep Mukherjee): starts from picking up these

[09:18:21] System audio (Shubhodeep Mukherjee): mails.

[09:18:20] Microphone: Okay, I know. Okay.

[09:18:21] System audio (Shubhodeep Mukherjee): We pick up the mail and that's where the trigger happens.

[09:18:24] Microphone: Got it.

[09:18:25] System audio (Shubhodeep Mukherjee): Now everything

[09:18:26] System audio (Shubhodeep Mukherjee): that happens after this is a downstream

[09:18:28] System audio (Shubhodeep Mukherjee): effect, domino, right? I get a mail, I trigger the downstream process. Again, I get a mail, I trigger the downstream process. Now the downstream process consists of extraction, sending this document into an engine for extraction as per the language, unzipping,

[09:18:42] System audio (Shubhodeep Mukherjee): zipping files, classifying

[09:18:44] System audio (Shubhodeep Mukherjee): everything.

[09:18:40] Microphone: Yeah.

[09:18:44] Microphone: Okay, perfect. No, makes, makes sense. Thank you.

[09:18:48] System audio (Shubhodeep Mukherjee): Yep.

[09:18:49] Microphone: Okay.

[09:18:51] Microphone: Uh, interesting. Um, okay, so I know Hemant, you signed up for, uh, Studio, correct? And got a chance to look at the viewer that, um, Ryan sent over the other day.

[09:19:08] System audio: Hey, Manth. Yeah, sorry, can you, can you please repeat again? Your voice break for me.

[09:19:13] Microphone: Yeah.

[09:19:14] Microphone: I, I believe Ryan sent over a viewer, uh, the other day who signed up for it, if I'm not mistaken.

[09:19:18] System audio: E-A.

[09:19:21] System audio: Yes, yes, I have logged into that and I've seen the questions and everything over there.

[09:19:27] Microphone: Okay, got it. So Here's how I kind of envision things, right? Like, I appreciate the context. Totally understand it, right? You essentially want to have a subset of fields that will encompass every single invoice, and then there's of course specific fields relative to each market or region or country that needs to be extracted. And to your point, Chabot is like, you know, you envision a world where regardless of what that invoice looks like, Now the extraction schemas and rules are automatically applied and then essentially gets sent downstream so that finance could say, yes, this makes sense, no, this does not make sense, and then you don't have any retraining required. Did I just summarize that correctly?

[09:20:14] System audio: Sorry, can you, Vinnie, can you repeat that last bit, please?

[09:20:17] Microphone: Yeah, in a short— I was just kind of recapping what you had just said, so I completely understand.

[09:20:20] System audio: Yeah, yeah, yeah, absolutely. Yeah, yeah. So the IDP v4 that I said, that Envision, right? So that's, yeah, that's a newer version. Of the IDP that we have been running, so that helps us having more control on what Ryan's point was today. Right? If we have to roll out an IDP for a country, we kind of. Create a classification model for that country. We create a document into content understanding resources. Our Azure resources are different for each markets. So we want to move from that scattered implementation approach to a more centralized approach. So envision it as one engine at a central enterprise level at WPP, and then we draw

[09:20:25] Microphone: And at the top as well.

[09:21:03] System audio: Rule sets, we define classifications per markets in that one.

[09:21:08] System audio: Instance of that engine, and every market knows which classifier to hit, and the endpoint, the calling of that engine would be same across all markets, but the input and output will vary depending on which country is asking for it.

[09:21:24] Microphone: Okay, makes sense. Yeah. Okay, so would it be helpful

[09:21:27] System audio: And then we cross-learn out of each other. So if, let's say, France and Spain and Germany have the same taxation rules, like it says in this invoice, in this line item, add these 2 tax line items and then calculate the tax as a business rule.

[09:21:51] System audio: So that we can train the model and that can learn to other regions as well.

[09:21:57] Microphone: Yep. Okay, totally makes sense. So why don't we take this time then Like, we, we built obviously this viewer. I don't want to go into the nuances of the viewer.

[09:22:10] Microphone: Um, but I do want to spend this time as like, you know, just kind of thinking about like what a pipeline would look like for this specific use case, because everything you're describing, Shubho, is something we have done many, many times for our customers. And at the end of this call, I'd love to just understand like, you know, what is the criteria for you, technically speaking, that you would need to see in order for this to be a successful outcome? Right, and then we can walk away with a very clear understanding of like, this is what we need, this is what the pipeline will look like.

[09:22:46] Microphone: And here are the relevant fields that need to be extracted with your given schema.

[09:22:52] System audio: Yeah, so the 4 things mainly the outcome that will define as cost, speed, accuracy, quality.

[09:22:53] Microphone: Yeah.

[09:22:55] Microphone: Exactly.

[09:22:59] Microphone: Yep, yep. And those are mostly the same things a lot of our customers usually evaluate— accuracy, cost, and latency. We can talk about the per-page cost in a minute, but I guess Ryan, would it be helpful to just show some examples of like, you know, what would Yeah, yeah, absolutely. Sorry. Yeah, no worries. Um, yeah, so, uh, Shubo, Lokesh, Hamad, are you familiar with what Tom had sent us before this call or what, um, Reduct built on? All right, perfect. Um,

[09:23:10] System audio: Yep.

[09:23:15] System audio (Ryan Clymer): What

[09:23:15] System audio (Ryan Clymer): would I want to give in this situation?

[09:23:29] System audio: Yes.

[09:23:32] System audio: Lokesh is the person and Hemant, they both work together to create that set to be sent out to you.

[09:23:38] Microphone: Okay, great. So, uh, just for background, and I'll just share this for a moment, uh, we received 2 schemas, which I— this one's, I'm not sure, really like a full schema, but we received at least one. That appears to be a content understanding schema, which I believe is for likely the US market.

[09:23:39] System audio: Yeah.

[09:23:56] System audio: Yes, it's a US market.

[09:24:00] Microphone: Um, and then we got what appeared to be, uh, some kind of generalized description across markets of the various rules and, and some fields, but Not a full schema, just more of a generalized informational JSON kind of body here. Is that fair to say? Is that what this file is? More of a generalized understanding of what content understanding is pulling out across specific markets other than the US.

[09:24:30] System audio: I think the first one is definitely US. That's NMS. I can say Lokesh can comment on this. And the second one, Lokesh. That's US as well, right? This is France, Shuvo, but I can see USA as well.

[09:24:47] System audio: This is USA, NMS. Yeah, this is France.

[09:24:53] Microphone: Yeah, I just want to kind of call out, I wasn't in— What this one is, and we did only receive the US schema, right? So as we get into

[09:24:53] System audio: Yeah.

[09:24:55] System audio: This is multi-market.

[09:25:03] System audio: No, I think, I think the schema is US. I think the first one that you're showing, the first tab, Hemant, did you consolidate this, like put across all the things? Yes, actually what I remember, like this was consolidated by Tom and he shared this first JSON with Reducto team, and then we have shared the second one which is related to US to them. So the first one is just a draft, like how the JSON will look like and what all are the fields required. It's for all market, not for any specific market.

[09:25:39] System audio: But the second one is specific to US market.

[09:25:42] System audio: Yeah, but just to put a context, Ryan, that is not an exhaustive list. That is just a, I would say, the tip. The bare minimum skeleton that we need for each of the markets, but that is not inclusive of all the fields that we extract today.

[09:25:42] Microphone: Yep, let me Absolutely understood. The reason why I was asking that is that we also created this viewer for you all, or mostly for Tom when we were speaking with him, right? He gave us a number of invoices across France, Netherlands, Spain, UK, and India. However, because I had just received the US schema, this particular viewer that you looked at, Hemant, is Very, uh, it's probably not perfect, right? Like, we got a very high accuracy rate, but we're grading ourselves because we don't have ground truth from you all yet, which you usually want as you go into an evaluation. And, uh, kind of like B, as we're getting into test criteria, it would be great, uh, Lokesh, if we could get the specific schemas that you're using within France, Netherlands, Spain, UK, right? That way you can have an apples-to-apples comparison of how Reducto performs versus how content understanding or any other solution you're evaluating we just want to make sure that it's a fair, um, you know, comp when you go into that testing. Does that, does that seem fair? Is that aligned with how you were thinking of evaluating, uh, Reducto, like apples to apples? Or did you have a particular market or region in mind?

[09:27:17] System audio: Yeah, I think that should be fine. We'll work on that and we can share the market-level schema with you.

[09:27:24] Microphone: Okay, yeah.

[09:27:26] Microphone: And, uh, for that, to that point, um, you all will be able to have access to this, and we'll get into that in a second. But come on, if you looked at the schema adjustments here and open questions There's a reasonable chance that these will actually be answered by some of those schemas you would provide, Lokesh, right? Like, I took some I don't want to call it a leap of faith, but I made some assumptions, right, as I was building this out. With that said, if you gain access to this, you can see a little bit about how Reducto pulls things out. And at least get a visual aid into citations. I think one of the things for financial instruments like invoices that we do well as you get into verifying details is that we do provide cited sources. And we'll go into that more as we get into actually kicking you off and letting you try out Reducto, but I think that'll be really useful as you get into validating details, right, across any of the markets you're working on. And these don't necessarily just need to be in English, right? Like I set up one schema because I just received the US schema and structurally it's pulling out details across.

[09:28:35] Microphone: You know, any of the languages in this example invoice set that we pulled out. So again, just framing, right, as you get into this. If you have any questions before I kind of get a little bit more into how to get access to this and maybe We'll start pulling apart success criteria and test strategy.

[09:28:54] System audio: Yeah, I have just one question.

[09:28:57] System audio: Yeah.

[09:28:58] System audio: Sorry, I have just one question. Just, I was going through this interface and one question which came in my mind, do you have any option where we can upload any invoice and see what fields are getting extracted automatically to see the accuracy level and everything?

[09:29:13] Microphone: Yes, so Hamad, when you were signing up for Reducto Studio, Which you're under Shubo's account, right? Shubo, I think you had signed up at some point in the past, so your wp.com email allowed you to just join his organization. You have the ability to create a pipeline. I can also create that for you. Um, we're probably going to want to spend some more time on a separate call getting into what these pipelines are and how to use them, but you can upload documents here and then they can be multi-step where the first Output would be Parse, which is the equivalent of Document Intelligence, right? Like Azure DI. But typically more powerful using R1, our flagship model here, and you'll be able to see that work and pull details out. And then part 2, and again, this is administrative interface, you have Extract.

[09:29:18] System audio: Mm-hmm.

[09:29:22] System audio: Yeah, yes.

[09:29:34] System audio: Mm-hmm.

[09:29:42] System audio: Okay.

[09:30:04] Microphone: And that is going to be where the schemas would live. And potentially these would be classified and split out per region, right? I have one extract schema for you. You can see the JSON here, but you'd be able to see the results, run tests, and then even have code examples you could use to call this on your own end.

[09:30:14] System audio: Okay.

[09:30:24] System audio: Got it.

[09:30:24] Microphone: And we can, um, we can definitely spend some more time as we kick things off for you educating on that, but I just wanted to give a bit of a lay of the land here of one of your documents.

[09:30:26] System audio: And Yeah, yeah.

[09:30:35] System audio: And after uploading the file, we can click on run to see the output.

[09:30:40] System audio: Okay, got it. So just Ryan, while we are at that, so Lokesh also has a WBP ID and so does Suresh. All of us have dual IDs, so you can— I saw your mail today, Vinnie, I believe, but I was on leave yesterday, so I did not have a chance to look into the mail. So if you can put Lokesh and Suresh as well onto this access, onto their WBP IDs. Suresh, Lokesh, can you leave your WBP IDs in this chat, meeting chat?

[09:30:41] Microphone: Yeah.

[09:31:13] Microphone: Yeah, you, um, We don't have direct access to your org. I'm sure I can ask an administrator here to try and invite you, but it's really as simple as doing what Hemant did. You can go to studio.reducto.com and sign up directly, and you'll just be able to join. Shubo's organization. So I'll send the link again after this, but it's fairly self-service. As long as you have a wpp.com domain, you should be able to get onboarded.

[09:31:14] System audio: Yeah, absolutely. Yes.

[09:31:46] System audio: When I'm trying to log in, it says I— my email ID is not registered for SSO. Is that something

[09:31:53] Microphone: Uh, single sign-on would have to be configured, um, but you should be able to log in with username and password. If you can't remember the password, there's a forget password option there. It might have been some time since you signed up.

[09:32:09] System audio: No, I do, I do remember my password. Uh, okay, let me try that. Yep, I can log in. Yes, I am able to log in. So where do I go if somebody registers?

[09:32:20] Microphone: Uh, yes, so I'm in like our internal org, but you could go to settings and see, uh, under users, the, uh, the various users inside of the organization, which it should just be Shubo, you, and Hemant, right?

[09:32:32] System audio: Okay, yeah, I can see him on this. All right.

[09:32:36] System audio: So I can invite location Suresh into this, right?

[09:32:39] Microphone: Uh, you should be able to, yeah.

[09:32:42] System audio: Okay, cool. Let me figure that out. Yeah.

[09:32:46] Microphone: Then if you have any issues, either of them should also be able to just directly sign up.

[09:32:54] System audio: Uh, yep.

[09:32:58] System audio: Sure.

[09:33:01] Microphone: Um, so as you get in there, that other link in my email, uh, Suresh and Lokesh, it does have a link to that viewer that I was displaying there briefly. It should again give you some invoices to click around at, but what we really want to typically drill into is how do you plan to evaluate us. I actually have no concerns about the accuracy number, yeah, Lokesh, that you called out. I, I think we should be able to blow past 80 to 85% accuracy if that's your bar. Um, like, for these invoices, I can't see a world where we're not getting significantly past 90%, um, in full transparency. I also don't think the handling of multiple languages should be a challenge. I think it was mentioned that there might be some like Arabic potentially even coming through, right? Like we can work through that. Scan files are something that we do very well as well. But we typically do want to hear from, from you all, like what would make an evaluation successful? You have access technically to Studio right now as you sign up, but we want to make sure that we're providing you the best resources. So usually I'll take a first pass on getting things configured. But what would be successful? I know you said You know, cost, latency, accuracy, Shubho, but are there particular subsets of documents that you have as like a golden set or that you test on today that you'd be running through Reducto? What do you have in mind for the evaluations procedurally?

[09:34:25] System audio (Shubhodeep Mukherjee): Okay, good

[09:34:27] System audio (Shubhodeep Mukherjee): question. So We, as I said, we have been running this IDP for multiple markets for quite some time now. So And there are new markets that we are building, right? So the evaluation set will be out of 2 things. One, definitely the existing markets that we have been running, we will run across, let's say, last 3 months of data that we have currently extracted, what's our percentage there with our current solution, and we will put through a reductor with the same set of invoices. Because we know that this is a proven set where we are, we were able to extract, let's say, 94% with accuracy and all of that. And we want to compare you with those 94%, 95%. Already extracted invoices in the past of what your accuracy comes up. That's one evaluation criteria. Then second, we are going to also evaluate with the newer sets that we are receiving. So right now we are training our models with the Korean, the Malaysia, and all of that. So that while we are doing during the testing phase, we are going to include Reducto as well, and we're going to side compare what our model currently is doing, what's the level of accuracy and quality, right, and the confidence. Around the scores because in Azure Content Understanding we also get field-by-field confidence scores. That's very important for us. It's a very good feature. A lot of business asks about it. Like when I say extracted, what's the confidence that you have on this field right, if it's a direct deterministic extraction, I think the confidence is pretty higher, but we have often seen that if we are doing a relative extraction, gouging to a— from a line description, picking up a

[09:36:02] Microphone: Yeah.

[09:36:17] Microphone: Yeah, like some info.

[09:36:18] System audio (Shubhodeep Mukherjee): Order ID. Yeah,

[09:36:19] System audio (Shubhodeep Mukherjee): that's where the confidence

[09:36:22] System audio (Shubhodeep Mukherjee): score goes low. So we are going to compare that. So because remember, our primary aim of document extraction is based on our vendor invoices. That means Our KPI on that one is we never miss an invoice and we never misinterpret an invoice, right? Because it has direct

[09:36:43] System audio (Shubhodeep Mukherjee): financial impacts on what our

[09:36:45] System audio (Shubhodeep Mukherjee): revenue is coming, right, from our vendors. So we get paid

[09:36:49] System audio (Shubhodeep Mukherjee): only when we present accurate invoice

[09:36:52] System audio (Shubhodeep Mukherjee): and match them to accurate buys. So if our extraction is wonky, we are not able to match it, and hence our payments get delayed from our vendors, right? So that's our criteria on the accuracy and the quality.

[09:36:21] Microphone: Yeah.

[09:37:05] Microphone: Okay, yeah, understood. For the markets that you plan to evaluate, What would be helpful for us as well is providing some ground truth. I know you've been iterating on these schemas presumably for some time on the content understanding side. I can take those and translate them into Reducto, but there's likely going to be some slight differences in performance, right? Just based on how we, you know, run our extractions. That usually we want to just validate and slightly hill climb around just to make sure that again, this is an apples-to-apples style comparison. So if you do have, and it doesn't have to be your full test set obviously, but if you have for us As you provide examples, right, maybe Excel or a CSV file that has ground truth for, you know, 10 to 20 at least of the files that you'd be using as a test set. That would be really helpful for us, again, just to make sure that when we hand this over to you, we're as close to apples-to-apples for you to evaluate against content understanding, and we're not losing some points on accuracy. purely due to some like minor imperfection in our schema or some slightly different behavior. Hopefully that makes sense and seems fair, but typically then you'd run it on

[09:37:45] System audio: Yep.

[09:38:17] System audio (Shubhodeep Mukherjee): Hey, Jaz, have you

[09:38:19] System audio (Shubhodeep Mukherjee): signed an NDA with us yet?

[09:38:21] Microphone: Yeah, we have an MSA reviewed and we have an NDA signed, so we can speak freely.

[09:38:25] System audio (Shubhodeep Mukherjee): Okay, then it

[09:38:26] System audio (Shubhodeep Mukherjee): shouldn't be a problem. So Lokesh, here is what we need from you and Hemant. All right, a take back for you guys. Lokesh, let's look at France, UK. NMS and

[09:38:42] System audio (Shubhodeep Mukherjee): US,

[09:38:43] System audio (Shubhodeep Mukherjee): Lokesh?

[09:38:40] Microphone: Mm-hmm.

[09:38:45] System audio (Shubhodeep Mukherjee): Right. Yeah. Let's look at these invoices, right? Let's, let's pick up by the vendor.

[09:38:53] System audio (Shubhodeep Mukherjee): client and pick up the

[09:38:55] System audio (Shubhodeep Mukherjee): top 10 of each markets,

[09:38:57] System audio (Shubhodeep Mukherjee): get our results of what we got, right, in the past, what we have processed.

[09:39:04] System audio (Shubhodeep Mukherjee): And then these are the set that we can give to Ryan and Vinnie for their evaluation, right? And we use the studio of Reducto. We give Lokesh this to someone like Aparna, Saurav the devs

[09:39:20] System audio (Shubhodeep Mukherjee): and ask them to do a

[09:39:22] System audio (Shubhodeep Mukherjee): side-by-side.

[09:39:23] System audio (Shubhodeep Mukherjee): Uh, extraction.

[09:39:24] System audio (Shubhodeep Mukherjee): For at least for the next couple of weeks so that we, we know what's happening on Azure Content Understanding and what's happening on Reducto. I know we have been, we are working on India, Malaysia, NMS. So this presents us with good opportunity to actually look into this.

[09:39:38] Microphone: Quick question for you. I know that this is attached to a Q1 rollout for these new markets, and Tom had mentioned that he wanted to support this Q1 initiative. As far as timing is, you know, What did you have in mind as far as the evaluation and how long you'll intend to evaluate Azure Content Understanding versus Reducto?

[09:40:03] System audio (Shubhodeep Mukherjee): It's going to be 2 to 4

[09:40:05] System audio (Shubhodeep Mukherjee): weeks because we are pressed against

[09:40:08] System audio (Shubhodeep Mukherjee): time. So we are actively rolling

[09:40:11] System audio (Shubhodeep Mukherjee): out IDPs to multiple countries and markets. As I said in the beginning, the evaluation is a parallel activity that will go on, and should we decide that Reducto

[09:40:23] System audio (Shubhodeep Mukherjee): is better than Azure Content Understanding

[09:40:25] System audio (Shubhodeep Mukherjee): in terms of cost, speed, accuracy, and quality, and it helps our purpose, and also helps our vision in future to actually expand this, then we are going to just switch. It's not something that we only need to switch from

[09:40:39] System audio (Shubhodeep Mukherjee): Azure Content Understanding API

[09:40:42] System audio (Shubhodeep Mukherjee): to Reducto API.

[09:40:05] Microphone: 2 to 4 weeks.

[09:40:09] Microphone: Yeah.

[09:40:20] Microphone: Yep.

[09:40:37] Microphone: Yeah.

[09:40:42] Microphone: Got it. That makes sense. So assuming we meet all criteria, then it's a very easy swap.

[09:40:48] Microphone: Um, with that being said, I foresee us getting to a point if, you know, once we get the schemas locked down, that you can probably come to a general understanding of what would be the ideal solution by the first week of December. Would that be unreasonable to assume we can get the technical evaluation wrapped up by the first week of December?

[09:40:48] System audio (Shubhodeep Mukherjee): Yeah, shouldn't be a big sweat.

[09:41:13] System audio (Shubhodeep Mukherjee): Let's do that second week of

[09:41:15] System audio (Shubhodeep Mukherjee): December because second week of December is when we hit our code freeze. That means We cannot go live with anything else. So the team will have a little more headspace in terms of these kinds of activities. So I would say a safer bet would be a 3rd week of December, not the last week, because last week everyone will be out. The 3rd week of December is when we can say that our developers will have more headroom because we are hitting the code freeze on 12th of December, I believe. So after that, no more going live till January. Let me quickly check the date.

[09:41:47] System audio (Shubhodeep Mukherjee): So yep, 12th of, 11th of December is last when we can go.

[09:41:53] System audio (Shubhodeep Mukherjee): With code.

[09:41:53] Microphone: Okay.

[09:41:55] System audio (Shubhodeep Mukherjee): Deployments

[09:41:56] System audio (Shubhodeep Mukherjee): after that.

[09:41:57] System audio (Shubhodeep Mukherjee): Our code

[09:41:58] System audio (Shubhodeep Mukherjee): freezes, so we just be on a keeping the

[09:42:02] System audio (Shubhodeep Mukherjee): lights on mode.

[09:41:59] Microphone: Yeah.

[09:42:01] Microphone: So it's not necessarily, but we can come to some understanding that this is either, okay, a thumbs up or thumbs down by December 11th. Okay, got it.

[09:42:06] System audio: Yes.

[09:42:07] System audio: Yes.

[09:42:10] System audio: Yep, yep.

[09:42:11] Microphone: That totally makes sense. And out of curiosity, you mentioned cost as something you're also evaluating. Do you know the approximate per-page cost today when you're using Azure Content Understanding?

[09:42:24] System audio (Shubhodeep Mukherjee): The last I checked, so we

[09:42:26] System audio (Shubhodeep Mukherjee): started with Form Recognizer, and then Form Recognizer became Document Intelligence. cost was 1 cent per page.

[09:42:37] Microphone: For extraction?

[09:42:38] System audio (Shubhodeep Mukherjee): Yeah, exactly.

[09:42:40] System audio (Shubhodeep Mukherjee): And content understanding, if

[09:42:42] System audio (Shubhodeep Mukherjee): I'm not wrong, we have not evaluated the cost, so I may not give you a right number,

[09:42:50] System audio (Shubhodeep Mukherjee): but it's somewhere around

[09:42:52] System audio (Shubhodeep Mukherjee): 4 to 6 cents.

[09:42:47] Microphone: Yeah.

[09:42:53] Microphone: 4 cents to parse and extract each page. Okay.

[09:42:54] System audio (Shubhodeep Mukherjee): I believe.

[09:42:57] System audio: Yeah.

[09:42:58] Microphone: So assuming we hit all the accuracy thresholds and all of the criteria you needed to have these fields extracted successfully, plus it's cheaper, is that in your opinion a win for Reducto?

[09:43:11] System audio (Shubhodeep Mukherjee): Plus the

[09:43:13] System audio (Shubhodeep Mukherjee): support.

[09:43:13] Microphone: Of course, of course.

[09:43:15] System audio (Shubhodeep Mukherjee): Yeah, exactly.

[09:43:16] System audio (Shubhodeep Mukherjee): Yes. Yeah. So, so

[09:43:19] System audio (Shubhodeep Mukherjee): if, so I, from, from our perspective, yes, cost is a factor, but The quality is also a factor. So if something goes wrong, something goes down at Reducto's end, or there is an issue that we are— our developers are not able to fix, maybe an issue with the Imbibe design of Reducto needs a code change or a upgrade or publish, right? So we would, we would need the SLAs around it. Like how quickly, if we report a bug, how quickly that gets into your development pipeline and gets solved. Because as I said,

[09:43:17] Microphone: I got your back.

[09:43:23] Microphone: Yeah.

[09:43:56] System audio (Shubhodeep Mukherjee): We need to control our own destiny in terms of extraction. We can't wait on a financial invoice being pending because of an extraction tool, right? So the work has to continue. So we will be keen to understand what those SLAs are in terms of support. Yeah.

[09:44:15] Microphone: Okay, um, yeah, that makes sense. Do you— and you guys are a team shop, correct? You guys have used— sorry, you guys use Microsoft Teams?

[09:44:23] System audio (Shubhodeep Mukherjee): Sorry, can you repeat that?

[09:44:26] System audio (Shubhodeep Mukherjee): Yes, we use Microsoft Teams. Yeah.

[09:44:29] Microphone: Okay, Ryan, would it be helpful if we get like a shared Teams channel going? Sure, they might have to invite us. Yeah, did you want to invite us or we could send you to our instance? Whatever, whatever works best so that we can, you know, start streamlining communication.

[09:44:43] System audio (Shubhodeep Mukherjee): I think we can

[09:44:45] System audio (Shubhodeep Mukherjee): put you into our teams, definitely.

[09:44:49] System audio (Shubhodeep Mukherjee): So Ryan, can

[09:44:51] System audio (Shubhodeep Mukherjee): you put your IDs here for The South

[09:44:56] System audio (Shubhodeep Mukherjee): SIG. Hemant, can you take this

[09:44:58] System audio (Shubhodeep Mukherjee): as an action, please? Can you create a Teams channel that's outward facing, not internal? And then

[09:45:05] System audio (Shubhodeep Mukherjee): add Ryan and Vinnie

[09:45:07] System audio (Shubhodeep Mukherjee): onto that.

[09:45:08] System audio (Shubhodeep Mukherjee): Like include Tom, include Matt, include

[09:45:11] System audio (Shubhodeep Mukherjee): this group here and get a Teams channel

[09:45:13] System audio (Shubhodeep Mukherjee): going so that we are all connected through a Teams channel where we can discuss and share artifacts and all of that.

[09:45:21] System audio (Shubhodeep Mukherjee): Sure.

[09:45:22] Microphone: Cool.

[09:45:22] System audio (Shubhodeep Mukherjee): Good.

[09:45:24] Microphone: So I know we are at time here, so we have some action items. Um, you know, Lokesh, I guess you'll work with Ryan on, you know, getting the market-level specific schemas. We'll create those schemas, start tuning them.

[09:45:36] Microphone: And, um, uh, Hemant, I believe you're going to start sending us an invitation for a shared channel. Um, I know it's the weekend.

[09:45:44] System audio (Shubhodeep Mukherjee): I think Suresh, let me ask Suresh, Suresh,

[09:45:46] System audio (Shubhodeep Mukherjee): do you have anything to add to this? Or are you happy with this? Yeah, I'm happy with this. So

[09:45:52] System audio (Shubhodeep Mukherjee): let's do a trial run on the invoice which we have and on 2 platforms. And based on the criteria as we mentioned, you'll have to do a quick check, probably. See the complexity of the invoices, probably structured, unstructured, have a classification and then probably run it and then see the Cost element and other aspects, quality, extra, extra.

[09:46:12] System audio (Shubhodeep Mukherjee): Yeah. So Suresh, would you

[09:46:14] System audio (Shubhodeep Mukherjee): be able to put that criteria into a checklist? Like, yes, so that we all are in track

[09:46:20] System audio (Shubhodeep Mukherjee): with that, like, absolutely. What

[09:46:23] System audio (Shubhodeep Mukherjee): are the criteria we are testing? We are going to test for Azure Content Understanding versus Document Intelligence versus Reducto, right? So that you can help us with that governance of it, like what helps us select or who is the winner, right? Absolutely. Yeah.

[09:46:40] Microphone: Yeah, that would be really cool.

[09:46:41] System audio (Shubhodeep Mukherjee): Keep

[09:46:41] System audio (Shubhodeep Mukherjee): in mind, yeah, keep in mind,

[09:46:44] System audio (Shubhodeep Mukherjee): Suresh, our endgame.

[09:46:46] System audio (Shubhodeep Mukherjee): And our end far side is to have IDP V4 use this.

[09:46:51] System audio (Shubhodeep Mukherjee): So yeah.

[09:46:52] System audio (Shubhodeep Mukherjee): Our checklist,

[09:46:53] System audio (Shubhodeep Mukherjee): our criteria should also be

[09:46:55] System audio (Shubhodeep Mukherjee): aligning to what we are going to develop as part of IDP V4. Correct. Correct. Yeah, yeah, absolutely.

[09:47:02] System audio (Shubhodeep Mukherjee): Yes.

[09:47:04] System audio (Shubhodeep Mukherjee): And one last question

[09:47:05] System audio (Shubhodeep Mukherjee): that I have, Vinnie and Ryan, when, so when we send an invoice to your API, you are not an on-prem, right? You are a cloud.

[09:47:19] Microphone: For this testing purposes, it's cloud. Is on-prem a requirement for you?

[09:47:24] System audio (Shubhodeep Mukherjee): No, I'm just asking because

[09:47:25] System audio (Shubhodeep Mukherjee): there are European invoices and things, so GDPR may come into play.

[09:47:29] Microphone: We have an EU endpoint if you want to run those there from a SaaS standpoint. There are other deployment options that we can explore with you all if needed. There are cost implications for that, but typically for

[09:47:41] System audio (Shubhodeep Mukherjee): Would you be able to share that as

[09:47:43] System audio (Shubhodeep Mukherjee): well? Because right now, that's one of the things that we are also looking in. We can't have a European processing done from a Singapore server, right? So we need to know where

[09:47:55] System audio (Shubhodeep Mukherjee): the data is going. We need to understand

[09:47:57] System audio (Shubhodeep Mukherjee): where the hops are. So if we are using, let's say, if you are using your one endpoint, if I send an invoice,

[09:48:04] System audio (Shubhodeep Mukherjee): how many hops does it go and where does the

[09:48:06] System audio (Shubhodeep Mukherjee): data actually get processed? How much of that data you retain? Do you, are you able to see that or use that data? Because these are all the questions that will come in from a security perspective, right? So WP Security is very particular about the ARB and all of that. So I'm just keeping ahead. of the things that they might ask later. And then what are my options of different endpoints per region? And what is it going to cost me? Is it going to cost me extra? If yes, what? And third, I want to know what are our other deployment options? Is it— is on-prem an option? What is the cost associated to it, right? And If I am using your endpoints, what's my higher limit? Is there a hard bound on what, how many requests can I do in a month, how many documents can I process, or is it flexible, is it pay-as-you-go, how? How does it work?

[09:48:57] Microphone: Yeah, okay, we can, uh, kind of concatenate all that information and get it to you. Yeah, absolutely.

[09:49:02] System audio (Shubhodeep Mukherjee): Yeah, those are all commercials. So we

[09:49:04] System audio (Shubhodeep Mukherjee): spoke about a lot of technical and comparison while the team will take care. I think I need to go back with these commercials and speak to Tom and we discuss, we have to understand the commercial bit of it as well.

[09:49:06] Microphone: Yeah.

[09:49:14] Microphone: Yeah, we have an EU endpoint though. That's, that's not an issue at all. Um, and he also mentioned a deletion endpoint, but we can talk about that. He said for the testing it's not needed, but perhaps. Um, yeah.

[09:49:24] System audio (Shubhodeep Mukherjee): For testing, it's not needed. Yes,

[09:49:26] System audio (Shubhodeep Mukherjee): absolutely. I agree. But for implementation, we need to think about that because now we have governing

[09:49:33] System audio (Shubhodeep Mukherjee): laws of Australia, India,

[09:49:34] System audio (Shubhodeep Mukherjee): Singapore. We have governing laws of Europe. We have governing laws, laws of UK, so we need to be careful about those things.

[09:49:29] Microphone: Right.

[09:49:42] Microphone: Okay, cool. Awesome. And I know it's the weekend, so I don't suspect we'll start beginning, uh, starting this work until Monday morning. Is that a fair assumption?

[09:49:51] System audio (Shubhodeep Mukherjee): Absolutely.

[09:49:54] Microphone: Enjoy your weekend then. I know we're at time.

[09:49:55] System audio (Shubhodeep Mukherjee): All right. Thank

[09:49:56] System audio (Shubhodeep Mukherjee): you. Nice meeting with you guys.

[09:49:56] Microphone: Take care. Thank you for organizing this, Shubham.

[09:49:58] System audio (Shubhodeep Mukherjee): Yep, take care. I will just copy

[09:50:00] System audio (Shubhodeep Mukherjee): these. Raymond, did you copy the IDs for Ryan? I see Ryan's ID. Vinnie, can you put your ID as well?

[09:50:07] Microphone: Yeah, thanks for that.

[09:50:09] System audio (Shubhodeep Mukherjee): Hemant, can you take Ryan's

[09:50:12] System audio (Shubhodeep Mukherjee): ID? I'm just copying it.

[09:50:14] System audio (Shubhodeep Mukherjee): Yeah, before,

[09:50:15] System audio (Shubhodeep Mukherjee): because this meeting will go

[09:50:17] System audio (Shubhodeep Mukherjee): away, we will lose access to chat before we say goodbye. Let's copy those.

[09:50:22] System audio (Shubhodeep Mukherjee): Yeah, thank you for highlighting this. I'm happy. Yeah,

[09:50:25] System audio (Shubhodeep Mukherjee): no, we are all like, we always do Teams meetings, so we know that we will find in our Teams

[09:50:30] System audio (Shubhodeep Mukherjee): meeting chat, but this is not Teams, this is Zoom. Yeah, we don't have access to this

[09:50:35] System audio (Shubhodeep Mukherjee): chat after this, right?

[09:50:33] Microphone: Yeah.

[09:50:39] Microphone: Cool.

[09:50:40] System audio: All done.

[09:50:41] System audio (Shubhodeep Mukherjee): Yes, I copied it. Thank you.

[09:50:43] Microphone: Thank you.

[09:50:44] System audio (Shubhodeep Mukherjee): Great. Okay. Thank

[09:50:45] System audio (Shubhodeep Mukherjee): you. All right. Thank you. Thank you. Thank you, guys. Have a good rest of your day. Bye-bye.

[09:50:45] Microphone: Thank you. Have a good weekend, guys.

[09:50:53] Microphone: Seem like a nice group.