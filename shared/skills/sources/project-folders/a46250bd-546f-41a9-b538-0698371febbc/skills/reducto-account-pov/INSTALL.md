# Reducto Account POV: install and use

A Claude Code skill that researches a target account (or a list) and builds a sales dossier with a pain-led point of view, a HOT/WARM/COOL/COLD fit ranking with the reason, ready outreach snippets, and an example email and LinkedIn message. It saves a CSV and a Word document per run.

It complements the Reducto lead-hunting skill: that one finds the right people at an account, this one researches the account and builds what to say.

## Prerequisites

- **Claude Code**, installed and signed in on your computer (you already use this).
- **Internet access**: the skill does live web research through Claude Code's built-in web search.
- **Python 3**: preinstalled on macOS. On Windows, install from python.org if you do not have it.
- **python-docx** (for the Word document), a one-time install:
  ```
  pip3 install python-docx
  ```
  Without it you still get the CSV, and the skill will remind you how to enable the Word file.

No API keys are needed. The skill uses Claude Code's own tools.

## Install (about 2 minutes)

1. Unzip the `reducto-account-pov` folder you were sent.
2. Move that folder into your Claude Code skills folder:
   - macOS / Linux: `~/.claude/skills/`
   - Windows: `C:\Users\<you>\.claude\skills\`
   You should end up with `~/.claude/skills/reducto-account-pov/SKILL.md`.
3. One-time: run `pip3 install python-docx` in a terminal.
4. Restart Claude Code (or start a new session) so it picks up the new skill.

To check it is installed, start Claude Code and type: `what skills do I have`, or just use it (below).

## How to use

Just ask, in plain language. The skill triggers on requests about researching an account or building a point of view.

- One account:
  - `Build a Reducto POV on Ramp`
  - `research rocketmortgage.com for Reducto outreach`
  - `what's our angle on Cohere Health`
- A list of accounts:
  - `Research these for Reducto: ramp.com, evenuplaw.com, sixfold.ai, hebbia.com`
- Want to be walked through it: add `guide me`.

You can give a company name or a domain. If you give a name, it finds the domain.

## What you get and where it goes

Each run creates one folder per query under a `Reducto Account POVs` parent folder in whatever directory you are working in:

```
Reducto Account POVs/
└── <name> (<date>)/
    ├── <name> - Reducto POV.csv     spreadsheet (for a CRM or Clay)
    ├── <name> - Reducto POV.docx    the document (Word, Pages, or Google Docs)
    └── source/                       working data, not deliverables
```

Open the `.docx` to read or share it. To open it as a Google Doc, upload the .docx to Google Drive, or right-click and Open with Google Docs.

Want it saved somewhere specific (for example a shared Drive folder)? Just say so, for example: `save it to my Desktop` or `put these in our shared Reducto folder`.

## How the fit ranking works

Every account gets a band and the reason for it:
- **HOT**: strong fit and a live reason to reach out now.
- **WARM**: strong fit but quiet, or a moderate fit with a recent trigger.
- **COOL**: moderate fit, no urgency.
- **COLD**: weak fit and quiet.
- **EXCLUDE**: a competitor, or no document workflows.

The document opens with a short "How fit is scored" legend, and each account states what was seen and what was missing, so the ranking explains itself.

## Troubleshooting

- **No Word document, only a CSV**: run `pip3 install python-docx`, then ask the skill to render the last run again.
- **The skill did not trigger**: start a new Claude Code session, and phrase it as account research, for example `research <company> for Reducto`.
- **Wrong company**: give the domain instead of the name to remove ambiguity.
