"""Deterministic NZ customs-preparation demo. Python 3 standard library only.

Input: {facts: <source extraction>, assessment: <separate reviewed/scenario inputs>}.
This module never files a declaration, grants release, or approves a classification.
Rule evidence and effective dates are recorded in rules.json. Monetary output is NZD.
"""
import argparse
import json
import re
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RULES = json.loads((ROOT / "rules.json").read_text())
ZERO = Decimal("0")
CENT = Decimal("0.01")


def amount(value):
    if value is None or isinstance(value, bool):
        return None
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None
    return result if result.is_finite() and result >= 0 else None


def money(value):
    return None if value is None else format(value.quantize(CENT, rounding=ROUND_HALF_UP), ".2f")


def value_only(value):
    """Accept cited scalar wrappers without interpreting the citation as source text."""
    if isinstance(value, dict):
        if "value" in value:
            return value_only(value["value"])
        return {key: value_only(val) for key, val in value.items()}
    if isinstance(value, list):
        return [value_only(val) for val in value]
    return value


def source_checks(facts):
    issues = []
    rows = facts.get("items") or []
    total = amount(facts.get("invoice_total"))
    lines = [amount(row.get("line_amount")) for row in rows]
    if rows and all(val is not None for val in lines) and total is not None:
        if abs(sum(lines, ZERO) - total) > CENT:
            issues.append("Invoice line amounts do not reconcile to the printed total.")
    for index, row in enumerate(rows):
        qty, price, extended = [amount(row.get(key)) for key in ("quantity", "unit_price", "line_amount")]
        if all(val is not None for val in (qty, price, extended)):
            if abs(qty * price - extended) > CENT:
                issues.append(f"Invoice row {index + 1}: quantity times unit price differs from printed amount.")
    gross, net = amount(facts.get("gross_weight")), amount(facts.get("net_weight"))
    if gross is not None and net is not None and net > gross:
        issues.append("Net weight exceeds gross weight; check the source and weight units.")
    status = str(facts.get("document_status") or "").lower()
    if any(word in status for word in ("pending", "open", "draft", "not final", "not be final")):
        issues.append("Source invoice is not final/approved.")
    if not facts.get("country_of_origin"):
        issues.append("Explicit origin missing; exporter/factory address does not establish origin.")
    if not facts.get("document_number"):
        issues.append("Document identifier missing.")
    return issues


def packet_checks(facts, related):
    issues = []
    kinds = {doc.get("document_type") for doc in related}
    if "packing_list" not in kinds:
        issues.append("Original matching packing list missing; quantities cannot be reconciled across documents.")
    if not kinds.intersection({"bill_of_lading", "air_waybill"}):
        issues.append("Original matching transport document missing; shipment/route/weight cannot be fully verified.")
    for doc in related:
        # Join on a printed shipment reference, or a reviewed cross-reference; never just a seller name.
        same_ref = facts.get("shipment_reference") and doc.get("shipment_reference") == facts["shipment_reference"]
        reviewed_join = doc.get("join_reviewed") is True and doc.get("invoice_reference") == facts.get("document_number") and doc.get("join_evidence_ref")
        if not (same_ref or reviewed_join):
            issues.append("Supporting document linkage is unresolved; do not merge unrelated shipments.")
            continue
        if doc.get("document_type") == "packing_list":
            left, right = amount(facts.get("total_units")), amount(doc.get("total_units"))
            lu, ru = facts.get("total_unit_label"), doc.get("total_unit_label")
            if left is not None and right is not None:
                if not lu or not ru or lu != ru:
                    issues.append("Invoice/packing quantity units differ or are unresolved; use verified set/carton conversions.")
                elif left != right:
                    issues.append("Invoice and linked packing-list quantities disagree.")
    return issues


def assess(record):
    raw = record.get("facts") or {}
    facts = value_only(raw)
    assessment = record.get("assessment") or {}
    issues = source_checks(facts) + packet_checks(facts, value_only(record.get("related_documents") or []))
    is_scenario = assessment.get("scenario") is True
    destination = assessment.get("destination_country") if is_scenario else facts.get("destination_country")
    result = {
        "shipment_id": record.get("shipment_id"),
        "record_kind": "nz_what_if_scenario" if is_scenario else "original_document",
        "original_destination_country": facts.get("destination_country"),
        "assessment_destination_country": destination,
        "source_document_number": facts.get("document_number"),
        "source_evidence": record.get("source_evidence", {}),
        "citations_preserved_in_input": raw,
        "rules_version": RULES["version"],
        "currency": "NZD",
        "assumptions": assessment.get("assumptions") or [],
        "review_reasons": issues,
        "duty": None, "import_gst": None, "customs_levy_ex_gst": None,
        "mpi_levy_ex_gst": None, "levy_gst": None, "levies_including_gst": None,
        "statutory_total": None, "additional_fees": [], "additional_fees_including_gst": None,
        "known_charges_total": None, "landed_cost_complete": False,
        "customs_submission_enabled": False, "customs_release_status": "not_requested",
        "manual_broker_review_required": True,
    }
    if str(destination or "").upper() not in ("NZ", "NEW ZEALAND"):
        result["status"] = "not_a_new_zealand_import"
        issues.append("Original destination is outside New Zealand or unresolved; no NZ charges applied.")
        return result
    if is_scenario and not result["assumptions"]:
        issues.append("Scenario assumptions must be explicit.")
    if not assessment.get("valuation_reviewed"):
        issues.append("Customs valuation and adjustments require review; invoice total is not automatically customs value.")
    if not assessment.get("consignment_aggregation_reviewed"):
        issues.append("Consignment aggregation and levy incidence require review; separate invoices may share one consignment.")
    if assessment.get("ordinary_commercial_goods") is not True:
        issues.append("Special goods, exemptions, excise, concessions or trade remedies need a separate assessment.")
        result["status"] = "review_required"
        return result
    try:
        entry = date.fromisoformat(assessment["entry_date"])
    except (KeyError, ValueError, TypeError):
        issues.append("Valid entry date required to select the exchange rate and levy schedule.")
        result["status"] = "review_required"
        return result
    if not date.fromisoformat(RULES["valid_from"]) <= entry <= date.fromisoformat(RULES["verified_through"]):
        issues.append("Entry date outside the verified rule snapshot; refresh tariff, GST and levy sources.")
        result["status"] = "review_required"
        return result
    currency = str(assessment.get("currency") or facts.get("currency") or "").upper()
    fx_window = RULES["fx"]
    if currency != "NZD" and not date.fromisoformat(fx_window["from"]) <= entry <= date.fromisoformat(fx_window["to"]):
        issues.append("No official exchange rate for this entry date.")
        result["status"] = "review_required"
        return result
    fx = amount("1" if currency == "NZD" else fx_window["foreign_units_per_nzd"].get(currency))
    if fx is None or fx == ZERO:
        issues.append("Supported official currency conversion missing; do not use a spot or invoice-date rate.")
        result["status"] = "review_required"
        return result
    result["exchange_rate"] = {"foreign_currency": currency, "foreign_units_per_nzd": str(fx), "entry_date": entry.isoformat(), "source": fx_window["source"]}
    values = assessment.get("lines") or []
    if not values:
        issues.append("Line-level customs values and NZ classifications required.")
        result["status"] = "review_required"
        return result
    value_sum, duty_sum, calculations = ZERO, ZERO, []
    complete = True
    gst_rate = amount(RULES["gst_rate"])
    for index, line in enumerate(values):
        declared = amount(line.get("customs_value"))
        code = re.sub(r"[.\s]", "", str(line.get("nz_tariff_code") or ""))
        tariff = RULES["tariff"].get(code)
        item = {"source_line_reference": line.get("source_line_reference"), "nz_tariff_code": code, "value_nzd": None, "rate": None, "duty_nzd": None}
        calculations.append(item)
        if declared is None or tariff is None:
            complete = False
            issues.append(f"Assessment line {index + 1}: invalid value or unsupported/unresolved NZ classification.")
            continue
        if line.get("classification_reviewed") is not True:
            issues.append(f"Assessment line {index + 1}: classification is provisional.")
        line_value = declared / fx
        value_sum += line_value
        normal = amount(tariff["normal_rate"])
        rate = normal
        decision = line.get("preference_decision")
        if decision == "broker_approved":
            candidate = amount(line.get("broker_approved_rate"))
            if (candidate is None or candidate > normal or not line.get("origin_country")
                    or not line.get("origin_evidence_ref") or not line.get("tariff_decision_ref")):
                complete = False
                issues.append(f"Assessment line {index + 1}: preferential rate lacks a documented origin and broker tariff decision.")
                continue
            rate = candidate
        elif decision != "normal_rate_no_preference_claim":
            complete = False
            issues.append(f"Assessment line {index + 1}: preference decision unresolved; origin alone does not earn a zero rate.")
            continue
        duty = (line_value * rate).quantize(CENT, rounding=ROUND_HALF_UP)
        duty_sum += duty
        item.update(value_nzd=money(line_value), rate=str(rate), duty_nzd=money(duty), tariff_source=tariff["source"])
    result["line_calculations"] = calculations
    result["customs_value_nzd"] = money(value_sum) if all(amount(line.get("customs_value")) is not None and re.sub(r"[.\s]", "", str(line.get("nz_tariff_code") or "")) in RULES["tariff"] for line in values) else None
    coverage_total = amount(assessment.get("customs_value_total"))
    if coverage_total is None or abs(sum((amount(line.get("customs_value")) or ZERO for line in values), ZERO) - coverage_total) > CENT:
        complete = False
        issues.append("Assessment lines do not cover an explicit full customs-value total; full taxes withheld.")
    if assessment.get("cif_or_freight_included") is not False:
        complete = False
        issues.append("Confirm international freight/insurance are excluded from line customs values to avoid double counting.")
    mode = str(assessment.get("transport_mode") or facts.get("transport_mode") or "").lower()
    mode = "sea" if mode in ("sea", "ocean") else mode
    if result["customs_value_nzd"] is None:
        issues.append("Incomplete goods classification/value coverage; shipment levy band and full total withheld.")
        result["status"] = "review_required"
        return result
    high_value = value_sum > Decimal("1000")
    band = "high" if high_value else "low"
    levy = RULES["levies"].get(f"{band}_{mode}")
    if levy is None:
        complete = False
        issues.append("Transport mode unresolved or outside air/sea scope; levy withheld.")
    else:
        customs, mpi = amount(levy["customs"]), amount(levy["mpi"])
        # Round GST per agency component; retain separate components for an auditable bill.
        levy_gst = (customs * gst_rate).quantize(CENT, rounding=ROUND_HALF_UP) + (mpi * gst_rate).quantize(CENT, rounding=ROUND_HALF_UP)
        result.update(customs_levy_ex_gst=money(customs), mpi_levy_ex_gst=money(mpi), levy_gst=money(levy_gst), levies_including_gst=money(customs + mpi + levy_gst))
        result["levy_payer"] = "usually_importer" if high_value else "usually_freight_forwarder"
        result["levy_pass_through_to_importer"] = "not_assumed"
    if not high_value:
        result.update(duty="0.00", import_gst="0.00")
        result["border_collection_note"] = "Ordinary goods at or below NZD 1000: no border duty/GST in this scoped demo; overseas point-of-sale GST and consignment aggregation must be checked. Low-value levies are still separate."
    elif complete:
        result["duty"] = money(duty_sum)
        freight, insurance = amount(assessment.get("international_freight_nzd")), amount(assessment.get("international_insurance_nzd"))
        if freight is None or insurance is None:
            complete = False
            issues.append("International freight/insurance missing; GST and total withheld. Missing is not zero.")
        else:
            result["import_gst_base_nzd"] = money(value_sum + duty_sum + freight + insurance)
            result["import_gst"] = money((value_sum + duty_sum + freight + insurance) * gst_rate)
    extra_total = ZERO
    extra_complete = True
    for fee in assessment.get("additional_fees") or []:
        ex_gst, fee_rate = amount(fee.get("amount_nzd_ex_gst")), amount(fee.get("gst_rate"))
        if ex_gst is None or fee_rate is None or fee_rate > 1 or not fee.get("evidence_ref"):
            extra_complete = False
            issues.append("An additional service fee lacks an amount, tax treatment or evidence; it is not assumed zero.")
            continue
        tax = (ex_gst * fee_rate).quantize(CENT, rounding=ROUND_HALF_UP)
        result["additional_fees"].append({"name": fee.get("name"), "ex_gst": money(ex_gst), "gst": money(tax), "including_gst": money(ex_gst + tax), "evidence_ref": fee["evidence_ref"]})
        extra_total += ex_gst + tax
    result["additional_fees_including_gst"] = money(extra_total) if extra_complete else None
    if complete and all(result[key] is not None for key in ("duty", "import_gst", "levies_including_gst")):
        result["statutory_total"] = money(sum((amount(result[key]) for key in ("duty", "import_gst", "levies_including_gst")), ZERO))
        if extra_complete:
            result["known_charges_total"] = money(amount(result["statutory_total"]) + extra_total)
    result["status"] = "scenario_estimate_review_required" if is_scenario else "broker_review_required"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.loads(args.input.read_text())
    result = [assess(record) for record in payload] if isinstance(payload, list) else assess(payload)
    encoded = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n")
    else:
        print(encoded)


if __name__ == "__main__":
    main()
