# Wiley living-context refresh — calendar and Attio meetings

Reviewed October 9, 2026, 8:39 a.m. EDT (America/New_York). Read-only; no calendar invitations, responses, meetings, or CRM records changed.

## Conclusion

No material calendar change was found relative to the saved October 8 baseline. The verbally agreed Tuesday, October 13, 2026, 4 p.m. EDT review still appears only as Vinnie's internal hold; the visible event does not establish that Wiley has received or accepted a follow-up invitation. Retain the existing invitation-verification action and date; do not treat the hold as customer-confirmed.

## Sources reviewed

- Google Calendar profile: Vinnie Vaswani, `vinnie@reducto.ai`; primary calendar `vinnie@reducto.ai` with owner access.
- Bounded primary-calendar searches for `Wiley`, `wiley.com`, and `sganhalaar@wiley.com`: October 6, 2026, 4:25 p.m. EDT through December 8, 2026, 8:38 a.m. EST. Every search returned `next_page_token: null`.
- Calendar listing returned all visible calendars in one page (`next_page_token: null`). The relevant SDR's visible calendar, `james@reducto.ai`, was also searched for `Wiley` in the same window and exhausted in one page. Other shared employee calendars were not searched.
- Full Google Calendar reads of discovery event `5doofvkt3hu5hghp8fqnssql9h` and follow-up hold `7cvkki934cifb1rj7gqabtbhh9`. A second full fetch of the hold corroborated its attendees and absence of a conference link.
- Attio meeting metadata searches in the same window, timezone `America/New_York`, individually filtered by primary participant email `sganhalaar@wiley.com`, related company `companies/b81c9a15-7318-459d-9071-2b31acce994b`, related opportunity `opportunities/606e46e9-c1e2-4078-afc3-476cc45e35bb`, and account `accounts/44ed6a9e-db63-4033-86cf-6444927d5957`. All returned `has_more: false`. Participant/company searches returned the single baseline discovery; opportunity/account searches returned zero meetings.

## Verified event details

### October 8 discovery

- Title: `Wiley <> Reducto`.
- Event ID: `5doofvkt3hu5hghp8fqnssql9h`.
- Actual start/end: October 8, 2026, 2–2:30 p.m. EDT. Returned RFC3339 timestamps are `2026-10-08T14:00:00-04:00` and `2026-10-08T14:30:00-04:00`.
- Organizer: `james@reducto.ai`.
- Calendar event status: confirmed.
- Attendees: James `james@reducto.ai`, Vinnie `vinnie@reducto.ai`, Wiley contact `sganhalaar@wiley.com` — each `accepted`.
- Google Meet: `https://meet.google.com/kam-yxva-bqt`.
- Calendar link: https://www.google.com/calendar/event?eid=NWRvb2Z2a3QzaHU1aGdocDhmcW5zc3FsOWggdmlubmllQHJlZHVjdG8uYWk&ctz=America/New_York
- Description now contains only whitespace; do not infer a change timestamp or new invitation from that.
- Attio meeting ID: `778e645a-402f-455c-9641-9cf23bdd1e5e`; call recording ID `3aa89fed-d426-4225-90ab-ca6f9ae6a7a2`. Start/end matched the Google event; recording was not read by this calendar-only reviewer.

### October 13 internal hold

- Title: `hold for wiley `.
- Event ID: `7cvkki934cifb1rj7gqabtbhh9`.
- Actual start/end: Tuesday, October 13, 2026, 4–5 p.m. EDT. Returned RFC3339 timestamps are `2026-10-13T16:00:00-04:00` and `2026-10-13T17:00:00-04:00`.
- Organizer/creator: `vinnie@reducto.ai`.
- Calendar event status: confirmed, referring to event state rather than buyer acceptance.
- Attendees: empty array. There is no Wiley attendee or RSVP.
- No Google Meet/conference link, attachments, or substantive description.
- Calendar link: https://www.google.com/calendar/event?eid=N2N2a2tpOTM0Y2lmYjFyajdncWFidGJoaDkgdmlubmllQHJlZHVjdG8uYWk&ctz=America/New_York
- No separate future Wiley invitation was found in the bounded primary/calendar or Attio meeting searches.

## Coverage and limits

The reviewed event-start window is October 6, 2026, 4:25 p.m. EDT through December 8, 2026, 8:38 a.m. EST. Searches were performed October 9 around 8:38–8:39 a.m. EDT and were paginated to exhaustion. Past-source coverage may conservatively advance to October 9, 2026, 8:38 a.m. EDT; the December 8 future horizon is not an activity-coverage checkpoint. Google tools return exact time offsets but do not expose the underlying event's stored IANA timezone field; America/New_York is the reporting/search timezone. Attio meeting search provides metadata but no invite-response detail, and Google Calendar keyword matching cannot prove absence across unsearched shared calendars or invitations not visible to Vinnie/James. The visible current events provide no evidence of a customer invitation after discovery. No new cancellation, reschedule, or conflicting review date was found.
