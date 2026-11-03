"""Write an attributed note for each roster identity, with facts separated from sales hypotheses."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
people = json.loads((ROOT / "contacts-master.json").read_text())
country_names = {c["code"]: c["name"] for c in json.loads((ROOT / "country-universe.json").read_text())}

GPAM = {
    "Sandeep Biradar": (
        "Existing GPAM/iCAP manager route identified by Emon. The formal saved title is Global Senior AI Product Manager; Emon's director-equivalent description is not an official grade.",
        "A relevant technical/product route for document-management and automation requirements. Emon describes a small team co-leading iCAP work, making ownership, maintenance effort and interfaces useful discovery topics; budget authority is not established.",
        "Map the current iCAP document pipeline, exception handling and integration ownership, then identify the application purchaser and operating functional VP for one concrete workflow."),
    "Emtiaz Ahamed Emon": (
        "Existing adviser/contact who describes his team as GPAM/iCAP and identifies Sandeep as his manager. Formal seniority and buying authority remain unknown.",
        "The strongest existing context route into the application group and country-adoption structure. His November 2 diagrams distinguish the application supplier/buyer, the operating VP and local adopter; these are his descriptions, not a verified organization chart.",
        "Validate the GPAM senior-leadership map, the functional owner for the chosen document workflow and a possible introduction through the existing relationship. No introduction or outreach has been sent."),
    "Ardian Halili": (
        "Own XING profile supports VP, Head of Global BU-IT Solutions Domain from August 2024. His direct GPAM membership/reporting line is inferred from domain terminology and needs confirmation; wrong-person profiles were excluded.",
        "Potential senior application/architecture route for build-versus-buy, reuse of common document components and deployment across operating units. This is an account-fit inference, not proof that he owns iCAP or its budget.",
        "Confirm whether the Solutions Domain owns shared parsing/OCR components and how a new component is evaluated with the relevant GPAM product owner and business VP."),
    "Katrina Alexis Yu": (
        "Public provider reports Head of Finance Rates & Billing within Global Process & Applications Management, updated October 10, 2026. A direct profile/current-title match remains unresolved; a returned DHL-domain email does not settle that question.",
        "A promising GPAM finance-domain candidate because document/rate normalization, billing exceptions and reconciliation could connect technical extraction to a business outcome. Those use cases are hypotheses to qualify, not observed projects assigned to her.",
        "Confirm identity and remit, then ask which rate/billing document flows generate manual exceptions, who owns the downstream schema and which finance/operations VP sponsors change."),
    "Prasad Attygalle": (
        "Explicit GPAM Manager title is reported in current profile/provider evidence. The prior Head of Business Process Excellence role must not be substituted for his current grade.",
        "A potential process and application subject-matter route. His usefulness would be in understanding workflow ownership, process changes and practical adoption, rather than assuming he is the senior group approver.",
        "Identify one high-friction document process, the systems it touches and the GPAM domain head and operating VP who would need to participate."),
    "Samuel Weiss": (
        "GPAM IT-renewal membership is historical in a 2021 speaker biography. A May 8, 2024 VirtusLab article credits him as Principal Consultant at adattada; Nooks returned an adattada.com address. Current DGF employment is unconfirmed.",
        "Potential external/historical context on freight-forwarding IT modernization and the application landscape. He should not be treated as a current GPAM buyer or counted toward verified current leadership.",
        "Establish current affiliation and whether an external advisory conversation about legacy-system interfaces, renewal programs and change ownership would be useful."),
    "Matt Davies": (
        "Clay's matched profile reports VP, Global Process & Application Management, Commercial Domain, from April 2025. This is more specific than the 2022 Digital Customer Interaction title, but current formal remit remains provider-reported.",
        "Clay's research connects him with myDHLi, reliable shipment data and document handling, including a Fersa Bearings example. That suggests a commercial application-domain conversation; these details are attributed provider research, not independently verified buyer commitments.",
        "Confirm Commercial Domain ownership and explore where document-derived data enters myDHLi or adjacent commercial workflows, who owns the data contract, and how the application and operating sponsors choose components."),
    "Faruk Akın": (
        "Own 2026 announcement supports Head of IT Product Management, AI & Digital Enablement, Europe. Direct GPAM membership is not established.",
        "A relevant regional IT/product route for AI enablement, deployment and adoption. His connection to the application group is a hypothesis; it does not establish global GPAM ownership or authority over all countries.",
        "Map the European AI/product roadmap, one document workflow and its integration/security requirements, then confirm the responsible GPAM domain and local business sponsor."),
}

GSC = {
    "Christian Allekotte": "VP Solution & Transition is supported by own profile and Clay's matching profile. The different 2023 Business Partner Management label remains a precise-remit caveat. Relevant to how shared-service solutions transition into operational use.",
    "Frank Schüler": "Managing Director, not retitled VP. Emon recommended Frank as an influential GSC route. The relationship to Mohit Rai's reported Global Head appointment is unresolved; neither a departure nor a reporting line is inferred.",
    "Mohit Rai": "Reported Global Head appointment in 2026 follows Mumbai leadership. The current Mumbai successor and reporting relationship to MD Frank Schüler need confirmation. Relevant to standardization across service-delivery centers.",
    "Ganesh Cumarasurier": "GSC CIO is a technical leadership route, not a verified VP grade. Keep GSC technology, DGF GPAM and group DHL IT Services distinct when mapping architecture, integration and purchasing responsibilities.",
    "Bernardo Londoño": "Director, GSC Americas/Bogotá, is preserved as the actual grade. This does not establish a regional DGF CEO mandate or a VP title. Relevant to delivery and adoption in the Americas service operation.",
    "Jino Panganiban": "Manila Center Head appears in 2026 event material; VP grade is unconfirmed. Relevant to center-level process ownership and adoption, without implying global application ownership.",
    "Swetha Shankar": "Own profile supports DGF/GSC leadership and a provider reports Chennai Center Head at VP grade as of September 2026. The VP grade is a separate provider assertion, not an independently verified promotion.",
    "David Valentinyi": "Head of Near-Shoring Center Europe is preserved without a VP promotion. Exact association with the Budapest GSC and the center's decision authority remain unconfirmed.",
    "Sonam Sharma": "A GSC event host names Global CFO; Clay reports CFO GSC from April 2024. The public registry email is unvalidated, and exact VP grade remains unconfirmed. Useful for economic measures and financial approval discovery.",
    "Shashank Jagirdar": "Historical 2018 host material and a 2024–25 college brochure support an HR VP/Global Head title; a provider lists the GSC role as current. Current DGF/GSC remit and direct-profile identity require confirmation. HR relevance depends on a specific document workflow.",
}


def general_angle(c):
    title = c["title"].lower()
    if c["layer"] == "gsc":
        if "cfo" in title:
            return ("Potential finance route for a quantified service-operation case: labor effort, exception handling and cost per completed transaction. No budget, saving target or purchasing authority is established.",
                    "Confirm process-level volumes and costs, the accountable operating owner, measurable acceptance and the financial approval path for one center/workflow.")
        return ("Potential shared-service route for recurring document work, human exceptions and multi-center adoption. This is an inference from the remit; ownership of iCAP or a particular queue has not been demonstrated.",
                "Choose one service queue and center, map inputs/outputs and manual exceptions, then identify the functional VP, application owner and country adopter who must agree.")
    if re.search(r"customs|\bcdz\b", title):
        return ("Potential operating sponsor for customs document workflows, where structured extraction, source evidence and exception handling could support reliable handoff. A customs title alone does not establish the current system, regulatory scope or procurement authority.",
                "Qualify one country/function workflow, representative documents, downstream fields, review rules and the GPAM team that supplies the application.")
    if re.search(r"\bcio\b|\bit\b|information technology|bpo|digital|product", title):
        return ("Potential technology/process route for interfaces, data contracts, deployment and reuse of document capabilities. An IT/BPO head is not relabeled CIO, and technical influence is separate from the business sponsor and budget owner.",
                "Identify the actual receiving system and application owner, the schema and exception contract, and the regional/country security and deployment requirements for one use case.")
    if re.search(r"air|ocean|road|multimodal|industrial|energy", title):
        return ("Potential functional operating route for freight documents and shipment data. Consistent extraction and traceable exceptions may be relevant, but the specific document types, systems, volumes and bottleneck have not been qualified with this person.",
                "Select a representative shipment/document process, define the downstream fields and acceptance measure, and map the operating VP, GPAM application owner and adopting country.")
    return ("Potential executive sponsor for a scoped operating improvement and local adoption. Seniority is not evidence of document-AI ownership, approved funding or authority to mandate a worldwide rollout.",
            "Identify the functional owner for one document-heavy process, the GPAM supplier/buyer, the first adopting operation and a measurable business outcome before discussing wider expansion.")


def build(c):
    countries = [country_names.get(x, x) for x in c["countries"]]
    scope = c["region"] + ("; explicitly supported country scope: " + ", ".join(countries) if countries else "; no constituent-country list inferred")
    status = {"confirmed": "Source-supported role; this is not a blanket independent verification of every field", "review": "Review candidate: current role, identity or precise remit remains unresolved", "adjacent": "Supporting/adjacent route; requested senior grade or direct membership is not established"}[c["role_status"]]
    evidence = c.get("notes") or "The saved evidence supports the stated role/remit; no direct relationship, approved project, budget or buying authority has been established."
    if c["name"] in GPAM:
        extra, fit, angle = GPAM[c["name"]]
        evidence = extra + " " + evidence
    else:
        fit, angle = general_angle(c)
        if c["name"] in GSC:
            evidence = GSC[c["name"]] + " " + evidence
    if c.get("additional_context"):
        evidence += " " + c["additional_context"]
    if c.get("email"):
        contact = f"DHL-group work address available: {c['email']}. Status: {c['email_status']}; mailbox validation was not run."
    elif c.get("provider_reported_email"):
        contact = f"Provider returned {c['provider_reported_email']}, outside the target DHL domain. It is retained for identity/current-affiliation review and is not accepted as a DHL work address."
    else:
        contact = "The approved missing-email lookup returned no accepted address. An empty field is not a verified provider no-match; inspect the per-field status."
    contact += " No mobile was obtained."
    if c.get("phone"):
        contact += f" Public office number: {c['phone']} ({c.get('phone_type', 'office')}); not a mobile."
    verified = "Confirm current title and scope, actual process/application ownership, the operating sponsor, and the budget/approval route."
    if c.get("gpam_relationship"):
        verified += " Confirm direct GPAM membership and reporting line independently."
    if c["name"] == "Ola Möllersten":
        verified += " Preserve the primary-source succession evidence over Clay's older Oceanfreight title; September/November effective-date conflict remains noted."
    record = {"contact_id": c["contact_id"], "name": c["name"], "title": c["title"], "scope": scope,
              "evidence_status": status, "observed_context": evidence, "fit_inference": fit, "suggested_discovery_angle": angle,
              "verification_gaps": verified, "contact_data": contact, "provider_work_history": c.get("provider_work_history"),
              "provider_research_notes": c.get("provider_research_notes"), "provider": c.get("person_context_provider"),
              "provider_title": c.get("latest_provider_title"), "provider_title_start": c.get("latest_provider_title_start"),
              "provider_profile_url": c.get("provider_research_profile_url"), "source_urls": list(dict.fromkeys(c["evidence_urls"] + c.get("additional_context_sources", []))),
              "provider_snapshot": c.get("person_context_source"), "checked_date": "2026-11-03", "notes_origin": "Cited saved research and account context, plus explicitly labeled Clay output where available; not Deepline output"}
    body = [f"{c['title']}. Scope: {scope}. {status}.", evidence, "Account-fit inference: " + fit,
            "Suggested discovery: " + angle, "Verify: " + verified, contact]
    if record["provider_work_history"]:
        body.append("Clay-reported work history (not independently verified): " + record["provider_work_history"])
    if record["provider_research_notes"]:
        body.append("Clay-reported additional context (not independently verified): " + record["provider_research_notes"])
    c["person_notes"] = "\n\n".join(body)
    c["account_fit_inference"] = fit
    c["suggested_discovery_angle"] = angle
    c["verification_gaps"] = verified
    c["notes_origin"] = record["notes_origin"]
    return record


notes = [build(c) for c in people]
assert len(notes) == len({n["contact_id"] for n in notes}) == 123
assert all(len(c["person_notes"].split()) >= 100 for c in people)
(ROOT / "contacts-master.json").write_text(json.dumps(people, indent=2, ensure_ascii=False) + "\n")
(ROOT / "person-notes.json").write_text(json.dumps(notes, indent=2, ensure_ascii=False) + "\n")


def markdown(rows, title):
    out = ["# " + title, "", "Updated November 3, 2026. Facts, attributed provider reports and account-fit inferences are separated. Current-role and identity caveats remain material. No new direct contact, introduction, budget or buying authority is inferred.", "",
           "Nooks supplied contact fields. Clay supplied fourteen work-history summaries and nine useful custom research rows; five unrelated custom responses were excluded. Other notes use the saved role evidence and meeting context. Deepline was not directly callable in this chat. All addresses remain unvalidated.", ""]
    for n in rows:
        anchor = re.sub(r"[^a-zA-Z0-9-]", "-", n["contact_id"])
        out += [f'<a id="{anchor}"></a>', "", "## " + n["name"], "", "**Role and remit:** " + n["title"] + ". " + n["scope"] + ".", "",
                "**Evidence and context:** " + n["observed_context"], "", "**Account-fit inference:** " + n["fit_inference"], "",
                "**Suggested discovery:** " + n["suggested_discovery_angle"], "", "**Verify:** " + n["verification_gaps"], ""]
        if n["provider_work_history"]:
            out += ["**Clay-reported work history — not independently verified:** " + n["provider_work_history"], ""]
        if n["provider_research_notes"]:
            out += ["**Clay-reported research — not independently verified:**", "", n["provider_research_notes"], ""]
        out += ["**Contact data:** " + n["contact_data"], "", "**Qualification:** " + n["evidence_status"] + ".", "",
                "**Sources:** " + " · ".join(f"[Evidence {i + 1}]({u})" for i, u in enumerate(n["source_urls"]))]
        if n["provider_profile_url"]:
            out[-1] += f" · [Clay-matched profile]({n['provider_profile_url']}) · [Provider snapshot]({n['provider_snapshot']})"
        out += ["", "---", ""]
    return "\n".join(out)


(ROOT / "person-notes.md").write_text(markdown(notes, "All 123 DHL leadership contacts — person-by-person notes"))
gpam_ids = {c["contact_id"] for c in people if c.get("gpam_relationship")}
(ROOT / "gpam-person-notes.md").write_text(markdown([n for n in notes if n["contact_id"] in gpam_ids], "GPAM leaders and candidates — eight individual notes"))
print(json.dumps({"people_with_detailed_notes": len(notes), "GPAM_notes": len(gpam_ids), "Clay_work_history_rows": sum(bool(n["provider_work_history"]) for n in notes), "Clay_custom_context_rows": sum(bool(n["provider_research_notes"]) for n in notes)}))
