# Prompt for Devin

I am attaching a folder named `Kroll Pipeline Upload Pack (2026-08-20)`. Build two working Reducto extraction pipelines from the supplied documents and schemas. Do not merely propose an architecture—implement the pipelines, run them against the supplied files, and document how I can run them again.

## Business context

This is a demo for Kroll's private-capital and credit work. The goal is to show how heterogeneous borrower documents can be converted into normalized, citation-backed data that can support a semantic layer across borrowers, facilities, reporting periods, covenant tests, and source documents.

Use Reducto's **Extract** workflow for the structured outputs below. Parse may be used internally for inspection, troubleshooting, or preserving document structure, but parse-only output is not the finished product.

## Pipeline 1: Borrower Financial Reporting

Input directory:

`01 Borrower Financial Reporting/`

Process these source documents:

1. `Iron_Mountain_Q2_2025_Quarterly_Financials_and_Debt_Schedule.pdf`
   - Current-period quarterly financial reporting.
   - Also contains capitalization and debt-maturity information.
2. `Iron_Mountain_Q1_2025_Prior_Period_Financials.pdf`
   - Prior-period reporting for the same company.
   - Deliberately pair this with the Q2 document for period-over-period comparison.
3. `Synchronoss_Management_Financial_Projections_2025-2029.pdf`
   - Management forecast and forward-looking financial projections.
4. `Illustrative_13_Week_Cash_Flow_Demo.xlsx`
   - Illustrative liquidity forecast template; it is not actual borrower reporting.
5. `Freshpet_Q1_2025_KPI_and_Management_Presentation.pdf`
   - KPI and management reporting pack.

Use the Borrower Financial Reporting schema embedded below without silently deleting or renaming fields.

## Pipeline 2: Covenant Compliance

Input directory:

`02 Covenant Compliance/`

Process these source documents:

1. `UNICEF_USA_Q3_FY26_Completed_Compliance_Certificate.pdf`
   - A genuinely completed public compliance certificate.
2. `DEMO_UNICEF_Covenant_Calculation_Workbook.xlsx`
   - A clearly labeled demo workbook derived from the UNICEF certificate.
   - Deliberately pair it with the UNICEF PDF to show the same covenant data arriving in two formats.
3. `Quintana_Form_of_Borrowing_Base_Certificate.pdf`
   - A blank legal form/template, not a completed borrowing-base submission.
4. `Barnes_and_Noble_Twelfth_Amendment_and_Waiver.pdf`
   - An executed amendment and waiver that may change operative credit terms.
5. `Sample_Annual_and_Quarterly_Officer_Certificates.pdf`
   - Blank legal forms/templates, not completed certificates.
6. `RigNet_Form_of_Compliance_Certificate_and_Covenant_Worksheets.pdf`
   - A blank compliance-certificate and covenant-workbook form, not a completed submission.

Use the Covenant Compliance schema embedded below without silently deleting or renaming fields.

## Critical data-handling rules

1. Do not treat all supplied documents as belonging to the same borrower or deal.
2. The only deliberate same-entity or same-information pairs are:
   - Iron Mountain Q1 2025 and Q2 2025.
   - The UNICEF completed certificate and the demo UNICEF calculation workbook.
3. Extract each document independently before creating any cross-document links.
4. Preserve the source document name, page or sheet, table or section, and Reducto citation information wherever the API returns it.
5. Never invent, calculate, or legally interpret a value when the schema says to extract only what is stated.
6. Distinguish reported results from calculated values. Do not convert a blank form into a completed result.
7. Preserve currency, scale, sign, period, actual/budget/forecast basis, and consolidation scope.
8. If a field is not stated, return null or omit it according to Reducto's schema behavior. Do not guess.
9. Keep raw Reducto responses in addition to normalized outputs so every result can be audited.
10. Record extraction errors per document without causing the entire batch to fail.

## Semantic-layer output

In addition to one JSON extraction result per document, create a normalized cross-document output suitable for a semantic layer. At minimum, model:

- entities or borrowers;
- source documents;
- reporting periods;
- financial metrics;
- debt instruments and balances;
- liquidity observations;
- covenant tests;
- covenant inputs and adjustments;
- borrowing-base observations;
- certification and default disclosures;
- amendments or waivers; and
- citations back to the source document.

Use stable IDs and explicit relationships. Do not merge records merely because names are similar. Include a simple example query or script showing:

1. Iron Mountain Q1 versus Q2 financial metrics and debt information.
2. UNICEF's reported covenant threshold, reported result, compliance status, and supporting calculation inputs across the PDF and XLSX.

## Implementation requirements

1. Use environment variables for the Reducto API key and any project-specific settings. Do not hard-code secrets.
2. Provide a runnable command that processes both directories and another command that processes one file.
3. Handle asynchronous Reducto jobs and polling robustly.
4. Use sensible retry logic for transient failures.
5. Write outputs into clearly separated raw and normalized directories.
6. Validate returned JSON against the applicable schema and report validation failures.
7. Add tests for document-to-pipeline routing, same-entity linking, null handling, and schema validation.
8. Include a README with setup, environment variables, commands, expected outputs, and troubleshooting.
9. At completion, give me the exact commands to run and a short summary of the extraction results from every supplied document.

## Acceptance criteria

- Every listed source document is routed to the correct pipeline.
- Every document produces a raw response or a clearly logged error.
- Successful jobs produce schema-conforming normalized JSON.
- Iron Mountain Q1 and Q2 are linked without linking unrelated issuers.
- The two UNICEF files are linked while remaining distinct source documents.
- Blank templates are labeled as templates and do not produce fabricated reported results.
- Source citations are retained.
- The implementation is runnable from a clean environment by following the README.

## Exact Borrower Financial Reporting extraction schema

```json
{
  "instructions": {
    "schema": {
      "type": "object",
      "properties": {
        "document_metadata": {
          "type": "object",
          "properties": {
            "document_type": {
              "type": "string",
              "enum": [
                "audited_financial_statements",
                "unaudited_financial_statements",
                "management_accounts",
                "kpi_pack",
                "budget",
                "forecast",
                "liquidity_forecast",
                "debt_schedule",
                "lender_presentation",
                "board_pack",
                "other"
              ],
              "description": "Best matching type based on the document title and contents."
            },
            "document_title": {
              "type": "string",
              "description": "Full title exactly as stated."
            },
            "borrower_name": {
              "type": "string",
              "description": "Legal or reported name of the borrower or portfolio company."
            },
            "reporting_entity": {
              "type": "string",
              "description": "Entity or consolidated group whose results are presented."
            },
            "reporting_period_start": {
              "type": "string",
              "description": "Start of the reporting period, YYYY-MM-DD when stated."
            },
            "reporting_period_end": {
              "type": "string",
              "description": "End of the reporting period, YYYY-MM-DD when stated."
            },
            "as_of_date": {
              "type": "string",
              "description": "Balance-sheet, liquidity, debt-schedule, or forecast as-of date, YYYY-MM-DD when stated."
            },
            "period_type": {
              "type": "string",
              "enum": [
                "monthly",
                "quarterly",
                "year_to_date",
                "annual",
                "point_in_time",
                "forecast_period",
                "other"
              ],
              "description": "Reporting cadence."
            },
            "value_basis": {
              "type": "string",
              "enum": [
                "actual",
                "budget",
                "forecast",
                "mixed",
                "other"
              ],
              "description": "Primary value basis in the document."
            },
            "accounting_basis": {
              "type": "string",
              "description": "Accounting basis exactly as stated, such as US GAAP, IFRS, cash basis, or management basis."
            },
            "audit_status": {
              "type": "string",
              "enum": [
                "audited",
                "reviewed",
                "compiled",
                "unaudited",
                "not_stated"
              ],
              "description": "Audit or review status."
            },
            "presentation_currency": {
              "type": "string",
              "description": "Primary ISO currency code or currency name exactly as stated."
            },
            "presentation_scale": {
              "type": "string",
              "description": "Primary scale such as units, thousands, or millions."
            }
          },
          "required": [],
          "description": "Document identity, period, basis, currency, and scale."
        },
        "financial_metrics": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "normalized_metric": {
                "type": "string",
                "enum": [
                  "revenue",
                  "net_revenue",
                  "gross_profit",
                  "operating_income",
                  "ebit",
                  "ebitda",
                  "adjusted_ebitda",
                  "net_income",
                  "cash",
                  "restricted_cash",
                  "total_assets",
                  "total_debt",
                  "net_debt",
                  "capital_expenditures",
                  "operating_cash_flow",
                  "free_cash_flow",
                  "liquidity",
                  "working_capital",
                  "accounts_receivable",
                  "inventory",
                  "accounts_payable",
                  "other"
                ],
                "description": "Best matching normalized metric."
              },
              "reported_label": {
                "type": "string",
                "description": "Metric label exactly as printed in the source."
              },
              "reported_value": {
                "type": "number",
                "description": "Numeric value exactly as reported after applying only the document's stated sign; do not calculate."
              },
              "currency": {
                "type": "string",
                "description": "Currency associated with the value."
              },
              "scale": {
                "type": "string",
                "description": "Units, thousands, millions, basis points, percentage, or other stated scale."
              },
              "period_start": {
                "type": "string",
                "description": "Metric period start, YYYY-MM-DD when stated."
              },
              "period_end": {
                "type": "string",
                "description": "Metric period end or as-of date, YYYY-MM-DD when stated."
              },
              "value_type": {
                "type": "string",
                "enum": [
                  "actual",
                  "budget",
                  "forecast",
                  "prior_actual",
                  "other"
                ],
                "description": "Whether the value is actual, budget, forecast, prior actual, or other."
              },
              "consolidation_scope": {
                "type": "string",
                "description": "Consolidated, segment, business unit, legal entity, or other scope exactly as stated."
              },
              "source_statement_or_table": {
                "type": "string",
                "description": "Statement, schedule, sheet, or table name where the metric appears."
              },
              "notes": {
                "type": "string",
                "description": "Source-stated qualifiers, footnotes, exclusions, or accounting notes."
              }
            },
            "required": []
          },
          "description": "Source-stated operating, balance-sheet, cash-flow, debt, and liquidity values. Keep every period, basis, and scope as a separate row."
        },
        "debt_balances": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "instrument_or_facility_name": {
                "type": "string",
                "description": "Debt instrument, facility, or tranche exactly as stated."
              },
              "borrower_or_issuer": {
                "type": "string",
                "description": "Borrower or issuer for this debt item."
              },
              "principal_outstanding": {
                "type": "number",
                "description": "Principal outstanding exactly as stated."
              },
              "drawn_amount": {
                "type": "number",
                "description": "Drawn amount exactly as stated."
              },
              "undrawn_amount": {
                "type": "number",
                "description": "Undrawn or available commitment exactly as stated."
              },
              "total_commitment": {
                "type": "number",
                "description": "Total commitment exactly as stated."
              },
              "current_portion": {
                "type": "number",
                "description": "Current portion exactly as stated."
              },
              "long_term_portion": {
                "type": "number",
                "description": "Long-term portion exactly as stated."
              },
              "accrued_interest": {
                "type": "number",
                "description": "Accrued interest exactly as stated."
              },
              "currency": {
                "type": "string",
                "description": "Currency for the debt values."
              },
              "scale": {
                "type": "string",
                "description": "Units, thousands, or millions."
              },
              "maturity_date": {
                "type": "string",
                "description": "Maturity date, YYYY-MM-DD when stated."
              },
              "stated_interest_rate": {
                "type": "string",
                "description": "Interest rate, benchmark plus spread, or fixed rate exactly as reported."
              },
              "balance_as_of_date": {
                "type": "string",
                "description": "Date the balance applies to, YYYY-MM-DD when stated."
              },
              "source_schedule": {
                "type": "string",
                "description": "Debt schedule, note, sheet, or table name."
              }
            },
            "required": []
          },
          "description": "Reported debt and commitment balances by instrument or facility. Never infer the facility from a total."
        },
        "liquidity": {
          "type": "object",
          "properties": {
            "unrestricted_cash": {
              "type": "number",
              "description": "Unrestricted cash exactly as stated."
            },
            "revolver_availability": {
              "type": "number",
              "description": "Available revolver amount exactly as stated."
            },
            "other_available_liquidity": {
              "type": "number",
              "description": "Other source-stated available liquidity."
            },
            "total_liquidity": {
              "type": "number",
              "description": "Total liquidity only when explicitly stated; do not sum components."
            },
            "minimum_cash_requirement": {
              "type": "number",
              "description": "Minimum cash requirement exactly as stated."
            },
            "forecast_low_point": {
              "type": "number",
              "description": "Forecast minimum liquidity or cash low point exactly as stated."
            },
            "low_point_date": {
              "type": "string",
              "description": "Date of the forecast low point, YYYY-MM-DD when stated."
            },
            "currency": {
              "type": "string",
              "description": "Currency for liquidity values."
            },
            "scale": {
              "type": "string",
              "description": "Units, thousands, or millions."
            },
            "as_of_date": {
              "type": "string",
              "description": "Liquidity as-of date, YYYY-MM-DD when stated."
            }
          },
          "required": [],
          "description": "Liquidity values explicitly stated in the source."
        },
        "management_adjustments": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "adjustment_name": {
                "type": "string",
                "description": "Adjustment or add-back label exactly as stated."
              },
              "amount": {
                "type": "number",
                "description": "Adjustment amount exactly as stated."
              },
              "direction": {
                "type": "string",
                "enum": [
                  "add_back",
                  "deduction",
                  "reclassification",
                  "other"
                ],
                "description": "Treatment stated in the source."
              },
              "recurrence": {
                "type": "string",
                "enum": [
                  "recurring",
                  "non_recurring",
                  "unknown"
                ],
                "description": "How management characterizes recurrence."
              },
              "applicable_period": {
                "type": "string",
                "description": "Period to which the adjustment applies."
              },
              "rationale": {
                "type": "string",
                "description": "Management's stated explanation or rationale."
              },
              "cap_or_limit": {
                "type": "string",
                "description": "Any source-stated cap, limit, or eligibility qualifier."
              },
              "related_metric": {
                "type": "string",
                "description": "Metric affected, such as Adjusted EBITDA."
              }
            },
            "required": []
          },
          "description": "Management adjustments and EBITDA add-backs exactly as presented, without evaluating eligibility."
        },
        "operational_kpis": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "kpi_name": {
                "type": "string",
                "description": "KPI label exactly as stated."
              },
              "value": {
                "type": "number",
                "description": "KPI value exactly as stated."
              },
              "unit": {
                "type": "string",
                "description": "Unit such as count, percentage, dollars, utilization, or days."
              },
              "period_start": {
                "type": "string",
                "description": "KPI period start, YYYY-MM-DD when stated."
              },
              "period_end": {
                "type": "string",
                "description": "KPI period end or as-of date, YYYY-MM-DD when stated."
              },
              "value_type": {
                "type": "string",
                "enum": [
                  "actual",
                  "budget",
                  "forecast",
                  "prior_actual",
                  "other"
                ],
                "description": "Actual, budget, forecast, or prior actual."
              },
              "segment_or_scope": {
                "type": "string",
                "description": "Business unit, geography, product, or other scope."
              },
              "notes": {
                "type": "string",
                "description": "Source-stated definition or qualifier."
              }
            },
            "required": []
          },
          "description": "Operational KPIs used to explain borrower performance."
        },
        "variances_and_explanations": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "metric_or_kpi": {
                "type": "string",
                "description": "Metric or KPI being discussed."
              },
              "comparison": {
                "type": "string",
                "description": "Comparison such as actual vs budget, current vs prior period, or forecast revision."
              },
              "stated_variance_value": {
                "type": "number",
                "description": "Variance only when explicitly stated."
              },
              "stated_variance_percentage": {
                "type": "number",
                "description": "Variance percentage only when explicitly stated."
              },
              "explanation": {
                "type": "string",
                "description": "Management's source-stated explanation for the variance."
              },
              "period": {
                "type": "string",
                "description": "Period to which the explanation applies."
              }
            },
            "required": []
          },
          "description": "Source-stated variances and management explanations. Do not calculate variances."
        },
        "qualifications_and_flags": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "flag_type": {
                "type": "string",
                "enum": [
                  "going_concern",
                  "audit_qualification",
                  "restatement",
                  "covenant_warning",
                  "liquidity_warning",
                  "subsequent_event",
                  "other"
                ],
                "description": "Type of qualification or warning."
              },
              "description": {
                "type": "string",
                "description": "Exact substance of the qualification, warning, restatement, or subsequent event."
              },
              "affected_period": {
                "type": "string",
                "description": "Period affected when stated."
              },
              "auditor_or_management": {
                "type": "string",
                "description": "Party making the statement."
              }
            },
            "required": []
          },
          "description": "Material accounting, audit, liquidity, covenant, or restatement flags."
        }
      },
      "required": [],
      "description": "Structured borrower reporting for private-credit monitoring and valuation."
    },
    "system_prompt": "This document is borrower financial reporting used for private-credit monitoring and valuation. Extract only values and explanations explicitly stated in the source. Process all statements, schedules, notes, tabs, tables, and footnotes. Preserve each value's reporting period, actual/budget/forecast basis, consolidation scope, currency, scale, and sign. Keep reported EBITDA and Adjusted EBITDA separate. Keep debt instruments and facilities separate. Do not calculate totals, ratios, variances, leverage, covenant compliance, free cash flow, net debt, or liquidity. Only populate a derived-looking field when the source itself explicitly states that value. Do not judge whether an adjustment is covenant-permitted. If a value or date is missing, omit it rather than infer it."
  },
  "settings": {
    "deep_extract": true,
    "citations": {
      "enabled": true,
      "numerical_confidence": true
    }
  }
}
```

## Exact Covenant Compliance extraction schema

```json
{
  "instructions": {
    "schema": {
      "type": "object",
      "properties": {
        "document_metadata": {
          "type": "object",
          "properties": {
            "document_type": {
              "type": "string",
              "enum": [
                "compliance_certificate",
                "covenant_calculation_workbook",
                "borrowing_base_certificate",
                "officer_certificate",
                "lender_report",
                "waiver_request",
                "default_notice",
                "reservation_of_rights",
                "other"
              ],
              "description": "Best matching document type."
            },
            "document_title": {
              "type": "string",
              "description": "Full title exactly as stated."
            },
            "borrower_name": {
              "type": "string",
              "description": "Legal name of the borrower or credit group."
            },
            "agreement_reference": {
              "type": "string",
              "description": "Credit agreement title and date referenced by the document."
            },
            "test_date": {
              "type": "string",
              "description": "Covenant or borrowing-base test date, YYYY-MM-DD when stated."
            },
            "reporting_period_start": {
              "type": "string",
              "description": "Start of the tested period, YYYY-MM-DD when stated."
            },
            "reporting_period_end": {
              "type": "string",
              "description": "End of the tested period, YYYY-MM-DD when stated."
            },
            "certificate_date": {
              "type": "string",
              "description": "Date of certification or delivery, YYYY-MM-DD when stated."
            },
            "currency": {
              "type": "string",
              "description": "Primary currency for calculations."
            },
            "scale": {
              "type": "string",
              "description": "Primary scale such as units, thousands, or millions."
            }
          },
          "required": [],
          "description": "Identity and tested period for the compliance document."
        },
        "covenant_tests": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "covenant_name": {
                "type": "string",
                "description": "Covenant name exactly as stated."
              },
              "covenant_type": {
                "type": "string",
                "enum": [
                  "maximum_total_leverage",
                  "maximum_first_lien_leverage",
                  "maximum_secured_leverage",
                  "minimum_fixed_charge_coverage",
                  "minimum_interest_coverage",
                  "minimum_liquidity",
                  "minimum_ebitda",
                  "borrowing_base",
                  "capital_expenditures",
                  "other"
                ],
                "description": "Best matching covenant type."
              },
              "agreement_section": {
                "type": "string",
                "description": "Credit agreement article, section, or schedule governing the test."
              },
              "definition_references": {
                "type": "array",
                "items": {
                  "type": "string"
                },
                "description": "Defined terms or agreement sections explicitly referenced by the calculation."
              },
              "test_frequency": {
                "type": "string",
                "description": "Monthly, quarterly, annual, springing, or other frequency."
              },
              "applicability_or_springing_trigger": {
                "type": "string",
                "description": "Conditions that make the covenant applicable, including source-stated springing triggers."
              },
              "threshold_operator": {
                "type": "string",
                "description": "Operator exactly as stated, such as not greater than, at least, or not less than."
              },
              "threshold_value": {
                "type": "number",
                "description": "Numeric covenant threshold exactly as stated."
              },
              "threshold_unit": {
                "type": "string",
                "description": "Ratio, percentage, currency, or other unit."
              },
              "reported_result": {
                "type": "number",
                "description": "Result reported in the certificate or workbook; do not recalculate."
              },
              "result_unit": {
                "type": "string",
                "description": "Ratio, percentage, currency, or other unit."
              },
              "reported_status": {
                "type": "string",
                "enum": [
                  "compliant",
                  "non_compliant",
                  "not_tested",
                  "not_stated"
                ],
                "description": "Compliance status expressly stated."
              },
              "stated_headroom": {
                "type": "number",
                "description": "Headroom or cushion only when explicitly stated; do not calculate."
              },
              "headroom_unit": {
                "type": "string",
                "description": "Ratio, percentage, currency, or other unit."
              },
              "cure_rights_or_actions": {
                "type": "string",
                "description": "Source-stated equity cure, cure period, remediation, or other action."
              },
              "notes_and_exceptions": {
                "type": "string",
                "description": "Qualifiers, exclusions, reservations, or explanatory notes."
              }
            },
            "required": []
          },
          "description": "Each covenant test and its source-stated threshold, result, and status."
        },
        "calculation_inputs": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "covenant_name": {
                "type": "string",
                "description": "Covenant test to which the input relates."
              },
              "input_label": {
                "type": "string",
                "description": "Calculation input label exactly as stated."
              },
              "reported_value": {
                "type": "number",
                "description": "Input value exactly as stated."
              },
              "currency": {
                "type": "string",
                "description": "Currency when applicable."
              },
              "scale_or_unit": {
                "type": "string",
                "description": "Units, thousands, millions, ratio, percentage, basis points, or other unit."
              },
              "period_start": {
                "type": "string",
                "description": "Input period start, YYYY-MM-DD when stated."
              },
              "period_end": {
                "type": "string",
                "description": "Input period end or as-of date, YYYY-MM-DD when stated."
              },
              "source_sheet_or_schedule": {
                "type": "string",
                "description": "Workbook tab, schedule, table, or section."
              },
              "subtotal_or_component": {
                "type": "string",
                "enum": [
                  "component",
                  "subtotal",
                  "final_input",
                  "other"
                ],
                "description": "Whether the source presents this as a component, subtotal, or final input."
              },
              "notes": {
                "type": "string",
                "description": "Source-stated definition, qualifier, or cross-reference."
              }
            },
            "required": []
          },
          "description": "Reported components and subtotals used in covenant calculations. Do not rebuild the calculation."
        },
        "covenant_adjustments": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "covenant_name": {
                "type": "string",
                "description": "Covenant test to which the adjustment relates."
              },
              "adjustment_label": {
                "type": "string",
                "description": "Add-back, deduction, pro forma item, or other adjustment exactly as stated."
              },
              "amount": {
                "type": "number",
                "description": "Adjustment amount exactly as stated."
              },
              "direction": {
                "type": "string",
                "enum": [
                  "add_back",
                  "deduction",
                  "pro_forma_increase",
                  "pro_forma_decrease",
                  "other"
                ],
                "description": "Treatment stated in the source."
              },
              "cap_or_limit": {
                "type": "string",
                "description": "Any source-stated cap, basket, percentage, or eligibility limit."
              },
              "rationale": {
                "type": "string",
                "description": "Source-stated explanation."
              },
              "period": {
                "type": "string",
                "description": "Applicable period."
              }
            },
            "required": []
          },
          "description": "Adjustments used in covenant calculations, without determining legal eligibility."
        },
        "borrowing_base": {
          "type": "object",
          "properties": {
            "gross_collateral_amount": {
              "type": "number",
              "description": "Gross collateral amount exactly as stated."
            },
            "eligible_receivables": {
              "type": "number",
              "description": "Eligible receivables exactly as stated."
            },
            "eligible_inventory": {
              "type": "number",
              "description": "Eligible inventory exactly as stated."
            },
            "other_eligible_collateral": {
              "type": "number",
              "description": "Other eligible collateral exactly as stated."
            },
            "receivables_advance_rate": {
              "type": "number",
              "description": "Receivables advance rate exactly as stated."
            },
            "inventory_advance_rate": {
              "type": "number",
              "description": "Inventory advance rate exactly as stated."
            },
            "reserves": {
              "type": "number",
              "description": "Total reserves exactly as stated."
            },
            "borrowing_base_amount": {
              "type": "number",
              "description": "Borrowing base amount exactly as stated."
            },
            "outstanding_revolver_usage": {
              "type": "number",
              "description": "Outstanding revolving usage exactly as stated."
            },
            "availability": {
              "type": "number",
              "description": "Availability exactly as stated."
            },
            "excess_availability": {
              "type": "number",
              "description": "Excess availability exactly as stated."
            },
            "currency": {
              "type": "string",
              "description": "Currency for borrowing-base amounts."
            },
            "scale": {
              "type": "string",
              "description": "Units, thousands, or millions."
            },
            "as_of_date": {
              "type": "string",
              "description": "Borrowing-base as-of date, YYYY-MM-DD when stated."
            }
          },
          "required": [],
          "description": "Borrowing-base values only when explicitly stated."
        },
        "breaches_exceptions_and_waivers": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "issue_type": {
                "type": "string",
                "enum": [
                  "breach",
                  "anticipated_breach",
                  "exception",
                  "waiver_request",
                  "waiver_granted",
                  "reservation_of_rights",
                  "other"
                ],
                "description": "Best matching issue type."
              },
              "covenant_or_obligation": {
                "type": "string",
                "description": "Affected covenant or obligation."
              },
              "description": {
                "type": "string",
                "description": "Exact substance of the issue or requested relief."
              },
              "occurrence_or_test_date": {
                "type": "string",
                "description": "Date or period of the issue."
              },
              "status": {
                "type": "string",
                "description": "Status exactly as stated."
              },
              "cure_deadline": {
                "type": "string",
                "description": "Cure or response deadline, YYYY-MM-DD when stated."
              },
              "waiver_or_amendment_reference": {
                "type": "string",
                "description": "Related waiver, amendment, consent, or lender communication."
              },
              "scope_and_limitations": {
                "type": "string",
                "description": "One-time/continuing nature, limited period, conditions, exclusions, and reservation language."
              }
            },
            "required": []
          },
          "description": "Compliance exceptions, breaches, waiver requests, and related relief."
        },
        "certification": {
          "type": "object",
          "properties": {
            "certification_statement": {
              "type": "string",
              "description": "Operative certification language or concise source-faithful summary."
            },
            "certifying_person_name": {
              "type": "string",
              "description": "Name of the signing or certifying person."
            },
            "certifying_person_title": {
              "type": "string",
              "description": "Title of the signing or certifying person."
            },
            "certifying_entity": {
              "type": "string",
              "description": "Entity on whose behalf the certificate is delivered."
            },
            "signature_date": {
              "type": "string",
              "description": "Signature date, YYYY-MM-DD when stated."
            },
            "delivery_requirement_reference": {
              "type": "string",
              "description": "Agreement section requiring delivery."
            }
          },
          "required": [],
          "description": "Certification and signatory details."
        }
      },
      "required": [],
      "description": "Structured covenant compliance data for private-credit monitoring."
    },
    "system_prompt": "This document is a compliance certificate, covenant calculation workbook, borrowing-base certificate, officer certificate, waiver request, lender report, or related monitoring document. Extract only source-stated covenant thresholds, reported results, statuses, calculation inputs, adjustments, borrowing-base values, exceptions, and certifications. Preserve the tested period, currency, scale, exact covenant name, agreement section, and defined-term references. Do not recompute any result, headroom, ratio, subtotal, borrowing base, or compliance status. Do not decide whether an adjustment is permitted under the credit agreement. If the source does not expressly state status or headroom, omit it. Keep each covenant and each period separate. If a value is missing, omit it rather than infer it."
  },
  "settings": {
    "deep_extract": true,
    "citations": {
      "enabled": true,
      "numerical_confidence": true
    }
  }
}
```

