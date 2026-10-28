# Filipe forwards POD requirements

Provider: Gmail. Message and thread ID: `1a18378c4c9883fc`.
Subject: FW: Reducto.ai - POC Test cases.
Event time: 2026-10-28T17:04:42Z (1:04 PM America/New_York).
Retrieved: 2026-10-28T17:58:38Z.
Source: https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a18378c4c9883fc

Coverage: complete returned text/plain email body, including quoted October 20–28 messages. Embedded images were not inspected; CID placeholders are retained. This is an email, not a meeting transcript. A demo access password in quoted history was redacted. No authentication headers, attachment access identifiers or signed URLs are preserved. No separate document attachments were present in this message.

## Interpretation (separate from source)

- Filipe and Antonella confirm that this specific POD sample scenario uses separator pages, variable-length packets and a barcode ID on the first page of each packet, approximately bottom left. It applies independently of file name or document type.
- Requested result: one PDF per POD packet plus its barcode ID. DHL's automation will match that ID against DocID/metadata sent from the TMS. Confirm the actual PDF/page-range output contract and downstream handoff; this email does not establish implemented integration or Reducto product behavior.
- The broader no-separator scenario remains a separate possible extension; do not impose it as a blocker for this initial separator-based sample. Filipe requested harder/no-separator cases October 26.
- Warehouse required fields and expected WMS output remain open. Do not transfer POD barcode requirements to the warehouse use case.
- Pricing matters now: Antonella requests an early cost view to compare current and potential solutions; Filipe says he aligned on cost with Kristin. This is not a budget or purchase approval.
- Older quoted questions cover timing, monitoring and review. Customer claims about product features are not independently verified product commitments.

## Original text/plain body (credential redacted)

Hi Vinnie,

The requirement is even simpler. It is always the Barcode on the first page after the separator.

Many thanks,
Filipe Macias Franco
Continuous Improvement and Innovation Lead
[cid:image003.png@01DD66FB.4ED21C40]<https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
Upcoming events:
Upcoming vacation:

From: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com>
Sent: Wednesday, 28. October 2026 4:42 PM
To: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com>
Subject: RE: Reducto.ai - POC Test cases

Hi Filipe,

right!
Independently from the file name or doc type, whatever, the barcode is always printed on the first page of each document pack (obtained from the split).
Also it’s approx. in the same position (left bottom side of the doc) for each document.

Best Regards,
Antonella Di Costa
IT EMEA Product Management
DHL Supply Chain
M: +39 345 5926411
2, Viale delle Industrie 20049 Settala, Italy

Next planned day(s)-off: -
Next bank holidays (Italy): -

DHL Supply Chain – Excellence. Simply delivered.

[cid:image001.png@01DD66FB.4ED21C40]<https://www.dhl.com/it-it/home/supply-chain/informazioni-su-dhl-supply-chain.html>

GOGREEN – Environmental protection with DHL
Please consider your environmental responsibility before printing this email

From: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>
Sent: mercoledì 28 ottobre 2026 15:54
To: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi Antonella,

Thank you.

That means even when Delivery Note name is not used, the barcode structure will remain there:
[cid:image002.png@01DD66FB.4ED21C40]

Many thanks,
Filipe Macias Franco
Continuous Improvement and Innovation Lead
[cid:image003.png@01DD66FB.4ED21C40]<https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
Upcoming events:
Upcoming vacation:

From: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>
Sent: Wednesday, 28. October 2026 10:12 AM
To: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi Filipe,

in this particular scenario the use case is very simple:

  *   Separate a multi document PDF file and generates one PDF for each PODs. Split is done according to the separator page. Number of pages might change every time, so we don’t have a fixed size.
  *   Once done, extract from the 1st page of each PDF document produced, the value reported in the barcode ID, representing the unique document identified (see below).



This is what is currently requested Reducto.ai to do.


Other part of the solution to be covered with an automation. In particular, we will use this value matching the DocID and other metadata sent from TMS directly, hence this DocumentID will help to match such info.
[cid:image004.jpg@01DD66FB.4ED21C40]

Thanks
Best Regards,
Antonella Di Costa
IT EMEA Product Management
DHL Supply Chain
M: +39 345 5926411
2, Viale delle Industrie 20049 Settala, Italy

Next planned day(s)-off: -
Next bank holidays (Italy): -

DHL Supply Chain – Excellence. Simply delivered.

[cid:image001.png@01DD66FB.4ED21C40]<https://www.dhl.com/it-it/home/supply-chain/informazioni-su-dhl-supply-chain.html>

GOGREEN – Environmental protection with DHL
Please consider your environmental responsibility before printing this email

From: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>
Sent: martedì 27 ottobre 2026 18:00
To: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi Antonella,

I had the first chat with Reducto.
One point I would like to ask you to confirm is on the metadata fields we need to extract.
Just the Delivery #? What are the possible variations of that name that could be found in the documents?

If you could highlight in the document you shared some of the values it should extract, it would help to narrow down the challenge with Reducto.

Many thanks,
Filipe Macias Franco
Continuous Improvement and Innovation Lead
[cid:image003.png@01DD66FB.4ED21C40]<https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
Upcoming events:
Upcoming vacation:

From: Filipe Franco (DHL Supply Chain)
Sent: Monday, 26. October 2026 3:26 PM
To: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi Antonella,

Thank you. Much appreciated.
In case you have more complex scenarios, please share them with us.
Especially the ones where you don’t have the separator page.

I have aligned on cost with Kristin, and we will review that with Reducto the earliest for a high level idea.

Many thanks,
Filipe Macias Franco
Continuous Improvement and Innovation Lead
[cid:image003.png@01DD66FB.4ED21C40]<https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
Upcoming events:
Upcoming vacation:

From: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>
Sent: Monday, 26. October 2026 2:55 PM
To: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi Filipe,

attached one of the examples we used also to design and evaluate the current automation solution.
Still trying to collect other examples but hope this could help to proceed further.

Still interested to have a look into the costs that might influence the decision to adopt the current or potentially, this future solution!
Please let me know as soon as you have any idea.

Thanks a lot
Best Regards,
Antonella Di Costa
IT EMEA Product Management
DHL Supply Chain
M: +39 345 5926411
2, Viale delle Industrie 20049 Settala, Italy

Next planned day(s)-off: -
Next bank holidays (Italy): -

DHL Supply Chain – Excellence. Simply delivered.

[cid:image001.png@01DD66FB.4ED21C40]<https://www.dhl.com/it-it/home/supply-chain/informazioni-su-dhl-supply-chain.html>

GOGREEN – Environmental protection with DHL
Please consider your environmental responsibility before printing this email

From: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>
Sent: giovedì 22 ottobre 2026 16:15
To: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>
Cc: David Vancata (DHL Supply Chain) <David.Vancata@dhl.com<mailto:David.Vancata@dhl.com>>; Michal Kabelka (DHL Supply Chain) <Michal.Kabelka@dhl.com<mailto:Michal.Kabelka@dhl.com>>; Alejandro Navarro (DHL Supply Chain) <alejandro.navarro.marin@dhl.com<mailto:alejandro.navarro.marin@dhl.com>>; Korbinian Berthold (DHL Supply Chain) <KORBINIAN.BERTHOLD@dhl.com<mailto:KORBINIAN.BERTHOLD@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi Antonella,

Answers below.

Many thanks,
Filipe Macias Franco
Continuous Improvement and Innovation Lead
[cid:image003.png@01DD66FB.4ED21C40]<https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
Upcoming events:
Upcoming vacation:

From: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>
Sent: Thursday, 22. October 2026 4:03 PM
To: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>
Cc: David Vancata (DHL Supply Chain) <David.Vancata@dhl.com<mailto:David.Vancata@dhl.com>>; Michal Kabelka (DHL Supply Chain) <Michal.Kabelka@dhl.com<mailto:Michal.Kabelka@dhl.com>>; Alejandro Navarro (DHL Supply Chain) <alejandro.navarro.marin@dhl.com<mailto:alejandro.navarro.marin@dhl.com>>; Korbinian Berthold (DHL Supply Chain) <KORBINIAN.BERTHOLD@dhl.com<mailto:KORBINIAN.BERTHOLD@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases


Hi Filipe,

I reviewed the demo and based on the examples provided it looks promising, especially considering the big problem to split documents when there is no separator page or to read handwritten part, which often causes extraction issues.

I have couple of questions:

  *   Users can be asked to verify or confirm content when the results are unexpected. In this case, are the users interact directly with Reducto UI? Yes, Reducto provides HITL (human in the loop) for verification, but we can evaluate confidence.
  *   Apparently, the tool identifies information in specific areas. Is this means that it supports position-based extraction or can it also extract information based on prompts? It is prompt based. Position is just how usually prompt for data extraction indicates what to expect. We already do the same for IXP. It is like guiding where usually the information to be found is expected. It is not restrictive though.
  *   I saw that result ends up with a JSON file with metadata extracted, but what about the documents produced after the split? Will be saved somewhere or included in the final produced JSON as base64? I’m checking this specific detail to figure out how this can fit with the DMS document processing and the overall solution we are currently building within Power platform.  That is just one functionality for the extraction. But even if it would only provide the page ranges, we have Azure functions that can split the documents and our automation tools to performing the last mile. So, always looking from the e2e perspective.

Btw, I assume you will include as connector to Power Platform, right? So somehow, we will be able to reuse the output produced. It would rather be consumed by the automation platforms.

  *   While checking the produced JSONs I noticed that it is also reported the execution time, and I saw for the split as well as for the extraction info. Do you have, on average, the execution time to process a document (split and extract)? In this example fine if we check for the Toshiba case with 19 pages. This might be also an important info to evaluate this solution. Executions can happen in parallel if the challenge is volume. If the challenge is processing entry for the second use case, they are usually around the seconds. But we will evaluate this as one of the success criterias.
  *   Is there the chance to have a report section within the tool to check and monitor the execution of the documents processed? Reducto also promises to provide that. We will review it as part of the POC.



In the meantime, I’m also collecting some examples to be used for testing purpose.

I’ll share with you asap.



Thanks a lot
Best Regards,
Antonella Di Costa
IT EMEA Product Management
DHL Supply Chain
M: +39 345 5926411
2, Viale delle Industrie 20049 Settala, Italy

Next planned day(s)-off: -
Next bank holidays (Italy): -

DHL Supply Chain – Excellence. Simply delivered.

[cid:image001.png@01DD66FB.4ED21C40]<https://www.dhl.com/it-it/home/supply-chain/informazioni-su-dhl-supply-chain.html>

GOGREEN – Environmental protection with DHL
Please consider your environmental responsibility before printing this email

From: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>
Sent: giovedì 22 ottobre 2026 10:03
To: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>; David Vancata (DHL Supply Chain) <David.Vancata@dhl.com<mailto:David.Vancata@dhl.com>>; Michal Kabelka (DHL Supply Chain) <Michal.Kabelka@dhl.com<mailto:Michal.Kabelka@dhl.com>>; Alejandro Navarro (DHL Supply Chain) <alejandro.navarro.marin@dhl.com<mailto:alejandro.navarro.marin@dhl.com>>; Korbinian Berthold (DHL Supply Chain) <KORBINIAN.BERTHOLD@dhl.com<mailto:KORBINIAN.BERTHOLD@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi all,

Reducto prepared a tailored presentation layer for the focused POC we want to run. Their capabilities are not limited to those. It is just more informative about the use case capabilities they want to support.


Anyone with a @dhl.com<http://dhl.com> email address can open it with the access password below, with no registration or Reducto account needed. Feel free to share it with your colleagues.
1.      Go to https://apps.reducto.ai/external/dhl-supply-chain-pod/
2.      Enter your DHL email address
3.      Enter the access password: [REDACTED]
What you'll see is Reducto working on real truck delivery paperwork, the kind a driver hands over at an inbound dock:
·         As you scroll, Reducto reads a carrier's freight bill value by value, including handwritten case counts and the driver's notes. Each value points to exactly where it came from on the scan.
·         You can flip through every page and see everything Reducto pulled from it. Every value has its box on the document, and one click switches the view to the raw JSON your systems would receive.
·         It checks that case counts match across the invoice, bill of lading and freight bill. It sends anything doubtful to a person, like a line the driver left blank.
·         In a mixed 19-page stack of invoices, delivery worksheets and bills of lading, Reducto sorts out each document and extracts its values page by page.


Many thanks,
Filipe Macias Franco
Continuous Improvement and Innovation Lead
[cid:image003.png@01DD66FB.4ED21C40]<https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
Upcoming events:
Upcoming vacation:

From: Filipe Franco (DHL Supply Chain)
Sent: Wednesday, 21. October 2026 12:02 PM
To: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>; David Vancata (DHL Supply Chain) <David.Vancata@dhl.com<mailto:David.Vancata@dhl.com>>; Michal Kabelka (DHL Supply Chain) <Michal.Kabelka@dhl.com<mailto:Michal.Kabelka@dhl.com>>; Alejandro Navarro (DHL Supply Chain) <alejandro.navarro.marin@dhl.com<mailto:alejandro.navarro.marin@dhl.com>>; Korbinian Berthold (DHL Supply Chain) <KORBINIAN.BERTHOLD@dhl.com<mailto:KORBINIAN.BERTHOLD@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi Antonella,

Thank you for the updates.
Yes, absolutely can be explored.

On cost, we still don’t have any idea, but I am sure they will share some details relatively quickly.
Most important is for us to evaluate both in combination (price and capabilities), but we will start with capabilities.

Appreciate if you can share with me the most challenging documents and samples (as much as possible) for both scenarios. And I am glad to loop you in the discussion.

I would also like to use them to challenge how UKI is currently using Ricoh, to evaluate if Ricoh can deliver on the same level and has a more attractive cost model.


Many thanks,
Filipe Macias Franco
Continuous Improvement and Innovation Lead
[cid:image003.png@01DD66FB.4ED21C40]<https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
Upcoming events:
Upcoming vacation:

From: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>
Sent: Wednesday, 21. October 2026 10:40 AM
To: David Vancata (DHL Supply Chain) <David.Vancata@dhl.com<mailto:David.Vancata@dhl.com>>; Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>; Michal Kabelka (DHL Supply Chain) <Michal.Kabelka@dhl.com<mailto:Michal.Kabelka@dhl.com>>; Alejandro Navarro (DHL Supply Chain) <alejandro.navarro.marin@dhl.com<mailto:alejandro.navarro.marin@dhl.com>>; Korbinian Berthold (DHL Supply Chain) <KORBINIAN.BERTHOLD@dhl.com<mailto:KORBINIAN.BERTHOLD@dhl.com>>
Subject: RE: Reducto.ai - POC Test cases

Hi Filipe,

I’m interested to evaluate it, considering that the solution we are working on is perfectly fitting with your point 1.
We are currently in the middle of design phase to cover this requirement, so I’m available to check or test asap.

In the past days, I also received other requests to use and apply similar logics, so potentially there might be other use cases we can use to further evaluate it.

There is one additional business case where users need to capture info from paper (with no fixed layout) and use to create data entries into WMS.
Not sure if this might be evaluated as well with this tool, but I assume yes. Please confirm and I will involve the right people.

Do you already have an HL idea of the costs?

Thanks
Best Regards,
Antonella Di Costa
IT EMEA Product Management
DHL Supply Chain
M: +39 345 5926411
2, Viale delle Industrie 20049 Settala, Italy

Next planned day(s)-off: -
Next bank holidays (Italy): -

DHL Supply Chain – Excellence. Simply delivered.

[cid:image001.png@01DD66FB.4ED21C40]<https://www.dhl.com/it-it/home/supply-chain/informazioni-su-dhl-supply-chain.html>

GOGREEN – Environmental protection with DHL
Please consider your environmental responsibility before printing this email

From: David Vancata (DHL Supply Chain) <David.Vancata@dhl.com<mailto:David.Vancata@dhl.com>>
Sent: martedì 20 ottobre 2026 22:44
To: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>; Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>; Michal Kabelka (DHL Supply Chain) <Michal.Kabelka@dhl.com<mailto:Michal.Kabelka@dhl.com>>; Alejandro Navarro (DHL Supply Chain) <alejandro.navarro.marin@dhl.com<mailto:alejandro.navarro.marin@dhl.com>>; Korbinian Berthold (DHL Supply Chain) <KORBINIAN.BERTHOLD@dhl.com<mailto:KORBINIAN.BERTHOLD@dhl.com>>
Subject: Re: Reducto.ai - POC Test cases

Filipe,
We are now starting use case for extracting customs documents, in SK, and for that we planned to use DPDHL AIDA developed tool, in use in Express. Do you think it can be the case for this tool?

Many thanks

David

Získat Outlook<https://aka.ms/qtex0l> pro iOS
________________________________
Od: Filipe Franco (DHL Supply Chain) <filipe.franco@dhl.com<mailto:filipe.franco@dhl.com>>
Odesláno: úterý, října 20, 2026 10:06 odp.
Komu: Antonella Di Costa (DHL Supply Chain) <antonella.dicosta@dhl.com<mailto:antonella.dicosta@dhl.com>>; Michal Kabelka (DHL Supply Chain) <Michal.Kabelka@dhl.com<mailto:Michal.Kabelka@dhl.com>>; Alejandro Navarro (DHL Supply Chain) <alejandro.navarro.marin@dhl.com<mailto:alejandro.navarro.marin@dhl.com>>; David Vancata (DHL Supply Chain) <David.Vancata@dhl.com<mailto:David.Vancata@dhl.com>>
Předmět: Reducto.ai - POC Test cases

Hi all,

Christophe Theys and Kristin Szekat have connected with a startup called Reducto<https://reducto.ai/> during an event in Munich last month.
We have agreed on doing a POC with them for Intelligent Document extraction.

There are multiple use cases we could explore, but we have selected 2:

  1.  Effective Proof of Delivery document split and extraction
In many warehouses our operations receive packs of documents which need to be scanned and stored.
Many times, those are not effectively split because of cost of IDP (Intelligent Document Processing) for each page extraction and reliability drop. (Splitting is not consistent. Pages 1-4, 5-15, etc…)
Proposal: Run a POC with Reducto to evaluate if they can reliably deliver this Split functionality with a cost per transaction which is attractive to the business (besides the high level metadata that is usually required)


  1.  Complex delivery notes/invoices extraction related to Inbound operations and WMS matching
Our operations need to deal daily in different scenarios with Inbound (or similar) tasks that require reviewing paper versus actuals and matching against the order in WMS.
The vendors send the documents in their own format, and SKUs can be very challenging when matching (especially in operations with a high number of items).
Proposal: Run a POC with Reducto to evaluate if their capabilities can truly extract in a very dynamic way (with notations, etc) with a cost model that is attractive to the business.

We already have NDA and Data usage agreements with Reducto.

Ask: We need operations which would be interested on participating to evaluate the above use cases.
In case you are interested or know a good fit for the use case, please contact me or connect me with your respective colleagues by Thursday 22nd October, as we are trying to first collect samples of the cases for the POC to be kicked off next week.
In case you are still interested but cannot manage on the timeline, please let me know and I will evaluate with the vendor for an extended plan.

Many thanks,
Filipe Macias Franco
Continuous Improvement and Innovation Lead
[cid:image003.png@01DD66FB.4ED21C40]<https://dpdhl.sharepoint.com/sites/DSCIPA/SitePages/MainPage.aspx>
Upcoming events:
Upcoming vacation:

