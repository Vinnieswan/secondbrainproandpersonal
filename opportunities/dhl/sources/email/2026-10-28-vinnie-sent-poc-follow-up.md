# DHL POC follow-up — sent October 28, 2026

Provider: Gmail. Message ID: 1a183b383bf9f02d. Thread ID: 1a15c37047e0305b.

Event time: 2026-10-28T18:09:01.000Z (2:09:01 PM America/New_York). Retrieved: 2026-10-29T16:00:00Z.

Source: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a183b383bf9f02d

Coverage: Full returned text/plain and text/html bodies, including quoted historical email chain; access password redacted. Inline image attachment metadata only; media not fetched. SENT label and message timestamp verify sending, not delivery or customer agreement.

Date: Wed, 28 Oct 2026 14:09:01 -0400
Message-ID: <CALt5QprsA8UQw2xqowrrhkTGXmNPTNZ1-BvF04AagHezvMh4JQ@mail.gmail.com>
Subject: Re: DHL / Reducto — POC scope and next steps
From: Vinnie Vaswani <vinnie@reducto.ai>
To: "Filipe Franco (DHL Supply Chain)" <filipe.franco@dhl.com>
Cc: "Alexandre Toshio (DHL Supply Chain)" <Alexandre.Toshio@dhl.com>, Ryan Clymer <ryan.clymer@reducto.ai>

## Full returned plain-text body (credential redacted)

Hey Filipe,

Thanks for sending the files and clarifying the POD requirements. We’ve
created the initial parsing pipelines, and the table results look promising.

Next Steps:

   - *Filipe:* Confirm the required fields and expected WMS output for the
   warehouse delivery notes/invoices, and share estimated monthly volumes and
   typical page counts for both use cases.
   - *Vinnie and Ryan:* Configure and test the POD workflow to split at
   separator pages and extract the barcode ID from the first page of each
   packet.
   - *Vinnie and Ryan:* Validate the warehouse tables against the
   requirements, fine-tune the schemas if needed, and share sample outputs and
   pricing for both use cases.
   - *Filipe, Vinnie and Ryan:* Review the results with the relevant
   operations owners, agree accuracy, completeness and processing-time
   criteria, and confirm how the outputs will pass into DHL’s automation.


For our next session, I suggest we review the results, agree success
criteria and how to handle incomplete outputs, and walk through pricing for
both use cases. Approximate monthly document/page volumes and typical pages
per delivery would help us prepare a meaningful cost comparison for the
business.

Could you share the warehouse requirements by Friday, October 30? Would
Friday or early next week work for a results review with you and Alexandre?

Best,

Vinnie


On Tue, Oct 27, 2026 at 12:55 PM Filipe Franco (DHL Supply Chain) <
filipe.franco@dhl.com> wrote:

> Hi Vinnie,
>
>
>
> As discussed, please find attached the documents we shared in the call.
>
> I will get you the missing pieces as soon as possible.
>
>
>
> Many thanks,
>
> Filipe Macias Franco
>
> *Continuous Improvement and Innovation Lead*
>
> <https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
>
> *Upcoming events:*
>
> *Upcoming vacation:*
>
>
>
> *From:* Vinnie Vaswani <vinnie@reducto.ai>
> *Sent:* Thursday, 22. October 2026 8:00 PM
> *To:* Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com>
> *Cc:* Alexandre Toshio (DHL Supply Chain) <Alexandre.Toshio@dhl.com>;
> Kristin Szekat (DHL Supply Chain) <Kristin.Szekat@dhl.com>; Ryan Clymer <
> ryan.clymer@reducto.ai>; Adit Abraham <adit@reducto.ai>
> *Subject:* Re: DHL / Reducto — POC scope and next steps
>
>
>
> Hi Filipe,
>
> Please see the attached POC agreement you sent over. My legal team
> suggested a few minor changes. Below is their feedback:
>
>
> *We’ve kept the changes light so we can get the POC moving. DHL still owns
> its POC-specific deliverables. We just clarified that Reducto’s core
> platform and any improvements to it stay with us. We kept our IP indemnity
> for third-party claims against DHL, but added carve-outs for issues caused
> by DHL’s own data or by changes we don’t control. Since this is a no-fee
> POC, we made the higher liability cap mutual at EUR 30,000. We also made
> the termination right mutual on the same 7 business days’ notice. We added
> DHL’s sign-off on our subprocessors at trust.reducto.ai
> <http://trust.reducto.ai>, and we stay fully responsible for them. If the
> POC goes well and we sign a production agreement, that agreement replaces
> these terms so we’re not juggling two contracts. Finally, we suggested
> Delaware law to match our NDA.*
>
>
>
> Let me know if you or your legal team have any further questions. Thank
> you!
>
>
>
> -Vinnie
>
>
>
> On Thu, Oct 22, 2026 at 3:56 AM Filipe Franco (DHL Supply Chain) <
> filipe.franco@dhl.com> wrote:
>
> Thank you. That is helpful.
>
>
>
> Many thanks,
>
> Filipe Macias Franco
>
> *Continuous Improvement and Innovation Lead*
>
> <https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
>
> *Upcoming events:*
>
> *Upcoming vacation:*
>
>
>
> *From:* Vinnie Vaswani <vinnie@reducto.ai>
> *Sent:* Thursday, 22. October 2026 3:16 AM
> *To:* Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com>
> *Cc:* Alexandre Toshio (DHL Supply Chain) <Alexandre.Toshio@dhl.com>;
> Kristin Szekat (DHL Supply Chain) <Kristin.Szekat@dhl.com>; Ryan Clymer <
> ryan.clymer@reducto.ai>; Adit Abraham <adit@reducto.ai>
> *Subject:* Re: DHL / Reducto — POC scope and next steps
>
>
>
> Hi Filipe,
>
>
>
> Thanks for confirming. Proof of delivery and delivery notes (invoices) are
> the two use cases we'll focus on, and thanks for getting the requests
> started on your side.
>
>
>
> On access: the page was first set up behind our standard Reducto login,
> which is built for our product, Reducto Studio. That's why you were asked
> to register and then landed in Studio. We've now given the demo landing
> page its own simple sign-in. Anyone with a @dhl.com email address can
> open it with the access password below, with no registration or Reducto
> account needed. Feel free to share it with your colleagues.
>
> 1.      Go to https://apps.reducto.ai/external/dhl-supply-chain-pod/
>
> 2.      Enter your DHL email address
>
> 3.      Enter the access password: [REDACTED_ACCESS_SECRET]
>
> What you'll see is Reducto working on real truck delivery paperwork, the
> kind a driver hands over at an inbound dock:
>
> ·         As you scroll, Reducto reads a carrier's freight bill value by
> value, including handwritten case counts and the driver's notes. Each value
> points to exactly where it came from on the scan.
>
> ·         You can flip through every page and see everything Reducto
> pulled from it. Every value has its box on the document, and one click
> switches the view to the raw JSON your systems would receive.
>
> ·         It checks that case counts match across the invoice, bill of
> lading and freight bill. It sends anything doubtful to a person, like a
> line the driver left blank.
>
> ·         In a mixed 19-page stack of invoices, delivery worksheets and
> bills of lading, Reducto sorts out each document and extracts its values
> page by page.
>
>
> Let me know if you run into any trouble logging in. I am excited to be
> working on this project with you.
>
>
>
> Best,
> Vinnie
>
>
>
> On Wed, Oct 21, 2026 at 5:28 PM Filipe Franco (DHL Supply Chain) <
> filipe.franco@dhl.com> wrote:
>
> Hi Vinnie,
>
>
>
> Thank you for sharing.
>
> Your understanding is correct. Proof of delivery and Delivery notes
> (invoices).
>
> They should address the 2 use cases we have discussed.
>
>
>
> I have already initiated the requests, as you might have noticed from my
> other email.
>
>
>
> By the POD Walkthrough page. I see it has requested me to register first.
> Do users need to be pre-registered to the organization or anyone with the
> domain would be able to access it right now?
>
> Because on the first login I was actually routed for the modeler, which I
> would like to avoid.
>
>
>
> Many thanks,
>
> Filipe Macias Franco
>
> *Continuous Improvement and Innovation Lead*
>
> <https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
>
> *Upcoming events:*
>
> *Upcoming vacation:*
>
>
>
> *From:* Vinnie Vaswani <vinnie@reducto.ai>
> *Sent:* Wednesday, 21. October 2026 6:25 AM
> *To:* Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com>
> *Cc:* Alexandre Toshio (DHL Supply Chain) <Alexandre.Toshio@dhl.com>;
> Kristin Szekat (DHL Supply Chain) <Kristin.Szekat@dhl.com>; Ryan Clymer <
> ryan.clymer@reducto.ai>; Adit Abraham <adit@reducto.ai>
> *Subject:* DHL / Reducto — POC scope and next steps
>
>
>
> Hi Filipe and Kristin,
>
> Thanks for the discussion and elaborating more on the proof of delivery
> use case.
>
> My understanding is that we need to focus on the following:
>
>    - We’ll start with POD splitting and extraction.
>    - You’d like to assess the quality and completeness of the results,
>    how uncertain or incomplete outputs can be flagged for review,
>    - The overall cost per POD transaction
>
> Please let me know if I captured everything correctly. Once we have
> representative samples and expected outputs, we can agree on specific
> acceptance criteria.
>
> I’ve completed the security questionnaire (see attached), while the trial
> agreement is still pending review by our legal team.
>
> Alexandre, here’s our documentation <https://docs.reducto.ai/overview> to
> help you get familiar with the platform ahead of our working session.
>
> I also put together a POD walkthrough
> <https://apps.reducto.ai/external/dhl-supply-chain-pod/> you can share
> internally to help colleagues identify and provide representative sample
> documents. It uses public delivery paperwork, to show actual Reducto
> extraction results, document splitting, source-linked values and review
> checks. The schemas, outputs and source documents are downloadable.
> Colleagues only need to sign in with their email address to access it.
>
> In parallel, you’ll work on gathering samples across regions and
> clarifying the legal requirements for the scope and document types.
>
> I’ve sent an invite for Tuesday, October 27 at 11 AM ET, with Ryan leading
> the working session from our side.
>
> Best,
> Vinnie
>
>
>
>
> --
>
>
>
> *R*
>
> *Vinnie Vaswani*
>
> *GTM-Enterprise Account Executive*
>
> vinnie@reducto.ai | 201.290.9680 <(201)%20290-9680>
>
> *reducto.ai <http://reducto.ai/>*
>
>
>
>
>
>
> --
>
>
>
> *R*
>
> *Vinnie Vaswani*
>
> *GTM-Enterprise Account Executive*
>
> vinnie@reducto.ai | 201.290.9680 <(201)%20290-9680>
>
> *reducto.ai <http://reducto.ai/>*
>
>
>


--

R
Vinnie Vaswani
GTM-Enterprise Account Executive
vinnie@reducto.ai | 201.290.9680 <(201)%20290-9680>
*reducto.ai <http://reducto.ai/>*

