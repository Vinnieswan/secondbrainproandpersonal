# Dodge Construction <> Reducto — meeting summary

Provider: Granola
Source ID: 537313d0-ec14-4bcd-88f7-7fb6f56b01ab
Source URL: https://notes.granola.ai/d/537313d0-ec14-4bcd-88f7-7fb6f56b01ab
Meeting: 2026-10-14 09:00 America/New_York
Source last updated: 2026-10-16T08:03:44.397-04:00
Original retrieval: 2026-10-27 in this chat; exact call time unavailable
Recovery: 2026-10-28
Coverage: Complete summary section copied from the prior visible Granola get_meetings result; this is an AI-generated meeting summary, NOT a verbatim meeting transcript. No private notes were present. No new meeting research was performed.
Known participants: Vinnie Vaswani (note creator), James (james@reducto.ai), Satyavrat Bondre, Sujit Kumar.

--- BEGIN RECOVERED SUMMARY ---

# Dodge Construction Background and Current Setup

- Exploratory call: evaluating Reducto as a potential alternative to Landing AI
- Use case: processing construction project PDFs (scans, searchable PDFs, handwritten notes, signatures, hierarchical tables, room/building layouts)
- Current pipeline: parse with Landing AI to get Markdown, then extract attributes from that Markdown
- Two systems in production using Landing AI today

# Pain Points with Landing AI

- Extraction accuracy at 80-85%, inconsistent across document types
- Extraction deviates from prompts on certain attributes
- Hierarchical tables (parent/child/subchild) parsed poorly, causing downstream extraction failures
- No reliable extraction-level confidence scoring
  - Built a custom confidence model internally, but it’s a workaround
  - Core need: token-level confidence scores for exact extracted values (e.g. “Bill of Rights” as a phrase), not just parse-level or bounding-box-level
  - Without this, routing decisions (human review vs. automated) are guesswork
- Goal: reduce human review workload by confidently routing only low-confidence documents to reviewers

# Reducto Capabilities Discussed

- Parses and extracts: handles scanned PDFs, handwriting, signatures, hierarchical tables, figures, maps
- R1 unified model: trained on 6-7B pages, faster and cheaper than prior multi-model approach
- Independent benchmark (Scale AI, June 2026): top-ranked on precision, recall, and leaf accuracy across 225 documents
- Confidence scoring at both parse and extraction level (0 to 1 scale)
- Word/token-level bounding boxes: confirmed supported (common for accounting use cases)
- Pricing: starts at 2 cents/page for extraction; volume discounts available at \~500K pages/month scale
  - Prices reduced \~40% in the last 3 months due to R1 efficiencies; trajectory is downward, not upward
- Upcoming product launch next week (details not disclosed)

# Next Steps

- **Send sample construction documents to Vinnie** (Sujit)

  Hardest document types they want to test, to kick off the eval process.
- **Set up eval process with a solutions engineer and issue trial credits**

  Define schemas, success criteria, and timeline; credits issued once eval scope is documented. Tuesday session to kick this off.
- **Schedule follow-up call for Tuesday 20th October at 9 AM ET**

  Sujit confirmed Tuesday works; Vinnie to send the calendar invite.
- **Explore shared communication channel**

  Slack and Teams both blocked by Dodge's security team; WhatsApp group chat floated as alternative.

--- END RECOVERED SUMMARY ---

These are historical meeting notes, not independently verified product claims or current deal status. Dated actions are not evidence of completion.

