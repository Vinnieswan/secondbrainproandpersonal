# Hexaware: Atlas feedback and next steps

Source: [Gmail thread](https://mail.google.com/mail/u/?authuser=vinnie%40reducto.ai#all/1a161c2f5b11ff2a)
Retrieved: 2026-10-28T15:48:24.735Z
Coverage: Seven returned messages, October 22–28, 2026. Complete returned plain-text bodies are preserved below, including quoted replies. Five credential-sharing URLs were redacted. Attachments and externally linked files were not downloaded.

## Thu, 22 Oct 2026 00:00:19 -0400 — Vinnie Vaswani <vinnie@reducto.ai>

Message ID: `1a161c455d302167`
Labels: SENT
To: Santhosh Viswanathan <santhoshv@hexaware.com>, Harshit Maurya <harshitm3@hexaware.com>, Deepika Dey <deepikad1@hexaware.com>
Cc: Abhi Arya <abhi@reducto.ai>, Ryan Clymer <ryan.clymer@reducto.ai>
Subject: Atlas feedback and next steps

Hi Santhosh and Harshit,

Thank you for the detailed testing and candid feedback. It’s encouraging to
hear that extraction quality meets your standards. You also made the
priorities clear: accurate business-rule outcomes, consistency across
repeated runs, and an easier way to review the results.

I apologize for the delay in getting API access to you. Our engineering
team has been reworking the implementation to deliver a significantly
improved experience, and we’ve just completed the capability for headless
workflow creation. I’m excited about what this enables for your team.

I met with Abhi, one of our FDEs, to coordinate the handoff, and he’ll
provide API access shortly.

From here, our next steps are to:

   - *Review the existing workflow:* Ryan and Abhi will investigate the
   inconsistent outcomes using the five packages already uploaded to your
   instance.
   - *Validate the results:* compare the rule outputs against your expected
   outcomes and repeat runs to check both accuracy and consistency.
   - *Provide hands-on guidance:* arrange a working session covering
   workflow configuration, prompting best practices, and accessing the
   rule-level results you need.

Please share the expected rule outcomes when you’re able, and we’ll confirm
receipt.

We appreciate the time your team has invested and are excited to build on
this feedback together.

Best,
Vinnie


## Wed, 21 Oct 2026 23:59:36 -0700 — Abhi Arya <abhi@reducto.ai>

Message ID: `1a16268a7b74c1d0`
Labels: IMPORTANT, CATEGORY_PERSONAL, INBOX
To: Vinnie Vaswani <vinnie@reducto.ai>
Cc: Santhosh Viswanathan <santhoshv@hexaware.com>, Harshit Maurya <harshitm3@hexaware.com>, Deepika Dey <deepikad1@hexaware.com>, Ryan Clymer <ryan.clymer@reducto.ai>
Subject: Re: Atlas feedback and next steps

Hi Santhosh and Harshit,

Thank you for your patience while we improved the API experience.

The Atlas API lets you define and run document workflows from code. Using
our TypeScript SDK, you can use code to define steps from Reducto
endpoints, business logic, agents, and human review. You can then publish
the workflow, submit documents, and retrieve the results through the Atlas
API.

To get started:

   1.

   *Open the docs
   <https://a1f40b41.streak-link.com/DFfNhHHoqMXxPWTvngudoe3K/https%3A%2F%2Fatlas-api-internal.reducto.ai%2F>.*
   You should sign in with your existing Reducto account and authorize with
   the *Hexaware* organization.
   2.

   *Follow the SDK setup guide
   <https://a1f40b41.streak-link.com/DFfNhHH5OWRFmmpqpQLBQRbx/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fdocs%2Fquickstart%23prerequisites>.*
   The SDK is a private NPM package, and the installation token mentioned in
   the docs can be found here at this secure link: Installation Token
   <[REDACTED ACCESS LINK]>.
   This link can be opened 10 times or up to 1 week from now, and the token
   itself will expire after 30 days.
   3.

   *Create a Reducto API Key.* The API authenticates using your Reducto API
   Key, and you can make a new one at: https://studio.reducto.ai/api-keys
   4.

   *View the examples
   <https://a1f40b41.streak-link.com/DFfNhHLX1-QKQdPz4QZAAnv0/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fexamples>.*
   Each example includes the workflow steps, SDK code, and a way to try it
   with a document. These cover extraction, human review, and agent-based
   processing. They should be a good starting point for building your own
   workflows.

Once you've run a workflow, you can put the API Key from Step 3 into
the Results
browser
<https://a1f40b41.streak-link.com/DFfNhHLVFVGI6yBl6wQEwwFt/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fbrowse>
to
view outputs, inspect source citations, and complete pending reviews.
Please note that the *API is currently in beta*. We'll keep you notified of
any changes, and please let us know if you run into any issues.

Looking forward to hearing your feedback and am happy to answer any
questions here or on a call!

Best regards,
Abhi

On Wed, Oct 21, 2026 at 9:00 PM Vinnie Vaswani <vinnie@reducto.ai> wrote:

> Hi Santhosh and Harshit,
>
> Thank you for the detailed testing and candid feedback. It’s encouraging
> to hear that extraction quality meets your standards. You also made the
> priorities clear: accurate business-rule outcomes, consistency across
> repeated runs, and an easier way to review the results.
>
> I apologize for the delay in getting API access to you. Our engineering
> team has been reworking the implementation to deliver a significantly
> improved experience, and we’ve just completed the capability for headless
> workflow creation. I’m excited about what this enables for your team.
>
> I met with Abhi, one of our FDEs, to coordinate the handoff, and he’ll
> provide API access shortly.
>
> From here, our next steps are to:
>
>    - *Review the existing workflow:* Ryan and Abhi will investigate the
>    inconsistent outcomes using the five packages already uploaded to your
>    instance.
>    - *Validate the results:* compare the rule outputs against your
>    expected outcomes and repeat runs to check both accuracy and consistency.
>    - *Provide hands-on guidance:* arrange a working session covering
>    workflow configuration, prompting best practices, and accessing the
>    rule-level results you need.
>
> Please share the expected rule outcomes when you’re able, and we’ll
> confirm receipt.
>
> We appreciate the time your team has invested and are excited to build on
> this feedback together.
>
> Best,
> Vinnie
>


-- 
Abhi Arya
Engineering @ Reducto
<https://a1f40b41.streak-link.com/DFfNhHLWFvJj_UwiPAtzSTgL/https%3A%2F%2Freducto.ai>

ᐧ


## Sun, 25 Oct 2026 21:58:09 -0400 — Vinnie Vaswani <vinnie@reducto.ai>

Message ID: `1a175ededb17d8dc`
Labels: SENT
To: Abhi Arya <abhi@reducto.ai>
Cc: Santhosh Viswanathan <santhoshv@hexaware.com>, Harshit Maurya <harshitm3@hexaware.com>, Deepika Dey <deepikad1@hexaware.com>, Ryan Clymer <ryan.clymer@reducto.ai>
Subject: Re: Atlas feedback and next steps

Hi Santosh and Team,

Have you had a chance to try the API? Please let us know if you’ve
encountered any setup or integration blockers.

Abhi has been testing your workflow, and we have some encouraging results
to share. He’ll follow up with the results and code to create the workflow
through the API.

Once you’ve had a chance to review those, let’s reconnect later next week
for a hands-on session with Abhi. We can walk through the code, review the
rule outcomes against your expected results, and address any remaining
questions.

I’m excited about the progress and looking forward to helping your team
achieve the consistent results you need.

Best,
Vinnie

On Thu, Oct 22, 2026 at 2:59 AM Abhi Arya <abhi@reducto.ai> wrote:

> Hi Santhosh and Harshit,
>
> Thank you for your patience while we improved the API experience.
>
> The Atlas API lets you define and run document workflows from code. Using
> our TypeScript SDK, you can use code to define steps from Reducto
> endpoints, business logic, agents, and human review. You can then publish
> the workflow, submit documents, and retrieve the results through the Atlas
> API.
>
> To get started:
>
>    1.
>
>    *Open the docs
>    <https://a1f40b41.streak-link.com/DFfNhHHoqMXxPWTvngudoe3K/https%3A%2F%2Fatlas-api-internal.reducto.ai%2F>.*
>    You should sign in with your existing Reducto account and authorize with
>    the *Hexaware* organization.
>    2.
>
>    *Follow the SDK setup guide
>    <https://a1f40b41.streak-link.com/DFfNhHH5OWRFmmpqpQLBQRbx/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fdocs%2Fquickstart%23prerequisites>.*
>    The SDK is a private NPM package, and the installation token mentioned in
>    the docs can be found here at this secure link: Installation Token
>    <[REDACTED ACCESS LINK]>.
>    This link can be opened 10 times or up to 1 week from now, and the token
>    itself will expire after 30 days.
>    3.
>
>    *Create a Reducto API Key.* The API authenticates using your Reducto
>    API Key, and you can make a new one at:
>    https://studio.reducto.ai/api-keys
>    4.
>
>    *View the examples
>    <https://a1f40b41.streak-link.com/DFfNhHLX1-QKQdPz4QZAAnv0/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fexamples>.*
>    Each example includes the workflow steps, SDK code, and a way to try it
>    with a document. These cover extraction, human review, and agent-based
>    processing. They should be a good starting point for building your own
>    workflows.
>
> Once you've run a workflow, you can put the API Key from Step 3 into the Results
> browser
> <https://a1f40b41.streak-link.com/DFfNhHLVFVGI6yBl6wQEwwFt/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fbrowse> to
> view outputs, inspect source citations, and complete pending reviews.
> Please note that the *API is currently in beta*. We'll keep you notified
> of any changes, and please let us know if you run into any issues.
>
> Looking forward to hearing your feedback and am happy to answer any
> questions here or on a call!
>
> Best regards,
> Abhi
>
> On Wed, Oct 21, 2026 at 9:00 PM Vinnie Vaswani <vinnie@reducto.ai> wrote:
>
>> Hi Santhosh and Harshit,
>>
>> Thank you for the detailed testing and candid feedback. It’s encouraging
>> to hear that extraction quality meets your standards. You also made the
>> priorities clear: accurate business-rule outcomes, consistency across
>> repeated runs, and an easier way to review the results.
>>
>> I apologize for the delay in getting API access to you. Our engineering
>> team has been reworking the implementation to deliver a significantly
>> improved experience, and we’ve just completed the capability for headless
>> workflow creation. I’m excited about what this enables for your team.
>>
>> I met with Abhi, one of our FDEs, to coordinate the handoff, and he’ll
>> provide API access shortly.
>>
>> From here, our next steps are to:
>>
>>    - *Review the existing workflow:* Ryan and Abhi will investigate the
>>    inconsistent outcomes using the five packages already uploaded to your
>>    instance.
>>    - *Validate the results:* compare the rule outputs against your
>>    expected outcomes and repeat runs to check both accuracy and consistency.
>>    - *Provide hands-on guidance:* arrange a working session covering
>>    workflow configuration, prompting best practices, and accessing the
>>    rule-level results you need.
>>
>> Please share the expected rule outcomes when you’re able, and we’ll
>> confirm receipt.
>>
>> We appreciate the time your team has invested and are excited to build on
>> this feedback together.
>>
>> Best,
>> Vinnie
>>
>
>
> --
> Abhi Arya
> Engineering @ Reducto
> <https://a1f40b41.streak-link.com/DFfNhHLWFvJj_UwiPAtzSTgL/https%3A%2F%2Freducto.ai>
>
> ᐧ
>


-- 

R
Vinnie Vaswani
GTM-Enterprise Account Executive
vinnie@reducto.ai | 201.290.9680
*reducto.ai <http://reducto.ai/>*


## Mon, 26 Oct 2026 09:59:55 +0000 — Harshit Maurya <HarshitM3@hexaware.com>

Message ID: `1a177a7363742643`
Labels: IMPORTANT, CATEGORY_PERSONAL, INBOX
To: Vinnie Vaswani <vinnie@reducto.ai>, Abhi Arya <abhi@reducto.ai>
Cc: Santhosh Viswanathan <santhoshv@hexaware.com>, Deepika Dey <deepikad1@hexaware.com>, Ryan Clymer <ryan.clymer@reducto.ai>
Subject: Re: Atlas feedback and next steps

Hi Vinnie,
We are currently facing a network restriction on Hexaware's side that is preventing access to the Atlas file upload host (*.r2.cloudflarestorage.com). Additionally, the installation of Bun is also restricted. We are working with our network team to have the required hostname allowlisted.
In the meantime, while the allowlist request is being reviewed, could you please let us know if there is an alternative supported method for uploading documents?
Also, based on the documentation, it appears that workflow creation is currently supported only through TypeScript. If Python support is available, could you please share the relevant documentation or examples for building workflows using Python? That would be very helpful for our evaluation.
Looking forward to your guidance.
Best regards,
Harshit

________________________________
From: Vinnie Vaswani <vinnie@reducto.ai>
Sent: Monday, October 26, 2026 7:28 AM
To: Abhi Arya <abhi@reducto.ai>
Cc: Santhosh Viswanathan <santhoshv@hexaware.com>; Harshit Maurya <harshitm3@hexaware.com>; Deepika Dey <deepikad1@hexaware.com>; Ryan Clymer <ryan.clymer@reducto.ai>
Subject: Re: Atlas feedback and next steps


CAUTION: This email originated from outside Hexaware. Do not click links or open attachments unless you recognize the sender and are sure the content is safe.

Hi Santosh and Team,

Have you had a chance to try the API? Please let us know if you’ve encountered any setup or integration blockers.

Abhi has been testing your workflow, and we have some encouraging results to share. He’ll follow up with the results and code to create the workflow through the API.

Once you’ve had a chance to review those, let’s reconnect later next week for a hands-on session with Abhi. We can walk through the code, review the rule outcomes against your expected results, and address any remaining questions.

I’m excited about the progress and looking forward to helping your team achieve the consistent results you need.

Best,
Vinnie

On Thu, Oct 22, 2026 at 2:59 AM Abhi Arya <abhi@reducto.ai<mailto:abhi@reducto.ai>> wrote:

Hi Santhosh and Harshit,

Thank you for your patience while we improved the API experience.

The Atlas API lets you define and run document workflows from code. Using our TypeScript SDK, you can use code to define steps from Reducto endpoints, business logic, agents, and human review. You can then publish the workflow, submit documents, and retrieve the results through the Atlas API.

To get started:

  1.  Open the docs<https://a1f40b41.streak-link.com/DFfNhHHoqMXxPWTvngudoe3K/https%3A%2F%2Fatlas-api-internal.reducto.ai%2F>. You should sign in with your existing Reducto account and authorize with the Hexaware organization.

  2.  Follow the SDK setup guide<https://a1f40b41.streak-link.com/DFfNhHH5OWRFmmpqpQLBQRbx/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fdocs%2Fquickstart%23prerequisites>. The SDK is a private NPM package, and the installation token mentioned in the docs can be found here at this secure link: Installation Token<[REDACTED ACCESS LINK]>. This link can be opened 10 times or up to 1 week from now, and the token itself will expire after 30 days.

  3.  Create a Reducto API Key. The API authenticates using your Reducto API Key, and you can make a new one at: https://studio.reducto.ai/api-keys

  4.  View the examples<https://a1f40b41.streak-link.com/DFfNhHLX1-QKQdPz4QZAAnv0/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fexamples>. Each example includes the workflow steps, SDK code, and a way to try it with a document. These cover extraction, human review, and agent-based processing. They should be a good starting point for building your own workflows.

Once you've run a workflow, you can put the API Key from Step 3 into the Results browser<https://a1f40b41.streak-link.com/DFfNhHLVFVGI6yBl6wQEwwFt/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fbrowse> to view outputs, inspect source citations, and complete pending reviews. Please note that the API is currently in beta. We'll keep you notified of any changes, and please let us know if you run into any issues.

Looking forward to hearing your feedback and am happy to answer any questions here or on a call!

Best regards,
Abhi

On Wed, Oct 21, 2026 at 9:00 PM Vinnie Vaswani <vinnie@reducto.ai<mailto:vinnie@reducto.ai>> wrote:

Hi Santhosh and Harshit,

Thank you for the detailed testing and candid feedback. It’s encouraging to hear that extraction quality meets your standards. You also made the priorities clear: accurate business-rule outcomes, consistency across repeated runs, and an easier way to review the results.

I apologize for the delay in getting API access to you. Our engineering team has been reworking the implementation to deliver a significantly improved experience, and we’ve just completed the capability for headless workflow creation. I’m excited about what this enables for your team.

I met with Abhi, one of our FDEs, to coordinate the handoff, and he’ll provide API access shortly.

From here, our next steps are to:

  *   Review the existing workflow: Ryan and Abhi will investigate the inconsistent outcomes using the five packages already uploaded to your instance.
  *   Validate the results: compare the rule outputs against your expected outcomes and repeat runs to check both accuracy and consistency.
  *   Provide hands-on guidance: arrange a working session covering workflow configuration, prompting best practices, and accessing the rule-level results you need.

Please share the expected rule outcomes when you’re able, and we’ll confirm receipt.

We appreciate the time your team has invested and are excited to build on this feedback together.

Best,
Vinnie


--
Abhi Arya
Engineering @ Reducto<https://a1f40b41.streak-link.com/DFfNhHLWFvJj_UwiPAtzSTgL/https%3A%2F%2Freducto.ai>
[https://mailfoogae.appspot.com/t?sender=aYWJoaUByZWR1Y3RvLmFp&type=zerocontent&guid=c0e4a626-a535-4431-9395-7b58779914c4]ᐧ


--

R
Vinnie Vaswani
GTM-Enterprise Account Executive
vinnie@reducto.ai<mailto:vinnie@reducto.ai> | 201.290.9680
reducto.ai<http://reducto.ai/>


This e-mail communication and any attachments to it are confidential and privileged to Hexaware and are strictly intended only for the personal and confidential use of the designated recipient(s) named above. If you are not the intended recipient of this message, you are hereby notified that any review, dissemination, distribution or copying of this message is strictly prohibited and may be unlawful.

Please notify the sender immediately and destroy all copies of this message along with all attachments thereto.


## Mon, 26 Oct 2026 05:32:04 -0700 — Abhi Arya <abhi@reducto.ai>

Message ID: `1a1783286bc27470`
Labels: IMPORTANT, CATEGORY_PERSONAL, INBOX
To: Harshit Maurya <HarshitM3@hexaware.com>
Cc: Vinnie Vaswani <vinnie@reducto.ai>, Santhosh Viswanathan <santhoshv@hexaware.com>, Deepika Dey <deepikad1@hexaware.com>, Ryan Clymer <ryan.clymer@reducto.ai>
Subject: Re: Atlas feedback and next steps

Hi Harshit,

Thank you for sharing the details blocking the setup process.

You can work around the network restriction and skip the Atlas upload step
by passing a direct document URL, such as a presigned URL from storage such
as S3 or Google Cloud Storage. For example: *documents:
[document.url("https://example.com/invoice.pdf
<https://example.com/invoice.pdf>")]*

The URL must allow direct file download without requiring a login and must
remain valid while the workflow processes it.

Bun is also optional for installing the SDK. We currently support Node.js
22 or later and allow installations from npm, pnpm, or Yarn using the same
token and .npmrc configuration from the setup guide. For example: *npm
install @reductoai/atlas-sdk*

Regarding your last question: Workflow authoring currently requires
TypeScript and we don’t have a Python SDK yet. Once a workflow is
published, however, you can submit documents, monitor progress, and
retrieve results from Python through the HTTP API. I’ll check with our team
about supporting Python workflow authoring and follow up soon, along with
TypeScript code tailored to the use case that Vinnie previously demoed to
give you a starting point.

I hope this helps unblock your evaluation and let us know if you have any
questions!

Best regrads,
Abhi


On Mon, Oct 26, 2026 at 3:00 AM Harshit Maurya <HarshitM3@hexaware.com>
wrote:
>
> Hi Vinnie,
> We are currently facing a network restriction on Hexaware's side that is
preventing access to the Atlas file upload host (*.r2.cloudflarestorage.com).
Additionally, the installation of Bun is also restricted. We are working
with our network team to have the required hostname allowlisted.
> In the meantime, while the allowlist request is being reviewed, could you
please let us know if there is an alternative supported method for
uploading documents?
> Also, based on the documentation, it appears that workflow creation is
currently supported only through TypeScript. If Python support is
available, could you please share the relevant documentation or examples
for building workflows using Python? That would be very helpful for our
evaluation.
> Looking forward to your guidance.
> Best regards,
> Harshit
>
> ________________________________
> From: Vinnie Vaswani <vinnie@reducto.ai>
> Sent: Monday, October 26, 2026 7:28 AM
> To: Abhi Arya <abhi@reducto.ai>
> Cc: Santhosh Viswanathan <santhoshv@hexaware.com>; Harshit Maurya <
harshitm3@hexaware.com>; Deepika Dey <deepikad1@hexaware.com>; Ryan Clymer <
ryan.clymer@reducto.ai>
> Subject: Re: Atlas feedback and next steps
>
>
> CAUTION: This email originated from outside Hexaware. Do not click links
or open attachments unless you recognize the sender and are sure the
content is safe.
>
> Hi Santosh and Team,
>
> Have you had a chance to try the API? Please let us know if you’ve
encountered any setup or integration blockers.
>
> Abhi has been testing your workflow, and we have some encouraging results
to share. He’ll follow up with the results and code to create the workflow
through the API.
>
> Once you’ve had a chance to review those, let’s reconnect later next week
for a hands-on session with Abhi. We can walk through the code, review the
rule outcomes against your expected results, and address any remaining
questions.
>
> I’m excited about the progress and looking forward to helping your team
achieve the consistent results you need.
>
> Best,
> Vinnie
>
>
> On Thu, Oct 22, 2026 at 2:59 AM Abhi Arya <abhi@reducto.ai> wrote:
>
> Hi Santhosh and Harshit,
>
> Thank you for your patience while we improved the API experience.
>
> The Atlas API lets you define and run document workflows from code. Using
our TypeScript SDK, you can use code to define steps from Reducto
endpoints, business logic, agents, and human review. You can then publish
the workflow, submit documents, and retrieve the results through the Atlas
API.
>
> To get started:
>
> Open the docs. You should sign in with your existing Reducto account and
authorize with the Hexaware organization.
>
> Follow the SDK setup guide. The SDK is a private NPM package, and the
installation token mentioned in the docs can be found here at this secure
link: Installation Token. This link can be opened 10 times or up to 1 week
from now, and the token itself will expire after 30 days.
>
> Create a Reducto API Key. The API authenticates using your Reducto API
Key, and you can make a new one at: https://studio.reducto.ai/api-keys
>
> View the examples. Each example includes the workflow steps, SDK code,
and a way to try it with a document. These cover extraction, human review,
and agent-based processing. They should be a good starting point for
building your own workflows.
>
> Once you've run a workflow, you can put the API Key from Step 3 into the
Results browser to view outputs, inspect source citations, and complete
pending reviews. Please note that the API is currently in beta. We'll keep
you notified of any changes, and please let us know if you run into any
issues.
>
> Looking forward to hearing your feedback and am happy to answer any
questions here or on a call!
>
> Best regards,
> Abhi
>
>
> On Wed, Oct 21, 2026 at 9:00 PM Vinnie Vaswani <vinnie@reducto.ai> wrote:
>
> Hi Santhosh and Harshit,
>
> Thank you for the detailed testing and candid feedback. It’s encouraging
to hear that extraction quality meets your standards. You also made the
priorities clear: accurate business-rule outcomes, consistency across
repeated runs, and an easier way to review the results.
>
> I apologize for the delay in getting API access to you. Our engineering
team has been reworking the implementation to deliver a significantly
improved experience, and we’ve just completed the capability for headless
workflow creation. I’m excited about what this enables for your team.
>
> I met with Abhi, one of our FDEs, to coordinate the handoff, and he’ll
provide API access shortly.
>
> From here, our next steps are to:
>
> Review the existing workflow: Ryan and Abhi will investigate the
inconsistent outcomes using the five packages already uploaded to your
instance.
> Validate the results: compare the rule outputs against your expected
outcomes and repeat runs to check both accuracy and consistency.
> Provide hands-on guidance: arrange a working session covering workflow
configuration, prompting best practices, and accessing the rule-level
results you need.
>
> Please share the expected rule outcomes when you’re able, and we’ll
confirm receipt.
>
> We appreciate the time your team has invested and are excited to build on
this feedback together.
>
> Best,
> Vinnie
>
>
>
> --
> Abhi Arya
> Engineering @ Reducto
> ᐧ
>
>
>
> --
>
> R
> Vinnie Vaswani
> GTM-Enterprise Account Executive
> vinnie@reducto.ai | 201.290.9680
> reducto.ai
>
>
> This e-mail communication and any attachments to it are confidential and
privileged to Hexaware and are strictly intended only for the personal and
confidential use of the designated recipient(s) named above. If you are not
the intended recipient of this message, you are hereby notified that any
review, dissemination, distribution or copying of this message is strictly
prohibited and may be unlawful.
>
> Please notify the sender immediately and destroy all copies of this
message along with all attachments thereto.



-- 
Abhi Arya
Engineering @ Reducto
ᐧ


## Tue, 27 Oct 2026 19:39:54 -0700 — Abhi Arya <abhi@reducto.ai>

Message ID: `1a18061127d8caff`
Labels: IMPORTANT, CATEGORY_PERSONAL, INBOX
To: Harshit Maurya <HarshitM3@hexaware.com>
Cc: Vinnie Vaswani <vinnie@reducto.ai>, Santhosh Viswanathan <santhoshv@hexaware.com>, Deepika Dey <deepikad1@hexaware.com>, Ryan Clymer <ryan.clymer@reducto.ai>
Subject: Re: Atlas feedback and next steps

Hi Harshit and team,

I hope you all are well! I saw in our analytics that you tried some
workflows earlier today, and I hope everything went smoothly.

I wanted to share two notes. Firstly, we've added a Python SDK to support
your team as you test. You can head to the quickstart
<https://a1f40b41.streak-link.com/DF9Lna2YGFaP4Vy27gEIbmTP/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fdocs%2Fquickstart>
to
see the installation instructions for Python. Here is a secure link
<[REDACTED ACCESS LINK]>
to the installation token for this new SDK. Note that this link can be
opened 10 times or for up to 1 week, and the token itself will expire in 90
days.

Secondly, I re-made the workflow that Vinnie previously demoed using the
Atlas API. Here is a link to a zip containing the definition for the
Mortgage Loan Lending workflow in both TypeScript and Python:
https://fileshare.reducto.ai/pNPuop4JcKRHVJizdN2HgLNPcne3OlPML8vQIrE991Q

Let us know if you have any questions or feedback during the process!

Best regards,
Abhi



ᐧ

On Mon, Oct 26, 2026 at 5:32 AM Abhi Arya <abhi@reducto.ai> wrote:

> Hi Harshit,
>
> Thank you for sharing the details blocking the setup process.
>
> You can work around the network restriction and skip the Atlas upload step
> by passing a direct document URL, such as a presigned URL from storage such
> as S3 or Google Cloud Storage. For example: *documents:
> [document.url("https://example.com/invoice.pdf
> <https://example.com/invoice.pdf>")]*
>
> The URL must allow direct file download without requiring a login and must
> remain valid while the workflow processes it.
>
> Bun is also optional for installing the SDK. We currently support Node.js
> 22 or later and allow installations from npm, pnpm, or Yarn using the same
> token and .npmrc configuration from the setup guide. For example: *npm
> install @reductoai/atlas-sdk*
>
> Regarding your last question: Workflow authoring currently requires
> TypeScript and we don’t have a Python SDK yet. Once a workflow is
> published, however, you can submit documents, monitor progress, and
> retrieve results from Python through the HTTP API. I’ll check with our team
> about supporting Python workflow authoring and follow up soon, along with
> TypeScript code tailored to the use case that Vinnie previously demoed to
> give you a starting point.
>
> I hope this helps unblock your evaluation and let us know if you have any
> questions!
>
> Best regrads,
> Abhi
>
>
> On Mon, Oct 26, 2026 at 3:00 AM Harshit Maurya <HarshitM3@hexaware.com>
> wrote:
> >
> > Hi Vinnie,
> > We are currently facing a network restriction on Hexaware's side that is
> preventing access to the Atlas file upload host (*.
> r2.cloudflarestorage.com). Additionally, the installation of Bun is also
> restricted. We are working with our network team to have the required
> hostname allowlisted.
> > In the meantime, while the allowlist request is being reviewed, could
> you please let us know if there is an alternative supported method for
> uploading documents?
> > Also, based on the documentation, it appears that workflow creation is
> currently supported only through TypeScript. If Python support is
> available, could you please share the relevant documentation or examples
> for building workflows using Python? That would be very helpful for our
> evaluation.
> > Looking forward to your guidance.
> > Best regards,
> > Harshit
> >
> > ________________________________
> > From: Vinnie Vaswani <vinnie@reducto.ai>
> > Sent: Monday, October 26, 2026 7:28 AM
> > To: Abhi Arya <abhi@reducto.ai>
> > Cc: Santhosh Viswanathan <santhoshv@hexaware.com>; Harshit Maurya <
> harshitm3@hexaware.com>; Deepika Dey <deepikad1@hexaware.com>; Ryan
> Clymer <ryan.clymer@reducto.ai>
> > Subject: Re: Atlas feedback and next steps
> >
> >
> > CAUTION: This email originated from outside Hexaware. Do not click links
> or open attachments unless you recognize the sender and are sure the
> content is safe.
> >
> > Hi Santosh and Team,
> >
> > Have you had a chance to try the API? Please let us know if you’ve
> encountered any setup or integration blockers.
> >
> > Abhi has been testing your workflow, and we have some encouraging
> results to share. He’ll follow up with the results and code to create the
> workflow through the API.
> >
> > Once you’ve had a chance to review those, let’s reconnect later next
> week for a hands-on session with Abhi. We can walk through the code, review
> the rule outcomes against your expected results, and address any remaining
> questions.
> >
> > I’m excited about the progress and looking forward to helping your team
> achieve the consistent results you need.
> >
> > Best,
> > Vinnie
> >
> >
> > On Thu, Oct 22, 2026 at 2:59 AM Abhi Arya <abhi@reducto.ai> wrote:
> >
> > Hi Santhosh and Harshit,
> >
> > Thank you for your patience while we improved the API experience.
> >
> > The Atlas API lets you define and run document workflows from code.
> Using our TypeScript SDK, you can use code to define steps from Reducto
> endpoints, business logic, agents, and human review. You can then publish
> the workflow, submit documents, and retrieve the results through the Atlas
> API.
> >
> > To get started:
> >
> > Open the docs. You should sign in with your existing Reducto account and
> authorize with the Hexaware organization.
> >
> > Follow the SDK setup guide. The SDK is a private NPM package, and the
> installation token mentioned in the docs can be found here at this secure
> link: Installation Token. This link can be opened 10 times or up to 1 week
> from now, and the token itself will expire after 30 days.
> >
> > Create a Reducto API Key. The API authenticates using your Reducto API
> Key, and you can make a new one at: https://studio.reducto.ai/api-keys
> >
> > View the examples. Each example includes the workflow steps, SDK code,
> and a way to try it with a document. These cover extraction, human review,
> and agent-based processing. They should be a good starting point for
> building your own workflows.
> >
> > Once you've run a workflow, you can put the API Key from Step 3 into the
> Results browser to view outputs, inspect source citations, and complete
> pending reviews. Please note that the API is currently in beta. We'll keep
> you notified of any changes, and please let us know if you run into any
> issues.
> >
> > Looking forward to hearing your feedback and am happy to answer any
> questions here or on a call!
> >
> > Best regards,
> > Abhi
> >
> >
> > On Wed, Oct 21, 2026 at 9:00 PM Vinnie Vaswani <vinnie@reducto.ai>
> wrote:
> >
> > Hi Santhosh and Harshit,
> >
> > Thank you for the detailed testing and candid feedback. It’s encouraging
> to hear that extraction quality meets your standards. You also made the
> priorities clear: accurate business-rule outcomes, consistency across
> repeated runs, and an easier way to review the results.
> >
> > I apologize for the delay in getting API access to you. Our engineering
> team has been reworking the implementation to deliver a significantly
> improved experience, and we’ve just completed the capability for headless
> workflow creation. I’m excited about what this enables for your team.
> >
> > I met with Abhi, one of our FDEs, to coordinate the handoff, and he’ll
> provide API access shortly.
> >
> > From here, our next steps are to:
> >
> > Review the existing workflow: Ryan and Abhi will investigate the
> inconsistent outcomes using the five packages already uploaded to your
> instance.
> > Validate the results: compare the rule outputs against your expected
> outcomes and repeat runs to check both accuracy and consistency.
> > Provide hands-on guidance: arrange a working session covering workflow
> configuration, prompting best practices, and accessing the rule-level
> results you need.
> >
> > Please share the expected rule outcomes when you’re able, and we’ll
> confirm receipt.
> >
> > We appreciate the time your team has invested and are excited to build
> on this feedback together.
> >
> > Best,
> > Vinnie
> >
> >
> >
> > --
> > Abhi Arya
> > Engineering @ Reducto
> > ᐧ
> >
> >
> >
> > --
> >
> > R
> > Vinnie Vaswani
> > GTM-Enterprise Account Executive
> > vinnie@reducto.ai | 201.290.9680 <(201)%20290-9680>
> > reducto.ai
> >
> >
> > This e-mail communication and any attachments to it are confidential and
> privileged to Hexaware and are strictly intended only for the personal and
> confidential use of the designated recipient(s) named above. If you are not
> the intended recipient of this message, you are hereby notified that any
> review, dissemination, distribution or copying of this message is strictly
> prohibited and may be unlawful.
> >
> > Please notify the sender immediately and destroy all copies of this
> message along with all attachments thereto.
>
>
>
> --
> Abhi Arya
> Engineering @ Reducto
> ᐧ
>


-- 
Abhi Arya
Engineering @ Reducto <https://reducto.ai>


## Wed, 28 Oct 2026 11:23:23 -0400 — Vinnie Vaswani <vinnie@reducto.ai>

Message ID: `1a1831bdd90a71c3`
Labels: Label_2, SENT, Label_5
To: Abhi Arya <abhi@reducto.ai>, Harshit Maurya <HarshitM3@hexaware.com>
Cc: Santhosh Viswanathan <santhoshv@hexaware.com>, Deepika Dey <deepikad1@hexaware.com>, Ryan Clymer <ryan.clymer@reducto.ai>
Subject: Re: Atlas feedback and next steps

Thanks you Abhi, for all the work debugging and testing the workflow,
sharing the API, and adding Python support to make it easier for the team
to get started.

Hi Santhosh and Team,

Following our testing, I’m confident the updated workflow will deliver the
outcomes you’re looking for: consistently evaluating mortgage applications
against your business rules and reliably determining whether they should be
approved or declined.

Please try the Python workflow Abhi shared with your test packages and let
us know how the results compare with your expected outcomes. Once you’ve
had a chance to review, let’s reconnect with Abhi to walk through the
results and address any remaining questions.

Did you have time Friday or next Tuesday? I wanted to reconnect before
Diwali if possible.

We appreciate your patience and the detailed feedback that helped us get
here. I’m excited for you to see the improvements firsthand.

Best,
Vinnie


On Tue, 27 Oct 2026 19:39:54 -0700, Abhi Arya <abhi@reducto.ai> wrote:

Hi Harshit and team, I hope you all are well! I saw in our analytics that
you tried some workflows earlier today, and I hope everything went
smoothly. I wanted to share two notes. Firstly, we've added a Python SDK to
support your team as you test. You can head to the quickstart <
https://a1f40b41.streak-link.com/DF9Lna2YGFaP4Vy27gEIbmTP/https%3A%2F%2Fatlas-api-internal.reducto.ai%2Fdocs%2Fquickstart>
to see the installation instructions for Python. Here is a secure link <
[REDACTED ACCESS LINK]>
to the installation token for this new SDK. Note that this link can be
opened 10 times or for up to 1 week, and the token itself will expire in 90
days. Secondly, I re-made the workflow that Vinnie previously demoed using
the Atlas API. Here is a link to a zip containing the definition for the
Mortgage Loan Lending workflow in both TypeScript and Python:
https://fileshare.reducto.ai/pNPuop4JcKRHVJizdN2HgLNPcne3OlPML8vQIrE991Q
Let us know if you have any questions or feedback during the process! Best
regards, Abhi ᐧ On Mon, Oct 26, 2026 at 5:32 AM Abhi Arya <abhi@reducto.ai>
wrote: > Hi Harshit, > > Thank you for sharing the details blocking the
setup process. > > You can work around the network restriction and skip the
Atlas upload step > by passing a direct document URL, such as a presigned
URL from storage such > as S3 or Google Cloud Storage. For example:
*documents: > [document.url("https://example.com/invoice.pdf > <
https://example.com/invoice.pdf>")]* > > The URL must allow direct file
download without requiring a login and must > remain valid while the
workflow processes it. > > Bun is also optional for installing the SDK. We
currently support Node.js > 22 or later and allow installations from npm,
pnpm, or Yarn using the same > token and .npmrc configuration from the
setup guide. For example: *npm > install @reductoai/atlas-sdk* > >
Regarding your last question: Workflow authoring currently requires >
TypeScript and we don’t have a Python SDK yet. Once a workflow is >
published, however, you can submit documents, monitor progress, and >
retrieve results from Python through the HTTP API. I’ll check with our team
> about supporting Python workflow authoring and follow up soon, along with
> TypeScript code tailored to the use case that Vinnie previously demoed to
> give you a starting point. > > I hope this helps unblock your evaluation
and let us know if you have any > questions! > > Best regrads, > Abhi > > >
On Mon, Oct 26, 2026 at 3:00 AM Harshit Maurya <HarshitM3@hexaware.com> >
wrote: > > > > Hi Vinnie, > > We are currently facing a network restriction
on Hexaware's side that is > preventing access to the Atlas file upload
host (*. > r2.cloudflarestorage.com). Additionally, the installation of Bun
is also > restricted. We are working with our network team to have the
required > hostname allowlisted. > > In the meantime, while the allowlist
request is being reviewed, could > you please let us know if there is an
alternative supported method for > uploading documents? > > Also, based on
the documentation, it appears that workflow creation is > currently
supported only through TypeScript. If Python support is > available, could
you please share the relevant documentation or examples > for building
workflows using Python? That would be very helpful for our > evaluation. >
> Looking forward to your guidance. > > Best regards, > > Harshit > > > >
________________________________ > > From: Vinnie Vaswani <vinnie@reducto.ai>
> > Sent: Monday, October 26, 2026 7:28 AM > > To: Abhi Arya <
abhi@reducto.ai> > > Cc: Santhosh Viswanathan <santhoshv@hexaware.com>;
Harshit Maurya < > harshitm3@hexaware.com>; Deepika Dey <
deepikad1@hexaware.com>; Ryan > Clymer <ryan.clymer@reducto.ai> > >
Subject: Re: Atlas feedback and next steps > > > > > > CAUTION: This email
originated from outside Hexaware. Do not click links > or open attachments
unless you recognize the sender and are sure the > content is safe. > > > >
Hi Santosh and Team, > > > > Have you had a chance to try the API? Please
let us know if you’ve > encountered any setup or integration blockers. > >
> > Abhi has been testing your workflow, and we have some encouraging >
results to share. He’ll follow up with the results and code to create the >
workflow through the API. > > > > Once you’ve had a chance to review those,
let’s reconnect later next > week for a hands-on session with Abhi. We can
walk through the code, review > the rule outcomes against your expected
results, and address any remaining > questions. > > > > I’m excited about
the progress and looking forward to helping your team > achieve the
consistent results you need. > > > > Best, > > Vinnie > > > > > > On Thu,
Oct 22, 2026 at 2:59 AM Abhi Arya <abhi@reducto.ai> wrote: > > > > Hi
Santhosh and Harshit, > > > > Thank you for your patience while we improved
the API experience. > > > > The Atlas API lets you define and run document
workflows from code. > Using our TypeScript SDK, you can use code to define
steps from Reducto > endpoints, business logic, agents, and human review.
You can then publish > the workflow, submit documents, and retrieve the
results through the Atlas > API. > > > > To get started: > > > > Open the
docs. You should sign in with your existing Reducto account and > authorize
with the Hexaware organization. > > > > Follow the SDK setup guide. The SDK
is a private NPM package, and the > installation token mentioned in the
docs can be found here at this secure > link: Installation Token. This link
can be opened 10 times or up to 1 week > from now, and the token itself
will expire after 30 days. > > > > Create a Reducto API Key. The API
authenticates using your Reducto API > Key, and you can make a new one at:
https://studio.reducto.ai/api-keys > > > > View the examples. Each example
includes the workflow steps, SDK code, > and a way to try it with a
document. These cover extraction, human review, > and agent-based
processing. They should be a good starting point for > building your own
workflows. > > > > Once you've run a workflow, you can put the API Key from
Step 3 into the > Results browser to view outputs, inspect source
citations, and complete > pending reviews. Please note that the API is
currently in beta. We'll keep > you notified of any changes, and please let
us know if you run into any > issues. > > > > Looking forward to hearing
your feedback and am happy to answer any > questions here or on a call! > >
> > Best regards, > > Abhi > > > > > > On Wed, Oct 21, 2026 at 9:00 PM
Vinnie Vaswani <vinnie@reducto.ai> > wrote: > > > > Hi Santhosh and
Harshit, > > > > Thank you for the detailed testing and candid feedback.
It’s encouraging > to hear that extraction quality meets your standards.
You also made the > priorities clear: accurate business-rule outcomes,
consistency across > repeated runs, and an easier way to review the
results. > > > > I apologize for the delay in getting API access to you.
Our engineering > team has been reworking the implementation to deliver a
significantly > improved experience, and we’ve just completed the
capability for headless > workflow creation. I’m excited about what this
enables for your team. > > > > I met with Abhi, one of our FDEs, to
coordinate the handoff, and he’ll > provide API access shortly. > > > >
From here, our next steps are to: > > > > Review the existing workflow:
Ryan and Abhi will investigate the > inconsistent outcomes using the five
packages already uploaded to your > instance. > > Validate the results:
compare the rule outputs against your expected > outcomes and repeat runs
to check both accuracy and consistency. > > Provide hands-on guidance:
arrange a working session covering workflow > configuration, prompting best
practices, and accessing the rule-level > results you need. > > > > Please
share the expected rule outcomes when you’re able, and we’ll > confirm
receipt. > > > > We appreciate the time your team has invested and are
excited to build > on this feedback together. > > > > Best, > > Vinnie > >
> > > > > > -- > > Abhi Arya > > Engineering @ Reducto > > ᐧ > > > > > > >
> -- > > > > R > > Vinnie Vaswani > > GTM-Enterprise Account Executive > >
vinnie@reducto.ai | 201.290.9680 <(201)%20290-9680> <(201)%20290-9680> > >
reducto.ai > > > > > > This e-mail communication and any attachments to it
are confidential and > privileged to Hexaware and are strictly intended
only for the personal and > confidential use of the designated recipient(s)
named above. If you are not > the intended recipient of this message, you
are hereby notified that any > review, dissemination, distribution or
copying of this message is strictly > prohibited and may be unlawful. > > >
> Please notify the sender immediately and destroy all copies of this >
message along with all attachments thereto. > > > > -- > Abhi Arya >
Engineering @ Reducto > ᐧ > -- Abhi Arya Engineering @ Reducto <
https://reducto.ai>

