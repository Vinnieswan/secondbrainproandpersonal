# Wiley calendar source recovery

This directory preserves a **filtered export of one actually retrieved Google Calendar event**, not a new calendar search or a reconstruction of missing original files.

- Provider: Google Calendar.
- Exact event ID: `7cvkki934cifb1rj7gqabtbhh9`, requested from `primary`.
- Retrieved October 28, 2026, **11:18:22–11:18:23 a.m. EDT** (America/New_York).
- [Stable source event](https://www.google.com/calendar/event?eid=N2N2a2tpOTM0Y2lmYjFyajdncWFidGJoaDkgdmlubmllQHJlZHVjdG8uYWk&ctz=America/New_York).
- Historical invitation: **Wiley <> Reducto: Scientific document parsing review**, October 16, 2026, **3–3:30 p.m. EDT**.
- Organizer: `vinnie@reducto.ai`; Wiley attendee `sganhalaar@wiley.com` remains `needsAction`; Ryan Clymer remains `accepted`.
- Calendar status `confirmed` and historical RSVP values do not themselves establish attendance. Previously reviewed transcripts and Attio finished recording `ad28b151-e1c3-43d9-bedb-60cab50d6093`, associated with meeting `e651dd3e-bc96-4391-acd3-61fef4345ca5`, provide separate attendance evidence and were not reread for this bounded export.

## Files

- `event-7cvkki934cifb1rj7gqabtbhh9.filtered.json`: selected returned event fields, attendees/RSVPs, organizer, exact event times and UTC offsets, source links, provenance and limitations.
- `invitation-description.redacted.txt`: the returned noncredential description, including demo access instructions, three-item agenda and unreviewed-output disclaimer; the appended Zoom joining-instructions block is replaced by a redaction marker.

## Scope and gaps

Only the known exact event was refetched. No calendar searches, invitation changes, messages, CRM writes, or GitHub writes were performed. This retrieval does **not** advance living-context activity coverage or prove whether another meeting exists.

The complete connector response was retrieved before filtering. This directory intentionally excludes the original raw response, Zoom passcodes, passcode-bearing/signed joining URLs, and dial-in strings. The bare Zoom meeting identifier is retained as metadata. Stored IANA timezone, provider modification time and invitation delivery/audit history are not exposed by the connector. America/New_York is the reporting timezone; `-04:00` is the actual returned historical event offset.

These are recovery source files, not the missing original research/brief artifacts.

