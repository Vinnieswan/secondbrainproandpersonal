import csv
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ACCOUNT = ROOT.parent.parent
baseline = json.loads((ROOT / 'baseline-and-sources.json').read_text())
research = json.loads((ACCOUNT / 'outputs/01a1d11b-073d-7b50-9eb0-a3ee1d454e40/hrblock-research-master.json').read_text())['selected']
evidence = {x['name']: x for x in research}
selected = {x['name']: x for x in baseline['selected']}
crm = {x['Id']: x for x in baseline['salesforce_before']}
prospects = {x['crmId']: x for p in baseline['nooks_before']['prospectPages'] for x in p['data'] if x.get('crmId')}
tasks = {x['prospect']['id']: x for p in baseline['nooks_before']['taskPages'] for x in p['data']}
FIELDS = ['Dynamic_Hook__c', 'Persona_Pain__c', 'Persona_Solution__c']
entries = []

def add(name, hook, pain, solution, task, work, output, relevance):
    s = selected[name]
    r = evidence[name]
    c = crm[s['id']]
    p = prospects[s['id']]
    entries.append({
        'name': name, 'salesforce_id': s['id'], 'nooks_id': p['id'],
        'researched_title': r['title'], 'salesforce_name': c['Name'],
        'first_name': 'Kyle' if name == 'Kyle Donaldson' else p.get('firstName') or c.get('FirstName'),
        'email': c['Email'], 'before': {f: c[f] for f in FIELDS},
        'proposed': dict(zip(FIELDS, [hook, pain, solution])),
        'business_rationale': {
            'supported_responsibility_or_interest': r['work_evidence'],
            'task_handoff_or_decision': task,
            'document_work': work,
            'useful_output': output,
            'job_relevance': relevance,
            'status': 'Proposed workflow relevance; individual ownership and unmet need are not established unless specifically supported by the cited evidence.'
        },
        'sources': [{'url_or_path': r['source_url'], 'event_date': r['source_date'], 'retrieved': r.get('source_retrieved_at', r.get('retrieved_at'))}] + r.get('additional_sources', []),
        'research_caveats': r['caveats'], 'evidence_class': r.get('evidence_class',r.get('icp_evidence','unclassified')),
        'salesforce_url': 'https://reducto.my.salesforce.com/lightning/r/Contact/' + s['id'] + '/view',
    })

add('Bob Crawford',
    'In June, you described Azure handling W-2s well, with mixed brokerage packets and cross-document checks still worth exploring.',
    'After the current extraction and tax-law checks, which brokerage discrepancies still require a professional to reopen the source documents?',
    'Reducto Atlas can group the forms in a brokerage packet, compare agreed fields and prepare a source-linked discrepancy list for review. Your team gets structured facts and flagged differences to work with, rather than another generated return to reconcile with H&R Block’s systems.',
    'Handoff from existing Azure extraction to professional review of difficult brokerage packets.',
    'Classify mixed forms, group by client and year, compare explicit factual fields and surface sources.',
    'Structured packet facts and a reviewable discrepancy list.',
    'Directly addresses the residual cross-document work Bob described, while respecting the existing application and tax-law checks.')

add('Liji Thomas',
    'Your WomenTech session connects agent quality with orchestration, completeness and safety, rather than just the final answer.',
    'When a document-backed agent reaches a confident answer, how does your team see which supporting facts are missing or contradictory?',
    'With Reducto Atlas, a document workflow can gather cited facts, check an agreed evidence list and flag unresolved conflicts before an agent uses them. The reviewer receives the supporting evidence and open questions together, making it easier to inspect a failed handoff rather than reconstruct the whole chain.',
    'Inspect evidence-dependent steps in multi-step agents.',
    'Prepare source-linked facts and compare packet contents with explicitly defined requirements.',
    'Evidence bundle with missing items and contradictions for a reviewer.',
    'Her published evaluation interests make intermediate evidence quality relevant; the email does not claim she owns document extraction.')

add('Vin Kamat',
    'Your Microsoft session described deploying GenAI assistants for H&R Block associates and customers on .NET and Azure.',
    'When an assistant needs facts from a client document, what preparation happens before those facts become a usable tool response?',
    'Reducto’s APIs turn the document into structured fields with source references that your application can use. Where the task spans several documents, Atlas adds configured comparisons and exception review, so the assistant can receive prepared evidence while your team keeps control of the application and orchestration.',
    'Document evidence entering an existing GenAI assistant tool response.',
    'API extraction with citations; Atlas grouping and comparisons for multi-document tasks.',
    'Structured evidence usable by the existing assistant, with unresolved items distinguished.',
    'Connects his published assistant deployment work to a reusable input capability without claiming a native Azure or .NET integration.')

add('Aditya Thadani',
    'H&R Block’s 2024 profile described your AI Platforms team bringing engineers, data scientists and designers together around business applications.',
    'Across those applications, which document-preparation steps are still built separately even when the underlying extraction is already available?',
    'Reducto Atlas lets teams configure the preparation around extraction: organizing packets, comparing facts and handing exceptions to a reviewer. That creates a reusable starting point for document-heavy applications, with a defined output each product team can assess instead of rebuilding the same preparation work.',
    'Decide which document preparation should be reusable across AI applications.',
    'Configured classification, grouping, factual checks and human exception review.',
    'Reusable preparation workflow and explicit reviewed output.',
    'Fits the historical cross-functional AI-platform remit; exact present title remains caveated and no current initiative is attributed.')

add('Nathan Hyde',
    'You describe your Assisted Tax product work as Guidance and Insights for tax professionals.',
    'How does a tax pro distinguish a document-backed insight from a conflicting figure that still needs checking before the client conversation?',
    'Atlas can prepare the relevant packet facts, compare the figures you specify and attach the source evidence to each discrepancy. Reducto gives the product team a clearer factual handoff for guidance, while the professional decides what the evidence means for the client’s tax situation.',
    'Handoff from document facts to assisted guidance and client consultation.',
    'Prepare cited facts and agreed comparisons before guidance is consumed.',
    'Facts and explicit discrepancies supporting the product’s insight experience.',
    'His self-described Guidance and Insights remit supports the handoff question, without assigning him extraction ownership.')

add('Ian Campbell',
    'H&R Block’s leadership announcement connected your product remit to the tools tax-office associates and their clients use.',
    'Between document upload and an appointment, how do those tools show a tax pro what is ready and what still needs attention?',
    'A Reducto Atlas workflow can organize the packet, check it against an agreed document list and prepare the exceptions for professional review. The output is a readiness checklist with supporting evidence, giving the product owner something concrete to use when improving that upload-to-appointment handoff.',
    'Document intake becoming an appointment-ready record in tax-office products.',
    'Classify and group documents; check an explicit expected list; flag review items.',
    'Readiness checklist with evidence, not a claim of complete tax information.',
    'Fits official tax-office product responsibilities; no particular product integration or budget ownership is assumed.')

add('Nicole Chang',
    'You coordinated the NDA, requirements and examples with Nathan and Bob during our earlier Reducto discussions.',
    'For a document workflow crossing product, engineering and operations, how do you make the required checks and final reviewer clear to everyone?',
    'Reducto Atlas can put the agreed preparation steps into a shared workflow: organize the packet, run explicit checks and present unresolved items for review. The team gets a concrete output and a visible review step to agree on, rather than separate descriptions of what the automation should do.',
    'Cross-functional agreement on the document handoff and reviewer responsibility.',
    'Configure agreed preparation and checks into an inspectable workflow.',
    'Shared packet output with explicit unresolved items and a human review step.',
    'Grounded in verified historical coordination, not an assertion of current interest or current AI-strategy title.')

add('Nathan Rigney',
    'Your HomeLight interview walked through the paperwork behind home-sale taxes, including records clients may need to gather.',
    'When a client uploads that paperwork, how does the product help a professional spot a missing record or a figure needing clarification?',
    'Reducto Atlas can sort the uploaded records, extract the relevant dates and amounts, and compare the packet with an agreed checklist. A professional receives a source-linked preparation sheet and specific follow-up items, so the client conversation can start with the gaps rather than another search through the uploads.',
    'Home-sale paperwork entering client collaboration and professional preparation.',
    'Sort records, extract cited dates and amounts, compare with an explicit checklist.',
    'Preparation sheet and specific client follow-up items.',
    'Uses his attributable home-sale interview and earlier evaluation involvement; detailed portal ownership from secondary sources is not asserted.')

add('Subin Krishna C',
    'Your profile explicitly calls out Document AI, NLP and generative AI as areas of specialization.',
    'When a table extraction looks wrong, how much work does it take to separate a layout error from a field-selection error?',
    'Reducto’s APIs preserve table structure and return extracted fields with source locations, giving you the row and page behind a suspect value. Atlas can then apply the packet checks and collect exceptions for review, so you can debug document preparation separately from the downstream agent’s response.',
    'Debug table and field extraction failures before downstream agent use.',
    'API table parsing and source-linked extraction; Atlas configured checks and exception review.',
    'Inspectable rows, source locations and reviewable exceptions.',
    'Direct Document AI specialization supports a detailed engineering conversation; no specific H&R document class is assigned to him.')

add('Maggie Griffith',
    'Aubrey’s Finance Forward announcement names you as the director leading Finance Transformation and AI Enablement.',
    'For a recurring finance review, which supporting-document checks do colleagues still repeat before a schedule is ready for approval?',
    'In Reducto Atlas, you can build those preparation checks around the supporting files and group the results into a review schedule. Reviewers see the source-backed figures and unresolved differences together, giving Finance Forward a consistent preparation standard that colleagues can follow and refine.',
    'Create a repeatable finance preparation standard before approval.',
    'Gather supporting figures, group by schedule and apply agreed checks.',
    'Review schedule with evidence and unresolved differences.',
    'Her transformation and enablement role makes repeatability and colleague adoption more relevant than a generic extraction pitch.')

add('Kyle Donaldson',
    'Your US Tax technology role and Enterprise AI panel participation span the systems behind different tax experiences.',
    'Where do assisted and DIY applications need different handling when the same document produces an uncertain or conflicting result?',
    'Reducto’s APIs provide structured document facts for application-controlled flows; Atlas adds packet comparisons and a review workspace where that extra preparation is useful. That gives the architecture team two distinct ways to handle the evidence, rather than forcing an interactive DIY flow and an assisted review process into one design.',
    'Choose API versus workflow handling across assisted and interactive tax applications.',
    'Structured extraction for application flows; configured packet checks and human review for suitable workflows.',
    'A clear capability boundary for the two experience types.',
    'Fits US Tax technology scope and acknowledged latency differences; does not promise embedded Atlas review or equal performance across channels.')

add('Chris Linderwell',
    'Your published portfolio includes AI Tax Assist, Online and Tax Pro Review, where self-service can lead into expert help.',
    'When a complex upload moves from the customer to a tax expert, what context has to be assembled again before review can begin?',
    'Reducto can prepare the document facts and source references through its APIs, with Atlas available for packet-level checks and exception preparation. The expert handoff can contain the relevant evidence and unresolved items together, helping the product team carry useful context from self-service into review.',
    'Preserve useful evidence as a digital customer moves to Tax Pro Review.',
    'API facts and citations; optional Atlas packet checks and exception preparation.',
    'Expert handoff containing document context and unresolved items.',
    'Directly tied to verified digital and Tax Pro Review scope; it acknowledges existing AI rather than proposing replacement.')

add('Jason Lenhart',
    'H&R Block’s leadership announcement described your engineering remit across scalable consumer and small-business products.',
    'Which document capabilities do those product teams maintain separately beyond extraction, such as packet checks or preparation for human review?',
    'Reducto Atlas combines document classification, configured comparisons and exception review in one workflow your teams can inspect. Engineering gets a defined preparation process and structured result to build around, making the reusable work clearer when deciding which parts belong in your applications and which do not need rebuilding.',
    'Engineering build-versus-buy boundary for recurring document preparation.',
    'Configured classification, cross-document comparison and exception review.',
    'Inspectable preparation process and structured result.',
    'Broad engineering leadership supports reuse and maintenance relevance without attributing ownership of Bob’s team or a purchasing decision.')

add('Sameer Agarwal',
    'H&R Block’s published Azure Form Recognizer work and your Adobe platform session both connect document data with existing enterprise applications.',
    'After classification and extraction, where does checking consistency across documents still fall between the platform and the application teams?',
    'Atlas can group the extracted packet, run agreed comparisons and prepare the mismatches with links to the supporting pages. Reducto makes that checking step explicit, so the platform and application owners can work from the same facts and exceptions without treating extraction as the end of the process.',
    'Ownership boundary between existing extraction platforms and application-level packet checks.',
    'Group related records and run explicit cross-document comparisons.',
    'Common facts and source-linked mismatches for both owners.',
    'Uses historical Azure and platform work without treating the older portfolio or reporting lines as current; respects the existing Microsoft investment.')

add('Rob Horrobin',
    'H&R Block’s appointment announcement described your remit across data science, analytics and machine-learning implementation.',
    'When document-derived numbers enter an analytical workflow, how does an analyst trace an unexpected result back to the supporting records?',
    'Reducto can extract source-linked figures, and Atlas can group them into a reconciliation table with explicit differences flagged. Analysts receive the numbers alongside their evidence, making it easier to investigate a suspect input before interpreting the result or passing it to a business team.',
    'Investigate document-derived analytical inputs before business interpretation.',
    'Extract cited figures and reconcile explicitly related records.',
    'Reconciliation table with source-backed inputs and differences.',
    'Matches published analytics and implementation work; does not invent document ownership or reactivate the existing finished/skipped enrollment.')

add('Janae Nicholson',
    'Your hiring posts describe a team developing and deploying AI and ML in production systems.',
    'When a production input comes from documents, how do you decide which uncertain cases need human review before downstream use?',
    'A Reducto Atlas workflow can apply your team’s preparation checks and separate flagged records for review, with the underlying document evidence attached. The team receives a consistent set of accepted facts and unresolved cases, giving engineers and reviewers the same concrete standard for that production handoff.',
    'Team standard for document-input acceptance and human review.',
    'Configured preparation checks with source evidence and conditional exception handling.',
    'Accepted facts and unresolved cases separated for the downstream handoff.',
    'Her production ML team-building activity supports a team-level quality process, not an assertion that her team handles brokerage packets.')

add('Vijay Velusamy',
    'Your description of platform-first, specification-driven engineering makes the contract around a document capability especially relevant.',
    'What must a document output include before another team can use it without reconstructing the source or guessing what still needs review?',
    'Reducto’s APIs return structured fields and source references; Atlas can add configured packet checks and explicit exception output. That gives platform teams concrete facts, provenance and unresolved items to define in the application contract, rather than leaving every consuming team to interpret an extraction response on its own.',
    'Specify a reusable document output contract for consuming applications.',
    'API extraction and citations plus Atlas packet checks where needed.',
    'Defined fields, source provenance and explicit unresolved items.',
    'Fits self-described specification-driven platform work; versioning, idempotency and correction synchronization are not represented as built-in guarantees.')

add('Maria Clarissa Fionalita 房珊珊',
    'Your background combines accounting and taxation with LLM work on generating reports from evidence.',
    'When an AI-written preparation summary combines several documents, how do you catch an omitted fact or a statement the sources do not support?',
    'In Reducto Atlas, a document agent can work from extracted facts and the source files to draft a structured preparation summary. Pairing it with explicit missing-item and consistency checks gives a reviewer the supporting evidence and open questions, so they can assess the narrative before it becomes part of a client handoff.',
    'Review factual support in a generated preparation narrative.',
    'Agent drafting from source files and fields, with configured missing-item and factual checks.',
    'Draft structured summary accompanied by evidence and open questions.',
    'Connects her accounting background and historical LLM capstone without asserting her employer deploys that project or owns a tax-document agent.')

add('Aditya Ajith',
    'Your posts about AutoGen and human feedback discuss how agents work together and where people should intervene.',
    'When a document tool returns conflicting evidence, what does the next agent receive so it knows what still needs a person’s judgment?',
    'Reducto Atlas can prepare source-linked facts, apply explicit comparisons and collect unresolved items for human review before the next handoff. The agent developer gets a clearer input than a single plausible answer: the evidence available, the check results and the questions that remain open.',
    'Agent-to-agent document tool handoff when evidence conflicts.',
    'Prepare cited facts and check outputs; collect unresolved items for human review.',
    'Evidence, check results and open questions as distinct inputs.',
    'His attributable AutoGen and human-feedback interests support the discussion; no H&R production agent ownership is implied.')

add('Van Cline',
    'Your small-business portfolio brings accounting, payroll, invoicing, payments and advisory products together.',
    'Beyond the bank feeds and capture tools already in place, what has to happen before scattered client records are ready for an advisor?',
    'Reducto Atlas can organize receipts and statements by client and period, compare agreed totals and prepare a reviewed exception schedule. The accounting or advisory team receives the outstanding records and differences together, helping the product team improve readiness across services rather than add another receipt-capture step.',
    'Cross-service readiness of small-business client records.',
    'Group receipts and statements by client and period; compare explicit totals and expected records.',
    'Reviewed exception schedule supporting service readiness.',
    'Fits his combined accounting and advisory portfolio while acknowledging existing feeds and receipt capture; exact readiness ownership is a discovery question.')

add('David Longnecker',
    'Your posts about AI-powered small-business advisory emphasize useful insights alongside the human client relationship.',
    'Before an advisor meets a client, how are the supporting records turned into a brief that distinguishes facts from questions to explore?',
    'A Reducto Atlas document agent can prepare a draft client brief from the supplied records, with extracted evidence and unresolved discrepancies alongside it. The advisor gets a starting point for the conversation and a focused follow-up list, while keeping interpretation and recommendations in the human relationship.',
    'Prepare a fact-grounded brief for a small-business advisory conversation.',
    'Organize records, extract source-linked facts and draft a brief with unresolved items.',
    'Draft client brief and focused follow-up list.',
    'Directly reflects his own AI-advisory hiring posts without claiming that he owns accounting intake or that an AI agent gives advice.')

add('Melissa Alger',
    'Your post about testing the tax-professional experience brings a practitioner’s perspective to product decisions.',
    'When a document packet looks ready, which checks does a tax pro repeat before they feel comfortable using the prepared facts?',
    'Reducto Atlas can put those preparation checks next to the extracted facts and their source pages, with discrepancies gathered for review. A tax pro can inspect and correct the handoff in one review workspace, giving you a concrete way to judge whether the preparation is useful in an actual appointment.',
    'Practitioner acceptance and correction of prepared document facts.',
    'Configured preparation checks with source-linked facts in the Atlas review workspace.',
    'Inspectable, correctable handoff with explicit discrepancies.',
    'Her public practitioner credentials and historical first-person testing post support this practical acceptance question; no embedded H&R interface is promised.')

add('Julia Starchevsky',
    'Your Retail Systems hiring post connects digital client experiences with support for the people delivering the service.',
    'When an uploaded packet needs clarification, how do the client and the associate get the same specific list of what is missing?',
    'Reducto Atlas can classify the uploads and compare them with the record list your process requires, then prepare the gaps for an associate to review. The resulting checklist gives the product team a concrete handoff to design around, with document evidence behind each item rather than a vague request to upload more.',
    'Clarification handoff from retail document intake to associate/client communication.',
    'Classify uploads and compare with an approved expected-record list.',
    'Specific reviewed missing-item checklist.',
    'Tied to her attributed client/workforce product statement; delivery into existing retail systems remains an implementation question.')

add('Mark Darling',
    'Your retail remit spans company and franchise offices, where preparation has to support the client consultation.',
    'After the collection and entry work already automated, which document checks still interrupt an appointment or send a professional back to the client?',
    'Reducto Atlas can prepare a packet against agreed office standards and put missing records or conflicting figures into a focused review list. Professionals get the exceptions to resolve before the conversation, giving operations a repeatable preparation step across offices while leaving tax judgment with the tax pro.',
    'Consistent preparation before client consultation across retail offices.',
    'Apply agreed packet standards and surface missing records or conflicting figures.',
    'Focused pre-consultation exception list.',
    'Connects official retail operations scope to preparation consistency; no unmeasured capacity or savings result is asserted.')

add('Piritta van Rijn',
    'Your post about co-creating with tax professionals connects product decisions directly to the work they do with clients.',
    'When tax pros ask for a better document handoff, how do you separate another extracted field from preparation that actually helps the conversation?',
    'With Reducto Atlas, a product team can configure a packet’s preparation checks and give tax pros the source evidence, discrepancies and follow-up items together. That makes the proposed change tangible for co-design: professionals can show which parts help them prepare and which still create unnecessary review.',
    'Co-design a useful preparation handoff with tax professionals.',
    'Configure packet checks and prepare evidence, discrepancies and follow-up items.',
    'Tangible preparation output for product/professional co-design.',
    'Uses her own co-creation activity and product remit, rather than assuming ownership of the assisted brokerage workflow.')

add('Scott Manuel',
    'Your published remit brings AI, product engineering, operations and data science into the same operating agenda.',
    'When those teams automate document work, how do they agree what is ready for use and who owns the remaining exceptions?',
    'Reducto Atlas can make the preparation sequence explicit: organize the records, apply agreed checks and present unresolved items for human review. Operations and engineering get a shared view of the evidence and remaining work, making accountability at the handoff clearer before the output moves into a business process.',
    'Cross-functional accountability for document readiness and exceptions.',
    'Configured preparation and checks followed by human exception review.',
    'Shared view of evidence and remaining work.',
    'His official cross-functional scope supports accountability across teams; no sponsorship or budget is inferred.')

add('Aubrey Holden',
    'Your Finance Forward announcement adds finance transformation and AI enablement to your Corporate Tax leadership.',
    'For a tax review package, how do reviewers separate figures supported by the underlying schedules from differences that still need an explanation?',
    'Reducto Atlas can assemble source-linked figures across the supporting files, compare agreed totals and flag unexplained differences for review. Corporate Tax receives a reconciliation package with the evidence behind each item, so the reviewer can concentrate on the tax position and approval rather than rebuilding the support.',
    'Corporate Tax review of support and unexplained reconciliation differences.',
    'Extract supporting figures, group related schedules and compare explicit totals.',
    'Source-backed reconciliation package for professional approval.',
    'Distinct from Maggie’s team preparation standard: this angle addresses Aubrey’s confirmed Corporate Tax review responsibility; the specific process remains hypothetical.')

add('Cheyanne Swarthout',
    'Colleagues’ accounts of your AI Democratization and Operational Excellence work connect associate adoption with how the work gets done.',
    'When colleagues adopt an AI workflow, how do they learn the same document-preparation checks and recognize when an exception needs review?',
    'Atlas lets a team build its preparation rules into the document workflow and show the evidence behind flagged items. Reducto gives colleagues a common checklist and review process to follow, making the operating standard concrete enough to use in training rather than relying on each person’s prompt.',
    'Translate associate AI adoption into a teachable operating standard.',
    'Encode preparation rules and expose flagged evidence for human review.',
    'Common checklist and review process for training.',
    'Grounded in attributed operational excellence and AI-democratization activity; no unsupported formal title or training program ownership is claimed.')

add('Kevin Kelley',
    'Your Reimagining Assistance post connects frontline observations with the consultation roadmap and work across training, product and operations.',
    'At the start of a consultation, what document uncertainty still forces a professional to stop and ask the client for clarification?',
    'Reducto Atlas can turn the uploaded packet into a preparation sheet with cited facts, conflicting amounts and missing items against an agreed list. The professional receives specific questions to resolve before the appointment, giving frontline teams a practical way to improve the transition from preparation to consultation.',
    'Frontline transition from packet preparation into a consultation.',
    'Prepare cited facts and explicit missing/conflicting items.',
    'Pre-appointment preparation sheet with specific client questions.',
    'Uses his first-person program and frontline collaboration account; no buying authority or existing document bottleneck is assumed.')

add('Bernard Jansen',
    'Your comment on Kevin Kelley’s Reimagining Assistance work describes the test-and-learn effort behind the proof of concept.',
    'As a new preparation process reaches more offices, how do you keep the document checks consistent while allowing staff to handle unusual cases?',
    'Reducto Atlas can run an agreed preparation checklist and separate exceptions from the records that meet it, with source evidence available for review. The program team gets a repeatable starting point for each office, while the unusual cases remain visible for staff to resolve and feed back into the process.',
    'Repeatable preparation with a clear exception path as a process spreads across offices.',
    'Apply explicit checklist checks and distinguish passing records from review cases.',
    'Consistent preparation output and visible unusual cases.',
    'Participation in Reimagining Assistance is sourced; scaling ownership is posed as a process question rather than attributed to an unverified manager title.')

add('Andy Phillips',
    'H&R Block describes The Tax Institute as supporting tax professionals and the technology they use.',
    'When a packet contains conflicting information, how do you distinguish a factual discrepancy to surface from a tax question that needs expert interpretation?',
    'Reducto Atlas can extract the stated facts, compare the fields your experts specify and gather the conflicting passages for review. The Institute’s team gets an evidence brief with the unresolved tax questions kept explicit, making it easier to guide the professional without letting a document agent choose the tax treatment.',
    'Separate factual discrepancy preparation from tax-law interpretation.',
    'Cited fact extraction and expert-defined comparisons; assemble conflicting passages.',
    'Evidence brief with unresolved tax questions.',
    'Fits confirmed Tax Institute support responsibilities; no tax notice service ownership or autonomous advice is asserted.')

add('Alison Flores',
    'Your guidance in H&R Block’s 2026 quotesheet explains changing tax forms and what filers need to understand.',
    'When a form changes, how does the content team compare the new wording with the prior version and find the passages needing expert review?',
    'A Reducto Atlas workflow can extract selected sections from both versions, compare the specified fields and prepare a source-linked change table. Your team gets the wording and differences together before updating guidance, with tax interpretation and publication approval staying with the content experts.',
    'Prepare tax-form version changes for content review.',
    'Extract selected sections from paired versions and compare specified fields.',
    'Source-linked change table for expert guidance updates.',
    'Her published changing-form guidance and tax-content leadership support this research preparation use case; no automatic detection of all legal changes is promised.')

add('John Towle',
    'The Fund Her Future announcement connects your work with small-business support across tax, bookkeeping, payroll and compliance.',
    'Before a small-business client moves between those services, who checks that the records cover the right periods and the outstanding requests are clear?',
    'Reducto Atlas can organize the supplied records by client and period, check an agreed service checklist and prepare the outstanding items for review. The receiving team gets a readiness sheet instead of another undifferentiated file bundle, helping operations make the service handoff more consistent.',
    'Readiness handoff between small-business services.',
    'Organize records by client/period and compare with a service-specific expected list.',
    'Readiness sheet with outstanding record requests.',
    'Connects his recent named small-business support work to routing and service handoffs; does not designate him the readiness owner.')

add('Gina Donnici',
    'Your recruitment post for the DIY State Regulatory team connects product work with state-specific requirements.',
    'When a state updates a form or instruction, how are the changed inputs and open questions prepared for product and tax experts to review?',
    'Reducto Atlas can extract selected requirements from the old and new documents and assemble a comparison table with source references. The product team receives a focused change list to review with tax experts before updating the DIY journey, rather than treating an agent’s reading as the regulatory decision.',
    'Prepare state-form and instruction changes for product/tax review.',
    'Extract specified requirements from paired documents and organize differences.',
    'Source-linked change list with open questions.',
    'Uses her historical state-regulatory hiring activity with no claim of present exact title or regulatory interpretation automation.')

add('Lauren Fallon',
    'Your product work sits in H&R Block’s DIY consumer-tax portfolio, where customers prepare and check their own information.',
    'If an uploaded document needs clarification, how does the customer learn which information was found and what they still need to provide?',
    'Reducto’s APIs can prepare structured fields and source references for an application’s upload experience; Atlas can add packet checks when a review workflow is needed. That gives the product team concrete found, missing and uncertain items to design around, instead of leaving the customer with a generic upload failure.',
    'Clarification feedback after document upload in a DIY product.',
    'API fields/citations and optional Atlas checks against explicit packet expectations.',
    'Found, missing and uncertain items for product design.',
    'Role-based hypothesis only: provider and secondary directory support DIY title, but no individual intake responsibility is established.')

add('Jeff Herman',
    'Your Codecademy biography connects your H&R Block work on automated systems with LLM and generative-AI expertise.',
    'When an automated workflow uses document-derived data, how do you identify whether an unexpected result came from the source input or the model?',
    'Reducto’s APIs provide structured values with source locations, and Atlas can prepare explicit consistency checks before those values move downstream. A data scientist can inspect the suspect input and its evidence separately from the model output, making error analysis more concrete than tracing back from the final response.',
    'Attribute errors between document input preparation and downstream model behavior.',
    'Source-linked extraction plus explicit pre-use consistency checks.',
    'Inspectable input facts and evidence for error analysis.',
    'Supported automated-systems and GenAI expertise; document ownership remains unverified. Missing work email blocks enrollment, not these field updates.')

add('Ian Thompson',
    'Your public NLP and graph-project background focuses on relationships that are harder to capture in a flat text response.',
    'When facts span several documents, how do you distinguish a real contradiction from two values referring to different entities or periods?',
    'Atlas can group records by the identifiers and periods you define, then compare the relevant fields with source references attached. Reducto gives the reviewer a structured set of related facts and specific differences to investigate, keeping unrelated records out of the same comparison when the matching rules distinguish them.',
    'Match entities and periods before comparing cross-document facts.',
    'Group using configured identifiers and periods; compare specified factual fields.',
    'Related fact set and cited differences for investigation.',
    'Fits named NLP/graph interests without asserting production graph architecture, native graph integration or tax-document ownership.')

add('Mark White',
    'Your published text-classification and LLM tool-use experiments explore how models turn text into useful decisions.',
    'When a classifier works on document text, how do you inspect whether a mistake came from the label choice or the way the page was prepared?',
    'Reducto’s parsing API preserves document structure and table content so the input can be inspected before classification. Atlas can organize documents by type and collect the exceptions for review, giving you a clearer separation between preparation errors and model errors when investigating a mislabeled record.',
    'Inspect preprocessing versus label-selection failures in document classification.',
    'API structure-preserving parsing; Atlas classification and configured exception review.',
    'Inspectable prepared input and organized exceptions.',
    'Grounded in historical personal classification experiments, not attributed as current employer work or a known production issue.')

add('Vivek K S',
    'Your profile places your work at the intersection of data engineering and generative AI.',
    'When documents feed a data pipeline, how much preparation is needed to give downstream teams consistent fields and a route back to the source?',
    'Reducto’s APIs convert the files into structured records with source references; Atlas can group related records and run agreed checks before review. The data team gets a defined set of fields and unresolved items to map into its pipeline, rather than asking every downstream consumer to interpret raw document text.',
    'Prepare a consistent document-derived record for downstream data consumers.',
    'API structured extraction and provenance, with optional Atlas grouping and checks.',
    'Defined records and unresolved items for downstream mapping.',
    'Role-based technical hypothesis; no current tax-document project or native pipeline integration is claimed. Missing work email does not prevent field updates.')

add('Rajan John',
    'Your Fabric community work and enterprise-data focus connect integration, analytics and AI around a shared data foundation.',
    'As document facts enter that foundation, how do consumers see which records belong together and where a disputed number came from?',
    'Reducto Atlas can group documents by an agreed business key and prepare a reconciliation table with source-linked figures. Your data team gets a clear record of the related evidence and exceptions to map into the platform, making lineage inspectable without assuming the document’s text alone defines the data contract.',
    'Business-key grouping and provenance at an enterprise data handoff.',
    'Configured document grouping and reconciliation with source-linked figures.',
    'Evidence-backed reconciliation table for downstream mapping.',
    'Grounded in his data-platform and Fabric activity; no native Fabric connector, automatic correction propagation or verified exact title is claimed.')

add('Helen Robb',
    'Your published Spruce product work focuses on financial wellbeing through the mobile banking experience.',
    'Where support does need a statement or other client document, how is the relevant evidence prepared before a specialist reviews the case?',
    'For that kind of support workflow, Reducto Atlas can organize the supplied files and prepare selected dates, amounts and unresolved inconsistencies with their sources. A specialist receives a focused evidence sheet for the conversation, while your team defines whether the process is useful and keeps every account decision in its existing controls.',
    'Conditional evidence preparation for a Spruce support process.',
    'Organize files, extract specified facts and prepare explicit inconsistencies for review.',
    'Focused specialist evidence sheet.',
    'Adjacent role-based hypothesis only: a recurring Spruce document process is not verified; the question establishes whether one exists, with no banking decision automation.')

add('Andrew Bussone',
    'Your posts about Coupa, digitization and process improvement overlap with the cross-functional Finance Forward work Aubrey described.',
    'Around the purchasing tools already in place, which invoice-support differences still need someone to gather files and explain the mismatch?',
    'Reducto Atlas can compare the specified invoice and supporting-order fields, then prepare a source-linked variance schedule for review. The finance or procurement team gets the differences and evidence together before acting in its purchasing system, rather than another capture tool or an agent making the approval decision.',
    'Invoice support preparation around existing procurement automation.',
    'Compare agreed invoice/order fields and gather cited variances.',
    'Variance schedule for finance/procurement review.',
    'Uses his Coupa/process interests and named Finance Forward participation without inventing AP ownership or claiming a Coupa integration.')

add('Bruce Daise',
    'Your legal-team hiring post brings privacy, data security and AI into the same role.',
    'When reviewing a document-AI use case, how do you trace a proposed output back to the personal information and source passages it actually uses?',
    'Reducto can prepare structured facts with source references, and Atlas can apply explicit checks before a person reviews the result. That gives a privacy reviewer concrete inputs and outputs to examine when setting the permitted use, with Atlas-specific access and retention requirements assessed against the chosen workflow.',
    'Privacy review of the information actually used in a document-AI output.',
    'Source-linked structured preparation and configured checks with human review.',
    'Concrete evidence inputs and outputs for permitted-use assessment.',
    'Based on his own privacy/security/AI hiring activity; no blanket security, retention, redaction or compliance guarantee is offered.')

add('Dara Redler',
    'Your official remit brings legal, risk, information security and The Tax Institute together.',
    'When document automation surfaces a discrepancy, how do those teams define the boundary between preparing the evidence and making the professional decision?',
    'Reducto Atlas can assemble cited facts and run the comparisons your experts specify, leaving unresolved items for human review. The operating team receives an evidence package with the open questions explicit, giving legal and tax leaders a concrete workflow in which to define responsibility and approval boundaries.',
    'Define accountable professional decision boundaries around document preparation.',
    'Assemble cited facts and expert-specified comparisons for human review.',
    'Evidence package with explicit unresolved questions.',
    'Fits verified governance and Tax Institute remit; does not position her as an operating buyer or claim the workflow enforces every governance requirement.')

add('Phillip Miller',
    'Your agent-security webinar listing focuses on governance of agentic applications, beyond the model itself.',
    'For a document-backed agent, what evidence does your review team need to understand the input, the configured checks and the human handoff?',
    'Reducto Atlas makes those preparation steps inspectable and presents extracted facts with source references and flagged exceptions. Security reviewers can examine a concrete document workflow and its outputs while assessing the required access, retention and deployment controls, rather than relying on an extraction API’s approval to cover the whole application.',
    'Security review of the complete document-agent application boundary.',
    'Inspectable configured preparation with source references and exceptions.',
    'Concrete workflow and evidence output for security assessment.',
    'Uses attributable agentic-security participation and CISO appointment; Atlas controls must be confirmed for the specific deployment, not inherited from API assurances.')

add('Monika Mehrotra',
    'H&R Block’s leadership announcement connects your operations and technology work with financial products, infrastructure and global systems.',
    'When an operations case needs supporting documents, how does it reach the right specialist with the relevant evidence already organized?',
    'A Reducto Atlas workflow can classify the supplied records, prepare the selected facts and route flagged items into review. The operations team gets a consistent evidence package for the specialist handoff, making the preparation work explicit across teams before it is connected to any existing case system.',
    'Consistent specialist evidence handoff in an operations process.',
    'Classify records, prepare selected facts and conditionally surface review cases.',
    'Consistent evidence package for specialist handling.',
    'Role-based hypothesis across her published operations portfolio, not assisted extraction ownership, automatic fraud decisions or a promised case-system integration.')

add('Tiffany Mason',
    'Aubrey Holden credited your support for Finance Forward’s transformation and AI-enablement work.',
    'As Finance considers document automation, which preparation checks must remain visible before a reviewer can stand behind the numbers?',
    'Reducto Atlas can assemble figures from supporting records, apply agreed reconciliations and present the exceptions with their source evidence. Finance gets a review schedule that shows what supports the numbers and what still needs explanation, giving the transformation work a concrete output to assess before attaching a savings claim.',
    'Financial accountability for prepared figures within Finance Forward.',
    'Assemble source figures and configured reconciliations for review.',
    'Supported review schedule with unexplained items explicit.',
    'Connects acknowledged Finance Forward support to finance-review accountability; no economic-buyer status, measured savings or displaced payroll is asserted.')

add('Brian Bustos',
    'Your portfolio describes assisted-tax workflows, MyBlock foundations and tools connecting clients with tax professionals.',
    'When a tax pro encounters a questionable figure, how does the experience help them see its source and understand what needs correcting?',
    'Reducto’s APIs can supply structured fields and source locations for an application’s review experience; Atlas adds configured packet checks where useful. The design team gets a specific evidence-and-exception handoff to work with, so the correction flow can be designed around the professional’s task rather than an unexplained AI result.',
    'Design the source-inspection and correction experience for a questionable figure.',
    'API structured fields/source locations and optional Atlas packet checks.',
    'Concrete evidence and exception handoff for interaction design.',
    'Grounded in his own assisted workflow portfolio; does not promise embedded Atlas UI or assign an old design title as current.')

add('Mike Halvorsen',
    'In your People of Product interview, you discussed trust in AI and routing complex interactions to a human expert.',
    'When a document question reaches that expert, what context needs to come with it so the client does not have to start over?',
    'Reducto Atlas can prepare the relevant source facts, conflicting information and unanswered questions into a brief for the specialist. The human receives the evidence behind the handoff, giving the customer-experience team a concrete way to preserve context while keeping the expert visible and responsible for the advice.',
    'Preserve client context during an AI-to-human expert handoff.',
    'Prepare source facts, conflicts and unanswered questions into a specialist brief.',
    'Evidence-backed specialist brief preserving conversation preparation.',
    'Directly tied to his attributable 2026 interview on AI trust and expert routing; no ownership of extraction or funded document project is inferred.')

add('Ben Kite',
    'Your AI and ML solutions remit brings the quality of prepared inputs into the same conversation as model behavior.',
    'When an AI solution uses figures from several documents, what does a reviewer need to see before accepting the assembled result?',
    'Reducto Atlas can gather the stated figures, compare the relationships you specify and present a source-linked reconciliation table for review. Your team gets the supporting values and unresolved differences alongside the result, making it easier to judge whether the output is ready for use rather than relying on a plausible explanation.',
    'Human acceptance of an AI-assembled multi-document result.',
    'Gather cited figures, perform specified comparisons and prepare a reconciliation table.',
    'Reviewable result with source values and unresolved differences.',
    'Explicit role-based hypothesis based on provider AI/ML Solutions title and public affiliation; current document responsibilities remain unverified. Historical semTable authorship is not used as a recent trigger.')

assert len(entries) == 50
assert {x['name'] for x in entries} == set(selected)
edits = json.loads((ROOT / 'copy-edits.json').read_text())
edit_fields = {'hook': FIELDS[0], 'pain': FIELDS[1], 'solution': FIELDS[2]}
for e in entries:
    for key,value in edits.get(e['name'],{}).items():
        e['proposed'][edit_fields[key]] = value
    if e['name'] == 'Tiffany Mason':
        e['business_rationale'].update({
            'task_handoff_or_decision':'Leadership visibility into readiness across finance review packages.',
            'document_work':'Group supporting records by package; apply explicit expected-support and reconciliation checks.',
            'useful_output':'Consistent overview of ready packages and outstanding evidence.',
            'job_relevance':'Connects acknowledged Finance Forward support and CFO responsibility to review-readiness visibility; no economic-buyer status or measured savings is asserted.'
        })
for e in entries:
    assert e['first_name'], e['name']
    p = e['proposed']
    assert p['Persona_Pain__c'].count('?') == 1
    assert p['Persona_Pain__c'].endswith('?')
    assert not any(re.search(r'https?://|\b(?:pilot|evaluate|evaluation)\b|\{\{', v, re.I) for v in p.values()), e['name']
    e['subject'] = 'question on H&R Block documents'
    e['full_email'] = '\n\n'.join([
        'Hi ' + e['first_name'] + ',', *[p[f] for f in FIELDS],
        'Open to connecting for 15 minutes next week?', 'Best,\nVinnie'
    ])
    task = tasks.get(e['nooks_id'])
    draft = task.get('email') if task else None
    e['preview_basis'] = 'existing draft with merge fields locally substituted' if draft else 'existing sequence template; no current draft'
    if draft:
        e['existing_task_id'] = task['id']
        e['existing_email_id'] = draft['id']
        e['full_email'] = draft['bodyText']
        replacements = {'first_name':e['first_name'], 'company_name':'H&R Block', 'sender.first_name':'Vinnie', **{'contact.'+k:v for k,v in p.items()}}
        for k,v in replacements.items():
            e['full_email'] = e['full_email'].replace('{{'+k+'}}',v)
        assert '{{' not in e['full_email'], e['name']
    e['word_count'] = len(e['full_email'].split())
    e['changed_fields'] = {f: p[f] for f in FIELDS if p[f] != e['before'][f]}

(ROOT / 'proposed-replacements.json').write_text(json.dumps(entries, ensure_ascii=False, indent=2) + '\n')
with (ROOT / 'final-fields.csv').open('w') as f:
    w = csv.DictWriter(f, fieldnames=['name','salesforce_id','nooks_id','first_name','email',*FIELDS,'word_count'])
    w.writeheader()
    w.writerows({**{k:e[k] for k in ['name','salesforce_id','nooks_id','first_name','email','word_count']},**e['proposed']} for e in entries)

md = ['# H&R Block — 50 finished Atlas emails', '',
      'Prepared November 17, 2026. These are local assembled previews using the existing Nooks subject, greeting, three Salesforce fields, CTA and sender name. They are not sent emails or proof of live Nooks rendering. The Nooks composer may append the sender’s saved signature.', '',
      'The cohort remains the 50 explicitly selected contacts. Kyle’s existing literal greeting is preserved; other greetings use the existing Nooks first name. Research notes and caveats appear separately below each finished email.', '']
for i,e in enumerate(entries,1):
    md += [f"## {i}. {e['name']}", '', f"**Subject:** {e['subject']}", '', e['full_email'], '',
           f"[Salesforce contact]({e['salesforce_url']}) · {e['word_count']} words", '',
           '**Business relevance and evidence — outside the email**', '']
    md += [f"- **{k.replace('_',' ').capitalize()}:** {v}" for k,v in e['business_rationale'].items()]
    md += [f"- **Caveats:** {e['research_caveats']}"]
    for s in e['sources']:
        url = s.get('url_or_path') or s.get('url') or s.get('path')
        source_label = f'[Source]({url})' if url and url.startswith('http') else str(url)
        md.append(f"- **Source:** {source_label} · event/source date: {s.get('event_date',s.get('date','undated'))}; {s.get('evidence','')}")
    md += ['']
(ROOT / 'all-50-finished-emails.md').write_text('\n'.join(md)+'\n')
sections = ''.join('<section><h2>'+html.escape(e['name'])+'</h2><p class="subject">Subject: '+html.escape(e['subject'])+'</p><div class="email">'+html.escape(e['full_email'])+'</div><p class="note">Local assembled preview · '+str(e['word_count'])+' words · <a href="'+e['salesforce_url']+'">Salesforce</a></p></section>' for e in entries)
(ROOT / 'all-50-finished-emails.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>H&R Block — 50 finished Atlas emails</title><style>body{font:16px/1.6 system-ui;max-width:820px;margin:40px auto;padding:0 24px;color:#172126}section{border-top:1px solid #ccd6d8;padding:20px 0 32px}.email{white-space:pre-wrap}.subject{font-weight:600}.note{font-size:13px;color:#5d6e73}h1{line-height:1.2}</style><h1>H&R Block — 50 finished Atlas emails</h1><p>November 17, 2026 · Local assembled previews using the existing Nooks template. No emails sent. Research, caveats and writeback evidence are in the companion Markdown and JSON files.</p>'+sections+'</html>')
print(json.dumps({'contacts':len(entries),'changed_fields':sum(len(e['changed_fields']) for e in entries),'word_count_range':[min(e['word_count'] for e in entries),max(e['word_count'] for e in entries)]}))
