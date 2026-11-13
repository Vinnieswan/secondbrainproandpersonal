# 2026-11-06-ryan-pod-updates

Provider: Gmail. Message: 1a1b2052d06d649f. Retrieved November 13, 2026.

Full returned text/plain and text/html bodies including quoted history; attachments not fetched. Transport and authentication headers omitted. Temporary access URLs and recognized passwords redacted.

https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a1b2052d06d649f

From: Ryan Clymer <ryan.clymer@reducto.ai>
Date: Fri, 6 Nov 2026 13:00:31 -0500
Subject: Re: DHL / Reducto — POC scope and next steps
To: "Filipe Franco (DHL Supply Chain)" <filipe.franco@dhl.com>
Cc: Vinnie Vaswani <vinnie@reducto.ai>, "Alexandre Toshio (DHL Supply Chain)" <Alexandre.Toshio@dhl.com>

Hi Filipe,

Thank you, and great to hear the regional team was impressed. Thanks also
for the quick answers. We’ve updated the results page with them:

https://apps.reducto.ai/external/dhl-poc-results/

   - *Same barcode in two places (2352_001_Antonella.pdf, pages 18–22 and
   32–36):* now kept as separate PODs, as Ops agreed. The setup handles
   this itself.
   - *POD Scan Example, pages 10–15:* split into 00096543 and 00098764, as
   you confirmed.
   - *Page 7 filed in the wrong pack:* yes, this is possible. The page is
   grouped with its delivery (page 9) and flagged for the responsible person
   to confirm. Each POD also carries a review flag when a barcode check
   disagrees with the printed number or no ID is found.
   - *Different customers in the same scan:* good catch. We can identify
   the customer on each POD and flag any POD that mixes them. There’s a short
   question about how you’d like this handled on the page.

Alexandre and I met today. He now has a new Downloads tab with the POD and
delivery-note schemas and the details for calling the API, including the EU
endpoint (https://eu.platform.reducto.ai). For our next session, I’ll mock
up a workflow on your documents that brings extraction, review flags and
exception handling into one place. We’ll get that session scheduled early
next week.

Happy to create more temporary links whenever you’d like to share the
updated page more widely in the business.
Best,
Ryan

On Fri, Nov 6, 2026 at 4:32 AM Filipe Franco (DHL Supply Chain) <
filipe.franco@dhl.com> wrote:

> Hi Ryan,
>
>
>
> Our regional team was quite impressed by the outcomes generated 😊
>
>
>
> Here is some feedback to the queries around POD:
>
>
>
>    - *2352_001_Antonella.pdf, pages 18–22 and 32–36:* both carry barcode
>    02371833 (Mars), so we treat them as one POD, as if scanned twice. -->
>    it might happens that Ops have 2 docs with the same BarcodeID, and this
>    might be found also on different source documents or it might be uploaded
>    on later stage respect to the previous one. In this case, we currently
>    agreed to keep them separated, so I expect as well in this case. More in
>    general, I can understand that this tool potentially can merge both
>    documents if necessary.
>    - *POD Scan Example.pdf, pages 10–15:* two delivery notes under one
>    separator. We split them into 00096543 (pages 10, 13–15) and 00098764
>    (pages 11–12). --> Yes, that's correct. Ops missed to insert the
>    separator page.
>    - *2352_001_Antonella.pdf, page 7:* a Reckitt invoice (PO 4500289497,
>    delivery 8014105076 <(801)%20410-5076>) is filed in the Kellogg pack
>    (pages 5–7). It matches the Reckitt delivery note on page 9 (02399374):
>    same delivery, PO and lines. We’ve grouped it with page 9, across the
>    separator on page 8. Should a page move across a separator like this, or
>    should the separator always decide? --> It seems to be a mistake of
>    the person that prepared the docs to scan. Interesting use case that I
>    think need to be notified to the responsible person in order to check and
>    take an action by confirming the docs to merge/include in the same POD.
>    Would this be possible?
>
>  Some good feedback around the outcome itself:
>
> I'm really surprised of the obtained result. Also, looking at the
> documents I can see they merge different customers on the same scanned
> docs, so with the current solution we have to ask them to pay attention
> before to scan documents as we are not checking/splitting docs based on
> customer.
>
>
>
> It might be a critical point to add customer control. I did not think it
> would be a matter, but looks like it got well identified.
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
> *From:* Filipe Franco (DHL Supply Chain)
> *Sent:* Thursday, 5. November 2026 5:36 PM
> *To:* 'Ryan Clymer' <ryan.clymer@reducto.ai>
> *Cc:* Vinnie Vaswani <vinnie@reducto.ai>; Alexandre Toshio (DHL Supply
> Chain) <Alexandre.Toshio@dhl.com>
> *Subject:* RE: DHL / Reducto — POC scope and next steps
>
>
>
> Thank you. I will actually try sharing the temporary link with the
> business and get their feedback.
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
> *From:* Ryan Clymer <ryan.clymer@reducto.ai>
> *Sent:* Thursday, 5. November 2026 4:48 PM
> *To:* Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com>
> *Cc:* Vinnie Vaswani <vinnie@reducto.ai>; Alexandre Toshio (DHL Supply
> Chain) <Alexandre.Toshio@dhl.com>
> *Subject:* Re: DHL / Reducto — POC scope and next steps
>
>
>
> Hi Filipe,
>
> Sorry for the trouble, and thanks Alexandre, glad it’s working for you.
>
> The quickest way in is this unique temporary link, which opens the results
> without signing in:
> [REDACTED temporary access link]
>
> For security purposes it expires in 24 hours.
>
> To fix your sign-in for later:
>
>    1. Open https://apps.reducto.ai/external/dhl-poc-results/, enter
>    filipe.franco@dhl.com and continue.
>    2. On the password step click “Forgot password?” (or “Email me a
>    sign-in link instead”).
>    3. If the email doesn’t arrive within a few minutes, please check spam
>    or quarantine, since DHL’s filters may hold mail from reducto.ai.
>
> Your account is active (you last signed in on October 21). If none of this
> works, I’ll ask our admin team to send you a reset directly.
>
> We can go through the results and anything still open in tomorrow’s
> session at 16:30 CET. Happy to move it if needed.
>
> Best,
> Ryan
>
>
>
> On Wed, Nov 4, 2026 at 11:36 PM Filipe Franco (DHL Supply Chain) <
> filipe.franco@dhl.com> wrote:
>
> Hi Ryan,
>
>
>
> I am getting incorrect password on the link provided:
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
> *From:* Ryan Clymer <ryan.clymer@reducto.ai>
> *Sent:* Thursday, 5. November 2026 1:47 AM
> *To:* Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com>
> *Cc:* Vinnie Vaswani <vinnie@reducto.ai>; Alexandre Toshio (DHL Supply
> Chain) <Alexandre.Toshio@dhl.com>
> *Subject:* Re: DHL / Reducto — POC scope and next steps
>
>
>
> Hi Filipe / Alexandre,
>
> Were you able to access the results page? Alexandre, let me know if the
> Studio sign-up gave you any trouble.
>
> To make Friday easy, I’ve held 16:30 CET (10:30am ET). I’d like to use the
> time to walk through how the results align with your needs for both use
> cases, from the CSV for WMS reconciliation to the POD splits, and settle
> the open format questions so we can move quickly into active testing. If
> that works, I’ll send the invite. If not, just suggest another time.
>
> Happy to set up a shared Teams or Slack channel too if that’s easier for
> quick questions during testing.
>
> Best,
> Ryan
>
>
>
> On Tue, Nov 3, 2026 at 11:20 AM Ryan Clymer <ryan.clymer@reducto.ai>
> wrote:
>
> Hi Filipe,
>
> Thank you, and thanks to Raul for the field list. We’ve used it to update
> the results page:
>
> https://apps.reducto.ai/external/dhl-poc-results/
>
> You can sign in with your existing Reducto login. Alexandre, please first
> sign up at studio.reducto.ai with your @dhl.com email, then open the link.
>
> *Inbound delivery notes*
>
> Each note now opens as a CSV with your eight columns, in your order. Item
> code is the supplier’s code as printed, ready for WMS comparison. Every
> value links to where it’s printed on the page, and rows needing a check are
> flagged (for example, a line marked as not served).
>
> Regarding your concern about extra fields compromising the extraction:
> we’ll run your four required fields on their own and compare them with the
> full set on these notes, so you can see whether the additional fields make
> any difference.
>
> A few format questions:
>
>    - *Order number:* Millás prints both “Nº Pedido” and “Referencia”.
>    Which one is the Pedido?
>    - *Lots:* we output one row per lot, with the lot’s own quantity. Or
>    would you prefer one row per item?
>    - *Units:* is this the unit printed with the quantity (UDS, KGS, BID),
>    or a second count, such as units vs. cases?
>    - *CSV layout:* what column names, delimiter and date format do you
>    need, and one file per note or per batch? Should lines marked as not served
>    be included?
>
> *POD packs: to confirm with the business*
>
>    - *2352_001_Antonella.pdf, pages 18–22 and 32–36:* both carry barcode
>    02371833 (Mars), so we treat them as one POD, as if scanned twice.
>    - *POD Scan Example.pdf, pages 10–15:* two delivery notes under one
>    separator. We split them into 00096543 (pages 10, 13–15) and 00098764
>    (pages 11–12).
>    - *2352_001_Antonella.pdf, page 7:* a Reckitt invoice (PO 4500289497,
>    delivery 8014105076 <(801)%20410-5076>) is filed in the Kellogg pack
>    (pages 5–7). It matches the Reckitt delivery note on page 9 (02399374):
>    same delivery, PO and lines. We’ve grouped it with page 9, across the
>    separator on page 8. Should a page move across a separator like this, or
>    should the separator always decide?
>
> Each POD shows its ID and pages. It is flagged for review when a barcode
> check disagrees with the printed number or no ID is found.
>
> If you find the QR-sticker delivery-note case you mentioned, we’d be glad
> to test it too.
>
> Would you have 30 minutes Friday to walk through the output together? We
> can go over these questions, the test structure and any technical details
> you wish to discuss. Let me know times that work for you and Alexandre, and
> I’ll send an invite.
>
> Best,
>
> Ryan
>
>
>
> On Tue, Nov 3, 2026 at 8:55 AM Filipe Franco (DHL Supply Chain) <
> filipe.franco@dhl.com> wrote:
>
> Hi Vinnie,
>
>
>
> As promised, this is the exchange conversation I have regarding the fields.
>
>
>
>
>
> Good morning everyone,
>
>
>
> Following our meeting last Thursday, I have reviewed with the OPS team the
> mandatory data that needs to be extracted in the .csv file in order to
> reconcile the information between the Delivery Note and the system records:
>
>
>
> *Fields*
>
> *Mandatory*
>
> Order number (Pedido)
>
> YES
>
> Item Code (Número de Artículo)
>
> YES
>
> EAN
>
> NO
>
> Description (Descripción)
>
> YES
>
> Quantity (Cantidad)
>
> YES
>
> Units (Unidades)
>
> NO
>
> Batch (Lote)
>
> NO
>
> Expiry date (Fecha de Caducidad)
>
> NO
>
>
>
> Let me know if you need any further information.
>
>
>
>
>
>
>
> Hi Raul,
>
>
>
> Thank you. Does it mean that the item code is the one provided by the
> supplier/carrier?
>
>
>
>
>
>
>
> Hi Filipe,
>
>
>
> Most of the time; however, it may happen that the item code corresponds to
> a supplier’s internal reference instead of the WMS Item Number. When this
> occurs, the operations team cross-checks the Delivery Note against the
> system information using the Description and Quantity fields to identify
> the correct item.
>
>
>
>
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
> *Sent:* Friday, 30. October 2026 5:25 AM
> *To:* Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com>
> *Cc:* Alexandre Toshio (DHL Supply Chain) <Alexandre.Toshio@dhl.com>;
> Ryan Clymer <ryan.clymer@reducto.ai>
> *Subject:* Re: DHL / Reducto — POC scope and next steps
>
>
>
> Hi Filipe,
>
> Thank you for organizing and obtaining the information for the use cases;
> it’s really helpful to Ryan and me.
>
> I sent the invite for Tuesday at 10:30 am EST / 4:30 pm CET. Let me know
> if that time doesn’t work for you.
> [image: Image removed by sender.]
>
>
>
> On Thu, Oct 29, 2026 at 1:16 PM Filipe Franco (DHL Supply Chain) <
> filipe.franco@dhl.com> wrote:
>
> Hi Vinnie,
>
>
>
> Case 2:
>
> I am yet to get the details for the Inbound process. I got a first reply.
> Hopefully I will get the details tomorrow, so I can share.
>
>
>
> Case 1:
>
> For volumes and more details, I will have to engage with the business.
>
> Early next week should work for us for results.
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
> *Sent:* Wednesday, 28. October 2026 7:09 PM
> *To:* Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com>
> *Cc:* Alexandre Toshio (DHL Supply Chain) <Alexandre.Toshio@dhl.com>;
> Ryan Clymer <ryan.clymer@reducto.ai>
> *Subject:* Re: DHL / Reducto — POC scope and next steps
>
>
>
> Hey Filipe,
>
> Thanks for sending the files and clarifying the POD requirements. We’ve
> created the initial parsing pipelines, and the table results look promising.
>
> Next Steps:
>
>    - *Filipe:* Confirm the required fields and expected WMS output for
>    the warehouse delivery notes/invoices, and share estimated monthly volumes
>    and typical page counts for both use cases.
>    - *Vinnie and Ryan:* Configure and test the POD workflow to split at
>    separator pages and extract the barcode ID from the first page of each
>    packet.
>    - *Vinnie and Ryan:* Validate the warehouse tables against the
>    requirements, fine-tune the schemas if needed, and share sample outputs and
>    pricing for both use cases.
>    - *Filipe, Vinnie and Ryan:* Review the results with the relevant
>    operations owners, agree accuracy, completeness and processing-time
>    criteria, and confirm how the outputs will pass into DHL’s automation.
>
> For our next session, I suggest we review the results, agree success
> criteria and how to handle incomplete outputs, and walk through pricing for
> both use cases. Approximate monthly document/page volumes and typical pages
> per delivery would help us prepare a meaningful cost comparison for the
> business.
>
> Could you share the warehouse requirements by Friday, October 30? Would
> Friday or early next week work for a results review with you and Alexandre?
>
> Best,
>
> Vinnie
>
> [image: Image removed by sender.]
>
>
>
> On Tue, Oct 27, 2026 at 12:55 PM Filipe Franco (DHL Supply Chain) <
> filipe.franco@dhl.com> wrote:
>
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
> 3.      Enter the access password: [REDACTED]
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
>

