# Prep: Hexaware — Commercial Discussion, Wed Dec 9, 9:00–9:30 AM ET (Google Meet)
Prepared Tue Dec 8, 2026, ~8:45 AM ET. Draft for Vinnie; nothing sent, no CRM or repo writes.

**Confirmed (Calendar, Gmail, Salesforce, Dec 8):** 9:00–9:30 AM ET, Meet `vvv-abaj-mmd`. Jith accepted. Santhosh Viswanathan has not responded. **Ryan Clymer declined (8:28 AM ET today)**, so don't count on him being there. Salesforce *Hexaware Land*: Stage 3 Technical & Business Validation, $100,000, close Dec 16, Best Case, 70%. Dec 16 is Reducto's date; Hexaware hasn't agreed to it.

## Goal
Jith agrees the shape of a first paid deal (scope, size band, who he wants on it) and names the procurement/legal owner with a dated path to paper. Good = scope and owner agreed on the call, working session booked before you hang up.

## Ask (one)
"Who owns procurement and legal for this, and can the three of us book 30 minutes Fri Dec 11 to walk the order form?" Send the invite while they're on the call. Get Hexaware to say Dec 16 or Dec 23 in their own words.

## Opening move
Upfront contract, then hypothesis, then stop: "Santhosh says DocAI meets your internal needs, so I'd like to use 30 minutes to agree what a first purchase covers and how it gets approved. I'll put one sizing view on the table, but first: you called it a 'kitty' so other teams can get access. What would you want that to unlock?" (Focus habit: take what's offered. Jith offered the kitty, so ask a sizing question, don't say "makes sense".)

## 3 questions (one at a time)
1. **Sizing the kitty:** "Santhosh gave us 20,000 pages a month for internal DocAI in year one. Which teams and use cases are behind that, what's the peak, and what does it look like in month 12?" (Confirm pages vs documents, and whether reruns count. See flag 1.)
2. **Price the problem:** "What does the current Azure DI plus LLM pipeline cost you, in spend and rework, per loan package? What budget range did you have in mind?" (Baseline is unquantified in every source I read.)
3. **Paper and approval:** "What do finance, procurement, security and legal each need, and who signs? Could the October trial agreement roll into an order form?" (C-0085, L01's ask.)

**Owe / owed:** We owe the roadmap deck, draft to Santhosh first (C-0022, partial; not seen sent), and the Nov 30 recap (still a Gmail draft, not sent). Santhosh gave monthly volume Dec 8; peak or all-in is still open (C-0051, C-0034). Credits: Hexaware went to `insufficientCredits` Dec 3 and you held the top-up; check the live balance with Abhi before the call (C-0052).

## Pricing and packaging (~20K pages/mo = ~240K/yr vs the $100K)
No approved Atlas price book exists in the repo. On Nov 30 several AEs said they don't know how to price Atlas, and L03 said he'd address it at the in-person the next week. **Everything below needs Ryan, Deal Desk or BizOps to confirm before it's quoted.**
- **Rate card (public, docs.reducto.ai/reference/credit-usage, eff. Sep 1; list):** Parse r-1 $10/1K, Extract $20/1K, Deep Extract $40/1K, Split $20/1K, Classify $7.50/1K. 1 credit = $0.01.
- **240K pages at list, endpoints only:** Extract only = **$4.8K**; Split + Extract = **$9.6K**; Parse + Split + Deep Extract = **$16.8K** (upper bound if parse is billed separately). Atlas agent and rule steps aren't priced in any source.
- **$100K ÷ 240K pages = $0.42 a page, or $417/1K.** That is roughly 6–21x list. A page-based quote won't reach $100K, and Hexaware will ask why they shouldn't pay as they go.
- **What $100K does fit:** at list, about 1.4M–2.5M pages a year. That matches the Aug 31 internal scenario (2,000 docs/mo × 60–80 pages = 1.4–1.9M pages/yr, so $56–76K at $40/1K). So the $100K forecast looks sized to that scenario, not to 240K.
- **Atlas run cost is unknown.** Hexaware reported ~2,200 credits (~$22) for one ~2-minute run on Oct 13, when their test packets were "~400+ pages" (unclear per packet). One 400-page packet would be ~$0.055/page (~$13K for 240K pages); one 60–80 page package would be ~$66–88K. Ask Ryan or Abhi for credits per run on a real package; the per-workflow cost API isn't built yet.
- **Angle: don't sell pages.** Sell a Year-1 Hexaware pool: platform fee plus prepaid credits across Parse, Split, Extract and Atlas runs. DocAI's 240K pages is workload #1, and the kitty gives other teams headroom. Frame cost per accepted package (price-per-accepted-document play), not per page.
- **Shape precedents from other accounts (not Hexaware quotes):** $25K commit at $9.00/1K plus $25K Growth platform fee = $50K; $50K commit at $8.66/1K plus $25K = $75K (Stack/Asana quote, Nov 17). Atlas: $90K commit, platform fee $12.5K waived if signed by a date (PTI, Nov 24). Hexaware needs its own VPC (Aug 31), so check whether a Hybrid VPC or Enterprise fee applies.
- **Fallback if Hexaware insists on 240K only:** a $25–50K first term with a written step-up to $100K when a second team or workflow goes live (land-small play; write the trigger into the first paper). Don't concede price before the value baseline (question 2).

## Upsell paths (evidence)
1. **Other Hexaware teams.** Jith wants a small paid start so teams can bring use cases (CEO's Dec 3 readout, [Slack](https://reductoai.slack.com/archives/C0CNLGGAV0E/p1796315128166269)). Build the expansion trigger into the first deal.
2. **Banking failed-transaction email to ticket.** A new customer ask on Nov 30; a Doc Agents use case. It's a demo idea, not a commitment.
3. **Client-facing mortgage and bank workflows.** Santhosh's Aug 25 and Oct 13 white-label intent. The Dec 1 correction applies: customer deployment is not an established plan. Needs separate resale paper.
4. **Product adds Hexaware asked about:** Document Agents, Evals, connectors (S3), BYOK, per-workflow cost visibility. BYOK scope and timing is still open (Abhi to check).
5. **Carlyle angle** (C-0021): explore only; no evidence of an intro yet.

## Close plan: sign by Dec 16 (realistic odds low; Santhosh called Dec 23 "quite difficult", mid-Jan possible)
| Date | Step | Owner |
|---|---|---|
| Tue Dec 8 | Check live credit balance; confirm technical cover for Ryan's decline; send Santhosh the roadmap deck draft | Vinnie / Abhi |
| Tue–Wed | Deal Desk: Atlas price, platform fee, VPC fee, ramp or step-up, and whether trial terms can roll (C-0085) | Vinnie to L03/BizOps |
| **Wed Dec 9** | Call: agree scope and band, name procurement/legal/security owners, book the Dec 11 session | Vinnie, Jith, Santhosh |
| Wed EOD | Send a one-page recap and ask Santhosh for the security questionnaire. Include SOC 2 and pen-test reports; **the public bridge letter ran through Nov 30, so get the current one** | Vinnie |
| Thu Dec 10 | Approved order form to Santhosh (re-approve any amendment before it goes out) | Deal Desk / Vinnie |
| Fri Dec 11 | Working session with the Hexaware commercial owner and procurement | All |
| Mon–Tue Dec 14–15 | Hexaware redlines, finance and legal review, security sign-off | Hexaware |
| **Wed Dec 16** | Signature (Hexaware signer: not established; Reducto signer: not in sources, confirm) | Jith / TBD |
Risks: no SLIP steps started; the order form took four redline rounds earlier; the legal entity and signer are unknown; Hexaware's finance and procurement haven't been engaged; the Nov 23 sent email made GA (mid-Jan 2027), Europe and SLA statements that paper must not turn into commitments; credits are low; first live call with Jith. If Dec 16 isn't real, hold Dec 23 as the target and keep Best Case. Don't discount to buy a date.

## Flags (verified Dec 8)
1. **Volume conflict.** 20,000 pages/mo is confirmed by Santhosh's WhatsApp (Dec 8, 8:19 AM ET), but that's 6–8x below the Aug 31 call (2,000 docs/mo × 60–80 pages = 120–160K pages/mo) and the Oct 13 "100,000 documents/month" reference. You asked for "doc volume" and he answered in pages. It's an estimate, not a commitment; peak is open. Salesforce `Total_Annual_Page_Volume__c` is empty.
2. **Ryan declined**, though the Chief of Staff listed him as attending.
3. **Stale snapshot.** `CURRENT.md` (Dec 7) says the call isn't scheduled, but Calendar and `commitments/open.md` show it booked. Santhosh's surname is spelled Viswanathan in the invite, Gmail and WhatsApp, and Vaidhyanadhan in the repo.
4. **Salesforce gaps:** the only contact role is Jith (role blank), and Economic Buyer, Champion, Paper Process and Term are unset or only narrative. The buyer has not confirmed amount or close date.

Sources: Calendar event `5vlbhvjt6nmcd8k3g5a79rb5rk`; Salesforce 006an00000xGpyUAAS; `opportunities/hexaware/CURRENT.md` and `sources/whatsapp/2026-12-08-santhosh-commercial-slot.md`; `commitments/open.md` (Dec 7, 9:45 PM); Nov 30 transcript; Gong context (Aug 31) and HEXAWARE_MEMORY (Oct 13); Slack #team-fde, #deal-desk, #team-customer-success; Granola Nov 30 and Dec 7 forecasts; Gmail (Nov 23 sent, Nov 30 draft, Dec 8 RSVPs); `brain/` plays (price-per-accepted-document, land-small-then-expand), lesson (commercial-paper-and-metering-rigor); public rate card note (plante-moran, Dec 4).
