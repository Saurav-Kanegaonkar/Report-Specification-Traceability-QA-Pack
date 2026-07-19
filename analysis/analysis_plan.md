# Analysis Plan

## Goal

Build an inspectable Business Analyst pack for a legacy BI/Cognos modernization workflow. The work translates existing data collections, code-change differences, report gaps, specifications, and testing requirements into a traceable release-readiness view.

## Questions

1. Which legacy reports carry the highest release risk based on traceability, UAT pass rate, report accuracy, escaped defects, and source profiling issues?
2. Which requirements are ready for programmer build, which need SME clarification, and which need additional UAT coverage?
3. Which domains should be prioritized before final report signoff?
4. What specific actions should a BA give programmers, QA, and business SMEs?

## Data

The project uses synthetic source-style CSV tables shaped around report modernization work:

- `report_inventory.csv`: one row per legacy Cognos report.
- `data_collection_profile.csv`: report-source-field profiling and transformation differences.
- `change_requests.csv`: requested report/code changes.
- `report_requirements.csv`: report specification requirements tied to change requests.
- `uat_test_cases.csv`: UAT and SQL reconciliation evidence tied to requirements.
- `report_defects.csv`: defect queue and resolution metadata.

Synthetic data is used because real client BI inventories, Cognos specifications, UAT evidence, and federal-contract reporting logic are confidential. The generated data is intentionally role-realistic, source-style, and reproducible.

## Method

1. Generate source-style tables using `scripts/generate_analysis.py`.
2. Score traceability by joining requirements to UAT test evidence.
3. Aggregate report-level quality signals: coverage, UAT pass rate, report accuracy proxy, escaped defect rate, profiling issue rate, and issue resolution hours.
4. Create a ranked report risk register with programmer-ready recommendations.
5. Render evidence images so the report can be inspected without running the code.
6. Use `analysis/sql_checks.sql` as a SQL-first validation checklist for analysts and developers.

## EDA Coverage Checklist

- Grain checks: report, collection-field, change request, requirement, test case, and defect.
- Distribution checks: domains, source systems, priorities, severity, execution status, owner, release.
- Data quality checks: missing UAT coverage, profiling issue rate, high/critical defects, production escape flags.
- Segment checks: business domain, report criticality, source system, Cognos version, defect owner.
- Outlier checks: high risk score, high escaped defects, long resolution hours, low coverage, low UAT pass rate.

## Success Criteria

- At least 1,000 generated source rows.
- At least three CSV source-style tables.
- At least two generated analytical output files.
- At least two rendered evidence images embedded in the README.
- Findings separate evidence from recommendations and avoid claiming real client impact.
