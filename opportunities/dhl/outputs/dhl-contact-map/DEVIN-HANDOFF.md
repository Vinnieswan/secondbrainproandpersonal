# Devin handoff — deploy James's DHL contact map

The application is implemented in `opportunities/dhl/outputs/dhl-contact-map/`. Deploy this code on our internal platform and return its stable HTTPS URL. Do not replace it with a new mockup or a generic directory.

## Intended use

James is the SDR. He needs a clear snapshot of each person's affiliation, why to contact them, a working hypothesis and the question to ask. The complete 123-contact roster, all eight GPAM routes and ten GSC contacts are packaged in `data/dhl.json`.

The structure view uses Vinnie's November 2 Granola call with Emtiaz Ahamed Emon (transcribed as Iman), the original screenshots and the curated country/region research. It distinguishes DGF, DSC, GSC, the GPAM application team, operating sponsors and country adopters. Emon's model is adviser context, not an official organization chart. Preserve all source/uncertainty labels.

## Deployment work

1. Inspect the internal platform's service conventions and deploy from this subdirectory. Use the Dockerfile, or a Node 24+ service with `npm ci`, `npm run build`, `npm start`. Python is not required in production because the snapshot is already generated.
2. Assign a stable internal HTTPS origin and set `PUBLIC_ORIGIN` to exactly that origin. Serve at the hostname root, including `/api/`, `/assets/` and `/brand/`. Health check: `GET /healthz`.
3. Prefer the platform's existing SSO. Use `AUTH_MODE=proxy` with a strong `PROXY_SHARED_SECRET` and an `ALLOWED_USERS` list containing the actual James/seller emails. The trusted proxy must strip incoming identity headers and inject the authenticated `X-Forwarded-User` and `X-Internal-Auth-Secret` on every API request. Keep the app reachable only through that proxy. If SSO integration is unavailable, configure the supported password mode with generated secrets; never use the browser-test credentials.
4. Provide one durable writable volume at `/var/lib/dhl-contact-map`, set `STATE_DIR` and run one instance. Configure automatic restart and backups. Keep the session secret stable across restarts. Notes are shared across devices, not stored only in the browser. For multi-replica operation, adapt the store to the platform's shared database with the same optimistic-version behavior before scaling.
5. Run the included unit/API and browser tests. Validate the deployed hostname on desktop and phone, including sign-in, a saved note, reopen from another browser/device, the structure screenshots and a contact deep link. Verify unauthenticated requests to `/api/snapshot`, `/api/activity` and `/api/evidence/page-07.png` are rejected.
6. Return the internal URL, the deployed source revision, the access method, the persistent-volume/database location and confirmation of the desktop/mobile checks. Leave James's actual credentials in the platform secret manager.

## Preserve the evidence and behavior

- Every one of the 123 people remains searchable, including uncertain and departed records. Four newer-employer identities stay out of the DHL call list. Seventy unverified affiliations stay flagged. Forty-nine have supported affiliation evidence; that does not mean their mailbox, authority or project is verified.
- Keep GPAM member/adjacent/historical distinctions, including Ardian's inferred membership and Matt's dated role. Preserve actual grades; do not promote Managers/Directors to VPs or IT heads to CIOs.
- Keep the original 250-jurisdiction research gaps and unresolved North America CIO visible. Do not imply a complete worldwide leadership census or DGF operations in every jurisdiction.
- Do not fabricate phone numbers, emails, buying authority, named reporting lines, a budget, a funded pilot or a global deployment commitment. Current phone values are unavailable; emails are unvalidated.
- No new enrichment provider, no Clay calls, no CRM mutations, no emails, calls or sequence enrollment. This task is the internal application deployment. No seller authentication material belongs in browser assets or the repository.
- Preserve the neutral Reducto styling, self-hosted Geist, official marks, mobile detail view, evidence links, server-persisted call plans and conflict handling.

See [README](README.md) for exact configuration, commands, auth contracts, storage and maintenance.
