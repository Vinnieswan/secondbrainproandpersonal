# Reducto<>Ascent Funding — full available provider transcript

Provider: Circleback. Meeting ID: `OTp66Iu3RJNRFioEsWLzg`.

Meeting time: 2026-09-23T19:30:26.016Z. Recovered: 2026-10-28T15:10:39Z.

Coverage: all 171 segments returned by the full-transcript endpoint. Machine-generated; speaker names and words may contain errors. First returned timestamp: 161s; last: 1941.8s. These bounds describe provider output, not independently verified complete audio coverage. No summary is substituted for transcript text.

[161s] **garrettgalley**

All right, is my mic working? Hello.

[163.4s] **Josh Rosenblum**

Hello. Is it Garrett?

[167.56s] **garrettgalley**

Yes, it is Garrett, and we got Josh.

[169.72s] **Josh Rosenblum**

That's me. Yep. Nice to meet you.

[171.8s] **garrettgalley**

Nice to meet you as well.

[174.08s] **Josh Rosenblum**

and we're I was just gonna say we're just waiting a moment uh for Vinnie who's coming from another call um who's on our team. Uh have you have you and Vinnie connected already?

[185.36s] **garrettgalley**

I don't know. So um uh maybe yes another call with uh you guys I actually met um with uh uh you had a team down at AI4 in Las Vegas Nikhil

[199.76s] **Josh Rosenblum**

have been Nick or Nikhil

[202.8s] **garrettgalley**

Nikhil I I have a Nick in the back of my head that's who yeah we had a Nick there. Yeah um and so I spent like an hour with them like and they let they were letting me drive the software and show me the functionality and and so then I brought it back to the org and was like, yes, so we need to start figuring out how to use this.

[221.32s] **Josh Rosenblum**

Yeah, super neat. Yeah. I think and so and then was there anyone else from our team? You had you engaged with anyone else from our team after AI four?

[231.56s] **garrettgalley**

Yeah, we had a call uh, but I passed off uh the main um product conversation and whether or not it would fit the use case to our operations team, who is um our um Chris  Boynton is our uh VP of operations and he's the one that does uh the underwriting and and you know manages the document flows of hey, we need to see uh passports and licenses and bank statements and all those fun things he his team and so I was wanting to make sure um he got a review of the product and he's joined us now um and now I think we're re to the point where we are getting down into potentially some technical implementations of

[279.76s] **Josh Rosenblum**

excited

[280.24s] **garrettgalley**

of how we connect this thing up so

[282.64s] **Josh Rosenblum**

super exciting well I'm I'm so excited to be on the call with you guys that's kind of my job here um we can do I like fuller intros in a minute once Vinnie joins but uh I like yeah I'm Josh solutions engineer here at Reducto so really focused on how we can get our product to to be um what you know to perform as you need it to and to ultimately get it deployed in your environment um to complete your uh to fulfill your needs. So I see Vinnie, we've got him here. Our camera's coming on. Can you hear us?

[321s] **Vinnie Vaswani**

Sorry about that. I had a call

[326.52s] **Josh Rosenblum**

We heard you for a second.

[327.8s] **Vinnie Vaswani**

We wouldn't stop talking.

[332.36s] **Josh Rosenblum**

Oh.

[333.08s] **garrettgalley**

Oh, we're catching every other word, Vinnie.

[335.8s] **Vinnie Vaswani**

Sorry, this is really slow right now. Apologies.

[339.64s] **garrettgalley**

The internet happens.

[343.24s] **Vinnie Vaswani**

Yes, I can hear you. How's everybody doing?

[346.16s] **garrettgalley**

Yourself. Oh.

[351.12s] **Vinnie Vaswani**

Can you hear me now?

[352.4s] **Josh Rosenblum**

Yeah, now it's getting better. Sorta.

[360.08s] **garrettgalley**

Your connection is slightly unstable.

[362.48s] **Josh Rosenblum**

Okay. Better? Better?

[365.84s] **garrettgalley**

It's getting better. Yes. I'd maybe disable your video because it makes the connection worse. That's all I can do.

[375.04s] **Vinnie Vaswani**

Yeah, that's good now.

[376.16s] **garrettgalley**

That's good.

[376.8s] **Vinnie Vaswani**

Okay. Better now. Okay. Yes. No one wants to see my mug anyway. Sorry about that, guys. I just had a call who would not stop talking. Despite telling him several times. Um cool. Uh thank you for filling in, uh Josh. And thank you so much for sending those documents over, Chris. Um, I guess Josh, uh, sorry to interrupt. What were you guys speaking about just now? Yeah,

[400.52s] **Josh Rosenblum**

oh we were we were just doing a quick little round of intros, just saying, you know, I'm a solutions engineer here. I I don't know if you guys have gotten the chance to meet yet, but um would love to hear just what your roles are. Um, and then Vinnie has prepared some uh some material for this call, so I'll let him drive.

[421.56s] **Vinnie Vaswani**

Yep. Um, so yeah, no, Chris, I uh did receive this docs. I created some pipelines, and I'm hoping today we can just get a sense. of like, you know, are these the outputs you're looking for? Um, I took exactly what you were looking for from uh both from a credit hours perspective, GPA, in conjunction with that, the transcript and uh some W2 examples. But um, Chris and Garrett, anything specific you wanted to talk about while we're here? Uh, you have a different spin-off.

[452.24s] **garrettgalley**

Um for me, uh I know that we've got the documents that we were gonna have review. Um, and then the other piece is you know, upon success of those documents, it's it's like what are the steps to get implemented? Um and uh I think that's that's where I'm at right now.

[473.76s] **Vinnie Vaswani**

Absolutely. And

[475.56s] **Chris Boynton**

I think the only thing in in talking um about it, Vinnie, was we didn't really do kind of a lot of what the team does is like check to see if there's like a legit background or quality. And and we didn't set up the test to do that. But I know you said you guys can do that. So, you know, I I I feel I feel like we'll get there, but uh that's that would be like the only thing. I think the gap in what I sent over was I was limited in what I could provide you. I couldn't go grab like what we've deemed a fraudulent talk.

[506.36s] **Vinnie Vaswani**

Yeah, I recall you mentioning like, are we able to determine for example, like is this a legitimate document in the sense like is it fabricated or was it made in Claude versus like an actual W2, for example, is that correct?

[521.04s] **Chris Boynton**

Or like is it just like a screenshot from the phone versus an actual picture? Does it have a is there a border on it? Like like things like that that come up.

[530.56s] **Vinnie Vaswani**

No, I guess curious, Chris. Um even if it was sent via a screenshot from a phone, like why is that problematic? Or if if if the content is like

[543.76s] **Chris Boynton**

we we have currently deemed that problematic. So how's that for an answer?

[549.6s] **Vinnie Vaswani**

Right. Got it, got it. So it's just been problematic for you because simply because it's um not like

[557.12s] **Chris Boynton**

it's been deemed problematic because we don't necessarily evolve with the technology of

[562.36s] **Vinnie Vaswani**

our

[562.6s] **Chris Boynton**

times.

[563.16s] **Vinnie Vaswani**

Fair enough. So if there was an opportunity to be able to use that screenshot despite being legitimate, that would be helpful for you.

[571.4s] **Chris Boynton**

Yeah, absolutely. So I think just like the authenticity of the document was something we can't test right here. So just you know, revisiting that a little bit just to remind us.

[581.56s] **Vinnie Vaswani**

Yeah. Like Josh, I don't know if you have any ideas, but like, is there is there really a way for anybody for that matter to like determine the authenticity of a document and whether it's legitimate versus being fabricated?

[596.04s] **Josh Rosenblum**

Um sometimes there are methods that we've we've built in. So sometimes customers are looking for like white. text in documents um that might be like might you know white text that's you know a human wouldn't see on the page but that might contain some kind of malicious content. So we have been able to flag those kinds of things in the past. Um

[619.36s] **Chris Boynton**

let me let me ask you this if we have if we have a list of like kind of

[623.2s] **garrettgalley**

rules

[623.68s] **Chris Boynton**

or images

[624.96s] **garrettgalley**

or

[625.28s] **Chris Boynton**

let's say a list of SSNs that are bad actor SSN,

[630.48s] **Josh Rosenblum**

something

[630.8s] **Chris Boynton**

like that, are we

[631.6s] **Josh Rosenblum**

able

[631.92s] **Chris Boynton**

to teach the system to look for those and

[634.8s] **Josh Rosenblum**

then

[635.28s] **Chris Boynton**

it could learn from that? That would be I guess the way to ask

[638.88s] **Josh Rosenblum**

the

[639.12s] **Chris Boynton**

question.

[640.16s] **Josh Rosenblum**

Yeah if you had like some type of uh predetermined list of of like essentially flags that like if you spot this in the document it's not a valid document.

[650.12s] **Chris Boynton**

Yeah like one of one of the things we've run into is like the text on a social security card

[654.6s] **Josh Rosenblum**

especially

[655.16s] **Chris Boynton**

from certain borrowers like the font is off. Like so um

[662.44s] **Josh Rosenblum**

font let's let's check. I mean it's it's I I would say it's I would say it's possible. Um

[668.2s] **Chris Boynton**

it's not important. We could have it flagged or get still reviewed. But anyway the that was the last thing I I realized I didn't include so and I couldn't include

[677.8s] **Vinnie Vaswani**

it.

[678.12s] **Chris Boynton**

Uh sure Garrett seems comfortable with it. And by way of introduction I'm Chris Boynton VP of operations. I lead our underwriting our loan processing teams and this is what we're looking to use you guys for is to you know we were we reviewed twenty four thirty thousand um what I would

[700.08s] **garrettgalley**

classify

[700.56s] **Chris Boynton**

as basic income documents in the previous academic year and we probably did more than that this year and just leveraging you guys to extract the data and then feed into our underwriting process and automate our underwriting process would relieve a lot of the operational strain of our seasonal business. So that's

[719.84s] **garrettgalley**

that's

[720.08s] **Chris Boynton**

what we're trying to do. I'll let Garrett introduce himself real quick. I know he probably already did

[724.96s] **garrettgalley**

yeah Garrett Gally CTO of Ascent and uh here to when we get to the point of either us feeding you uh a batch of documents for us to do some validation or um and i know we've got a few that were sent but might want to expand that testing uh and then also the technical implementation

[747.48s] **Vinnie Vaswani**

of

[747.72s] **garrettgalley**

how to uh incorporate you into our uh origination processes

[751.8s] **Vinnie Vaswani**

well yeah okay so why don't we do this i can show you

[755.72s] **Josh Rosenblum**

these

[755.88s] **Vinnie Vaswani**

pipelines based off the documents you've sent over and then we can talk about like assuming everything works perfectly right obviously we'll

[765.16s] **Josh Rosenblum**

give

[765.32s] **Vinnie Vaswani**

you access to the pipelines for you to do further testing with other transcripts another set of documents but I'd love to take some time today like assuming everything works as intended like where does that information information go? And that will answer, I think, some of the technical implementation and how you want this, you know, data to be sent and where it should be sent. Um, and I'll let Josh handle some of those discussions as well. Um, so let's kind of dive deeper. Uh Josh, anything else you wanted to add, by the way?

[792.32s] **Josh Rosenblum**

No, I think it makes sense to start where you've said, and we we

[795.04s] **Vinnie Vaswani**

can

[795.36s] **Josh Rosenblum**

we can move on after that.

[797.84s] **garrettgalley**

I I apologize. I have a uh I have a hard stop at um at like 55. Okay. And so just wanted to let you know that.

[807.04s] **Vinnie Vaswani**

Cool. So we'll be brief here. Um so we took the transcripts here and I built a schema that does a couple of things, right? Like the school, the academic level, the major. major, the you know, actual terms that these students were enrolled in, um, credit hours and exactly what you're looking for. And then, of course, right, like the um it was in in this scenario, right? There is actually no school here, but it's able to pull in very easily like the GPA, right? The actual major in conjunction with the credit hours, and then like school is not named on the parse transcript, select explicitly final overall. And then again, this is one pipeline for all the transcripts. So same thing here with University of Virginia, right? What were the total credit hours broken down by each academic term along, and then of course, right, taking the total. total credit hours, the GPA, and exactly what the major was. And again, same thing here. It's it's quite literally like the same outputs. Right. So this is actually not a very difficult set of uh schemas that needed to be built. Um, so I'm curious to see like, you know, are you experiencing some challenges around like multilingual? Right. I'm sure you get tons of customers or sorry, students enrolling from all over the world trying to get student loans. I don't know if you underwrite loans for international students, but this would also

[894.64s] **Chris Boynton**

we're not gonna look at transcripts. I think when the companies looked at OCR tech in the past, it was more just in the impression was the PDF. had to be very consistent to extract the data that was necessary. And that's why we didn't go down this path.

[912.76s] **Vinnie Vaswani**

Yeah. And that's usually the problem with legacy OCR, because either A, you're templatizing it, only free templates do not work for some small edge case or something that was slightly off from one PDF to the other. And then secondly, right, to your point, like it's works really well for a homogeneous set of documents. But as you could see here, we have three different transcripts from three different universities, even identifying that like one doesn't even have a school listed, right? But we're still able to pull in the relevant, pull out and extract the relevant information. So now with the bank statements, I know you said transactions, but they're really really is only like beginning and ending balance. So correct me if I'm wrong from an underwriting standpoint. You want to know over a course of a period of time, what is the typical beginning balance of you know their cash holdings and how much are they you know receiving? I would

[964.08s] **Chris Boynton**

actually want to know the deposit and the type of deposit.

[967.04s] **Vinnie Vaswani**

Okay, yeah. So unfortunately, there's nothing here, but but we were able to, and I did create the schema to show that okay, the deposits is this, and then the electronic withdrawals is you know, um, the subtract of that amount, right? Um, and ultimately what's the beginning and ending balance. Um, and of course, like the statement date. So I'd imagine like right, this information coupled with the the types of transactions is what is going into the underwriting calculations that you would need from these types of documents. And then of course, like W-2, right? It's just kind of the same. You know, who is the person? What is a taxier, employer identification number? Garrett,

[1010.6s] **Chris Boynton**

Garrett was not worried about W-2s or pay stubs.

[1013.56s] **Vinnie Vaswani**

No, those are those are pretty structured in nature, right? Those aren't the problems. But like what we do find a lot of challenges with, just not just with you know, customers in your industry, but a lot of financial customers, they will have like 600-page, you know, essentially like I want to call them bank statements, but transactions, right? Where there's like line by line by line. with tables that leak onto one page after the other, and like we're able to extract very specific values from each transaction. Um again, this is very common use case we see. Um so I I want to just stop you. Any thoughts or questions on your end?

[1050.88s] **garrettgalley**

Um my my questions are like this is a a a super super small. What I what's not clear to me is the overall effort to build these out or how much was this auto-detected. Because we uh when we get into testing, we'll have a large swath that are different and and just wondering how much overheads we should be considering um of I you know

[1075.28s] **Vinnie Vaswani**

I

[1075.68s] **garrettgalley**

going through and identifying. identifying the the fields.

[1078.68s] **Vinnie Vaswani**

Yeah. Um, so the way testing typically works is like we try to get a sense of like, okay, what are the most important documents for you to parse and extract? What are those key values you're looking to ultimately extract from those documents? Create pipelines and schemas. And the intention here is like once those schemas are created for you, which we will obviously help you do, um run a test through a set of heterogeneous set set of documents so that we can identify like this is exactly pulling, sorry, this is pulling exactly those values we need. So to answer your question very succinctly, like yes, like we will. configure that for you. This did not take me very long to do, right? So if you're asking an intentional, let's say I have another pipeline that needs to be built, like you can do that via natural language, you can do that via Claud, via ChatGPT. Um, but of course, like we are obviously, you know, an extension of your team, and we will help you build those schemas for you. Um, but my goal here is to create schemas so that at the end of the testing, like you are confident that like these pipelines will support your use case and can be, you know, deployed in production successfully.

[1154.16s] **Josh Rosenblum**

Okay.

[1156.16s] **Vinnie Vaswani**

Josh, anything you wanted to add there, by the way?

[1158.32s] **Josh Rosenblum**

Yeah, I actually just wanted to ask like how many different um types of documents are you interested in testing? And by by a type of document, I mean like doc document types that you would want to pull different information out of. Because the way that we've defined the schemas work in Reducto is essentially you're defining the set of information that you want to get out of a particular document. And so, like Vinnie's showed here with the transcripts, there are many different transcripts, but we're pulling the same information out every time, regardless of the format or the layout. So yeah, just curious about like the number of different uh types of documents that you would be testing on.

[1200.68s] **garrettgalley**

Yeah, so we get uh pay stubs, make uh state. statements, um W twos and uh uh these that you've already got, like well samples of different um from different schools. Got um and Chris, are

[1220.48s] **Chris Boynton**

there any others? The biggest the biggest batch is basic income, which I would say are pay stuffs, bank statements, W-2s. We have complex income, which is where you're gonna get into tax documents, um, and and how we review those. Um ninety nine. And then we do a decent amount of identity review, uh but I think our flow there can reduce that number and and update it and know figure out better ways to handle that so that that might be something that that isn't optimized right away and then

[1257s] **garrettgalley**

so yeah

[1257.64s] **Chris Boynton**

passports

[1258.36s] **garrettgalley**

and licenses are the other other

[1260.68s] **Chris Boynton**

passports for international students like um the the the i'm for I'm drawing a blank like the the permanent residence kind of documents

[1272.44s] **Josh Rosenblum**

yeah

[1272.92s] **Chris Boynton**

those and then the last one is transcripts is the smallest bucket

[1277.08s] **Josh Rosenblum**

got it

[1278.04s] **Chris Boynton**

but that's the biggest that's the biggest like like fight internally about going with a technology

[1287.16s] **Josh Rosenblum**

oh the the trend the transcript

[1289.24s] **Chris Boynton**

the transcripts is why there's been a lot of pushback against against implementing technology to solve the

[1294.96s] **Josh Rosenblum**

like because they've historically been quite hard to to solve

[1299.76s] **Chris Boynton**

because there hasn't been faith that

[1302.16s] **Josh Rosenblum**

the

[1302.32s] **Chris Boynton**

system would do it correctly.

[1303.76s] **Josh Rosenblum**

Understood. So can I another question I have is is just like it so when you um are think considering whether to underwrite like a a loan do you get in do you receive like some packet of these documents that you need to like review and then you maybe like have to like assemble essentially like a yeah a packet or case file or something for a particular student. Like I'm I'm trying to understand more of the

[1333.84s] **Chris Boynton**

Yeah so someone some gets approved and accepts our loan. They're going to receive like we need these documents based on, you know, X, Y, or Z. So we have a minimum income requirement that they have to hit, let's say. So they have to provide if they're a US citizen to verify that they're US citizens. We use so a different vendor to do that.

[1354.2s] **Josh Rosenblum**

But

[1354.44s] **Chris Boynton**

we get the income documents. That's the biggest one. The income is then fed into our underwriter who populates an Excel template that says they make over X amount a year.

[1364.28s] **Josh Rosenblum**

Got it. Are there are there humans involved in doing these processes? Or how automatic oh, okay. Yeah. I was just

[1373.56s] **Chris Boynton**

a hundred percent human.

[1375s] **Vinnie Vaswani**

Yeah, it's all manual right now.

[1377.4s] **Josh Rosenblum**

Okay. I see the interest now in streamlining this. Okay.

[1382.8s] **Chris Boynton**

Correct. Yeah.

[1384.4s] **Josh Rosenblum**

Um,

[1384.8s] **Chris Boynton**

so like like if if you can help me get the data out, Garrett can help get in the database and then perform the calculations, and I've I've eliminated a lot of work hours.

[1396.16s] **Josh Rosenblum**

Yeah. Um Vinnie, have we talked about Atlas yet?

[1400.48s] **Vinnie Vaswani**

Yeah, I was gonna bring that up if time permits. That's why I wanted to ask. Like, okay, like we give you the data, it all works. Like, where does it end up? And it sounds like a database, and then like what happens after that is someone just manually reviewing that information via some sort of dashboard of sorts. Is that the intention?

[1420s] **garrettgalley**

Yeah, we we had. had talked previously a little bit about Atlas and the hurdle that Chris and I are trying to um overcome is this doubt that anyone can parse or anyone can you know pull out data from a transcript. And so we're trying to make sure we have this covered off where it's like nope, we can do this. And maybe I I don't know what if you guys do these things, but if we can get to the point where we could send you in maybe the last thousand uh of these that we had and see what the results are looking like, right? Yeah. So we can build the business case. Um we got to overcome that business case hurdle and once we do do then the conversation becomes a lot easier as far as the technology adoption.

[1470.08s] **Vinnie Vaswani**

Interesting. So here just trying to recap what you said. Is it fair to assume that if we get transcripts right, then that will confirm and make a valid business case that Reducto could support all the other documents like bank statements, 1099 identity documents, etc.

[1489.52s] **garrettgalley**

Yeah, I I and Chris correct me if I'm wrong. By far and away these are the most complex documents, I think, the most varied documents that we get, right? The other ones a bank statement is a bank statement and a venture has rows and transactions, right? Like it's it's just a table. a table, right? But these are the more complex the

[1511.08s] **Chris Boynton**

it's it's where it's where the business is is pushed back, right? Like I think I think the identity documents are gonna be a little bit tough for us to get comfortable with out of the gate, but I think we'll get there. Like I They're all the same

[1524.12s] **garrettgalley**

though.

[1524.76s] **Chris Boynton**

I I I think you know, I I'm relatively comfortable, Garrett, with with where things are at, and I don't know what we're allowed to send. So I you know 'cause

[1536.2s] **Vinnie Vaswani**

the reason I asked this question is like we can test anything you want to test, right? But ultimately, if there is kind of like a gold standard that the business would see as a success, stating that this is if we can get this right, then arguably the reductive we get bank statements correctly extract the values correctly, then then I don't want to have us, you know, start testing 10 different pipelines because that's just going to cause you to allocate more resources too. So if we can limit this to let's say identity documents and transcripts, document these you know success criteria you're looking for that would define this as a success for you. Then we can go ahead and just like proceed with that plan. The only thing I would ask in return is just to you know really identify like what are the key values we need so that Josh and I can create the schemas in such a way where it's like the second we give this to you, this is production ready and you start underwriting loans like 10 times faster.

[1596.2s] **garrettgalley**

Yeah, and the the complexity of these documents is been the pushback.

[1601s] **Vinnie Vaswani**

Yeah

[1601.96s] **garrettgalley**

at that. And so that's been my understanding, Chris. And so I don't want to be putting you know words in your mouth or anything like that. But that has been the pushback that I've got from like day one is that technology would never be able to do this with a transcript because it's so difficult and so varied. Um and so uh I feel like we have a very a very good use case, but this is like one sample. If

[1625.08s] **Josh Rosenblum**

we

[1625.32s] **garrettgalley**

can go back and say hey 10 out of 10 we got it or uh eight out of 10 we got it. Uh like some level of like hey we were able to make it this far we with this technology, I think would allay any other concerns and allow us to just move forward completely. And I apologize, I have to drop

[1648s] **Josh Rosenblum**

good.

[1648.48s] **garrettgalley**

I will leave this discretion as to like um some of how much we need to test up to uh uh Chris uh as it is his department that will be impacted by it. And there we'll afford it. So thank you.

[1662.88s] **Vinnie Vaswani**

Absolutely.

[1663.44s] **garrettgalley**

See ya.

[1665.04s] **Vinnie Vaswani**

Uh Chris, quick question for you. When you say pushback, like who the business is pushing back on the validity of a solution like this.

[1674.64s] **Chris Boynton**

Um as a business, Vinnie, no, like Garrett would agree with this statement. this statement. We are trapped in like 2013.

[1683.64s] **Vinnie Vaswani**

Okay.

[1684.84s] **Chris Boynton**

So like just that's where we're at. And like Garrett and I are trying to pull us forward. Um I am I am comfortable, and like he and I need to have a different conversation about this testing process, mostly because I got some different pushback from like so. I I think where we're at from my perspective is yes, we can run some additional transcripts through if we can get them to you. That's great. I think this looks great to me and where we need to head. Um I need to get you guys through our InfoSec process.

[1720.28s] **Vinnie Vaswani**

Okay.

[1720.92s] **Chris Boynton**

Um I think I've I'm comfortable. I need to get you like I just have some a couple internal hurdles, the InfoSec being the biggest one. Then it's a quick review of budget and what I'm not spending next year to bring you guys in.

[1733.04s] **Vinnie Vaswani**

Yep.

[1733.52s] **Chris Boynton**

And then I'll I'll be if Garrett wants to do another test just to feel better, he and I will cover that off and we'll get reached back out to you. So I've submitted the infosec stuff. Um so I

[1747.28s] **Vinnie Vaswani**

And what I do want to do is like just like just document like success criteria. I can get a kind of give you a first like take a stab at what I think success criteria would help. Yeah, that's

[1760.96s] **Chris Boynton**

fine. I uh like success criteria from an overall project or getting you guys on onboarded.

[1766.36s] **Vinnie Vaswani**

No, for you for you to determine this is even worthwhile to entertain, right? Like like, you know, 95% plus accuracy able to support. Yeah, I'm just throwing a spitballing here, right? 20 plus

[1779s] **Chris Boynton**

you can get me 95% accuracy away that exceptions route to a real person to double check sampling so we can understand that. You know, like that there's a good sampling process to validate everything is working correctly. That would be like you know work for me. So like you know knowing that the system knows when it's messed up or something feels off like you know this person says they're a junior but they have 200 credits credit hours. I don't know what they are. But like if there are ways to kick off an exception process so it still goes to a human for review. Um and then yeah.

[1817.68s] **Vinnie Vaswani**

Yeah. And I think this is where like Atlas possibly could come into play. What is Atlas?

[1822.16s] **Chris Boynton**

I don't think I've I've

[1823.76s] **Vinnie Vaswani**

Yeah. So like I'm gonna just show you something. Like this is not a student loan use case, and I could build one for you, but like this is like a commercial loan underwriting use case that I built for uh a credit union once. Right. So like essentially like a source of documents get you know ingested, and that packet of documents that you would typically need to underwrite a loan in the first place will then obviously get classified and get the key values from those document types after it gets. automatically classified gets extracted, right? So there's like debt obligations, there's like bank evidence, there's you know KYC information, et cetera, et cetera. And then it like assembles the structured information and then under and then calculates based on this you know mock underwriting logic. I believe it was like 1.52x debt to service coverage ratio. And then of course so you can draft a cited memo. But how does this look like in practice, right? So imagine like you take out application numbers and so swap it with like student names here, right? You can be able to take every document, look at each specific cited value back to its source, right? And then it would take like you know exactly even look at like parsed uh parsed out sorry this is set wifi is a bit slow here but it's gonna load the application here let me give you another suggest uh value here

[1903.2s] **Chris Boynton**

i'm gonna i have i have a hard stop i didn't realize right now

[1906.88s] **Vinnie Vaswani**

fair enough so

[1908.08s] **Chris Boynton**

i'll i'll cover this off on my agenda with garrett on monday um let us let he and i connect this looks good to me

[1916.48s] **Vinnie Vaswani**

yeah

[1916.88s] **Chris Boynton**

let me let me push on the i have an infosec meeting tomorrow so i'll have an update on that and then

[1923.68s] **Vinnie Vaswani**

yeah

[1924.16s] **Chris Boynton**

i'll be in in decent spot and then we'll figure out what garrett and i'll figure out what the we need to do to get over this hurdle and and move yeah

[1933.84s] **Vinnie Vaswani**

let's kick off the infosec and then we could talk next up sound good

[1937.24s] **Chris Boynton**

That sounds perfect.

[1938.52s] **Vinnie Vaswani**

Excellent. Thank you for your time.

[1940.04s] **Chris Boynton**

Appreciate you guys very much.

[1941.8s] **Vinnie Vaswani**

You too. Bye bye. Bye.
