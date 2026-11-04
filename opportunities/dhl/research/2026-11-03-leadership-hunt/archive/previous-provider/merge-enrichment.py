"""Merge the authorized Nooks execution by returned provider IDs, preserving original evidence."""
import csv
import json
import re
import unicodedata
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


def save(name, data):
    (ROOT / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def structured(result):
    return result.get("structuredContent") or json.loads(next(c["text"] for c in result["content"] if c["type"] == "text"))


def key(first, last):
    return unicodedata.normalize("NFKC", (first + " " + last)).casefold().strip()


original = ROOT / "contacts-before-live-enrichment.json"
if not original.exists():
    original.write_text((ROOT / "contacts-master.json").read_text())
people = json.loads(original.read_text())
by_id = {c["contact_id"]: c for c in people}
plan = read("approved-execution-plan.json")
receipts, snapshots, outcomes = [], [], []
all_seen = set()
for n in range(1, 8):
    batch = read(f"raw/live-batch-{n}.json")
    result = structured(batch["result"])
    snapshot = structured(read(f"raw/live-readback-{n}.json"))
    assert not batch["result"].get("isError")
    assert result["dryRun"] is False
    assert not snapshot["links"].get("next"), "Incomplete readback pagination"
    records = {r["id"]: r for r in snapshot["data"]}
    returned = {key(r["firstName"], r["lastName"]): r for r in result["prospects"]}
    assert len(returned) == len(batch["payload"]) == len(batch["contact_ids"]) == len(records)
    for cid, payload in zip(batch["contact_ids"], batch["payload"]):
        assert cid not in all_seen
        all_seen.add(cid)
        c = by_id[cid]
        returned_person = returned[key(payload["firstName"], payload["lastName"])]
        provider_id = returned_person["prospectId"]
        r = records[provider_id]
        assert r["account"]["id"] == plan["account"]["nooks_account_id"]
        assert r["crmId"] == returned_person["crmId"]
        if key(r["firstName"], r["lastName"]) != key(payload["firstName"], payload["lastName"]):
            # Emon's existing CRM record joins his given names. Require the known ID AND exact email.
            assert payload.get("prospectId") == provider_id and payload.get("email") == r.get("primaryEmail"), "Unresolved provider identity mismatch"
            c["provider_name_alias"] = r["firstName"] + " " + r["lastName"]
        if c["name"] == "이영기":
            c.update(first_name=payload["firstName"], last_name=payload["lastName"],
                     identity_preparation="Native Korean family name 이 and given name 영기 submitted; no Romanization/profile inferred.")
        c.setdefault("provider_ids", {}).update(nooks=provider_id, salesforce=r["crmId"])
        c["included_in_approved_enrichment"] = True
        c["email_lookup_requested"] = not bool(payload.get("email"))
        c["provider_reported_email"] = r.get("primaryEmail") or None
        c["provider_email_source"] = f"raw/live-readback-{n}.json; Nooks prospect {provider_id}"
        c["provider_linkedin_url"] = r.get("linkedInUrl") or None
        c["crm_outcome"] = returned_person["outcome"]
        c["crm_readback_verified"] = True
        c["email_enrichment_batch"] = n
        c["email_validation_status"] = "not_run"
        c["enrichment_requested_scope"] = "All 123 roster contacts, including GPAM and supporting/review candidates"
        c["mobile_status"] = "not_run"
        c["mobile_gap_reason"] = "Nooks offers an async phone start but no documented result-retrieval route; no unretrievable paid job started."
        email = r.get("primaryEmail")
        if email:
            assert re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email), f"Invalid provider email syntax: {cid}"
        if email and email.lower().endswith("@dhl.com"):
            if not c.get("email"):
                c.update(email=email, email_source="Nooks email enrichment, verified by prospect readback", email_status="provider_reported_unvalidated")
            c["enrichment_state"] = "email_reused_unvalidated" if payload.get("email") else "email_returned_unvalidated"
            c["email_review_reason"] = None
        elif email:
            c["email"] = None
            c["email_status"] = "external_domain_review_required"
            c["enrichment_state"] = "provider_match_requires_review"
            c["email_review_reason"] = "Provider primary email is outside the target DHL domain. Ownership and current-work relevance require review; it is preserved in Provider Reported Email, not accepted as a DHL work address."
            c["crm_email_review_required"] = True
        elif payload.get("email"):
            c["enrichment_state"] = "existing_email_preserved_provider_readback_empty"
            c["email_review_reason"] = "Existing sourced email retained; provider readback returned no primary address."
        else:
            c["email_status"] = "not_returned"
            c["enrichment_state"] = "email_lookup_requested_no_value_returned"
            c["email_review_reason"] = "Nooks email enrichment requested; no address or definitive per-field no-match verdict returned."
        c["needs_email_enrichment"] = not bool(c.get("email"))
        c["enrichment_checked_at"] = r.get("updatedAt")
        if c["name"] == "Samuel Weiss":
            c["additional_context"] = "A May 8, 2024 VirtusLab article credits Samuel Weiss as Principal Consultant at adattada. Nooks returned an adattada.com address. GPAM membership is historical, and current DGF employment is unconfirmed."
            c["additional_context_sources"] = ["https://virtuslab.com/blog/business-insights/information-technology-in-freight-forwarding/"]
        outcomes.append({"contact_id": cid, "name": c["name"], "batch": n, "outcome": c["crm_outcome"],
                         "nooks_id": provider_id, "salesforce_id": r["crmId"], "email_lookup_requested": c["email_lookup_requested"],
                         "existing_email_supplied": bool(payload.get("email")), "provider_reported_email": email,
                         "accepted_DHL_work_email": c.get("email"), "email_status": c["email_status"], "readback_verified": True})
    receipts.append({"batch": n, "summary": result["summary"], "readback_count": len(records)})
    snapshots += snapshot["data"]

assert len(all_seen) == len(people) == len(snapshots) == len({r["id"] for r in snapshots}) == 123
assert len(outcomes) == 123
counts = Counter()
for r in receipts:
    counts.update(r["summary"])
assert counts["created"] == 121 and counts["matched_existing"] == 2
assert counts["failed"] == counts["refused"] == counts["updated"] == 0
report = {
    "status": "all_123_roster_contacts_processed", "authorization": plan["authorization"],
    "completed_at": max(r["updatedAt"] for r in snapshots), "batches": receipts, "crm_totals": dict(counts),
    "contacts_processed": 123, "email_fields_requested": sum(c["email_lookup_requested"] for c in people),
    "existing_sourced_emails_reused": sum(bool(c.get("email")) for c in json.loads(original.read_text())),
    "email_values_in_provider_readback": sum(bool(c["provider_reported_email"]) for c in people),
    "DHL_work_email_values": sum(bool(c.get("email")) for c in people),
    "new_DHL_work_emails": sum(bool(c.get("email")) and c["email_lookup_requested"] for c in people),
    "external_domain_email_values_for_review": sum(c["email_status"] == "external_domain_review_required" for c in people),
    "email_requested_no_value_returned": sum(c["email_status"] == "not_returned" for c in people),
    "mailbox_validated": 0, "mobiles": 0, "public_office_numbers": sum(bool(c.get("phone")) for c in people),
    "GPAM_people": sum(bool(c.get("gpam_relationship")) for c in people),
    "GPAM_DHL_work_emails": sum(bool(c.get("gpam_relationship")) and bool(c.get("email")) for c in people),
    "provider_quote": None, "credits_or_spend_reported": None,
    "provider_context": "Nooks returns contact fields, not biographies. Detailed notes use separately attributed research sources.",
    "worldwide_country_and_VP_census_complete": False,
}
save("contacts-master.json", people)
save("nooks-prospect-snapshot.json", snapshots)
save("enrichment-results.json", outcomes)
save("live-enrichment-summary.json", report)
with (ROOT / "enrichment-results.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(outcomes[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(outcomes)
print(json.dumps(report, indent=2))
