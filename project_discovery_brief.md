# Project Discovery Brief

## JD Pain Point

The Business Analyst role is centered on reporting modernization work: review existing data collections and reports, compare current code with required changes, capture gaps, document report specifications and testing requirements, partner with programmers, validate final report accuracy, and resolve issues.

The artifact therefore focuses on the point where BA work becomes inspectable: every requirement must connect to a report, a change request, a source-field gap, a UAT or SQL validation case, and a defect-resolution path.

## Stakeholder Workflow

- Business SMEs explain current reporting gaps and acceptance criteria.
- The BA turns gaps into report specifications and testing requirements.
- Cognos developers use the specification and source-field mappings to implement the report.
- QA and business users execute UAT and SQL reconciliation tests.
- The BA manages defect triage, retesting, and stakeholder acceptance.
- Program, compliance, finance, and operations leaders receive the final report only after accuracy and coverage gates pass.

## Decision Supported

The pack helps decide which legacy reports are ready for build or signoff, which requirements need additional detail, which reports need extra UAT coverage, and where programmers should focus fixes before release.

## Data-Generating Process

The synthetic data models a realistic modernization release:

- a Cognos report inventory;
- source-field profiling for existing data collections;
- change requests from SMEs, policy updates, code comparisons, UAT findings, and audit findings;
- report specification requirements;
- UAT and SQL reconciliation test cases;
- report defects with severity, owner, phase, and resolution time.

## Public/Synthetic Data Choice

Synthetic data is the right choice because real Cognos inventories, federal-contract reporting requirements, client source data, and UAT evidence are confidential. Public data could show SQL skill, but it would not credibly represent the JD's private report-specification, traceability, and programmer QA workflow. The synthetic data is documented, reproducible, and clearly not claimed as real Ask IT Consulting Inc. data.

## Alternatives Considered

- A shadcn dashboard was rejected because the JD emphasizes BA deliverables, specifications, gap capture, and testing requirements more than building a production web experience.
- A notebook-only analysis was rejected because it would show computations but not the specification and traceability artifacts a BA hands to programmers.
- A written memo with no data was rejected because SQL, final report accuracy, and UAT readiness need source-style evidence.

## Selected Format

The strongest artifact is a non-web data-backed report specification, requirements traceability, and UAT QA pack. It is easier for a recruiter or hiring manager to inspect than a dashboard and maps directly to the role's real work.

## Assumptions

- Cognos is represented as legacy BI metadata and report outputs rather than a live Cognos environment.
- SQL checks are written as portable validation queries over source-style tables.
- Report accuracy is a synthetic proxy based on defect and profiling signals, not a measured production KPI.
- The project demonstrates BA analysis and QA structure, not real client outcomes.
