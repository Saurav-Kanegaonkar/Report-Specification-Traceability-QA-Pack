-- SQL validation checks for the legacy BI/Cognos report modernization pack.
-- The script is written for analysts to run after loading the CSV files into
-- tables with the same names.

-- 1. Requirements with no linked UAT evidence should block signoff.
SELECT
  r.report_id,
  COUNT(*) AS uncovered_requirements
FROM report_requirements r
LEFT JOIN uat_test_cases t
  ON r.requirement_id = t.requirement_id
WHERE t.test_case_id IS NULL
GROUP BY r.report_id
ORDER BY uncovered_requirements DESC;

-- 2. High or critical report defects by report and phase.
SELECT
  report_id,
  detected_phase,
  COUNT(*) AS high_critical_defects
FROM report_defects
WHERE severity IN ('high', 'critical')
GROUP BY report_id, detected_phase
ORDER BY high_critical_defects DESC;

-- 3. UAT execution health by business domain.
SELECT
  i.business_domain,
  COUNT(t.test_case_id) AS test_cases,
  SUM(CASE WHEN t.execution_status = 'passed' THEN 1 ELSE 0 END) AS passed_cases,
  ROUND(1.0 * SUM(CASE WHEN t.execution_status = 'passed' THEN 1 ELSE 0 END) / COUNT(t.test_case_id), 3) AS uat_pass_rate
FROM uat_test_cases t
JOIN report_inventory i
  ON t.report_id = i.report_id
GROUP BY i.business_domain
ORDER BY uat_pass_rate ASC;

-- 4. Source profiling issue pressure for report specification review.
SELECT
  report_id,
  source_system,
  COUNT(*) AS profiled_fields,
  ROUND(AVG(profiling_issue_rate), 4) AS avg_profiling_issue_rate
FROM data_collection_profile
GROUP BY report_id, source_system
HAVING AVG(profiling_issue_rate) > 0.05
ORDER BY avg_profiling_issue_rate DESC;

-- 5. Programmer queue by owner and status.
SELECT
  owner,
  status,
  COUNT(*) AS defects,
  ROUND(AVG(resolution_hours), 1) AS avg_resolution_hours
FROM report_defects
GROUP BY owner, status
ORDER BY defects DESC, avg_resolution_hours DESC;
