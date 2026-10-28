/**
 * Reducto → Cloudflare Worker: "Filled 1040" webhook receiver + live viewer
 *
 * Routes:
 *   POST /        Receives the Reducto `row.completed` webhook (Svix-signed),
 *                 verifies the signature, and stores the latest payload in KV.
 *   GET  /        Renders the most recent draft return for a reviewer / for the demo
 *                 (1040 line values + link to the filled PDF + reconciliation flags).
 *                 Auto-refreshes so it updates live when a webhook lands.
 *   GET  /raw     Returns the latest raw JSON payload.
 *
 * Bindings (see wrangler.toml):
 *   RECEIPTS        KV namespace (stores latest + a short history)
 *   WEBHOOK_SECRET  (secret) the Svix "whsec_..." signing secret from the Reducto
 *                   webhook node. If unset, signatures are NOT verified (fine for a
 *                   quick demo; set it before anything real).
 */

// ---- 1040 line values we want to surface (workflow column names) ----
const FIELD_MAP = [
  ["line_1a_wages",                "1a",    "Wages (W-2 box 1)"],
  ["line_2a_taxexempt_interest",   "2a",    "Tax-exempt interest"],
  ["line_2b_taxable_interest",     "2b",    "Taxable interest"],
  ["line_3a_qualified_dividends",  "3a",    "Qualified dividends"],
  ["line_3b_ordinary_dividends",   "3b",    "Ordinary dividends"],
  ["line_4b5b_retirement_taxable", "5b",    "Taxable pensions & annuities"],
  ["line_7_capital_gains",         "7",     "Capital gain or (loss)"],
  ["line_9_total_income",          "9",     "Total income"],
  ["line_11_agi",                  "11",    "Adjusted gross income"],
  ["deduction_used",               "12",    "Deduction"],
  ["line_15_taxable_income",       "15",    "Taxable income"],
  ["line_16_tax_before_credits",   "16",    "Tax"],
  ["foreign_tax_credit",           "20",    "Credits (Schedule 3)"],
  ["line_22_total_tax",            "24",    "Total tax"],
  ["federal_withholding",          "25d",   "Federal tax withheld"],
  ["balance",                      "34/37", "Refund (+) / Amount owed (–)"],
];
const FLAG_FIELDS = ["name_match", "triage_status", "refund_or_owed", "missing_cost_basis", "ssn_present", "doc_count"];

// ---------- helpers: deep-scan the (variably-nested) payload ----------
function collectValues(obj, wanted, out = {}) {
  if (obj == null || typeof obj !== "object") return out;
  if (Array.isArray(obj)) { for (const v of obj) collectValues(v, wanted, out); return out; }
  for (const [k, v] of Object.entries(obj)) {
    if (wanted.has(k) && (v == null || typeof v !== "object") && !(k in out) && v !== null && v !== "")
      out[k] = v;
    if (v && typeof v === "object") collectValues(v, wanted, out);
  }
  return out;
}
function collectUrls(obj, keyHint = "", out = []) {
  if (obj == null) return out;
  if (typeof obj === "string") {
    if (/^https?:\/\//.test(obj)) out.push({ key: keyHint, url: obj });
    return out;
  }
  if (Array.isArray(obj)) { for (const v of obj) collectUrls(v, keyHint, out); return out; }
  if (typeof obj === "object") { for (const [k, v] of Object.entries(obj)) collectUrls(v, k, out); }
  return out;
}
const fmtMoney = (v) => {
  const n = Number(v);
  if (!isFinite(n)) return String(v ?? "");
  return (n < 0 ? "-$" : "$") + Math.abs(Math.round(n)).toLocaleString("en-US");
};
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

// ---------- Svix signature verification (Web Crypto) ----------
async function verifySvix(secret, headers, body) {
  if (!secret) return { ok: true, verified: false };
  const id = headers.get("svix-id"), ts = headers.get("svix-timestamp"), sig = headers.get("svix-signature");
  if (!id || !ts || !sig) return { ok: false, verified: false, reason: "missing svix headers" };
  const raw = secret.startsWith("whsec_") ? secret.slice(6) : secret;
  const keyBytes = Uint8Array.from(atob(raw), (c) => c.charCodeAt(0));
  const key = await crypto.subtle.importKey("raw", keyBytes, { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const signed = new TextEncoder().encode(`${id}.${ts}.${body}`);
  const mac = await crypto.subtle.sign("HMAC", key, signed);
  const expected = btoa(String.fromCharCode(...new Uint8Array(mac)));
  const provided = sig.split(" ").map((p) => p.split(",")[1]).filter(Boolean);
  return { ok: provided.includes(expected), verified: true };
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // ---------- receive webhook ----------
    if (request.method === "POST") {
      const body = await request.text();
      const check = await verifySvix(env.WEBHOOK_SECRET, request.headers, body);
      if (!check.ok) return new Response("signature verification failed", { status: 401 });
      const record = { received_at: new Date().toISOString(), verified: check.verified, body };
      if (env.RECEIPTS) {
        await env.RECEIPTS.put("latest", JSON.stringify(record));
        await env.RECEIPTS.put("hist:" + Date.now(), JSON.stringify(record), { expirationTtl: 86400 });
      }
      return new Response(JSON.stringify({ ok: true }), { headers: { "content-type": "application/json" } });
    }

    // ---------- read latest ----------
    let record = null;
    if (env.RECEIPTS) { const s = await env.RECEIPTS.get("latest"); if (s) record = JSON.parse(s); }

    if (url.pathname === "/raw") {
      return new Response(record ? record.body : "{}", { headers: { "content-type": "application/json" } });
    }

    // ---------- render viewer ----------
    if (!record) return new Response(waitingPage(), { headers: { "content-type": "text/html" } });

    let payload = {};
    try { payload = JSON.parse(record.body); } catch (e) {}
    const vals = collectValues(payload, new Set([...FIELD_MAP.map((f) => f[0]), ...FLAG_FIELDS, "Taxpayer SSN (last 4)"]));
    const urls = collectUrls(payload);
    // the filled 1040 = the file whose key path hints at the edit/fill/1040 output
    const filled = urls.find((u) => /fill|1040|edit|output/i.test(u.key));
    const sources = urls.filter((u) => u !== filled);

    return new Response(viewerPage(record, vals, filled, sources), {
      headers: { "content-type": "text/html" },
    });
  },
};

function shell(inner) {
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="6"><title>Reducto → Draft 1040</title>
<style>
 body{font:15px/1.5 -apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#f4f6f9;color:#12233b}
 .wrap{max-width:900px;margin:0 auto;padding:28px 20px}
 .card{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:22px 24px;margin-bottom:18px;box-shadow:0 1px 3px rgba(0,0,0,.05)}
 h1{font-size:22px;margin:0 0 4px} .sub{color:#5b6b82;font-size:13px;margin-bottom:18px}
 .pipe{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}
 .step{background:#e8f3ec;color:#1a7f42;border-radius:999px;padding:5px 12px;font-size:12.5px;font-weight:600}
 table{width:100%;border-collapse:collapse} td{padding:7px 6px;border-bottom:1px solid #eef1f5}
 td.n{color:#8a97a8;width:48px;font-weight:600} td.a{text-align:right;font-weight:700;font-variant-numeric:tabular-nums}
 .owe{color:#b0321f} .ref{color:#1a7f42}
 .flag{background:#fff7e6;border-left:3px solid #e0a800;padding:8px 12px;border-radius:6px;margin:6px 0;font-size:13.5px}
 .btn{display:inline-block;background:#0b3d6b;color:#fff;text-decoration:none;padding:11px 18px;border-radius:8px;font-weight:600}
 .btn.g{background:#eef2f7;color:#0b3d6b;border:1px solid #cdd7e3}
 a.src{display:block;color:#3a6ea5;font-size:12.5px;margin:3px 0;word-break:break-all}
 .hd{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:#0b3d6b;font-weight:700;margin:0 0 8px}
 iframe{width:100%;height:520px;border:1px solid #dbe2ea;border-radius:8px;margin-top:10px}
</style></head><body><div class="wrap">${inner}</div></body></html>`;
}

function waitingPage() {
  return shell(`<div class="card"><h1>Waiting for a draft return…</h1>
   <div class="sub">This page will show the completed 1040 the moment Reducto delivers it. It refreshes automatically.</div>
   <div class="pipe"><span class="step">Classify</span><span class="step">Extract</span><span class="step">Reconcile</span><span class="step">Fill 1040</span><span class="step">Deliver →</span></div>
   <p style="color:#5b6b82">Point the Reducto “Filled 1040 Delivery” webhook node at <code>this Worker's URL</code> and run a case.</p></div>`);
}

function viewerPage(record, v, filled, sources) {
  const rows = FIELD_MAP.filter(([k]) => k in v).map(([k, no, label]) => {
    const raw = v[k];
    let cls = "a", disp = fmtMoney(raw);
    if (k === "balance") { const n = Number(raw); cls = "a " + (n < 0 ? "owe" : "ref"); disp = (n < 0 ? fmtMoney(Math.abs(n)) + " owed" : fmtMoney(n) + " refund"); }
    return `<tr><td class="n">${no}</td><td>${esc(label)}</td><td class="${cls}">${esc(disp)}</td></tr>`;
  }).join("");

  const flags = [];
  if (v.name_match === "mismatch") flags.push("Name mismatch across documents — verify same taxpayer.");
  if (v.missing_cost_basis === true || v.missing_cost_basis === "true") flags.push("Missing cost basis on noncovered lots — gain may be understated.");
  if (v.triage_status === "needs_review") flags.push("Triaged to human review.");
  if (v.ssn_present === false) flags.push("A document is missing the taxpayer SSN.");
  const flagHtml = flags.length ? `<div class="card"><div class="hd">Reviewer flags</div>${flags.map((f) => `<div class="flag">⚠ ${esc(f)}</div>`).join("")}</div>` : "";

  const ssn = v["Taxpayer SSN (last 4)"] ? "XXX-XX-" + esc(v["Taxpayer SSN (last 4)"]) : "";
  const filledHtml = filled
    ? `<a class="btn" href="${esc(filled.url)}" target="_blank">Open filled Form 1040 (PDF) ↗</a>
       <iframe src="${esc(filled.url)}"></iframe>`
    : `<div class="flag">⚠ No filled-PDF URL in this payload yet. Attach the blank 1040 template to the “Fill Form 1040” edit node in the Reducto builder and re-run, and it will appear here.</div>`;

  const srcHtml = sources.length
    ? `<div class="card"><div class="hd">Source documents (${sources.length})</div>${sources.map((s) => `<a class="src" href="${esc(s.url)}" target="_blank">${esc(s.key)} — ${esc(s.url)}</a>`).join("")}</div>`
    : "";

  return shell(`
   <div class="card">
     <h1>Draft Form 1040 — received</h1>
     <div class="sub">Taxpayer ${ssn || "(see documents)"} · received ${esc(record.received_at)} · ${record.verified ? "signature verified ✓" : "signature not verified"}</div>
     <div class="pipe"><span class="step">Classified ✓</span><span class="step">Extracted ✓</span><span class="step">Reconciled ✓</span><span class="step">Form filled ✓</span><span class="step">Delivered ✓</span></div>
   </div>
   <div class="card"><div class="hd">Filled return</div>${filledHtml}</div>
   ${flagHtml}
   <div class="card"><div class="hd">1040 line values</div><table>${rows || '<tr><td colspan=3 style="color:#8a97a8">No mapped line values found in payload — see <a href="/raw">/raw</a>.</td></tr>'}</table></div>
   ${srcHtml}
   <div class="sub">Raw payload: <a href="/raw">/raw</a></div>`);
}
