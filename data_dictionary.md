# Data Dictionary

## `data/report_inventory.csv`

One row per legacy Cognos report in the modernization inventory.

| Field | Definition |
|---|---|
| `report_id` | Stable report identifier used across specifications, tests, and defects. |
| `report_name` | Human-readable legacy report name. |
| `business_domain` | Functional owner domain such as Finance, Compliance, Operations, Program Ops, or Executive. |
| `cognos_version` | Legacy Cognos version label used for modernization planning. |
| `source_system` | Primary upstream data collection or reporting source. |
| `refresh_cadence` | Expected refresh cadence for the report. |
| `business_criticality` | Business risk tier used in prioritization. |
| `active_users` | Approximate stakeholder user count in the synthetic scenario. |
| `current_runtime_seconds` | Current report runtime used as modernization context. |
| `last_certified_date` | Most recent date the report logic was certified. |
| `primary_stakeholder` | Main business stakeholder for requirements review and acceptance. |

## `data/data_collection_profile.csv`

One row per report-source-field profiling item.

| Field | Definition |
|---|---|
| `collection_id` | Stable profiling row identifier. |
| `report_id` | Linked report. |
| `source_system` | Upstream data source. |
| `source_table` | Source table or collection name. |
| `source_field` | Legacy source field. |
| `legacy_expression` | Legacy transformation expression label. |
| `required_expression` | Required modernized expression label. |
| `data_owner` | SME or steward for source interpretation. |
| `profiling_issue_rate` | Synthetic share of rows with profiling exceptions. |

## `data/change_requests.csv`

One row per requested report or code-change item.

| Field | Definition |
|---|---|
| `change_request_id` | Stable change request identifier. |
| `report_id` | Report affected by the change. |
| `request_type` | Type of requested change or gap. |
| `request_source` | Origin of the request. |
| `received_date` | Date received in the synthetic release cycle. |
| `target_release` | Planned release bucket. |
| `complexity_points` | Relative implementation complexity. |
| `stakeholder_priority` | Business priority. |
| `current_state_summary` | Current-state gap summary. |
| `required_change_summary` | Required future-state behavior. |

## `data/report_requirements.csv`

One row per documented report specification requirement.

| Field | Definition |
|---|---|
| `requirement_id` | Stable requirement identifier. |
| `report_id` | Report affected by the requirement. |
| `change_request_id` | Parent change request. |
| `requirement_type` | Requirement category. |
| `description` | Plain-language requirement. |
| `priority` | Business priority. |
| `source_field` | Legacy source field referenced by the requirement. |
| `target_field` | Target output field or semantic label. |
| `acceptance_criteria` | Testable condition for signoff. |
| `spec_status` | Draft, reviewed, approved, or blocked state. |

## `data/uat_test_cases.csv`

One row per UAT, SQL reconciliation, prompt, layout, or negative test case.

| Field | Definition |
|---|---|
| `test_case_id` | Stable test case identifier. |
| `requirement_id` | Requirement under test. |
| `report_id` | Report under test. |
| `test_type` | Test method. |
| `test_owner` | Owner responsible for execution. |
| `expected_result` | Expected test outcome. |
| `actual_result` | Observed result. |
| `execution_status` | Passed, failed, or blocked. |
| `execution_cycle` | UAT execution cycle. |
| `evidence_link` | Synthetic evidence pointer. |
| `executed_date` | Synthetic execution date. |

## `data/report_defects.csv`

One row per defect logged during specification review, developer QA, BA testing, UAT, or production.

| Field | Definition |
|---|---|
| `defect_id` | Stable defect identifier. |
| `requirement_id` | Requirement tied to the defect. |
| `report_id` | Report affected by the defect. |
| `severity` | Low, medium, high, or critical. |
| `defect_type` | Defect category. |
| `detected_phase` | Phase where the defect was detected. |
| `escaped_to_production` | Whether the issue escaped UAT into production. |
| `opened_date` | Defect open date. |
| `resolution_hours` | Hours to resolve or current elapsed hours. |
| `owner` | Current owner. |
| `status` | Defect state. |
