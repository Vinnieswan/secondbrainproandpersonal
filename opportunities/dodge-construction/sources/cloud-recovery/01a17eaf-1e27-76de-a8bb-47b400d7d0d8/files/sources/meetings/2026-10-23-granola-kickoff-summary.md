# Dodge Construction <> Reducto Eval Kickoff — meeting summary

Provider: Granola
Source ID: fa3a9628-0089-4a89-8430-e077fb913522
Source URL: https://notes.granola.ai/d/fa3a9628-0089-4a89-8430-e077fb913522
Meeting: 2026-10-23 09:00 America/New_York
Source last updated: 2026-10-26T17:18:46.523-04:00
Original retrieval: 2026-10-27 in this chat; exact call time unavailable
Recovery: 2026-10-28
Coverage: Complete summary section copied from the prior visible Granola get_meetings result; this is an AI-generated meeting summary, NOT a verbatim meeting transcript. No private notes were present. Attachments were excluded from the original get_meetings call; search metadata indicated 30 attachments. No new meeting research was performed.
Known participants: Vinnie Vaswani (note creator), Satyavrat Bondre, Ryan Clymer, Sujit Kumar.

--- BEGIN RECOVERED SUMMARY ---

# Drawing-Sheet Indexing

- Dodge indexes each plan page by discipline, then sheet title and sheet number
  - Contractors use those fields to find relevant pages for bids and other work
  - 100-page set can span 7 disciplines; plumbing might account for 10 pages
- Pages arrive in random order after Dodge splits documents of roughly 100 pages
  - Project number printed on a plan page is not Dodge’s project identifier
  - Scope today is 3 attributes; Dodge expects to extract more later
- Sheet-number prefixes do not always determine discipline
  - Dodge has business rules for ambiguous prefixes
  - Sujit needs approval before sharing those rules externally

# Auto-Acceptance and Confidence Scores

- Sujit’s business metric: correct extraction with confidence above the attribute’s production threshold
  - Discipline: 90%; sheet number: 75%; sheet title: 80%
  - About 55-60% of outputs auto-accepted today; the rest go to human review
- Dodge’s custom confidence model uses derived Boolean features and often scores correct values too low
  - False rejections add human review, estimated at 30% extra effort
  - Higher auto-acceptance must not increase errors that pass straight into production
- Reducto’s initial extraction looked good to Sujit and Satyavrat; granular confidence scores drew interest
  - FD131 came back as discipline “Other,” showing why Dodge’s rules matter in a fair comparison

# Index Tables and Figure Parsing

- Satyavrat sent 3 index pages during the call; for these pages, table parsing matters more than extraction
  - One index page per document; its sheet list can help with at least 60% of extractions for the first 3 fields
  - Structural table parse looked good, though some entries had gaps
- Sujit also wants usable descriptions of room layouts and diagram symbols
  - Agentic figure run produced separate, more detailed layout descriptions; Sujit said the output looked good
  - More specific prompts are needed for further experiments
  - Agentic parsing adds roughly 1-2 cents per page and takes longer

# Full-Document Pipeline

- Satyavrat wants to test feeding an entire document through a custom pipeline, with different extraction by page type
  - Smart splitting sparked an additional use case beyond the current engineering plan
  - Details need further internal conversations and likely an NDA

# Next Steps

- **Test the index pages with an API key** (Satyavrat)

  Check the table parse firsthand this weekend
- **Explore the full-document custom pipeline** (Satyavrat)

  Test smart splitting and page-type-specific extraction, then report back
- **Compare Reducto OCR parse and extraction outputs with Landing AI locally** (Sujit)

  Include confidence scores in the comparison

--- END RECOVERED SUMMARY ---

These are historical meeting notes, not independently verified product claims or current deal status. Dated actions are not evidence of completion.

