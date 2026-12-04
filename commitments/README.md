# Commitments

The one list of everything owed: asks made of Vinnie, promises Vinnie made, and things others owe Vinnie. Built automatically from Granola meetings and Slack by the sweep that runs three times each weekday.

- [open.md](open.md) — everything still open, grouped by urgency. **Check this daily.**
- [done.md](done.md) — closed items with how they were closed.

## Item format

```markdown
### C-0001 · <short title>
- **Owner:** <who does it> · **For:** <who asked / who it's promised to> · **Due:** YYYY-MM-DD (Day) | none stated
- **What:** <one or two lines, concrete>
- **Source:** [<meeting or channel>, Mon DD](<link>) · [<second source>](<link>)
- **Account:** [<slug>](../opportunities/<slug>/CURRENT.md) | internal · **Added:** YYYY-MM-DD · **Status:** open | waiting | done
```

## Rules
- One item per distinct deliverable. Repeat mentions add a source link; they don't create duplicates.
- Due dates come from the source. "This week" means Friday of that week; "tomorrow" is resolved to a date. If none is stated, write "none stated".
- An item closes only on evidence (a message, a sent file, a meeting note) or Vinnie saying so. Record the evidence in done.md.
- Sections in open.md: Overdue · Due in the next 7 days · Later · No date · Waiting on others · Standing asks (recurring rules with no single due date, e.g. the Friday Gong forecast).
