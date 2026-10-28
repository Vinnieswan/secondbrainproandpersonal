"""Synchronize the verified October 26 contact audit into maintained exports."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACCOUNT = ROOT / "elevance-health"
audit = json.loads((ACCOUNT / "research/stakeholder-audit-2026-10-26.json").read_text())
manifest = json.loads((ROOT / "abm-sheet-update/elevance-contact-audit-2026-10-26.json").read_text())
sheet_path = ROOT / "abm-sheet-update/elevance.json"
sheet = json.loads(sheet_path.read_text())
for person, contact in zip(audit["contacts"], sheet["contacts"]):
    contact.update(name_role=person["name"] + " | " + person["title"], lob=person["lob"],
                   why=person["why"], atlas_owner=person["buying_role"], comments=person["comment"])
    contact["note"] = next(c["note"] for c in manifest["changes"] if c["row"] == person["row"] and c["col"] == 2)
    if person["row"] in (33, 42):
        contact["use_case"] = ""
    if person["row"] == 42:
        contact["historical_email"] = contact.get("email") or contact.get("historical_email")
        contact["email"] = ""
sheet["contact_audit_record"] = "elevance-contact-audit-2026-10-26.json"
sheet["contact_audit_date"] = audit["as_of"]
sheet_path.write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + "\n")

source = ACCOUNT / "source/results.json"
data = json.loads(source.read_text())
row = data[0]
row["stakeholder_audit"] = audit
row["recommended_angle"] = ("Lead through Blake Main to the accountable Health Benefits claims queue owner; Blake is an executive routing contact, not a verified operating or budget owner [S11]. Reconfirm Christol Green's current role: her June 2025 CAQH attachment work makes her a specific workflow-discovery/technical routing candidate [S26]. Tie discovery to the claims-efficiency initiative [S07]. Business hypothesis: lower fully loaded administrative cost per accepted packet; buyer metrics: receipt-to-review-ready time and avoidable repeat requests per 100 eligible claims. Use synthetic examples; confirm residual work, funding and Atlas feasibility. Keep provider-data and Carelon contacts in separate H2/H3 pursuits. Exclude Meghna Mittal from active Elevance targeting after her own departure announcement [S25]. Reconcile Vinnie/Annabeth coverage before outreach [S16-S17].")
row["refresh_scope"] += " Contact audit: rechecked 15 listed contacts, corrected Beth Franke to Staff Vice President, excluded former employee Meghna Mittal, distinguished workflow relevance from title verification and added conditional specialist Christol Green. No current queue owner or buyer authority established."
new_sources = [
    "S25 | Meghna Mittal's own announcement of leaving Elevance and joining OpenAI in AI Deployment Engineering for Healthcare and Life Sciences. Page displayed 1mo Edited when read October 26, 2026; exact publication/transition date not exposed. " + audit["sources"]["meghna"],
    "S26 | CAQH/X12 claims-attachments webinar, June 12, 2025, pp3 and15. Christol Green named E-Solutions Sr. Business Consultant/Advisor, Elevance; attachment matching/formats/acknowledgements panel. Historical role, current remit and Colorado queue ownership unverified. " + audit["sources"]["christol"],
]
for entry in new_sources:
    if entry not in row["sources"]:
        row["sources"].append(entry)
row["source_records"].extend([
    {"purpose":"Exclude former employee from active account targets", "url":audit["sources"]["meghna"], "date":"Exact date unavailable; displayed 1mo Edited, accessed October 26, 2026", "scope":"Self-announced employer change; historical invitations do not establish a warm relationship"},
    {"purpose":"Specific attachments workflow routing lead", "url":audit["sources"]["christol"], "date":"June 12, 2025; accessed October 26, 2026", "scope":"Title last verified June 2025; no verified current queue or budget ownership"},
])
source.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
messaging_path = ACCOUNT / "research/skill-messaging.json"
messaging = json.loads(messaging_path.read_text())
messaging["recommended_angle"] = row["recommended_angle"]
messaging_path.write_text(json.dumps(messaging, ensure_ascii=False, indent=2) + "\n")
with (ROOT / "abm-sheet-update/README.md").open("a") as handle:
    handle.write("\n\n## October 26 Elevance contact audit\n\nReassessed all 15 contacts against the Colorado Commercial attachment hypothesis. Corrected Beth Franke to Staff Vice President; marked Meghna Mittal as former Elevance/now OpenAI and cleared her stale corporate email and use-case mapping. Separated initial routing, later sponsors, unverified contacts and adjacent H2/H3 pursuits. Christol Green is a conditional workflow specialist in Blake's routing comment and the maintained map, with her June 2025 role date explicit. Updated 78 cells' values/notes; native readback preserved 114 other cells in A27:L42 and all inspected formatting/validation. No rows, maps, locations, outreach or CRM records changed. See [contact audit publication](elevance-contact-audit-2026-10-26.json).\n")
print("Synchronized contact draft, structured dossier, messaging and publication index.")
