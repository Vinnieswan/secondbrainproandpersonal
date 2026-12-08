# Hexaware: Atlas Year-1 pricing one-pager (internal), for Wed Dec 9, 9:00 AM ET
Draft, Tue Dec 8, 2:45 PM ET. Matches v2 of the prep (commit d8d515f4). **Not a quote.** Every number marked ⚠ needs approval; pricing approval is still open under C-0091. Nothing sent.

## Approval status
- **Not approved.** No approved Atlas price book exists, and there's no SKU for agent usage.
- **To submit:** the method below with the reasoning written out (P04: a documented method should pass). Ask Ibra (no code) what agent margin he recommends.

## Method (P04's approach, matching Abhi's structure)
1. **Atlas platform fee ⚠**, with the estimated agent cost rounded up and bundled in. The order form says so in plain language.
2. **Endpoints at standard list per 1K pages:** Deep Split $40, Extract $20. Edit is $0.06/page, only when it runs; the Atlas mortgage workflow doesn't use it.
3. **No charge for Aggregate or Lookup nodes.**
4. **Agent margin is your call ⚠.** Keep it modest: a savvy buyer could route through their own model.

## Year-1 math at 240K pages (Santhosh: "20000 pages monthly", Dec 8)
| Line | $/yr | Status |
|---|---:|---|
| Deep Split on all pages + Extract on ~68% (non-"Other"), at list | ~$12.8K | list rates; volume is a buyer estimate |
| Agent: our model cost (~$5.54/1K) | ~$1.3K | internal cost, not shown to the customer |
| Agent priced at $15–20/1K, bundled into the fee | $3.6–4.8K | ⚠ Devin's proposal; margin unapproved |
| **Usage + agent, before the platform fee** | **~$16.4–17.6K** | ⚠ |
| Platform fee | **unconfirmed ⚠** | Abhi ~$15–25K ("I believe"); Metronome Atlas fees $30K–65K |

- **Year-1 total by platform fee ⚠:**
  - With a $15–25K fee: ~$32–43K.
  - With a $30–65K fee: ~$47–83K.
- **240K pages can't carry the $100K SFDC amount.** Getting there needs a pool sized for a second team or workflow, or a written step-up.
- **Fallback ⚠:** a $25–50K first term, with the step-up trigger written into the paper.
- **How to pitch it:** a cost per accepted package, not per page. A median packet is 558 pages and costs ~$32.68 at list.
- **Volume history:** earlier figures were 120–160K pages/mo (Aug 31) and 100K docs/mo (Oct 13). Confirm the peak and month-12 volume on the call.
- **Don't quote other accounts' rates** to Hexaware.

## Open items before 9 AM
- [ ] **Pricing approval (C-0091):**
  - Pick the agent margin and get Ibra's view.
  - Confirm the platform fee.
  - Submit the method for approval.
- [ ] **Roadmap deck for Santhosh (C-0022):** still unsent. The deck goes to Santhosh before the call.
- [ ] **SE confirmation:**
  - Ryan Clymer declined. Abhi was offered a seat but isn't on the invite and hasn't confirmed.
  - Confirm cover, or go solo: keep it commercial and push technical questions to Fri Dec 11.
- [ ] **Live credit balance (C-0052):** no runs since Nov 26.

Sources:
- v2 prep (`outputs/2026-12-09-prep-commercial-discussion.md`, commit d8d515f4)
- Granola `not_ml21p62ry6nhkp` (P04, Dec 8)
- Slack #vibe-coding Devin thread `p1796739027639799`, plus the Dec 8 group DM with Abhi
- `sources/whatsapp/2026-12-08-santhosh-commercial-slot.md`
- `CURRENT.md`
- Calendar `5vlbhvjt6nmcd8k3g5a79rb5rk`
