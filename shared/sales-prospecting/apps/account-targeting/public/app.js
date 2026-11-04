"use strict";
const $ = (id) => document.getElementById(id);
let accounts = [], importing = "", busy = false, refreshId = 0;
const owners = ["", "Vinnie", "James"];
const safeLink = (value) => { try { const url = new URL(value); return url.protocol === "https:" ? url.href : null; } catch { return null; } };
function node(tag, text, className) {
  const element = document.createElement(tag);
  if (text !== undefined) element.textContent = text;
  if (className) element.className = className;
  return element;
}
function status(message, error = false) { $("status").textContent = message; $("status").classList.toggle("error", error); }
async function api(path, options = {}) {
  const response = await fetch(path, { cache: "no-store", ...options });
  const body = await response.json();
  if (!response.ok) throw new Error(body.error || "Request failed. Please retry.");
  return body;
}
function write(path, method, body) {
  return api(path, { method, headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
}
async function refresh(quiet = false) {
  const request = ++refreshId;
  try {
    const data = await api("api/accounts?sort=" + $("sort").value);
    if (request !== refreshId) return;
    accounts = data.accounts;
    render();
    if (!quiet) status("Saved data loaded. Select an account for its use case and research notes.");
  } catch (error) { status(error.message, true); }
}
function render() {
  $("total").textContent = accounts.length;
  $("great").textContent = accounts.filter(a => Math.max(a.api_fit, a.atlas_fit) >= 8).length;
  $("assigned").textContent = accounts.filter(a => a.targeting_owner).length;
  $("drop").textContent = accounts.filter(a => a.recommendation === "Drop").length;
  const query = $("search").value.trim().toLowerCase();
  const visible = accounts.filter(a => (!query || [a.name, a.hypothesis, a.buyer].join(" ").toLowerCase().includes(query))
    && ($("owner").value === "all" || a.targeting_owner === $("owner").value)
    && ($("decision").value === "all" || a.recommendation === $("decision").value));
  const body = document.createDocumentFragment();
  for (const a of visible) {
    const row = node("tr");
    row.append(node("td", String(a.rank)));
    const company = node("td", undefined, "account");
    const name = node("button", a.name, "name");
    name.addEventListener("click", () => details(a));
    company.append(name, node("div", a.hypothesis || "Use case needs qualification.", "pitch"));
    row.append(company, node("td", a.lead_product || (a.api_fit === a.atlas_fit ? "API + Atlas" : a.api_fit > a.atlas_fit ? "API" : "Atlas"), "route"));
    for (const key of ["api_fit", "atlas_fit"]) {
      const cell = node("td", String(a[key]), "score" + (a[key] >= 8 ? " high" : ""));
      cell.append(node("small", " / 10")); row.append(cell);
    }
    const decision = node("td");
    const tone = a.recommendation === "Drop" ? "drop" : a.recommendation === "Target" ? "target" : a.recommendation === "Verify first" ? "verify" : "";
    const badge = node("span", a.recommendation, "badge " + tone);
    badge.title = a.decision_reason;
    decision.append(badge); row.append(decision);
    const assignment = node("td"), select = node("select", undefined, "assign");
    select.setAttribute("aria-label", "Targeting for " + a.name);
    for (const owner of owners) { const option = node("option", owner || "Unassigned"); option.value = owner; select.append(option); }
    select.value = a.targeting_owner;
    select.addEventListener("change", async () => {
      busy = true; select.disabled = true; ++refreshId;
      try {
        const updated = await write("api/accounts/" + encodeURIComponent(a.id), "PATCH", { targeting_owner: select.value, version: a.version });
        Object.assign(a, updated); render();
        status(a.name + " saved: " + (a.targeting_owner || "Unassigned") + ".");
      } catch (error) {
        select.value = a.targeting_owner;
        await refresh(true); status(error.message, true);
      } finally { busy = false; select.disabled = false; }
    });
    assignment.append(select); row.append(assignment); body.append(row);
  }
  if (!visible.length) { const row = node("tr"), cell = node("td", "No matching accounts. Change your search or filters.", "empty"); cell.colSpan = 7; row.append(cell); body.append(row); }
  $("rows").replaceChildren(body);
  $("count").textContent = visible.length + " of " + accounts.length + " accounts · ranks stay global";
  $("export").href = "api/export?sort=" + $("sort").value;
}
function details(a) {
  $("detail-title").textContent = a.name;
  const body = $("detail-body"); body.replaceChildren();
  for (const [label, value] of [["Fit", `API ${a.api_fit}/10 · Atlas ${a.atlas_fit}/10 · ${a.tier}`], ["Opportunity to test", a.hypothesis], ["Suggested buyer function", a.buyer], ["Prospecting recommendation", a.recommendation + ". " + a.decision_reason]]) {
    body.append(node("h3", label), node("p", value || "Not yet researched."));
  }
  for (const [label, url] of [["Open Salesforce account", a.salesforce_url], ["Open supporting source", a.source_url]]) {
    const href = safeLink(url);
    if (href) { const p = node("p"), link = node("a", label); link.href = href; link.target = "_blank"; link.rel = "noopener noreferrer"; p.append(link); body.append(p); }
  }
  $("detail-dialog").showModal();
}
$("search").addEventListener("input", render);
for (const id of ["owner", "decision"]) $(id).addEventListener("change", render);
$("sort").addEventListener("change", () => refresh());
$("refresh").addEventListener("click", () => refresh());
for (const button of document.querySelectorAll("[data-close]")) button.addEventListener("click", () => $(button.dataset.close).close());
$("import-open").addEventListener("click", () => $("import-dialog").showModal());
$("csv-file").addEventListener("change", () => { importing = ""; $("commit-import").disabled = true; $("import-status").textContent = ""; });
$("preview-import").addEventListener("click", async () => {
  const file = $("csv-file").files[0];
  if (!file) { $("import-status").textContent = "Choose a CSV file first."; return; }
  if (file.size > 1_000_000) { $("import-status").textContent = "Choose a CSV smaller than 1 MB."; return; }
  $("commit-import").disabled = true; importing = "";
  try {
    const text = await file.text();
    const result = await write("api/import/preview", "POST", { csv: text });
    importing = text;
    $("import-status").textContent = `${result.added} new accounts, ${result.updated} updates. Existing targeting choices stay saved.`;
    $("commit-import").disabled = false;
  } catch (error) { $("import-status").textContent = error.message; }
});
$("commit-import").addEventListener("click", async () => {
  if (!importing) return;
  busy = true; $("commit-import").disabled = true;
  try {
    const result = await write("api/import", "POST", { csv: importing });
    importing = ""; $("csv-file").value = "";
    $("import-status").textContent = ""; $("import-dialog").close();
    await refresh(true); status(`Imported ${result.added} new accounts and updated ${result.updated}.`);
  } catch (error) { $("import-status").textContent = error.message; $("commit-import").disabled = false; }
  finally { busy = false; }
});
setInterval(() => { if (!busy && !document.hidden && !document.querySelector("dialog[open]") && document.activeElement?.tagName !== "SELECT") refresh(true); }, 15000);
refresh();
