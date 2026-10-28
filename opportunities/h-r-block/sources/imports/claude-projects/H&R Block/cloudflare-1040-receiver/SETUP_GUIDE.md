# Step-by-step: deploy the 1040 webhook viewer (no prior experience needed)

You'll copy a few commands into your Mac's Terminal, click a couple of buttons in a browser,
and end up with a web page that shows the filled 1040 live during the demo. Take it one step
at a time — each step says what to type and what you should see.

---

## Phase 0 — One-time accounts & tools (~10 min)

**A. Get a free Cloudflare account.**
Go to https://dash.cloudflare.com/sign-up, sign up with your email, verify it. That's all —
you don't need to add a domain or a credit card.

**B. Make sure Node.js is installed** (it comes with the `npm` tool we need).
1. Open **Terminal** (press `Cmd + Space`, type "Terminal", hit Enter).
2. Type this and press Enter:
   ```
   node -v
   ```
3. If you see a version like `v20.11.0`, you're good — skip to Phase 1.
   If you see "command not found", go to https://nodejs.org, download the **LTS** version,
   run the installer (click through the defaults), then close and reopen Terminal.

---

## Phase 1 — Go to the project folder

In Terminal, type `cd ` (the letters c, d, and a space), then **drag the
`cloudflare-1040-receiver` folder from Finder onto the Terminal window** (it pastes the path),
then press Enter. It looks like:

```
cd /Users/vinnie/Claude/Projects/H&R Block/cloudflare-1040-receiver
```

To confirm you're in the right place, type `ls` and press Enter — you should see
`worker.js`, `wrangler.toml`, and `README.md`.

---

## Phase 2 — Connect Terminal to Cloudflare

Type:
```
npx wrangler login
```
- The first time, it may ask "Ok to proceed? (y)" — type `y` and Enter.
- Your browser opens a Cloudflare page. Click **Allow**.
- Back in Terminal you'll see "Successfully logged in."

*(We use `npx wrangler` so nothing has to be permanently installed.)*

---

## Phase 3 — Create the storage the viewer uses

Type:
```
npx wrangler kv namespace create RECEIPTS
```
You'll see output containing an **id**, like:
```
id = "a1b2c3d4e5f6...."
```
**Copy that id** (just the value inside the quotes).

Now open **`wrangler.toml`** (double-click it, or open it in TextEdit / VS Code). Find this line:
```
id = "PASTE_KV_NAMESPACE_ID_HERE"
```
Replace `PASTE_KV_NAMESPACE_ID_HERE` with the id you copied (keep the quotes). Save the file.

---

## Phase 4 — Put it live

Type:
```
npx wrangler deploy
```
When it finishes it prints a URL like:
```
https://hrblock-1040-receiver.YOURNAME.workers.dev
```
**Copy that URL.** Open it in your browser — you should see a page that says
**"Waiting for a draft return…"**. That means it's live and working. 🎉

---

## Phase 5 — Point Reducto at it

1. Open the workflow in the Reducto builder:
   https://workflows.reducto.ai/workflows/say3w8si
2. Click the **"Filled 1040 Delivery"** node.
3. Find its destination URL field, delete the placeholder
   (`https://intake.hrblock.example.com/...`), and paste your Worker URL from Phase 4.
4. In that same node, reveal the **signing secret** (a value starting with `whsec_`) and copy it.

Back in Terminal, type:
```
npx wrangler secret put WEBHOOK_SECRET
```
It asks for the value — paste the `whsec_...` secret and press Enter. (This makes the viewer
verify that deliveries really came from Reducto.)

---

## Phase 6 — Turn on the form fill, then run it

1. In the builder, open the **"Fill Form 1040"** node.
2. Set its input file to an **upload**, and drag in **`Form1040_Template_Blank.pdf`**
   (it's in the `Mock Tax Docs - Michael Smith` folder). This is what gets filled in.
3. Re-run the workflow (re-run from the start, or re-upload Michael's documents).
4. Switch to your Worker URL in the browser. Within a few seconds the page flips from
   "Waiting…" to the **completed 1040** — line values, reviewer flags, and a button to open
   the filled PDF. It refreshes on its own.

---

## For the live demo with Bob
Open your Worker URL on screen first, then run the workflow. He watches documents get
classified → extracted → reconciled, and the page fill itself in with the finished return.

---

## If something goes wrong
- **"command not found: npx"** → Node.js isn't installed; redo Phase 0-B.
- **`wrangler deploy` complains about KV id** → the id in `wrangler.toml` wasn't pasted/saved
  correctly; redo Phase 3.
- **Page still says "Waiting…" after a run** → the webhook URL in Reducto doesn't exactly match
  your Worker URL, or the case hasn't finished yet. Check `/raw` on your Worker URL to see if
  anything arrived.
- **Filled-PDF preview asks you to log in** → those file links are Reducto-hosted; open them in
  a browser where you're signed in to Reducto.
- **Locked behind Cloudflare Access?** → an external service can't POST to a route behind Access.
  Keep the Worker route public (the default) or add a service token. Ask your Cloudflare/Zero Trust
  admin if unsure.
