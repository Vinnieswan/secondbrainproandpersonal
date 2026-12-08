# Internal (non-opportunity) capture

Work that isn't tied to one customer: internal meetings, team asks, events, enablement, pipeline hygiene.

| Path | Holds |
|---|---|
| `meetings/YYYY-MM-DD-<slug>.md` | Internal Granola meetings (Revenue Weekly, forecast calls, 1:1s, team syncs): summary, decisions, asks, link to the Granola note. |
| `meetings/unmapped/` | Customer meetings for accounts that have no `opportunities/` folder yet. |
| `slack/YYYY-MM-DD.md` | One digest per day of the Slack threads worth tracking, each with a link back to Slack. |
| `capture-config.json` | Watched channels, the dynamic watch list, and exclusion rules. Edit to add or drop channels. |
| `capture-state.json` | Sweep checkpoints. |
| `gmail-connector.md` | Gmail connector status. The Mac connector has been invalid since the Dec 7, 9:10 AM ET dossier run. |

Customer meetings go to `opportunities/<account>/transcripts/meetings/granola/`.
Every ask and promise found here goes to [../commitments/open.md](../commitments/open.md).

**Excluded on purpose:** compensation, HR and personnel matters, personal chatter, health and family details. The sweep stores the work commitment from a DM, not the DM itself.
