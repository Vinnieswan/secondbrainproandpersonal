"""Reconcile final prospect readbacks, including late-arriving values and approved writebacks."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


def save(name, data):
    (ROOT / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


people = read("contacts-master.json")
snapshots = []
for f in sorted((ROOT / "raw").glob("nooks-final-readback-*.json")):
    data = json.loads(f.read_text())["structuredContent"]
    assert not data["links"].get("next")
    for r in data["data"]:
        r = dict(r)
        r["snapshot_source"] = str(f.relative_to(ROOT))
        snapshots.append(r)
assert len(snapshots) == len({r["id"] for r in snapshots}) == 123
by_id = {r["id"]: r for r in snapshots}
writeback = read("raw/clay-email-crm-writeback.json")
returned_updates = {r["prospectId"]: r for r in writeback["written"]["structuredContent"]["prospects"]}
assert all(p["prospectId"] == r["prospectId"] for p, r in zip(writeback["prospects"], writeback["written"]["structuredContent"]["prospects"]))
audit = [r for r in read("provider-match-audit.json") if r["provider"] != "Nooks"]
for c in people:
    r = by_id[c["provider_ids"]["nooks"]]
    assert r["crmId"] == c["provider_ids"]["salesforce"]
    assert r["account"]["id"] == "bb36cc4a-ad10-4cea-8807-b05eb4547888"
    c["final_crm_readback_verified"] = True
    c["final_crm_readback_source"] = r["snapshot_source"]
    email = r.get("primaryEmail") or None
    previous = c.get("provider_reported_email")
    if previous and previous != email:
        history = c.setdefault("provider_email_history", [])
        if not any(e["email"] == previous for e in history):
            history.append({"email": previous, "source": c.get("provider_email_source")})
    c["provider_reported_email"] = email
    c["provider_email_source"] = r["snapshot_source"] + "; Nooks final readback"
    if email:
        assert re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email)
    accepted = email and email.rsplit("@", 1)[1].lower() in {"dhl.com", "dpdhl.com"}
    if accepted:
        old = c.get("email")
        if old and old.lower() != email.lower():
            alternatives = c.setdefault("alternate_emails", [])
            if not any(e["email"] == old for e in alternatives):
                alternatives.append({"email": old, "source": c.get("email_source"), "status": c.get("email_status")})
        if not old or old.lower() != email.lower():
            c.update(email=email, email_source="Nooks final prospect readback after authorized enrichment", email_status="provider_reported_unvalidated",
                     enrichment_state="email_returned_after_final_readback_unvalidated")
        c["email_review_reason"] = None
        c["crm_email_review_required"] = False
    elif email:
        c.update(email=None, email_status="external_domain_review_required", enrichment_state="provider_match_requires_review", crm_email_review_required=True)
        c["email_review_reason"] = "Address is outside the DHL group domains used here (dhl.com and dpdhl.com); ownership and current affiliation need review. Preserve it as provider output, not an accepted DHL work address."
        audit.append({"provider": "Nooks", "contact_id": c["contact_id"], "name": c["name"], "status": "external_domain_review_required", "email": email, "source": r["snapshot_source"]})
    elif not c.get("email"):
        c.update(email_status="not_returned", enrichment_state="email_lookup_requested_no_value_returned")
    c["needs_email_enrichment"] = not bool(c.get("email"))
    if r["id"] in returned_updates:
        u = returned_updates[r["id"]]
        assert r["primaryEmail"] == u["email"]
        c["crm_followup_email_outcome"] = u["outcome"]
    if c["name"] == "Sonam Sharma":
        c["additional_context"] = "Final Nooks readback returns sonam.sharma@dpdhl.com, an official DHL group domain. The earlier public-registry sonam.sharma@dhl.com is retained as an unvalidated alternate; neither address has a mailbox verdict."
    if c["name"] == "Alexandre Bertolino":
        c["additional_context"] = "Final Nooks readback returned a hellmann.com address. This conflicts with using the older Americas VP title as a current DGF role. Current employer and exact cross-region remit must be confirmed before treating him as a DHL leader."
save("contacts-master.json", people)
save("provider-match-audit.json", audit)
save("nooks-final-prospect-snapshot.json", snapshots)

old = read("enrichment-results.json")
if not (ROOT / "enrichment-results-before-final-readback.json").exists():
    save("enrichment-results-before-final-readback.json", old)
people_by_id = {c["contact_id"]: c for c in people}
for row in old:
    c = people_by_id[row["contact_id"]]
    row.update(provider_reported_email=c.get("provider_reported_email"), accepted_DHL_work_email=c.get("email"),
               email_status=c["email_status"], email_source=c.get("email_source"), final_readback_verified=True,
               final_readback_source=c["final_crm_readback_source"], followup_email_outcome=c.get("crm_followup_email_outcome"))
save("enrichment-results.json", old)
with (ROOT / "enrichment-results.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(old[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(old)
report = read("live-enrichment-summary.json")
report.setdefault("initial_Nooks_stage_counts", {k: report[k] for k in ["email_values_in_provider_readback", "DHL_work_email_values", "external_domain_email_values_for_review", "email_requested_no_value_returned"]})
report.update(email_values_in_final_provider_readback=sum(bool(c.get("provider_reported_email")) for c in people),
              DHL_work_email_values=sum(bool(c.get("email")) for c in people),
              new_DHL_work_emails=sum(bool(c.get("email")) and c["email_lookup_requested"] for c in people),
              external_domain_email_values_for_review=sum(c["email_status"] == "external_domain_review_required" for c in people),
              email_requested_no_value_returned=sum(not c.get("email") and not c.get("provider_reported_email") for c in people),
              Clay_gap_fill_values=4, CRM_followup_email_updates=writeback["written"]["structuredContent"]["summary"]["updated"],
              final_readback_contacts=len(snapshots), accepted_DHL_group_domains=["dhl.com", "dpdhl.com"])
save("live-enrichment-summary.json", report)
print(json.dumps({k: report[k] for k in ["DHL_work_email_values", "new_DHL_work_emails", "external_domain_email_values_for_review", "email_requested_no_value_returned", "CRM_followup_email_updates", "final_readback_contacts"]}))
