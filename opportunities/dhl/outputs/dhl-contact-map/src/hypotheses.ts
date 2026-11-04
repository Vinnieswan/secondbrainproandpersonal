export type HypothesisArea = {
  id: string; name: string; scope: string; context: string;
  problems: { persona: string; statement: string }[];
  hypotheses: { title: string; problem: string; help: string; question: string; measure: string }[];
};

export const hypothesisAreas: HypothesisArea[] = [
  {
    id: 'forwarding', name: 'Global Forwarding',
    scope: 'The end-to-end forwarding operation',
    context: 'Emon describes separate country systems and adoption decisions. Pair a common document-data capability with one operating sponsor and a first country adopter.',
    problems: [
      { persona: 'Country manager', statement: 'Inconsistent shipment documents may force local teams to re-key information and resolve exceptions, making service levels and cost per shipment harder to control.' },
      { persona: 'CIO', statement: 'Different local document tools and interfaces may create repeated integration work and make a shared data standard difficult to maintain.' },
      { persona: 'CEO', statement: 'Growth across markets may add processing effort faster than capacity. Fragmented workflows could make it difficult to scale productivity gains across the business.' },
    ],
    hypotheses: [
      { title: 'Turn varied shipment documents into consistent data', problem: 'Supplier and customer layouts may produce inconsistent headers and line items.', help: 'Reducto could parse and extract agreed fields into one schema, supplying structured data to the existing forwarding workflow.', question: 'Which document types require the most re-keying before a shipment can move to the next step?', measure: 'Time to usable shipment data; manual touches; field-level accuracy against ground truth.' },
      { title: 'Make document exceptions easier to resolve', problem: 'Teams may spend time locating the source of a missing or incorrect field.', help: 'Field-level source references and bounding boxes could help reviewers inspect extracted values and resolve unclear cases in the receiving application.', question: 'Which exceptions require someone to reopen the original document, and how long does resolution take?', measure: 'Exception rate; review time per exception; incorrect values escaping review.' },
      { title: 'Reuse an extraction component across local systems', problem: 'A successful country pilot may be hard to reuse when other countries have different tools and requirements.', help: 'A shared extraction interface with scoped local schemas could supply existing systems while each country validates its own requirements.', question: 'What would a second country need to reuse the first pilot without replacing its existing workflow?', measure: 'Integration effort; time to add a layout or country; local acceptance results.' },
      { title: 'Test productivity before expanding', problem: 'An attractive demo may not show whether document automation improves operating economics.', help: 'A bounded document set could compare extraction, review and downstream acceptance with the current process before a wider rollout.', question: 'Which operation can provide a baseline and an owner for cost per successfully processed shipment?', measure: 'Total processing and review cost per successful shipment; throughput; downstream rejection rate.' },
    ],
  },
  {
    id: 'gpam', name: 'GPAM',
    scope: 'The application team and its business stakeholders',
    context: 'Emon connects GPAM/iCAP to document management and automation, and describes GPAM supplying tools to operating functions. Confirm current ownership and the receiving-system contract.',
    problems: [
      { persona: 'Country manager', statement: 'A global application may not fit local document formats or systems. Local teams could resist adoption if it adds work or misses country-specific requirements.' },
      { persona: 'CIO', statement: 'The application team may need to support changing layouts, extraction quality and downstream interfaces while managing maintenance effort and deployment requirements.' },
      { persona: 'CEO', statement: 'Investment in central automation may not translate into business value if operating functions and countries do not adopt it or measure its results.' },
    ],
    hypotheses: [
      { title: 'Evaluate a component inside the existing capture stack', problem: 'The team may have difficult document types that its current capture approach handles poorly.', help: 'Reducto could be assessed as an extraction component for a narrow iCAP/application use case, preserving the surrounding workflow and validating the actual interface.', question: 'Which document type or field is hardest for the current application to support reliably?', measure: 'Accuracy on the agreed hard cases; integration effort; accepted output rate.' },
      { title: 'Reduce repeated layout configuration', problem: 'New suppliers and changing layouts may require repeated extraction configuration or maintenance.', help: 'Schema-based extraction could be tested across representative layouts to see whether the same field contract can be reused with less configuration.', question: 'How much effort does a new document layout take today, including later maintenance?', measure: 'Configuration time per new layout; quality on unseen layouts; maintenance effort.' },
      { title: 'Provide traceable data to a review workflow', problem: 'Reviewers may struggle to trust an extracted value if they cannot locate it in the original document.', help: 'Source references and bounding boxes could support the application’s review experience, with unreadable and missing values handled explicitly.', question: 'Which teams need to verify extracted fields, and what evidence must the application show them?', measure: 'Review time; reviewer agreement; unflagged extraction errors.' },
      { title: 'Design adoption around one business outcome', problem: 'A technically useful component may stall without an operating sponsor or a country willing to use it.', help: 'A pilot could connect GPAM, one functional sponsor and one country to an agreed schema, deployment requirement and acceptance measure.', question: 'Who would judge the operating result, and which country would test it with real documents?', measure: 'Time to accepted pilot; adoption by the named operation; cost per accepted document.' },
    ],
  },
  {
    id: 'customs', name: 'Customs',
    scope: 'Customs operations, supported by applications and country teams',
    context: 'Emon identifies Customs as an operating function that draws on GPAM, while warning that countries have different rules and systems. Document extraction is an input to customs workflows, not a customs decision.',
    problems: [
      { persona: 'Country manager', statement: 'Missing or inconsistent invoice and shipment fields may create manual follow-up and processing queues before the local customs workflow can proceed.' },
      { persona: 'CIO', statement: 'Customs applications may need consistent, traceable document data while accommodating different country schemas and existing systems.' },
      { persona: 'CEO', statement: 'Document-related rework may constrain brokerage capacity and service predictability. A global improvement may be difficult to reproduce across different country operations.' },
    ],
    hypotheses: [
      { title: 'Reduce manual preparation of customs data', problem: 'Staff may have to transcribe invoice headers and line items before entering data into customs systems.', help: 'Reducto could extract agreed product descriptions, quantities, weights and other source fields into a schema for the existing preparation workflow.', question: 'Which source fields are re-keyed most often before a customs case reaches the next system?', measure: 'Preparation time per case; manual touches; accuracy on required source fields.' },
      { title: 'Surface missing and ambiguous information earlier', problem: 'Incomplete or unclear source documents may only be noticed late in a case.', help: 'Extraction with explicit missing/unreadable values could supply the application’s validation rules and a human exception queue before downstream submission.', question: 'Which document-data problems create the most follow-up, and when are they detected today?', measure: 'Time to identify an exception; follow-up cycles; document-related downstream rejections.' },
      { title: 'Help reviewers trace values back to the document', problem: 'Brokers may need to reopen documents to check where an entered value came from.', help: 'Field-level source evidence could make the extracted data easier to inspect in the receiving review application.', question: 'Which fields require manual verification, and what source evidence would make review faster?', measure: 'Review time per case; corrections after review; traceability coverage for required fields.' },
      { title: 'Prove one country workflow before reusing it', problem: 'Different country requirements may prevent a single global workflow from working unchanged everywhere.', help: 'A common parsing/extraction layer could be paired with country-specific schemas and application rules, beginning with one country’s approved test set.', question: 'Which country and customs workflow can define the first schema, rules and acceptance criteria?', measure: 'Country-specific acceptance results; time to support another schema; total cost per accepted case.' },
    ],
  },
];
