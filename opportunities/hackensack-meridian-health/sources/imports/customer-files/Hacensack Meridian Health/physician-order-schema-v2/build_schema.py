"""Build a version-locked extraction contract and its machine-checkable coverage policy."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROFILE = "BG-C0979-101-v2.0-phase1a-Q3W-C1D1-v2"


def obj(properties, description=""):
    return dict(type="object", properties=properties, required=list(properties),
                additionalProperties=False, description=description)


def string(description=""):
    return dict(type="string", minLength=1, pattern=r"\S", description=description)


def nullable_string(description=""):
    return dict(type=["string", "null"], minLength=1, pattern=r"\S", description=description)


def array(items, minimum=0, description=""):
    return dict(type="array", items=items, minItems=minimum, description=description)


def ref(name):
    return {"$ref": "#/$defs/" + name}


def has_key(key):
    return {"properties": {"coverage_keys": {"contains": {"const": key}}},
            "required": ["coverage_keys"]}


def build():
    schema = json.loads((ROOT / "legacy-schema.json").read_text())
    schema["title"] = "BG-C0979-101 v2.0 Phase 1a Q3W C1D1 - coverage-enforced extraction v2"
    schema["description"] = (
        "Visit-specific review-draft extraction. Every named coverage topic must be extracted "
        "with evidence or explicitly unresolved. Never invent data to satisfy a constraint. "
        "Schema-valid does not mean complete or clinically approved. Run validate_extraction.py. "
        "Do not reuse for another protocol version, phase, regimen or visit without a new policy.")
    d = schema["$defs"]
    topics = {}

    def topic(key, category, instruction, pages, document="protocol", **extra):
        topics[key] = dict(category=category, instruction=instruction,
                           source_document=document, source_pages=pages, **extra)

    groups = {
        "administrative_requirements": [
            ("medication_review", "Prior/concomitant medication review and recording, including applicable collection period.", [29, 85, 86]),
            ("eligibility_review", "Completed eligibility review before treatment; distinguish screening from local EDC workflow.", [28, 98]),
            ("irt_assignment", "IRT study-drug assignment; do not invent vendor or local workflow.", [82]),
            ("dose_identity_verification", "Independent dose and patient-ID confirmation at dosing, from Section 6.5.", [82]),
        ],
        "clinical_assessments": [
            ("physical_exam", "Selected-visit targeted physical exam, supported by schedule and narrative.", [28, 102]),
            ("ecog", "ECOG on C1D1, not just a generic during-study statement.", [28, 106]),
            ("weight", "Measure and record weight for the visit; AiBW dose basis alone does not cover measurement.", [28, 102]),
            ("vital_parameters", "Temperature, pulse, respiratory rate, systolic/diastolic BP and SpO2; measurement/rest conditions.", [31, 102]),
            ("ecg_assessment", "Single ECG schedule and triplicate confirmation when indicated; preserve rest/meal qualifications.", [28, 31, 32, 102, 103]),
        ],
        "safety_and_adverse_event_rules": [
            ("ae_reporting_period", "AE/SAE/AECI reporting period and new-anticancer-therapy endpoint; include predose procedure-related SAEs separately.", [32, 107]),
            ("late_related_sae", "Related serious-event reporting after the usual collection period; preserve exception.", [32, 107]),
            ("reporting_deadlines", "SAE and AECI reporting urgency, distinguishing serious and nonserious events.", [107, 111]),
            ("aeci_liver", "Full AND/OR liver-test trigger, units, ULN and abnormal-baseline comparisons, and reporting response.", [111]),
            ("aeci_ild", "Grade threshold for ILD/pneumonitis events of clinical interest and reporting response.", [111]),
            ("aeci_ocular", "Grade threshold for ocular events of clinical interest and reporting response.", [111]),
            ("qtc_repeat_hold", "Exact QTcF trigger, repeat triplicate ECG within stated window, and drug-hold response.", [103]),
            ("qtc_persistent_response", "Response to unchanged repeat ECG: discontinuation, notification, evaluation and follow-up endpoint.", [103]),
            ("qtc_confirmed_pk", "Unscheduled PK after confirmed QTc prolongation; preserve should rather than may.", [103]),
        ],
        "supportive_treatment_recommendations": [
            ("antiemetic_recommendation", "Preinfusion prophylaxis should be considered; preserve optional NK1 combination, not mandatory dual therapy.", [90]),
        ],
        "procedures_and_imaging": [
            ("echo_conditional", "Cardiac assessment as indicated and source-permitted alternatives.", [29, 106]),
            ("ophthalmology_conditional", "Ophthalmology as clinically indicated, with examination scope; distinguish visual-acuity-only schedule.", [29, 32, 106]),
            ("visual_acuity_reminder", "Day 1 every other cycle starting Cycle 3, labeled future reminder.", [29, 106]),
            ("tumor_non_crpc", "Non-CRPC imaging schedule, modalities, sites, intervals, windows and change after first 24 weeks.", [29, 99, 100, 101]),
            ("tumor_crpc", "CRPC-specific imaging schedule and assessment criteria, including bone lesions.", [29, 32, 99, 100]),
            ("bone_crpc", "CRPC bone-scan modality, schedule, window and change point.", [100]),
            ("bone_non_crpc", "Non-CRPC conditional bone imaging and repeat-imaging triggers, preserving compound conditions.", [100]),
            ("brain_imaging", "Baseline NSCLC/other-tumor conditions and clinically indicated follow-up; not an unconditional C1D1 order.", [30, 32, 100]),
        ],
        "laboratory_tests": [
            ("lab_hematology", "Complete Table 22 hematology, including reticulocytes and all differential components; reuse conditions.", [29, 32, 104, 105]),
            ("lab_chemistry", "All Table 22 chemistry analytes individually, including total and direct bilirubin; footnotes and reuse conditions.", [29, 32, 104, 105]),
            ("lab_coagulation", "PT, PTT or aPTT, INR, schedule and reuse conditions.", [29, 32, 104, 105]),
            ("lab_urinalysis", "Dipstick components plus microscopy conditional on abnormal blood/protein; reuse conditions.", [29, 32, 104, 105]),
            ("lab_pregnancy", "C1D1 serum hCG and documented-negative timing; distinguish later-cycle urine and source/local ambiguities.", [29, 32, 105, 106]),
            ("lab_psa", "PSA for CRPC, Day 1 of each cycle; conditional lab, not an imaging row.", [30, 32, 101]),
            ("lab_hbv_followup", "HBV DNA follow-up: screening-result predicate, recommended interval/start cycle and clinically indicated alternative.", [29, 106]),
            ("lab_hcv_followup", "HCV RNA follow-up: positive HCV-antibody predicate, interval/start cycle and clinically indicated alternative.", [29, 106]),
        ],
        "research_sample_requirements": [
            ("pk_collection", "C1D1 routine PK and opposite-arm/different-site rules.", [40, 43]),
            ("ada_collection", "Predose ADA, separate from PK; opposite-arm/different-site rules.", [40, 43]),
            ("toxicity_pk", "Additional PK may be collected after DLT, SAE or postbaseline QTcF >=Grade 3; keep confirmed-QTc rule separate.", [43, 111]),
        ],
        "drug_administration": [
            ("drug_regimen", "BG-C0979 only, IV Q3W on Day 1, AiBW basis and protocol dose options; do not assign patient dose.", [33, 79, 80]),
            ("infusion_c1d1", "C1D1 infusion duration, with temporal anchor and inclusive comparison.", [80]),
            ("observation_c1d1", "C1D1 postinfusion monitoring duration with explicit infusion-end anchor.", [80, 81]),
            ("later_cycle_monitoring", "C2/C3+ duration/monitoring reminders, prior-tolerability and missed-cycle qualifications.", [80, 81]),
            ("administration_environment", "Emergency equipment/trained personnel and no concurrent drug administration.", [80, 90]),
        ],
        "procedure_sequence_rules": [
            ("ecg_precedence", "ECG before other simultaneous assessments and close to PK; do not imply an unsupported total sequence.", [31, 103]),
            ("vitals_blood_precedence", "Vitals before laboratory blood collection; flag applicability to PK versus local sequence for clarification.", [102]),
        ],
    }
    for category, rows in groups.items():
        for key, description, pages in rows:
            topic(key, category, description, pages)

    for key, description, pages in [
        ("ref_dose_modification", "Section 6.6 dose-modification pointer.", [82, 83]),
        ("ref_table15", "Table 15 hematologic toxicity pointer.", [89]),
        ("ref_table16", "Table 16 gastrointestinal toxicity pointer.", [90]),
        ("ref_table17", "Table 17 infusion-reaction pointer.", [91]),
        ("ref_table18", "Table 18 anaphylaxis pointer.", [92]),
        ("ref_table19", "Table 19 ILD/pneumonitis pointer.", [93]),
        ("ref_table20", "Table 20 ocular-toxicity pointer.", [93]),
        ("ref_table21", "Table 21 other nonhematologic-toxicity pointer.", [94]),
    ]:
        topic(key, "dose_modification_and_safety_references", description, pages)

    timed = [
        ("vitals_predose", "vital_signs", "infusion_start", "before", 0, 60, 0, [31]),
        ("vitals_during", "vital_signs", "infusion", "during", None, None, None, [31]),
        ("vitals_post", "vital_signs", "infusion_end", "after", 0, 0, 30, [31]),
        ("pk_predose", "pk_sample", "infusion_start", "before", 0, 60, 0, [40]),
        ("pk_eoi", "pk_sample", "infusion_end", "after", 0, 0, 15, [40]),
        ("pk_2h", "pk_sample", "infusion_end", "after", 120, 15, 15, [40]),
        ("pk_4h", "pk_sample", "infusion_end", "after", 240, 60, 60, [40]),
        ("pk_6h", "pk_sample", "infusion_end", "after", 360, 60, 60, [40]),
        ("pk_24h_handoff", "pk_sample", "infusion_end", "after", 1440, 240, 240, [40]),
        ("ada_predose", "ada_sample", "infusion_start", "before", 0, None, 0, [40]),
        ("ecg_predose", "ecg", "dose", "before", 0, None, 0, [31]),
        ("ecg_4h", "ecg", "dose", "after", 240, None, None, [31]),
        ("ecg_24h_handoff", "ecg", "dose", "after", 1440, None, None, [31]),
    ]
    for key, procedure, anchor, relation, offset, before, after, pages in timed:
        topic(key, "timed_procedure_events", "One event for " + key + "; retain source anchor and windows. Do not borrow another procedure's timing.", pages,
              procedure=procedure, expected_minutes=dict(offset=offset, window_before=before, window_after=after),
              anchor=anchor, relation=relation,
              requirement_topic={"pk_sample": "pk_collection", "ada_sample": "ada_collection", "vital_signs": "vital_parameters", "ecg": "ecg_assessment"}[procedure],
              visit="Cycle 1 Day 2" if "handoff" in key else "Cycle 1 Day 1",
              relevance="future_visit_reminder" if "handoff" in key else "selected_visit")

    for key, description, pages in [
        ("local_eligibility_workflow", "Template vendor/EDC/data-team/cohort workflow, separate from protocol eligibility and IRT.", [1]),
        ("local_id_card", "ID card/info-sheet and note-documentation task.", [1]),
        ("local_gcsf", "G-CSF precertification and long-acting preference as local content.", [1]),
        ("local_antiemetic_precert", "Local palonosetron/fosaprepitant precertification, separate from protocol recommendation.", [1]),
        ("local_lab_labels", "CBC/TP Chem/direct bilirubin and other form labels; names do not prove panel equivalence.", [2]),
        ("local_tumor_marker", "SOC tumor-marker line; do not invent marker identity or population.", [2]),
        ("local_study_kit", "Local study-kit label, not invented kit contents.", [2]),
        ("local_vitals_grid", "Exact template timing and shaded grid-cell applicability, supported by visual inspection.", [3]),
        ("local_procedure_sequence", "Template ECG -> PK -> vitals sequence; preserve discrepancy with protocol for review.", [3]),
    ]:
        topic(key, "template_or_local_requirements", description, pages, "order_example")
    topic("pharmacy_preparation", "drug_administration", "Manual-based preparation/handling details or explicit missing-manual gap.", [], "pharmacy_manual")
    topic("sample_processing", "research_sample_requirements", "Laboratory-manual handling/labeling/storage/shipping details or explicit missing-manual gap.", [], "laboratory_manual")

    source_ids = ["protocol", "order_example", "pharmacy_manual", "laboratory_manual", "local_mapping", "study_team_clarification"]
    id_schema = dict(type="string", minLength=1, pattern=r"^[A-Za-z][A-Za-z0-9_-]*$")
    keys_schema = dict(type="array", minItems=1, uniqueItems=True, items={"enum": list(topics)})
    d["coverage_keys"] = copy.deepcopy(keys_schema)

    # Eliminate blank-string placeholders; null means unknown, never the empty string.
    def tighten(node):
        if isinstance(node, dict):
            if node.get("type") == "string" or (isinstance(node.get("type"), list) and "string" in node["type"]):
                node.setdefault("minLength", 1)
                node.setdefault("pattern", r"\S")
            for value in node.values():
                tighten(value)
        elif isinstance(node, list):
            for value in node:
                tighten(value)
    tighten(schema)

    d["source"]["properties"]["document_id"] = {"enum": source_ids}
    d["source"]["properties"]["pdf_page"] = {"type": "integer", "minimum": 1}
    d["source"]["properties"]["evidence_type"] = {"enum": ["exact_quote", "table_interpretation", "source_summary"], "description": "Never label paraphrase as exact_quote. A table interpretation must join headers, row and relevant footnotes."}
    d["source"]["required"].append("evidence_type")
    for name in ["fact", "condition", "timing", "requirement", "guidance_reference", "timed_event", "sequence_rule"]:
        d[name]["properties"]["sources"]["minItems"] = 1
    d["fact"]["properties"]["value"] = string("Required known study fact for this fixed profile. Unsupported/mismatched study must not use this profile.")
    for name in ["requirement", "timed_event", "guidance_reference", "sequence_rule"]:
        d[name]["properties"]["id"] = copy.deepcopy(id_schema)
        d[name]["properties"]["coverage_keys"] = ref("coverage_keys")
        for field in ["id", "coverage_keys"]:
            if field not in d[name]["required"]:
                d[name]["required"].append(field)
    d["gap"]["properties"]["id"] = copy.deepcopy(id_schema)
    d["gap"]["required"].append("id")
    d["gap"]["properties"]["needed_from"]["enum"].append("laboratory_manual")
    d["requirement"]["properties"]["order_text"] = string("Faithful draft text for this sourced record. Missing content belongs in coverage and unresolved_fields, not a null record.")
    d["requirement"]["properties"]["origin"]["enum"].remove("unresolved")
    d["requirement"]["allOf"] = [{
        "if": {"anyOf": [
            {"properties": {"modality": {"const": "conditional"}}},
            {"properties": {"relevance": {"const": "conditional_for_selected_visit"}}},
        ]},
        "then": {"properties": {"conditions": {"minItems": 1}, "population": string()}},
    }]
    d["condition"]["properties"]["depends_on"]["minItems"] = 1
    for f in ["offset", "window_before", "window_after"]:
        d["timing"]["properties"][f]["minimum"] = 0
    d["timing"]["properties"]["duration"] = {"type": ["number", "null"], "minimum": 0, "description": "Length of an infusion/observation interval in unit, distinct from its offset from anchor. Use null for a point event. Operator applies to the stated duration when present."}
    d["timing"]["required"].append("duration")
    d["timing"]["properties"]["operator"] = {"enum": [None, "<", "<=", ">", ">=", "=", "≤", "≥"]}
    d["timed_event"]["properties"]["linked_requirement_ids"]["minItems"] = 1
    d["timed_event"]["properties"]["linked_requirement_ids"]["uniqueItems"] = True
    d["timed_event"]["properties"]["visit"] = string()
    d["safety_rule"]["properties"]["trigger_expression"] = string()
    d["safety_rule"]["properties"]["actions"]["minItems"] = 1
    d["drug"]["properties"]["drug_name"] = {"const": "BG-C0979"}
    d["drug"]["properties"]["route"] = {"enum": ["IV", "IV infusion", "intravenous"]}
    d["drug"]["properties"]["cycle_length"] = string()
    d["drug"]["properties"]["dose_days"]["minItems"] = 1
    d["drug"]["properties"]["dose_basis"] = string()
    d["drug"]["properties"]["assigned_dose_status"] = {"const": "requires_cohort_or_patient_input"}
    schema["properties"]["drug_administration"]["maxItems"] = 1

    lab_codes = {
        "lab_hematology": ["hematocrit", "hemoglobin", "mcv", "mch", "platelets", "rbc", "reticulocytes_percent", "wbc", "neutrophils", "lymphocytes", "monocytes", "eosinophils", "basophils"],
        "lab_chemistry": ["alt", "ast", "alkaline_phosphatase", "albumin", "bun_or_urea", "calcium", "creatinine", "glucose", "ldh", "magnesium", "potassium", "sodium", "total_bilirubin", "direct_bilirubin", "total_protein"],
        "lab_coagulation": ["pt", "ptt_or_aptt", "inr"],
        "lab_urinalysis": ["urine_blood", "urine_glucose", "urine_ph", "urine_protein", "urine_microscopy"],
        "lab_pregnancy": ["serum_hcg"], "lab_psa": ["psa"],
        "lab_hbv_followup": ["hbv_dna"], "lab_hcv_followup": ["hcv_rna"],
    }
    d["analyte"] = obj({
        "code": {"enum": sorted({v for values in lab_codes.values() for v in values})},
        "name": string("Source name; codes normalize identity but do not replace actual source evidence."),
        "specimen": nullable_string("Only when source specifies it."),
        "conditions": array(ref("condition")), "sources": array(ref("source"), 1),
    }, "One analyte. Keep microscopy conditions and chemistry footnotes at component level.")
    d["analyte"]["allOf"] = [{"if": {"properties": {"code": {"const": "urine_microscopy"}}}, "then": {"properties": {"conditions": {"minItems": 1}}}}]
    d["lab"]["properties"]["analytes"] = array(ref("analyte"), 1)
    d["lab"]["properties"]["panel_or_test"] = string()
    d["lab"]["allOf"] = []
    for key, codes in lab_codes.items():
        topics[key]["analyte_codes"] = codes
        consequence = {"analytes": {"allOf": [{"contains": {"properties": {"code": {"const": code}}, "required": ["code"]}, "minContains": 1, "maxContains": 1} for code in codes]}}
        if key in ["lab_hematology", "lab_chemistry", "lab_coagulation", "lab_urinalysis"]:
            consequence["repeat_or_reuse_rule"] = string()
        if key == "lab_pregnancy":
            consequence.update(specimen={"const": "serum"}, result_requirement=string())
        if key in ["lab_pregnancy", "lab_psa", "lab_hbv_followup", "lab_hcv_followup"]:
            consequence["requirement"] = {"properties": {"conditions": {"minItems": 1}, "population": string(), "timing": {"minItems": 1}}}
        d["lab"]["allOf"].append({"if": {"properties": {"requirement": has_key(key)}}, "then": {"properties": consequence}})

    # Coverage keys on records also require topic-specific structural detail.
    conditional_topics = ["echo_conditional", "ophthalmology_conditional", "tumor_non_crpc", "tumor_crpc", "bone_crpc", "bone_non_crpc", "brain_imaging", "toxicity_pk", "qtc_repeat_hold", "qtc_persistent_response", "qtc_confirmed_pk", "aeci_liver", "aeci_ild", "aeci_ocular", "later_cycle_monitoring"]
    timed_topics = ["infusion_c1d1", "observation_c1d1", "later_cycle_monitoring", "visual_acuity_reminder", "tumor_non_crpc", "tumor_crpc", "bone_crpc"]
    for key in conditional_topics:
        d["requirement"]["allOf"].append({"if": has_key(key), "then": {"properties": {"conditions": {"minItems": 1}, "population": string()}}})
    for key in timed_topics:
        d["requirement"]["allOf"].append({"if": has_key(key), "then": {"properties": {"timing": {"minItems": 1}}}})
    d["requirement"]["allOf"].append({"if": has_key("late_related_sae"), "then": {"properties": {"exceptions": {"minItems": 1}}}})
    for key, anchor, relation in [("infusion_c1d1", "infusion", "during"), ("observation_c1d1", "infusion_end", "after")]:
        d["requirement"]["allOf"].append({"if": has_key(key), "then": {"properties": {"timing": {"contains": {"properties": {"anchor": {"const": anchor}, "relation": {"const": relation}, "duration": {"type": "number", "exclusiveMinimum": 0}, "unit": {"enum": ["minutes", "hours"]}, "operator": {"enum": [">=", "≥"]}}, "required": ["anchor", "relation", "duration", "unit", "operator"]}}}}})
    d["safety_action"] = copy.deepcopy(d["requirement"])
    d["safety_action"]["properties"]["action_type"] = {"enum": ["record_or_report", "repeat_ecg", "hold_drug", "discontinue_drug", "notify_medical_monitor", "evaluate_cause", "collect_pk", "follow_up", "other"]}
    d["safety_action"]["required"].append("action_type")
    d["safety_action"]["allOf"].append({"if": {"properties": {"action_type": {"const": "repeat_ecg"}}}, "then": {"properties": {"timing": {"minItems": 1}}}})
    d["safety_rule"]["properties"]["actions"]["items"] = ref("safety_action")
    d["safety_rule"]["allOf"] = []
    for key, actions in {"qtc_repeat_hold": ["repeat_ecg", "hold_drug"], "qtc_persistent_response": ["discontinue_drug", "notify_medical_monitor", "evaluate_cause", "follow_up"], "qtc_confirmed_pk": ["collect_pk"]}.items():
        d["safety_rule"]["allOf"].append({"if": {"properties": {"requirement": has_key(key)}}, "then": {"properties": {"actions": {"allOf": [{"contains": {"properties": {"action_type": {"const": action}}, "required": ["action_type"]}} for action in actions]}}}})

    coverage = {}
    for key, policy in topics.items():
        coverage[key] = obj({
            "status": {"enum": ["extracted", "unresolved", "source_conflict"]},
            "item_ids": dict(type="array", items=copy.deepcopy(id_schema), uniqueItems=True),
            "gap_ids": dict(type="array", items=copy.deepcopy(id_schema), uniqueItems=True),
            "explanation": nullable_string(),
        }, policy["instruction"] + " Source anchors (navigation hints, not evidence): " + str(policy["source_pages"]) + ". An unavailable source must produce an unresolved gap, never invented content. Conditional patient applicability must be extracted as a rule, not omitted as not-applicable.")
        coverage[key]["allOf"] = [
            {"if": {"properties": {"status": {"const": "extracted"}}}, "then": {"properties": {"item_ids": {"minItems": 1}, "gap_ids": {"maxItems": 0}}},
             "else": {"properties": {"gap_ids": {"minItems": 1}, "explanation": string()}}}
        ]
    d["coverage_entry"] = copy.deepcopy(next(iter(coverage.values())))
    d["coverage_entry"]["description"] = "A sourced coverage claim or an explicit linked gap; the topic-specific instruction is on its named property."
    coverage = {key: {**ref("coverage_entry"), "description": definition["description"]} for key, definition in coverage.items()}
    schema["properties"]["coverage"] = obj(coverage, "Every key is mandatory. An explicit gap is valid extraction output but blocks completeness; it must never be treated as permission to render a complete order.")
    schema["properties"]["profile_id"] = {"const": PROFILE}
    inventory_item = obj({"status": {"enum": ["supplied", "not_supplied"]}, "filename": nullable_string(), "pages_reviewed": dict(type="array", items={"type": "integer", "minimum": 1}, uniqueItems=True), "limitations": array(string())})
    inventory_item["allOf"] = [{"if": {"properties": {"status": {"const": "supplied"}}}, "then": {"properties": {"filename": string(), "pages_reviewed": {"minItems": 1}}}, "else": {"properties": {"filename": {"type": "null"}, "pages_reviewed": {"maxItems": 0}, "limitations": {"minItems": 1}}}}]
    schema["properties"]["source_inventory"] = obj({key: copy.deepcopy(inventory_item) for key in source_ids}, "Echo actual submitted sources, not files merely mentioned in a prompt. Compared against separately supplied caller context by validator.")

    questions = {
        "ecg_postdose_anchor": "Resolve whether source postdose ECG is anchored to infusion start/end before merging with template EOI/PK rows; verify ECG window separately.",
        "pk_vitals_sequence": "Resolve template ECG-PK-vitals versus protocol ECG-first/vitals-before-laboratory-blood instructions, including applicability to PK.",
        "local_grid_intervals": "Confirm exact local vitals intervals and shaded-cell applicability without calling them protocol requirements.",
    }
    question_schema = {}
    for key, instruction in questions.items():
        q = obj({"status": {"enum": ["resolved_from_supplied_evidence", "unresolved"]}, "resolution": nullable_string(), "sources": array(ref("source")), "gap_ids": dict(type="array", items=copy.deepcopy(id_schema), uniqueItems=True)}, instruction)
        q["allOf"] = [{"if": {"properties": {"status": {"const": "resolved_from_supplied_evidence"}}}, "then": {"properties": {"resolution": string(), "sources": {"minItems": 1}, "gap_ids": {"maxItems": 0}}}, "else": {"properties": {"gap_ids": {"minItems": 1}, "resolution": {"type": "null"}}}}]
        question_schema[key] = q
    schema["properties"]["review_questions"] = obj(question_schema, "Known source/template interpretation questions. Confidence scores or model judgment alone cannot resolve these.")
    schema["required"] += ["profile_id", "coverage", "source_inventory", "review_questions"]
    target = dict(phase="Phase 1a", arm="BG-C0979 monotherapy", regimen="Q3W (every 3 weeks; 21-day cycle)", cycle=1, day=1)
    for key, value in target.items():
        schema["properties"]["order_context"]["properties"][key] = {"const": value}
    schema["properties"]["order_context"]["properties"]["sources"]["minItems"] = 1
    schema["properties"]["study"]["properties"]["protocol_number"]["allOf"] = [{"properties": {"value": {"const": "BG-C0979-101"}}}]
    schema["properties"]["study"]["properties"]["protocol_version"]["allOf"] = [{"properties": {"value": {"const": "2.0"}}}]

    policy = dict(profile_id=PROFILE, target_order=target, topics=topics,
                  source_ids=source_ids, required_review_questions=questions,
                  reviewed_page_tables={"28": 1, "29": 1, "30": 1, "31": 1, "32": 1, "33": 1, "40": 3, "41": 3, "42": 3, "43": 3, "104": 22, "105": 22})
    for filename, data in [("physician-order.schema.json", schema), ("coverage-policy.json", policy)]:
        (ROOT / filename).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")

    customer = ROOT.parent
    docs = [
        dict(document_id="protocol", role="clinical_protocol", filename="BG-C0979-101_Protocol_V2_14MAY2026.pdf", source_path=str(customer / "BG-C0979-101_Protocol_V2_14MAY2026.pdf"), availability="supplied", page_count=172),
        dict(document_id="order_example", role="hospital_template_and_comparison_example", filename="Cycle 1, Day 1 Phase 1a BG-C0979-101 .pdf", source_path=str(customer / "Cycle 1, Day 1 Phase 1a BG-C0979-101 .pdf"), availability="supplied", page_count=3),
    ]
    for key in source_ids[2:]:
        docs.append(dict(document_id=key, role=key, filename=None, source_path=None, availability="not_supplied", page_count=None))
    context = dict(profile_id=PROFILE, target_order=target, documents=docs,
                   include_future_visit_reminders=True,
                   local_mappings=[], patient_fields_policy="Leave patient identity, assigned dose, measurements, timestamps, dates and signatures blank. They are not protocol-extracted values.",
                   instruction="This manifest must match the actual documents submitted to the extractor. Local paths are preparation aids; mentioning a path is not uploading a source. Missing optional documents must stay not_supplied.")
    (ROOT / "example-request-context.json").write_text(json.dumps(context, indent=2) + "\n")
    print(f"Built {len(topics)} mandatory coverage topics, {len(questions)} review questions and {len(schema['properties'])} top-level fields.")


if __name__ == "__main__":
    build()
