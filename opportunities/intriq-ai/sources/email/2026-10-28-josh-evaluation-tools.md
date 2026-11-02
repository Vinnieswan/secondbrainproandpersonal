# 2026-10-28-josh-evaluation-tools

Provider: Gmail

Source: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a184291c671e70a

Retrieved: 2026-11-02T16:30:16.107Z

Coverage: Complete newly authored plain-text message and signature; duplicated quoted earlier email history and inline signature images omitted.

To: Jess Liew <jess@intriq.ai>
Cc: Vinnie Vaswani <vinnie@reducto.ai>, Jeremias Romero <jeremias@intriq.ai>, Shynggys Menglibay <Shynggys@intriq.ai>, Dana Echazu <dana@intriq.ai>
Date: Wed, 28 Oct 2026 20:17:11 +0000
From: Josh Nkoy <josh@reducto.ai>
Subject: Re: Your receipt from Reducto, Inc. #2982-5522

Hi Jess,

I'm sorry for the time and frustration this evaluation has cost you, Dana and Jeremias. I know your team has put a lot into it, and I want to be clear about how we got here.

You'll notice I'm replying rather than Vinnie. Your concerns about accuracy and hard-coded settings are about the technical work I led, so I'd rather answer them myself than have them relayed. Vinnie is still your contact for anything account-related, and I'll keep this thread to the technical side.

The settings we tuned matched the documents and grading criteria we had, but not your full production environment. Two examples: your grader expects business-purpose tags like Transfer and Debt-related, and it requires source references on every summary line. Neither was in the schema we were working from. That's where the 18 yellows and 1 red on the Escalade set came from. The same goes for layouts. We could only optimize against the samples we received, not the full range of statements your clients send.

On our Oct 8 call, Jeremias and I agreed the last step was to align on exactly that. Intriq would send a varied set of your hardest layouts and the field definitions from your accountant, and we would generalize the configuration against them. I understand things got busy on your end, but we never received those inputs, so we couldn't confirm the improvements would hold across your production volume.

The changes were never meant to be hard-coded. Where a setting looked tied to particular files, that was because we could only see a small slice of your production data. Our goal has always been a configuration built on clear definitions for each field that works on statements it hasn't seen. I'm sorry it broke things when you tested it in your product. That's exactly the kind of failure the holdout testing we discussed was meant to catch before anything reached you.

If it's useful, I'd like to give your team access to the same evaluation tooling we used internally (our Studio MCP's schema optimization and evaluation tools). You can run it on your own production documents with your grader's criteria, compare results against your ground truth, and verify accuracy and consistency directly rather than relying on our samples. I'll send setup details, and I'm happy to walk through it with Dana and Jeremias, as well as the larger team for transparency.

Again, I apologize for the inconvenience, and I appreciate the effort your team has put into this.

All the best,

Josh

Sent via Superhuman ( https://superhuman.com/refer/j6ygyeoj?utm_medium=signature&utm_source=product )

