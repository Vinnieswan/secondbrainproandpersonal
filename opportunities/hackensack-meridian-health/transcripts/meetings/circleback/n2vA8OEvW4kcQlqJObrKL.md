# Reducto <> Hackensack Meridian Health | Nursing Order Workflow Review

Provider: Circleback. Retrieved: 2026-11-02T05:22:11Z. Source: https://circleback.ai/meetings/n2vA8OEvW4kcQlqJObrKL

Coverage: full available provider transcript; recording completeness unverified. Generated speaker names can be unreliable. October 6 is an internal discussion/customer no-show; unrelated account discussion is not HMH deal evidence.

[75.08s] Vinnie Vaswani: Oh gosh.

[76.28s] Josh Nkoy: What's up? How are you?

[78.04s] Vinnie Vaswani: Good. I'm making some uh changes and it's just taking longer. Do you find that making workflows takes a while for you?

[86.52s] Josh Nkoy: Yeah, it does take a

[88.16s] Vinnie Vaswani: Well, like tweaking it. It's not like getting 80%'s fine. It's the extra 20%.

[92.72s] Josh Nkoy: Yeah. Absolutely.

[94.64s] Vinnie Vaswani: Yeah. All right. We have a good one anyways that we build, so it's fine. Um

[101.2s] Josh Nkoy: yeah. I'll I'll um I'll be prep to provide colors on their side if they ask it.

[109.68s] Vinnie Vaswani: Good And like do you know why it says Q to run?

[117.12s] Josh Nkoy: Um I think it's um there was like

[127.68s] Vinnie Vaswani: a pending review. Oh, is it a manual review? review? Is that why?

[131.96s] Josh Nkoy: It's a manual review. Yep.

[133.96s] Vinnie Vaswani: So i is it the is it the formula one?

[137.56s] Josh Nkoy: Um I think it might be the formula one. Or uh

[140.84s] Vinnie Vaswani: or document needs routing.

[142.84s] Josh Nkoy: Mm-hmm. Wow. We can either stop it or set a review or something like that. Um just like it's uh approve it or deny it real quick.

[157.96s] Lane Glenn: Hey guys.

[158.92s] Vinnie Vaswani: Uh hey, how are you?

[160.6s] Lane Glenn: I'm good. How are you?

[162.2s] Vinnie Vaswani: Good, good. Uh how is your week coming along?

[168.92s] Lane Glenn: I mean it's Thursday, so I always tell people I'm better today than I was yesterday. Um and sometimes that's all you gotta go on. That's that's what you got.

[179.6s] Vinnie Vaswani: Did you want to go into Jersey? I think you were gonna

[182.88s] Lane Glenn: I am going on the 28th, although I have to have a few procedures done next week. So assuming all goes well, then I'm flying up to Jersey on the 28th. I'm coming back that Friday. Um, but yeah, it's just been a heck of a week. Too many projects going live all at the same time.

[203.52s] Vinnie Vaswani: I could imagine. So let's kind of just dive right in it. Uh I wanted to introduce my colleague Josh. He's a solutions engineer that I work with on a variety of client engagements. Um so I did receive the documents you sent over yesterday evening. evening. So what we did here was one of two things, right? Take the protocol that you'd sent over, extracted what I think are some of the key values you would want extracted from that document that ultimately would end up in the order. And then with the limited time we have, we've built kind of like a small workflow. It's still running. So I'm hoping I can show you something as far as an output is concerned regarding like what this order would look like after values are extracted. And I'm hoping at the end of the call, we can kind of decide, you know, if this would, you know, serve the use case that you had described to me earlier, which is ultimately right, if I'm not mistaken, the condense. condense the time it takes for your analyst to actually take this information and staff and create these orders.

[266.56s] Lane Glenn: Yeah, and it's it's it's not even analysts, you know, it's the nurses themselves that are creating this. Wait, these

[272.72s] Vinnie Vaswani: are actual nurses that should be giving care to patients.

[275.84s] Lane Glenn: Yeah, that's my point. I was getting the same thing, like it's taking away their time in these phase one trials, these patients, this is a last resort usually. Um, so there's not very many of them, but it they're extremely talented and strapped for time. And these trials, I'm sure as you look through the protocol, they're very complex, require a lot from the nurse, from the patient. Yeah, so the nurses are creating these. So that's where the request is coming from. Like, hey, Lane, we don't have enough time to create these for every study.

[309.56s] Vinnie Vaswani: Wow. So as a hospital, right? They shouldn't even be doing that. They should be tending to patients.

[314.52s] Lane Glenn: Yeah. Yeah.

[316.28s] Vinnie Vaswani: Oh my God. All right. Okay. That's

[318.6s] Lane Glenn: a good thing. He took the words right out of my mouth. I was getting ready to say, and no, it's not analysts, it's nurses. Um, but yeah. Where are we going?

[327.4s] Vinnie Vaswani: Okay. All right. Understood. So let me go ahead and share my screen. Um gotta walk you through what we've built here. Uh one second. Josh, anything you wanted to ask, by the way?

[338.68s] Josh Nkoy: Yeah, not too much. Um great to meet you. Uh Wayne. Just just wanted to get to know your use case. I feel like my job here is usually the way I like to view it is like Reducto has its jargon, it's text stuff. You have your jargon and your text up and kind of like melding that together in a way that makes sense. So um decided to do that.

[361.92s] Lane Glenn: Yeah, that's great. Nice to meet you.

[364.64s] Vinnie Vaswani: Okay. So we took this 172 page protocol, right? And it appears that of let's say these 170 to 171 pages, there's maybe like and correct me if I'm wrong, like 10% of it that's actually going into the order, if I'm not mistaken. Is that a fair percentage?

[384.88s] Lane Glenn: 10 to 20%. I mean, you know, there are things that that I I mean one, I just wanted to see what we could do, but then, you know, can we once we see output and we like it, you know, can we do some can we look for something extra, like contraindicated medications or prohibited medications? Huge for phase one. So it's not something I originally told you because I just want to see what we can do. Um, but I would say like if we include prohibited medications, inclusion, exclusion, and the schedule of events, I would say I would say it's probably less than 20%. Yes.

[422.44s] Vinnie Vaswani: Okay. Yeah. And I I could imagine that's you know ultimately what's taking the time from the nurses, right? Just review reviewing like every single page just to find this information. So the first thing that I mentioned in our previous call, like, you know, we're parsing the document, like we're just making sense of what is on the document. Like, is it a table, text, footers, right? And giving you kind of this output here. Right now, just throwing you all this information doesn't do anyone justice because ultimately all we're doing is taking what's on the content of this page and just showing you in a different format. And you can even see that this JSON. So what I did was I took that order, right? And if I'm not mistaken, the order you sent me is related to this very uh this particular protocol. Is that correct?

[468.08s] Lane Glenn: It is. It's a one cycle line.

[470.8s] Vinnie Vaswani: Okay, got it. So what I did was I was like, all right, let me just get a sense of like like what is on this order and how does this map back to this protocol? And I built this schema. And the schema is essentially um built for this particular

[487.64s] Lane Glenn: use case

[488.36s] Vinnie Vaswani: to pick up and uh extract the values you would need for that particular order. Right. So there's about like 200 and something fields, right? And enabling deep extract, which essentially allows you to reconfirm that the value is correct, will take this entire parsed output that I showed you

[507.8s] Lane Glenn: and

[508.12s] Vinnie Vaswani: deduct it from what it's actually needed, right? And this took a matter of a few minutes after parsing and extracting, because there's a lot of fields to sift through. But does this kind of give you an indication of like what exactly is happening and like the types of values you would need?

[524.64s] Lane Glenn: Yeah, I mean, you know, my technological um I'm gonna say expertise is not this. Um, you know, so I'm leaning on you to kind of tell me, explain to me exactly what, you know, I I know parsing and I know, you know, we're we're extracting certain things, but

[546.96s] Vinnie Vaswani: you

[547.12s] Lane Glenn: know, being an epic analyst and uh someone who like created her own software to pull not pull, but to use the information in these protocols to create a schedule of events in a system, that's where my technology lives.

[567.32s] Vinnie Vaswani: Right.

[568.12s] Lane Glenn: So I built a system that somebody could read this protocol and input value. So now I'm I'm taking it a step more. I want to instead of using my own system, I just want it to pull directly from the protocol instead of anybody having to go in and and manually enter something. So I think like I'm looking at this screen right here, right? Like ecog. Yeah, absolutely. Assess e cog performance 100%. So if you know if this produces something that looks remotely close to an order, I think we're on the right track.

[607.6s] Vinnie Vaswani: Yeah. So these are just values at the end. Sorry, Josh, did you want to chime in?

[612.16s] Josh Nkoy: No, I I I kind of just had a really small follow-up question of just like essentially trying to understand your question or understand your uh use case. But essentially you're just worried as well like downstream from these values, where where can I put this

[628.96s] Lane Glenn: kind of

[629.2s] Josh Nkoy: thing? Uh being able to replace that manual flow of like somebody

[633.52s] Vinnie Vaswani: would have to manually read the document

[636.32s] Josh Nkoy: and kind of like write down okay, a cog needs to be in the order

[639.92s] Vinnie Vaswani: form. And they'll

[641.28s] Lane Glenn: still read it. It's just they don't if if if I showed you the email that this came. came from, it's this protocol, the order that I sent you, plus 10 other different orders for the same protocol that are at that level of detail. So, Vinnie, I'm sure you can now that you you know you've seen what, and I'm sure Josh, you you've seen it too, but you've seen how detailed these orders are, multiply that one by 10, right? So we've got actually 12. You've got 12 different orders, all from the same protocol, all with that level of complexity. I'm trying to save my nurses time to create all those orders. It doesn't have to look exactly like that. Um, you know, nurses are nurses though, and they like things a certain way. certain way. Um, but the that's my ultimate, my ultimate goal is can I take can I take this protocol, which is very complex and create nursing kind of order sets.

[704.08s] Josh Nkoy: Got it. And and you're essentially creating all 12 of those orders as they're coming in from this singular protocol or mixed up.

[711.76s] Lane Glenn: Singular protocol, yes. And it,

[714.16s] Josh Nkoy: you know,

[714.56s] Lane Glenn: with

[714.8s] Josh Nkoy: for clinical

[715.6s] Lane Glenn: research,

[716s] Josh Nkoy: you know,

[716.32s] Lane Glenn: we get the protocol, we sign an MDA, you know, the site selects us, we start, you know, the the regulatory requirements. And then at some point prior to initiating enrollment, that's when we create all of these things. And usually it goes you know each protocol has its and then we're we're talking a very small team but each protocol has its a a primary nurse so it's their responsibility to create in this case it was Mike's responsibility to create all 12 order sets um or flow sheets however you want to think of it but that they call them orders I think of them as flow sheets um but yeah I I mean we we get this massive stack of documents and the nurses are trying to make sense of it all and so I'm just saying I want to look at just this one document forget about the pharmacy manual forget about the lab manual can we just pull what's needed when into a format and you know, look at all those funny footnotes, because Vinnie, I'm sure if you looked at this, a lot of the important details are in the footnotes, not the tapes.

[784.32s] Josh Nkoy: Yes,

[784.88s] Lane Glenn: absolutely. And so, I mean, that's where that's what I'm trying to do. I I'm trying to say bend time, but also be accurate because this is such a sensitive patient population and this really is their last resort. I don't want to mess anything up. Um, so you know.

[802.24s] Josh Nkoy: I know this this takes a lot of time currently as well. I I think the only other thing that I want to dig into is like the the when aspect, the temporality of of things of just like when particular protocols are coming in, when we're making these order forms. we're like trying to, for example, um if you get ever get an email with just order forms, do we have to like go back and search for the like match to a specific protocol that we know we got before or is there like ideal to get a protocol?

[836.36s] Lane Glenn: So the order of operations is we'd get the protocol from a sponsor like Pfizer, right? We get the protocol and all that regulatory finance, budget, coverage analysis, all that happens. And once we're officially selected as a site, we create using Pfizer's protocol our own order. So it would never go the opposite where we're we have orders and we got to find the protocol. It'll always be the case that somebody has given the protocol, a sponsor or CRO, given us the protocol, and we create all of these nursing orders. As far as time though, it takes a while for phase one studies to start up. So we do have a little bit of time to create these detailed nurses. However, phase one trials, because the providers are continuously, constantly making changes as patients react to this new drug, amendments kill us. So we'll have an amendment that says, okay, cycle one day 14, we're gonna add a CBC. And all of a sudden, those nursing orders that were manually created, now they've got to go back and change cycle one day. day fourteen. So amendments for phase one trials are killer. Also why I wanted to look into this because if we do have some sort of tool like this, you know, Mike's not going to have to go back and redo cycle one day 14, which is what's happening now.

[921.96s] Josh Nkoy: Got it. Got it. Um

[923.64s] Lane Glenn: that helps at all.

[925.16s] Josh Nkoy: Those amendments are basically coming on the fly of just like when we look at the order form, um we're just essentially doing all of that localized edition first. It's not like we're making a whole new order form.

[939s] Lane Glenn: No, we just we don't make a whole new one. We take the existing one we make the change but what happens for us and I'm kind of leaving off the the second most important piece is all of these have to be validated. So the amendment might be approved and patients might need a different dose, but before that's nothing's gonna happen before um nothing's gonna happen before that order set is validated by the provider. So we in our current circumstance we get an amendment, we make the manual change, only you know two days later we get the provider. If we could just knock out that manual step, provider gets it more quickly, provider gets it in a consistent fashion, right? Nurses aren't, they all like to make their own order sets. Nope, we're gonna do it in this this way. Um so I really think this could be very powerful. But you know, it certainly depends on, you know, you guys as well. But that's what I'm looking for.

[999.24s] Vinnie Vaswani: Of course. And what does it mean if the provider is getting it faster? Um, like what does that actually entail? Like, what's the general impact of getting, you know, the order faster than the

[1011.08s] Lane Glenn: yeah? Yeah. So right now, Mike gets an email from Pfizer saying, hey, we're adding the CBC to cycle one day 14. Mike pulls that paper order and manually changes it and then schedules time with Dr. Gua, who has to provide a signature. Like, yes, this looks good, right? Because they're essentially, you know, on death row here. They're the again, this is their last chance. We want to make sure we're, you know, really clean, accurate orders. So what takes the longest amount of time isn't tracking Dr. Gua down. That's difficult, but it's it's the time between when we get the amendment and when we can get Dr. Gua because there's that intermediary place where Mike has to manually make updates. If he didn't have to manually make updates, we could go from we get amendment, reducto does its thing, we get to Dr. Gua. And what that means is the patient, you get the better treatment, you get the higher dose because you know it all relates back. to

[1078.28s] Vinnie Vaswani: and the amendments are made by the pharmaceutical companies, correct?

[1081.8s] Lane Glenn: Yep. The sponsor. Yep.

[1083.48s] Vinnie Vaswani: Understood. So Josh, just thinking out loud here, right? Like, I would imagine this scenario where there's a workflow, right? The order the protocols come in, it gets filled out, but if there is an amendment which would be picked up by reductive workflows, that amendment is reflected automatically back into I guess the existing order form and the changes get made without a node. Am I mistaken here?

[1109.56s] Josh Nkoy: That's that's essentially what I'm saying, where we have like we have like initial like protocols, protocol amendments, and then we have like the uh the actual order forms all kind of working at tandem where protocols will spawn a whole bunch of order forms and then eventually down the line as we get amendments in we're adding uh particular things to the running order form that we have

[1136.16s] Lane Glenn: right you got you nailed it that's exactly right

[1139.6s] Josh Nkoy: got

[1140.16s] Vinnie Vaswani: okay got it so let me kind of show you an example again this is more like a V1 based on

[1146.56s] Lane Glenn: yeah

[1146.8s] Vinnie Vaswani: yeah what you sent me but this

[1148.72s] Lane Glenn: I don't know how often you guys work on like research stuff so uh

[1152.88s] Vinnie Vaswani: we work on a lot of unique cases. Yeah

[1155.04s] Lane Glenn: so as I was name I say this is this is unique.

[1158.64s] Vinnie Vaswani: This is unique but there's lives at stake so I really don't want to screw this up.

[1163s] Lane Glenn: Me neither. I don't want to propose. And you know, in in all transparency, let's say this is great. It's still gonna come down to me presenting this um from an IT perspective and then a dollar amount, right? Like it's gonna come down to finance eventually. Um, but I want to give Mike a chance to say, yeah, this looks great so that I have a better case going to IT leadership and our CIO saying, hmm, let's maybe consider paying for whatever. Um and you know, I have a stronger case if I have the phase one unit behind me saying this is exactly what we want.

[1203.64s] Vinnie Vaswani: Reference, who is Mike?

[1206s] Lane Glenn: use Mike because he he's the one who made the request. So Mike Cataffo is our the research nurse. The the example I gave you was created by Mike. So there's three nurses, I believe, on the phase one unit, maybe four. Mike is one of the the primary nurses on the on the phase one floor.

[1223.52s] Vinnie Vaswani: Mike is bearing the pain of this.

[1225.68s] Lane Glenn: Yes, he is. So what you saw is his output.

[1229.68s] Josh Nkoy: Got

[1230.24s] Vinnie Vaswani: it. So uh I took the document you gave me, the protocol, which is the same one that you send over by email. Um, and what's happening here? Sorry, the internet's a bit slow on my end, is essentially like don't worry about so much like these individual nodes, but it's ingesting the document. And then in the world of amendments, right? I could probably be able to classify that it's an amendment. But what is the actual protocol? Routing it. And then it's going to extract again what I had looked at on that order form, the key values that would be needed. That's but Mike is manually inputting it, checking the extract in, excuse me, extraction. And then I reverse engineer that order form. I know there's templatized. So just again, just bear with me. This is like a V1 version here. But essentially, like what would be the output is right, reconciling it by each protocol and each individual document. It would give you like individual citations across. like the entire um document set here but more importantly right for Mike's use case like you can actually have a pre-filled position order template. So I made one up based on kind of what you sent and reverse engineered it. But this is taking all the values out automatically, extracting the values and then actually writing it out on a document like this. So this is of course I'm gonna get a condense the time it takes Mike and the rest of the research team from several hours down to a few minutes. Right.

[1326.24s] Lane Glenn: Yep. Does

[1327.36s] Vinnie Vaswani: this kind of give you an indication or like an illustration of what this might look like for you guys?

[1331.84s] Lane Glenn: Yeah if you're if we're not thinking four minutes yeah yet, this is the information and kind of reading here. Cycle on day one, physical exam, eCOG. Um do you have the drugs somewhere? Yeah. Uh first dose.

[1350.28s] Vinnie Vaswani: Sorry, the formatting's not the best with the limited time I've had, but uh No.

[1354.6s] Lane Glenn: I gave it to you like, you know, twelve hours ago. Wait earlier or later than that. Um I wanted to see the did it pick up the drug name.

[1365.56s] Vinnie Vaswani: The drug name.

[1367s] Lane Glenn: Umab. Uh this one is um BGC0979. it's phase one, it doesn't have a name. Um yeah, so you got it in the title. Okay. Um and we can we can work on that. But I just this first page, people are driving me crazy. So I gotta take my watch off because it buzzes every time somebody messages me. Um single leave EKG after first study. Okay, AEs, report all SAEs, all right, QT.

[1408.96s] Josh Nkoy: Yeah.

[1409.76s] Lane Glenn: Um SAE's, CRF, grade two. So those are SAEs. Um concomitant therapies necessary for consistency. with local students here. Okay. All right, let's scroll down just a little bit. Umor assessment, CRPC tumor imaging. Yeah, you're pulling all of the right data. Yeah. You're you're pulling all of it. You got Resist right there, I see, which is really important. You I see words like baseline, you know, day one. You're pulling it all. It's just, I think, a matter of formatting.

[1452.12s] Vinnie Vaswani: The formatting, and then there's one element that what's missing. It's likely we need to be able to trigger that an amendment was added. And that would, you know, of course, like retroactively change the. this order form, but that's easy to do.

[1466.96s] Lane Glenn: And you know, the one thing that it it baffles me, like it is amazing to me. That's just for one visit, right? So there are 12 of those that would have to be created from that protocol. So there would need to the platform would need to be able to pull out cycle one day one, cycle one day 14, cycle two day one. And sometimes we skip day 14 and we'll have a cycle two day 28. Um, so you know, I think using this order as an example, you you've got all the right information formatting aside, because you know there's nurses, again, they're gonna be really picky about formatting. I see all the right information that you have. I see all the information that you have is accurate.

[1516.76s] Vinnie Vaswani: Perfect. And like imagine, like now there's different protocol numbers, right? You can group them by different protocol numbers. And that's easy for let's say Mike and team to go back and say, all right, there's BG, BG C09979 and like 9780, et cetera, et cetera. And you'd have a whole spreadsheet of all these orders

[1536.04s] Lane Glenn: that

[1536.2s] Vinnie Vaswani: are actively being edited as amendments come in. But the the the whole, you know, kind of outcome here is that we're removing this, the process off the plates of nurses so they can go back to and that. Dr. What was it? Uh Yuan his name was?

[1552.88s] Lane Glenn: Gua. It's funny.

[1554.24s] Vinnie Vaswani: Gua, Dr. Gua would be able to treat the patients who are obviously on a time crunch.

[1560.56s] Lane Glenn: Yeah.

[1561.12s] Vinnie Vaswani: Um I have a cough that doesn't want to go away, Glenn. Uh so bear with me here. But um yeah, uh thoughts and I guess how does it kind of compare with how you're doing things today?

[1571.6s] Lane Glenn: I mean it's a complete 180 on how we're doing things today, right now. Um, and oddly enough, Mike sent me an email yesterday saying, Hey, just I know this is probably pie in the sky, but can you do anything? And I was like, Well, I didn't want to give him too much. I was like, I'm looking at some stuff. Um today, they I mean me see if I can see how

[1595.08s] Vinnie Vaswani: here's what I would recommend. It sounds like Mike is intimately aware of like the challenges and exactly what would need to be on the order form. So despite, you know, making an attempt at this workflow, because there's other nodes here that, for example, as an agent node, just you know, validating the outputs of the extracted values and how it was filled out. Um, and I don't want to, you know, bore you with all these technical details. But what I do wanna, I would love to actually get on a call with Mike and just see like, all right, Mike, imagine a perfect scenario. Let's just whiteboard this out and then reverse engineer that and come back and say, Mike, this is exactly what you're looking for

[1635.48s] Lane Glenn: based.

[1636.24s] Vinnie Vaswani: on um the or how you want the order forms to look like in conjunction with you know amendments that need to be made

[1643.68s] Lane Glenn: i think we're fine to do that i think i want to finesse it a little bit mike is a great guy mike is an excellent nurse and he's gonna give you what you want really that honest feedback but I don't want him to come in and see it and immediately write it off because it doesn't look like what he wants it to look like. So I think getting on a call with him is is perfectly fine. But I do want to finesse what we show him just a little bit. So that again you don't show your screen and Mike's like what the hell am I doing here? You know?

[1677.44s] Vinnie Vaswani: Right. Okay So what would be the best approach uh in your opinion, Lane?

[1683.56s] Lane Glenn: I don't know formatting wise, like if you have any ideas. I was looking for how many phase one trials we have. We have to do that.

[1690.68s] Vinnie Vaswani: Do you actually have a blank template of that order form by any chance?

[1695.4s] Lane Glenn: I can get one sent to you.

[1697.08s] Vinnie Vaswani: If you can give me that, that would make this 10 times easier from a formatting perspective. And then then Josh and I would need to work on like, all right, are there values missing? If so, then that's really easy to just add that into schema.

[1711.88s] Lane Glenn: Yeah. Um

[1713.32s] Vinnie Vaswani: and Josh, am I missing anything here, by the way?

[1716.04s] Josh Nkoy: Um yeah, no, not not really. I think um we would just need uh I think the the only things we would need. need are what the original protocol looks like what we have. Um just a blank template for an order form. And then uh if we can get as well, like what an amendment looks like as well. Yes. I I think or like a a a couple of them as well, just so that we can kind of uh work with our team as well. I mean, a good thing about our uh Atlas product product that uh Vinnie just showed you is like we're we're entering like a very big design build uh phase with it, uh with all of uh the people that we're designing it with. So um you get extra support, you don't just get me to get like product people and engineers and stuff from our end to the helping focus out so um uh they'll get to know your use case and understand your documents like we do as well

[1773.56s] Lane Glenn: okay um so sorry i had like our i don't know how much you know about epic but um epic is obviously our em r and i'm our lead research

[1785.64s] Josh Nkoy: got it

[1786.2s] Lane Glenn: right analyst and for some reason they have condensed our timeline to go live and we start training on monday but our testing's not done and i'm like guys how can you train on an untested product but so if you're hearing tweets we have about a million of them like ling ling ling ling um So amendment blank protocol template. And then, you know, the other thing, and I know you guys, you know, right? I I work with lots of vendors as the liaison. You know, I sit between, I met with a nurse director today. I sit between the user and what they want, right? So I'm the liaison that says, okay, let me break it down for you from an IT perspective. Let me present it to IT. You know, so Mike came to me saying, I want this thing. It might be a pie in the sky. What I also don't want to happen is the reverse. You guys show this. this great product, and then it'd be something that IT the cost is going to be cost prohibitive, right? Like IT leadership, C suite leadership is going to be like laugh at me. Um

[1863.48s] Vinnie Vaswani: yeah. Um regarding that, quick question, right? Um it sounds like, of course, like patient lives are at stake, but is it fair to assume that the sooner treatment happens, like the more money the hospital is making, and there's a delay.

[1882.36s] Lane Glenn: One probably not.

[1883.96s] Vinnie Vaswani: Okay.

[1884.92s] Lane Glenn: Uh we'd I mean, maybe um, yeah,

[1887.56s] Vinnie Vaswani: sorry to be so like blunt here, I guess. That's

[1890.36s] Lane Glenn: no. Um I mean, here's where they make more money. The more patients you enroll, the more money you get. So when you do a budget for a clinical trial, it's a per patient budget. So Pfizer's gonna pay us $8,372 for every patient that gets to month six, right? Because we don't know if the patient's gonna survive. Um, so if we bring in more patients, we get paid $8,372 for every patient that makes it that far. Um, doing something like this would free up time. The kind of explaining doing this would free up Mike's time so Mike could go recruit patients, right? So we have a a lot of recruitment tools in Epic. So he can say, hmm, you look like a good kindlet. Let me reach out to you.

[1943.32s] Vinnie Vaswani: Mike is also responsible for recruiting patients as a result.

[1946.76s] Lane Glenn: So on the phase one unit and on uh for HMH on the oncology side, adult oncology side, our nurses are our study coordinators. And study coordinators, if you're not familiar with the term, that's boots on the ground running the trial. So the providers in the background, signing orders, doing whatever he or she does, but the coordinator is the one seeing the patient, consenting the patient. On the oncology side at HMH, the nurses are the coordinators. So yeah, they do do recruitment. Might not might might Mike might not do a ton. Um, but with these new tools coming, the phase one unit is really kind of like banging at the door. We we want these things, and I would love to see them succeed. It's a new unit. It's you know, the the chair of that unit is I mean gung-ho. So I think if we come up it and I always tell my requesters, like we need to paint a pretty picture, right? So the three of us understand

[2013.44s] Josh Nkoy: at

[2013.68s] Lane Glenn: the end of the day, it is what it is. But if I can paint a pretty picture for our CIO, it becomes very different. So yeah, I I I think it is a patient, you know, safety issue when we start. I mean, it's also a patient safety issue if Mike has to generate all these on our his own, right? There's his data entry error. So it exists on both sides, but I try to think of all the things that are gonna make this appealing to the Dr. Gua's and our directors and our chairs and you know our CIO. Um every request, just so you have an idea of what I would do. Let's say we get to the point we're okay with the price and we say, Yeah, we want to pursue this, we have an IT governance process. And that is you start with IT review. And I work with an intake analyst and we put together a nice slide. We go to IT review and IT says yes or no right then and there. And if they say yes, we have six advisory councils clinical, AI, business, um, research, and two more infrastructure, I can't remember. But we go down the list for every single project, clinical, they say yes or no, AI, yes or no, research, yes or no. And so one project like this probably, if we get to that point, would go to probably clinical AI and research. And they have to be approved to each one of those advisory councils.

[2107.92s] Vinnie Vaswani: And

[2108.16s] Lane Glenn: then the last step is enterprise steering. It's just I don't go to that. I'm not allowed to go to that. But our VP of Health Apps goes after she meets with me and she presents it. And it's a final like rubber stamp of approval. So, you know, it's a pretty detailed process, which is why I want to make sure

[2129.64s] Vinnie Vaswani: a lot of consent is building. So before we even proceed on this journey, we have to make sure everything is buttoned up, I's are dotted, T's are crossed in such a way that you, Mike, and the rest of the team look excellent. Yeah, we could help you with that. That's that's something Josh and I do regularly. Uh so before we even get to that point, I want to also just make sure the workflow looks excellent for Mike and get a sense of what Mike. Mike wants to do because this is very malleable, right? Part of today's call just to showcase like it is possible based on the limited time and information we had. And we can take this V1 and make it, you know, production ready. We just need the inputs and just some sort of like the engagement from you and Mike and getting to a point would that look like.

[2172s] Josh Nkoy: Yeah.

[2172.32s] Vinnie Vaswani: Um, and then from a budget perspective, um I can come in with a general preliminary price, but I would need to just understand like the number of like orders you're trying to generate and how and how does that correlate to like the number of like I guess protocols you're receiving or pages. I know it's kind of a

[2190.88s] Lane Glenn: you

[2190.96s] Vinnie Vaswani: know,

[2191.2s] Lane Glenn: a

[2191.36s] Vinnie Vaswani: loaded question.

[2192.24s] Lane Glenn: I can get that. I can get our number of trials. our average number of orders per trial, and I can tell you, you know, that each each phase one trial is gonna be, I would say at least a hundred and twenty, hundred and thirty page document. Just because it's so complex.

[2211.64s] Vinnie Vaswani: Trials equal orders, and then that equals like the number of pages based on the protocol, correct?

[2219.56s] Lane Glenn: Yeah, there's your your umbrella is your trial, then orders are all, you know, everything under that umbrella, and the pages are how many umbrellas do we have? Um so one trial, let's say 120 pages creates 15 orders. Um bye Josh. 15 orders like paper orders. So I can get you those numbers. Um then I'm gonna get you a blank template. But yeah, if you can come back and I never hold people to these things, right? I always make it known to IT this is the very preliminary proposal.

[2258.56s] Vinnie Vaswani: We

[2258.88s] Lane Glenn: don't move forward with contracting or final quote until IT has said yes. We don't want to waste your time, you know. So if you can get some idea, you know, that I think would be helpful. And then you know maybe after I send you the blank template, if you want to look at it, maybe you and I can meet one more time. time and kind of massage what we saw just now into something that Mike is gonna be more open to.

[2289.96s] Vinnie Vaswani: Okay, let's do that. Um and like I just want to match your level of urgency and the team's level of urgency. Is this something is like imagine like 60 days from now, this problem isn't solved. Is that is like what would happen? Is that

[2304.68s] Lane Glenn: Mike is thinking that he's like, if I can get it, that's great. So he's not it's we're not under any time constraint here. I will say the fiscal year will start at the end of the year, right? We'll have the new fiscal year. So sometimes we like to try to budget these things in. So that's something to consider. from a patient safety workflow, there's a time constraint.

[2327.6s] Vinnie Vaswani: So from a timing perspective, we wanted to get this in for the following year's budget. Um, when do those budget discussions stop happening? Is it end of November, October?

[2338.08s] Lane Glenn: No, sorry, looking at my paper calendar. So every month has IT review governance. Um so the the last the I I would say the budget's probably going in fairly soon. Um yeah, because I just met with somebody today. Um I

[2358.64s] Vinnie Vaswani: just noticed his meeting's gonna end in a minute. I I don't know why I'm not a part of this enterprise plan on Zoom. I'm gonna fix that. Sorry. So if we cut off, I apologize.

[2367.08s] Lane Glenn: Yeah no no no um I can get I'll get that to you as well when when the cutoff.

[2374.36s] Vinnie Vaswani: Cool. So yeah I'll I guess you want to reconnect sometime next week like Wednesday or Thursday.

[2379.24s] Lane Glenn: That's

[2379.72s] Vinnie Vaswani: all right cool. Uh how does the same time on Wednesday look for you?

[2384.68s] Lane Glenn: Um Wednesday the 23rd I have uh Wednesday the 23rd is not great because I have a procedure being done.

[2395s] Vinnie Vaswani: You want to do Thursday at 2 p.m ET?

[2399.24s] Lane Glenn: Yeah.

