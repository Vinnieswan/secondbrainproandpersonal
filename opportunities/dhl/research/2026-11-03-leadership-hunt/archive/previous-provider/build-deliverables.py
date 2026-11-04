"""Build auditable DHL leadership exports from saved research, without network calls."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATE = "2026-11-03"


def read(name):
    return json.loads((ROOT / name).read_text())


def save(name, value):
    (ROOT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def csvfile(name, rows, columns=None):
    columns = columns or (list(rows[0]) if rows else [])
    with (ROOT / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: json.dumps(row.get(k), ensure_ascii=False) if isinstance(row.get(k), (dict, list))
                        else row.get(k) for k in columns})


people = read("contacts-master.json")
audit = read("candidate-audit.json")
countries = read("country-universe.json")
presence = read("country-presence-facts.json")
sources = read("sources.json")
survey = {r["country_code"]: r for r in read("world-survey-log.json")}
aliases = {r["country_code"]: r for r in read("country-alias-survey-log.json")}
proposal = read("nooks-enrichment-proposal.json")
execution = read("live-enrichment-summary.json") if (ROOT / "live-enrichment-summary.json").exists() else None
by_id = {c["contact_id"]: c for c in people}
qualified = [c for c in people if c["eligible_for_email_enrichment"]]
selected_ids = [i for b in proposal["batches"] for i in b["contact_ids"]]
selected = [by_id[i] for i in selected_ids]
gpam = [c for c in people if c.get("gpam_relationship")]
gsc = [c for c in people if c["layer"] == "gsc"]
source_by_url = {s["url"]: s for s in sources}

priority = {
    "Sandeep Biradar": (1, "Existing iCAP/GPAM manager route; document-automation remit attributed to Emon; senior title provider-reported."),
    "Ardian Halili": (2, "Current BU-IT Solutions Domain VP; plausible application-owner route, but GPAM membership is inferred."),
    "Tim Robertson": (3, "Official accelerated-digitalization remit connects GSC/back-office and customs AI transformation."),
    "Greg Nichols": (4, "Global Customs functional VP; relevant demand-owner route for customs document workflows."),
    "Christian Allekotte": (5, "GSC solution/transition VP; precise current remit requires confirmation."),
    "Swetha Shankar": (6, "GSC Chennai center leadership; VP grade provider-reported, not independently verified."),
}
ranked = sorted(qualified, key=lambda c: (priority.get(c["name"], (100, ""))[0], c["name"]))
ranks = {c["contact_id"]: i + 1 for i, c in enumerate(ranked)}


def reason(c):
    if c["name"] in priority:
        return priority[c["name"]][1]
    return ("User-requested " + c["layer"].replace("_", " ") + " leadership. "
            "Document-AI ownership and buying authority are not established by seniority.")


def export(c):
    eligible = c["eligible_for_email_enrichment"]
    return {
        "Company": c["unit"], "Domain": "dhl.com", "Name": c["name"],
        "First Name": c.get("first_name"), "Last Name": c.get("last_name"),
        "Title": c["title"], "Location": c.get("location"), "LinkedIn URL": c.get("linkedin_url"),
        "Currently at Company": True if c["role_status"] == "confirmed" else None,
        "Title Match": eligible, "Excluded": False,
        "Keyword Status": "not_required_by_user_title_and_geography_scope",
        "Keyword Matches": None, "Evidence URLs": c["evidence_urls"],
        "ICP Rank": ranks.get(c["contact_id"]), "ICP Reasoning": reason(c),
        "Discovery Sources": [source_by_url[u]["id"] for u in c["evidence_urls"] if u in source_by_url],
        "Search Mode": "public_title_search_with_local_current_role_evidence",
        "Enrichment State": c.get("enrichment_state", "existing_or_public_email_unvalidated" if c.get("email") else "not_run"),
        "Email": c.get("email"), "Email Source": c.get("email_source"),
        "Email Status": c.get("email_status", "not_run"),
        "Email Validation Source": None, "Email Validation Status": "not_run",
        "Mobile": c.get("mobile"), "Mobile Source": None,
        "Mobile Status": c.get("mobile_status", "not_run"),
        "Phone Type": c.get("phone_type"), "Phone Confidence": "publicly_listed_unverified" if c.get("phone") else None,
        "Office Phone": c.get("phone"), "Office Phone Source": c.get("phone_source"),
        "Alternate Phones": None, "Notes": c.get("person_notes") or c.get("notes"), "Contact ID": c["contact_id"],
        "Provider IDs": c.get("provider_ids", {}), "Layer": c["layer"], "Region": c["region"],
        "Countries Explicitly Supported": c["countries"],
        "Role Evidence Status": "source_supported" if c["role_status"] == "confirmed" else c["role_status"],
        "GPAM Relationship": c.get("gpam_relationship"),
        "Original Qualified Set": eligible, "Included in Approved Enrichment Scope": c.get("included_in_approved_enrichment", False),
        "Nooks Returned Primary Email": c.get("provider_reported_email"), "Email Review Reason": c.get("email_review_reason"),
        "CRM Outcome": c.get("crm_outcome"), "CRM Readback Verified": c.get("crm_readback_verified"),
        "Latest Provider Title": c.get("latest_provider_title"), "Provider Title Start": c.get("latest_provider_title_start"),
        "Provider Work History": c.get("provider_work_history"), "Provider Research Notes": c.get("provider_research_notes"),
        "Alternate Emails": c.get("alternate_emails"), "Final CRM Readback Verified": c.get("final_crm_readback_verified"),
        "Provider Research Profile": c.get("provider_research_profile_url"), "Original Role Evidence Notes": c.get("notes"),
        "Account Fit Inference": c.get("account_fit_inference"), "Suggested Discovery Angle": c.get("suggested_discovery_angle"),
        "Verification Gaps": c.get("verification_gaps"), "Notes Origin": c.get("notes_origin"), "Checked Date": DATE,
    }


csvfile("leadership-contacts.csv", [export(c) for c in people])
csvfile("qualified-leaders.csv", [export(c) for c in ranked])
csvfile("review-bench.csv", [export(c) for c in people if not c["eligible_for_email_enrichment"]])
csvfile("candidate-audit.csv", audit)
csvfile("gpam-leaders.csv", [export(c) for c in gpam])
csvfile("gsc-leaders.csv", [export(c) for c in gsc])
csvfile("subregional-cluster-leaders.csv", [export(c) for c in people if c["layer"] in {"country_cluster", "subregion"}])


def names(rows):
    return " | ".join(c["name"] + " — " + c["title"] for c in rows)


def is_it(c):
    return bool(re.search(r"\bCIO\b|information technology|information officer|\bIT\b|\bBPO\b", c["title"], re.I))


def is_vp(c):
    return bool(re.search(r"\b[ES]?VP\b|vice president", c["title"], re.I))


def is_head(c):
    return not is_it(c) and not is_vp(c) and bool(re.search(
        r"\bCEO\b|managing director|country manager|country head|president|président|^director|geschäftsführer|代表", c["title"], re.I))


coverage = []
for country in sorted(countries, key=lambda x: x["name"]):
    code = country["code"]
    scoped = [c for c in people if code in c["countries"] and c["layer"] in {"country", "country_cluster", "subregion"}]
    # Additional country roles are explicit source evidence, never inferred from residence or a regional mandate.
    extras = []
    for c in people:
        for role in c.get("additional_country_roles", []):
            if role["country_code"] == code and c not in scoped:
                extra = dict(c, title=role["title"], layer="country", evidence_urls=[role["source_url"]])
                extras.append(extra)
    scoped += extras
    supported = [c for c in scoped if c["role_status"] == "confirmed"]
    heads = [c for c in supported if is_head(c)]
    cio = [c for c in supported if re.search(r"\bCIO\b|chief information officer", c["title"], re.I)]
    it = [c for c in supported if is_it(c) and c not in cio]
    vps = [c for c in supported if is_vp(c)]
    entities = [p["entity"] for p in presence if p["country_code"] == code]
    footprint = ("Current DGF leader evidence; standalone national organization not established" if supported else
                 "2025 DGF legal entity observed; current operation not established" if entities else
                 "DGF footprint/partner arrangement not established by this research")
    gaps = []
    if not heads:
        gaps.append("Country CEO/equivalent unresolved")
    if not cio:
        gaps.append("Exact country CIO title unresolved" + ("; IT/BPO counterpart identified" if it else ""))
    if not vps:
        gaps.append("Country VP candidates unresolved")
    gaps.append("All relevant VPs not exhaustively enumerated")
    if any(c["layer"] != "country" for c in heads):
        gaps.append("Cluster/subregional head identified; separate country incumbent/organization still to verify")
    coverage.append({
        "Country Code": code, "Country or Territory": country["name"], "Footprint Evidence": footprint,
        "Legal Entities at 2025-12-31": entities,
        "CEO or Local Equivalent — Source Supported": names(heads),
        "Exact CIO — Source Supported": names(cio),
        "IT/BPO Counterpart — Not Retitled CIO": names(it),
        "Relevant VPs — Source Supported": names(vps),
        "Review Candidates": names([c for c in scoped if c["role_status"] != "confirmed"]),
        "Evidence URLs": list(dict.fromkeys(u for c in scoped for u in c["evidence_urls"])),
        "CEO/Equivalent Found": bool(heads), "Exact CIO Found": bool(cio),
        "IT Counterpart Found": bool(it), "VP Candidate Found": bool(vps),
        "Discovery Status": "partial" if scoped else "open",
        "Worldwide Baseline": survey.get(code, {}).get("status", "not_run"),
        "Local Title Alias Pass": aliases.get(code, {}).get("status", "not_run"),
        "Gaps": gaps, "Exhaustive Coverage": False, "Checked Date": DATE,
    })
csvfile("country-coverage.csv", coverage)

region_rows = []
for region in ["Asia Pacific", "Europe", "North America", "Latin America", "Middle East & Africa"]:
    local = [c for c in people if c["region"] == region and c["layer"] == "region"]
    confirmed = [c for c in local if c["role_status"] == "confirmed"]
    ceos = [c for c in confirmed if re.search(r"\bCEO\b", c["title"])]
    cios = [c for c in confirmed if re.search(r"\bCIO\b", c["title"])]
    vps = [c for c in confirmed if is_vp(c) and c not in cios]
    note = "All functional/subregional VPs remain an open census."
    if region == "North America":
        note += " Alejandro Palacios has a broader Americas title; a post-split NORAM CIO mandate is not established."
    narrower = [c for c in people if c["region"] == region and c["layer"] in {"country", "country_cluster", "subregion"}
                and c["role_status"] == "confirmed" and is_vp(c)]
    region_rows.append({"Region": region, "CEO": names(ceos), "CIO": names(cios),
                        "VPs Identified": names(vps), "Country or Subregional VPs — Narrower Scope": names(narrower),
                        "Review or Adjacent Leaders": names([c for c in local if c not in confirmed]),
                        "Exhaustive Coverage": False, "Gaps": note})
csvfile("region-coverage.csv", region_rows)

centers = [
    ("Bogotá", "CO", "Bernardo Londoño", "Director, Americas; VP grade and exact center remit unconfirmed"),
    ("Budapest", "HU", "David Valentinyi", "Near-shoring Europe head; exact center association/VP grade unconfirmed"),
    ("Chengdu", "CN", "", "Current center head and relevant VPs unresolved; Ann Wan title not established"),
    ("Chennai", "IN", "Swetha Shankar", "VP grade provider-reported; own profile supports GSC leadership"),
    ("Manila", "PH", "Jino Panganiban", "Center Head; VP grade unconfirmed"),
    ("Mumbai", "IN", "", "Current center head unresolved following Mohit Rai reported global-head promotion"),
]
csvfile("gsc-centre-coverage.csv", [{"Center": city, "Country": code, "Leader Candidate": name, "Evidence/Gaps": note,
                                     "All Relevant VPs Enumerated": False} for city, code, name, note in centers])

review = []
for b in proposal["batches"]:
    for i, cid in enumerate(b["contact_ids"]):
        c = by_id[cid]
        row = export(c)
        row.update({"Batch": b["batch"], "Preview Outcome": b["preview"]["prospects"][i]["outcome"],
                    "Proposed CRM Effect": "Create new Salesforce and Nooks person under existing Dhl account",
                    "Proposed Lookup": "Billable email enrichment; price and balance unavailable",
                    "User Approval": "approved; subsequently expanded to all 123" if execution else "pending",
                    "Live Write/Lookup Executed": bool(c.get("crm_readback_verified"))})
        review.append(row)
csvfile("nooks-enrichment-review.csv", review)

reuse_raw = read("raw/dhlNooksReuse-0.json")
reuse = reuse_raw.get("structuredContent", {}).get("data", [])
if not isinstance(reuse, list):
    raise ValueError("Unexpected saved Nooks reuse shape")
reuse_rows = []
for r in reuse:
    matches = [c for c in people if c.get("email") and c["email"].lower() == (r.get("primaryEmail") or "").lower()]
    reuse_rows.append({"Name": r["name"], "Saved Title": r.get("title"), "Saved Email": r.get("primaryEmail"),
                       "Nooks ID": r["id"], "Salesforce ID": r.get("crmId"), "Updated At": r.get("updatedAt"),
                       "Reused For": " | ".join(c["name"] for c in matches),
                       "Scope Status": "Existing GPAM route reused" if matches else "Not qualified from saved record alone; title/division/current remit unresolved or outside scope",
                       "Email Validation": "not_run", "Writes": 0})
csvfile("nooks-existing-prospect-audit.csv", reuse_rows)

summary = {
    "run_id": "dhl-leadership-2026-11-03", "checked_date": DATE,
    "curated_people": len(people), "source_supported_current_role_people": sum(c["role_status"] == "confirmed" for c in people),
    "eligible_for_email_enrichment": len(qualified), "supporting_or_review_bench": len(people) - len(qualified),
    "excluded_or_unresolved_identity_audit": len(audit), "gpam_and_adjacent_routes": len(gpam), "gsc_people": len(gsc),
    "world_jurisdictions_checked": len(countries), "world_country_records_partial": sum(r["Discovery Status"] == "partial" for r in coverage),
    "countries_with_source_supported_head_or_equivalent": sum(r["CEO/Equivalent Found"] for r in coverage),
    "countries_with_source_supported_exact_CIO": sum(r["Exact CIO Found"] for r in coverage),
    "countries_with_IT_BPO_counterpart": sum(r["IT Counterpart Found"] for r in coverage),
    "countries_with_VP_candidate": sum(r["VP Candidate Found"] for r in coverage),
    "regional_CEOs_identified": sum(bool(r["CEO"]) for r in region_rows), "regional_CIOs_source_supported": sum(bool(r["CIO"]) for r in region_rows),
    "emails_reused_or_public": execution["existing_sourced_emails_reused"] if execution else sum(bool(c.get("email")) for c in people),
    "DHL_work_emails_available": sum(bool(c.get("email")) for c in people),
    "emails_within_eligible_set": sum(bool(c.get("email")) for c in qualified),
    "mailbox_validated_emails": 0, "mobiles": sum(bool(c.get("mobile")) for c in people),
    "public_office_phones": sum(bool(c.get("phone")) for c in people),
    "original_proposed_new_CRM_people": len(selected),
    "processed_enrichment_scope": execution["contacts_processed"] if execution else 0,
    "live_CRM_creates": execution["crm_totals"]["created"] if execution else 0,
    "live_CRM_existing_matches": execution["crm_totals"]["matched_existing"] if execution else 0,
    "CRM_followup_email_updates": execution.get("CRM_followup_email_updates", 0) if execution else 0,
    "live_email_enrichment_batches": len(execution["batches"]) if execution else 0,
    "missing_email_fields_requested": execution["email_fields_requested"] if execution else 0,
    "external_domain_email_values_for_review": sum(c.get("email_status") == "external_domain_review_required" for c in people),
    "no_email_value_returned": sum(not c.get("email") and not c.get("provider_reported_email") for c in people),
    "people_with_detailed_notes": sum(bool(c.get("person_notes")) for c in people),
    "Clay_work_history_rows": sum(bool(c.get("provider_work_history")) for c in people),
    "Clay_custom_research_rows": sum(bool(c.get("provider_research_notes")) for c in people),
    "GPAM_DHL_work_emails": sum(bool(c.get("gpam_relationship")) and bool(c.get("email")) for c in people),
    "existing_Nooks_records_reviewed": len(reuse), "source_catalog_entries": len(sources),
    "public_source_catalog_entries": sum(s["url"].startswith("http") for s in sources),
    "saved_public_web_response_records": len(read("search-log.json")),
    "legal_entities_observed_2025": len(presence), "legal_entity_countries_observed_2025": len({p["country_code"] for p in presence}),
    "all_country_leadership_census_complete": False, "all_relevant_VPs_complete": False,
    "provider_quote": None, "credit_balance": None, "spend_reported": None,
}
save("coverage-summary.json", summary)
state = {
    "run_id": summary["run_id"], "status": "all_123_contacts_processed_with_notes; worldwide_census_partial" if execution else "awaiting_execution",
    "scope": {"company": "DHL Global Forwarding", "domain": "dhl.com", "regions": "Every region and every country; exact CEO/CIO/VP plus documented local equivalents",
              "additional_units": ["Relevant Global Service Center VPs", "GPAM senior leaders and explicitly marked adjacent routes"],
              "cap": None, "user_clarification": "EVERY SINGLE REGION AND EVERY SINGLE COUNTRY", "requested_route": "lead hunter and Deepline via Nooks"},
    "filters": {"current_employer_required_for_qualified_set": True, "division": "Global Forwarding", "unrelated_DHL_divisions": "excluded",
                "keyword_gate": "not required for explicit user title/geographic scope", "default_top10_cap": "overridden by user"},
    "summary": summary, "nooks_account": proposal["crm_account"],
    "routes": {"deepline": "No directly callable connection", "apollo": "Agent endpoints returned Unknown tool; no discovery pagination or enrich results",
               "nooks_reuse": "20 saved prospects, accessible pagination exhausted", "nooks_preview": "Seven approved live batch previews, plus a four-person email writeback preview",
               "nooks_live": "All 123 processed in seven batches: 121 created, two existing; all read back" if execution else "Not run",
               "clay": "All 123 names searched in batches; 14 matched biographies, nine useful custom context rows; five custom rows unusable; four additional work emails",
               "public_web": "Worldwide role baseline for 250 jurisdictions, 41 additional local-title alias passes, and targeted identity/role research",
               "email_validation": "No connected callable validation route used", "mobile": "Not run; no supported async result-retrieval route"},
    "pagination": {"nooks_saved_prospects": "exhausted", "apollo_discovery": "unavailable", "public_web": "ranked provider-selected search results; not a paginated employee census"},
    "authorization": read("approved-execution-plan.json")["authorization"] if execution else None,
    "async_jobs": [], "paid_live_enrichment_jobs": execution["batches"] if execution else [],
    "spend": {"actual_reported": None, "quote": None, "balance": None},
    "preview_batches": [{"batch": b["batch"], "size": len(b["contact_ids"]), "preview_id": pv["previewId"],
                         "expires_at": pv["previewExpiresAt"], "executed": bool(execution)} for b in
                        ([read(f"raw/live-batch-{n}.json") for n in range(1,8)] if execution else proposal["batches"])
                        for pv in [b["preview"].get("structuredContent", b["preview"])]],
    "resume": ["Standing user authorization covers this DHL enrichment/CRM workflow; do not repeat the approval question.",
               "Resolve remaining email gaps/external-domain identities and mailbox validation through supported available routes.",
               "Continue remaining country and VP discovery; ranked public results and named-person searches do not certify an exhaustive census.",
               "Resolve NORAM CIO, GPAM group head/current reporting lines, and GSC center/VP gaps."],
    "outputs": sorted(set([p.name for p in ROOT.iterdir() if p.is_file()] + ["README.md", "run-state.json"])),
}
save("run-state.json", state)

# Dataset integrity checks cover meaningful scope, identity and provenance errors.
assert len(people) == len(by_id) == 123
assert len(countries) == len({c["code"] for c in countries}) == 250
assert set(survey) == {c["code"] for c in countries}
assert len(qualified) == 84 and len(selected_ids) == len(set(selected_ids)) == 80
baseline = read("contacts-before-live-enrichment.json") if execution else people
assert set(selected_ids) == {c["contact_id"] for c in baseline if c["eligible_for_email_enrichment"] and not c.get("email")}
assert all(c["role_status"] == "confirmed" and c.get("first_name") and c.get("last_name") for c in selected)
assert all(b["preview"]["dryRun"] for b in proposal["batches"])
assert sum(b["preview"]["summary"]["will_create"] for b in proposal["batches"]) == 80
assert sum(b["preview"]["summary"]["created"] + b["preview"]["summary"]["updated"] for b in proposal["batches"]) == 0
assert {c["name"] for c in qualified}.isdisjoint({a["name"] for a in audit})
assert all(not c.get("mobile") for c in people)
assert all(re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", c["email"]) for c in people if c.get("email"))
linkedin = [re.sub(r"^https?://(?:[a-z]+\.)?linkedin.com", "linkedin.com", c["linkedin_url"].rstrip("/"))
            for c in people if c.get("linkedin_url")]
assert len(linkedin) == len(set(linkedin)), "Duplicate LinkedIn identity"
assert len(sources) == len({s["id"] for s in sources}) == len({s["url"] for s in sources})
assert all(u in source_by_url for c in people for u in c["evidence_urls"]), "Uncatalogued contact evidence"
assert summary["emails_reused_or_public"] == 8
if execution:
    assert all(c.get("included_in_approved_enrichment") and c.get("crm_readback_verified") and c.get("person_notes") for c in people)
    assert len({c["provider_ids"]["nooks"] for c in people}) == 123
    assert summary["DHL_work_emails_available"] == 85
    assert summary["external_domain_email_values_for_review"] == 5
    assert summary["no_email_value_returned"] == 33
print(json.dumps(summary, indent=2))
