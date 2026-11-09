# Oguzhan Karaca — early-call use case and boring-log pain points

Prepared November 9, 2026. Historical account summary, not a current deal-status update.

## Evidence and coverage

Reviewed preserved Gong transcript text from June 30 (7281315811690246428), July 9 (7544601841404699853), and August 4 (3537185010269865276), 2026. Original archive retrieval October 28, 2026; reviewed locally November 9. Full available archive text remains in transcripts/meetings/gong/. No fresh Gong retrieval. Latest remote CURRENT.md was retrieved through GitHub and matched local before this task update.

- June 30: https://us02-20917.app.gong.io/call?id=7281315811690246428
- July 9: https://us02-20917.app.gong.io/call?id=7544601841404699853
- August 4: https://us02-20917.app.gong.io/call?id=3537185010269865276

## Use case

Turn geotechnical reports into reliable structured data and searchable content for NextEra's estimating team and internal agents/RAG. Reports contain soil boring logs, thermal/electrical resistivity graphs, geohazards and design recommendations. Data informs site conditions, foundation/pile choices, construction methods and early project cost estimates. June 30, 01:50–05:21 and 12:11–13:58.

He described roughly 60 estimators, a three-to-four-day estimate turnaround and expected fivefold growth in requests without additional hiring (June 30, 18:47–19:35). This turnaround describes estimating, not document parsing latency. July 9, 16:22: around 3,000 PDFs, typically 200–300 pages, about 20 new PDFs monthly. August 4, 13:23: also planned to provide extracted data to Terracon for a nationwide virtual soil profile.

## Boring-log difficulties

1. Sample depths must be inferred from graphical position: the top and bottom of small sample boxes against a depth scale. His example: five feet is insufficient; the needed interval is five to six-and-a-half feet (June 30, 06:52–07:07).
2. Values are linked by visual alignment: blow counts, N-values, groundwater markers and descriptions must be associated with the appropriate sample or depth interval; text recognition alone does not establish those relationships (June 30, 07:07–09:14).
3. Vendor layouts and symbols vary. Around 20 vendors use different report structures and category names. Legends may be on another page; sample boxes may touch/merge, be partly black and partly white, or use different shapes (June 30, 03:02 and 08:28; July 9, 05:20).
4. Small depth errors undermine usefulness. After over a year, the incumbent still returned ranges such as 2.5–5.5 feet for an actual 3–5-foot interval; offsets could reach 1–1.5 feet (June 30, 11:06). These can affect pile selection or whether drilling is required. He described multimillion-dollar decisions; no measured loss or realized savings was established.
5. Reliability deteriorated in long files. He described hallucinations after around 20 borings or 50 pages, requiring sample-by-sample checking (July 9, 10:13).

## Pain and buying motivation

- Existing extraction captured content but depth ranges and sample-associated values were unreliable (August 4, 17:18).
- A colleague spent close to full time verifying results; Oguzhan felt manual extraction could take a similar amount of time (July 9, 09:01–11:14). Do not present an independently measured 40-hour workload.
- Engineers were reluctant to use unreliable output (June 30, 11:29).
- He wanted a lower-cost replacement and said he was involved to reduce cost (July 9, 18:37).
- By August 4 he reported custom boring-log scripts built in two weeks, but expected roughly six months to build the full solution. His claimed 100% script accuracy was not independently verified (03:38–05:20).
- Thermal graphs present a separate difficulty: engineering needs the full curve, not only plotted points, and vendors do not share the underlying equations (June 30, 15:52).

## Success criterion clarification

On August 4, 13:23–17:18, he distinguished capturing every boring log/sample from getting the associated depths and values right. The discussed target was complete sample capture and approximately 95% fully correct samples/depth results. These were proposed evaluation targets, not demonstrated Reducto performance. Parsing latency was not a critical requirement (07:00); trustworthy data and economics were.

## Practical interpretation

The core problem was preserving the relationships between sample, exact depth interval, soil description and test values well enough to eliminate exhaustive verification and support engineering decisions. This interpretation synthesizes his statements; it is not a direct quote.
