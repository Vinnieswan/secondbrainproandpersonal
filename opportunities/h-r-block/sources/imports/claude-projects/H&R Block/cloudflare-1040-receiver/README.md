# H&R Block × Reducto — Filled 1040 webhook receiver (Cloudflare Worker)

A tiny Cloudflare Worker that **receives** the Reducto "Filled 1040 Delivery" webhook and
gives you a **live page** to show the finished draft return — the 1040 line values plus the
filled PDF — right after the pipeline classifies, extracts, reconciles, and fills the form.

- `POST /` — Reducto posts the `row.completed` payload here (Svix-signed). The Worker verifies
  the signature and stores the latest payload.
- `GET /` — a clean viewer: pipeline status, 1040 line values, reconciliation flags, and a
  link + inline preview of the filled PDF. Auto-refreshes, so it updates on screen the moment
  a case is delivered.
- `GET /raw` — the raw JSON payload.

## Deploy (about 5 minutes)

```bash
npm install -g wrangler          # if you don't have it
wrangler login                   # opens Cloudflare auth in your browser

# from this folder:
wrangler kv namespace create RECEIPTS
#  -> copy the printed id into wrangler.toml (replace PASTE_KV_NAMESPACE_ID_HERE)

wrangler deploy
#  -> prints your URL, e.g. https://hrblock-1040-receiver.<your-subdomain>.workers.dev
```

## Wire it to Reducto

1. In the Reducto builder, open the **Filled 1040 Delivery** webhook node.
2. Replace the placeholder URL with your Worker URL from `wrangler deploy`.
3. Reveal the node's **`whsec_...` signing secret**, then set it on the Worker so deliveries
   are verified:
   ```bash
   wrangler secret put WEBHOOK_SECRET      # paste the whsec_... value
   ```
4. Run a case. Open your Worker URL in a browser — the draft return appears (and refreshes live).

> Tip for the demo: open the Worker URL on screen, then run the workflow. Bob watches the page
> flip from "Waiting…" to the filled 1040 as the pipeline completes.

## Important: Cloudflare Access / Zero Trust

If you publish this behind **Cloudflare Access** (the usual way internal apps are locked down),
an outside service like Reducto **cannot** POST to it — Access will challenge the request.
For the webhook to be delivered you must either:
- leave the Worker route public (Workers are public by default — simplest), **or**
- put a **service token** on the route and have Reducto send the matching headers.
Confirm with whoever owns your Cloudflare Zero Trust setup before locking it down.

## Notes
- The filled-PDF link points at Reducto's file storage; those URLs may be access-controlled, so
  the inline preview can require you to be signed in to Reducto in the same browser.
- The viewer deep-scans the payload for the 1040 line values (`line_1a_wages`, `federal_withholding`,
  `balance`, …) and for the filled-form file, so it keeps working if the payload nesting changes.
- No secrets are committed: the KV id is not sensitive; the signing secret lives only as a Wrangler secret.
