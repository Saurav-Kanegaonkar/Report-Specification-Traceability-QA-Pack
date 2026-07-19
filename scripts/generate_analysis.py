from __future__ import annotations

import csv
import random
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from textwrap import fill

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUTS = ROOT / "analysis" / "outputs"
IMAGES = ROOT / "docs" / "images"

random.seed(42)
np.random.seed(42)


REPORTS = [
    ("FIN-001", "Federal Grant Expense Summary", "Finance", "Cognos 10", "Oracle Grants", "monthly", "high"),
    ("FIN-002", "Vendor Payment Aging", "Finance", "Cognos 10", "Accounts Payable", "weekly", "medium"),
    ("FIN-003", "Budget Variance Detail", "Finance", "Cognos 11", "General Ledger", "monthly", "high"),
    ("PRG-001", "Program Enrollment Snapshot", "Program Ops", "Cognos 10", "Eligibility", "daily", "high"),
    ("PRG-002", "Case Status Exceptions", "Program Ops", "Cognos 10", "Case Management", "daily", "high"),
    ("PRG-003", "Service Utilization Trend", "Program Ops", "Cognos 11", "Service Events", "weekly", "medium"),
    ("COM-001", "Compliance Evidence Tracker", "Compliance", "Cognos 10", "Audit Repository", "weekly", "high"),
    ("COM-002", "SLA Breach Register", "Compliance", "Cognos 10", "Workflow Queue", "daily", "high"),
    ("EXE-001", "Executive KPI Book", "Executive", "Cognos 11", "Metric Mart", "monthly", "high"),
    ("EXE-002", "Regional Performance Pack", "Executive", "Cognos 10", "Metric Mart", "monthly", "medium"),
    ("OPS-001", "Operations Staffing Coverage", "Operations", "Cognos 10", "Workforce", "weekly", "medium"),
    ("OPS-002", "Intake Backlog Monitor", "Operations", "Cognos 11", "Workflow Queue", "daily", "high"),
]

REQUIREMENT_TYPES = [
    "field mapping",
    "business rule",
    "filter parameter",
    "layout change",
    "security rule",
    "reconciliation check",
    "drill-through behavior",
]

TEST_TYPES = ["SQL reconciliation", "Cognos prompt", "layout validation", "negative test", "UAT scenario"]
SEVERITIES = ["low", "medium", "high", "critical"]
STATUS = ["open", "in remediation", "ready for retest", "closed"]
OWNERS = ["BA", "Cognos Developer", "Data Engineer", "Program SME", "QA Analyst"]


@dataclass
class Requirement:
    requirement_id: str
    report_id: str
    change_request_id: str
    requirement_type: str
    description: str
    priority: str
    source_field: str
    target_field: str
    acceptance_criteria: str
    spec_status: str


def ensure_dirs() -> None:
    for folder in [DATA, OUTPUTS, IMAGES]:
        folder.mkdir(parents=True, exist_ok=True)


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def generate_source_tables() -> dict[str, pd.DataFrame]:
    report_rows = []
    for idx, (report_id, report_name, domain, cognos_version, source_system, cadence, criticality) in enumerate(REPORTS, 1):
        report_rows.append(
            {
                "report_id": report_id,
                "report_name": report_name,
                "business_domain": domain,
                "cognos_version": cognos_version,
                "source_system": source_system,
                "refresh_cadence": cadence,
                "business_criticality": criticality,
                "active_users": int(np.random.randint(18, 185)),
                "current_runtime_seconds": int(np.random.randint(35, 620)),
                "last_certified_date": f"2026-06-{(idx % 27) + 1:02d}",
                "primary_stakeholder": random.choice(["Finance Director", "Program Manager", "Compliance Lead", "Operations Director"]),
            }
        )

    data_collection_rows = []
    for idx in range(1, 37):
        report = random.choice(REPORTS)
        field_name = random.choice(["client_id", "program_code", "expense_amount", "service_date", "case_status", "region", "sla_days", "evidence_flag"])
        data_collection_rows.append(
            {
                "collection_id": f"COL-{idx:03d}",
                "report_id": report[0],
                "source_system": report[4],
                "source_table": random.choice(["fact_case", "fact_payment", "dim_program", "fact_workflow", "audit_evidence", "metric_snapshot"]),
                "source_field": field_name,
                "legacy_expression": f"{field_name}_legacy_transform",
                "required_expression": f"{field_name}_modernized_rule_v{np.random.randint(2, 5)}",
                "data_owner": random.choice(["Finance Data Steward", "Program Data Steward", "Compliance Analyst", "Operations SME"]),
                "profiling_issue_rate": round(float(np.random.beta(2, 28)), 4),
            }
        )

    change_request_rows = []
    for idx in range(1, 97):
        report = random.choice(REPORTS)
        change_request_rows.append(
            {
                "change_request_id": f"CR-{idx:03d}",
                "report_id": report[0],
                "request_type": random.choice(["new requirement", "code comparison", "defect fix", "policy update", "field retirement"]),
                "request_source": random.choice(["business SME", "program policy", "developer code review", "UAT finding", "audit finding"]),
                "received_date": f"2026-{np.random.randint(1, 7):02d}-{np.random.randint(1, 29):02d}",
                "target_release": random.choice(["Release 1", "Release 2", "Release 3"]),
                "complexity_points": int(np.random.choice([1, 2, 3, 5, 8], p=[0.18, 0.28, 0.28, 0.2, 0.06])),
                "stakeholder_priority": random.choice(["low", "medium", "high", "must have"]),
                "current_state_summary": "Legacy Cognos report logic differs from requested field, filter, or reconciliation behavior.",
                "required_change_summary": "Document the gap, update specification, validate SQL result parity, and support UAT signoff.",
            }
        )

    requirement_rows: list[dict] = []
    requirements: list[Requirement] = []
    req_idx = 1
    for cr in change_request_rows:
        req_count = int(np.random.choice([2, 3, 4, 5], p=[0.2, 0.45, 0.25, 0.1]))
        for _ in range(req_count):
            req_type = random.choice(REQUIREMENT_TYPES)
            req = Requirement(
                requirement_id=f"REQ-{req_idx:04d}",
                report_id=cr["report_id"],
                change_request_id=cr["change_request_id"],
                requirement_type=req_type,
                description=f"{req_type.title()} requirement for {cr['report_id']} tied to {cr['request_type']}.",
                priority=random.choice(["low", "medium", "high", "must have"]),
                source_field=random.choice(["client_id", "program_code", "amount_paid", "case_status", "region_code", "service_month", "sla_due_date"]),
                target_field=random.choice(["client_key", "program_group", "approved_amount", "status_bucket", "region_name", "report_month", "sla_bucket"]),
                acceptance_criteria=random.choice(
                    [
                        "SQL extract and Cognos output reconcile within 0.5 percent.",
                        "Prompt returns expected population for all active regions.",
                        "Null and exception values are labeled for business review.",
                        "Drill-through keeps source report filters and security scope.",
                    ]
                ),
                spec_status=random.choice(["drafted", "reviewed", "approved", "needs SME answer"]),
            )
            requirements.append(req)
            requirement_rows.append(req.__dict__)
            req_idx += 1

    test_rows = []
    test_idx = 1
    for req in requirements:
        test_count = int(np.random.choice([2, 3, 4], p=[0.42, 0.45, 0.13]))
        for _ in range(test_count):
            expected = random.choice(["pass", "pass", "pass", "fail"])
            actual = random.choice(["pass", "pass", expected, "blocked"])
            test_rows.append(
                {
                    "test_case_id": f"TC-{test_idx:05d}",
                    "requirement_id": req.requirement_id,
                    "report_id": req.report_id,
                    "test_type": random.choice(TEST_TYPES),
                    "test_owner": random.choice(["BA", "QA Analyst", "Program SME"]),
                    "expected_result": expected,
                    "actual_result": actual,
                    "execution_status": "passed" if actual == expected == "pass" else random.choice(["failed", "blocked", "passed"]),
                    "execution_cycle": random.choice(["cycle 1", "cycle 2", "cycle 3"]),
                    "evidence_link": f"evidence/{req.report_id}/{req.requirement_id}",
                    "executed_date": f"2026-07-{np.random.randint(1, 18):02d}",
                }
            )
            test_idx += 1

    defect_rows = []
    for idx in range(1, 337):
        req = random.choice(requirements)
        severity = np.random.choice(SEVERITIES, p=[0.22, 0.42, 0.28, 0.08])
        escape_probability = 0.12 if severity in ["low", "medium"] else 0.18
        escaped = bool(np.random.choice([0, 1], p=[1 - escape_probability, escape_probability]))
        defect_rows.append(
            {
                "defect_id": f"DEF-{idx:04d}",
                "requirement_id": req.requirement_id,
                "report_id": req.report_id,
                "severity": severity,
                "defect_type": random.choice(["missing field", "incorrect aggregation", "prompt mismatch", "security scope", "layout variance", "source reconciliation"]),
                "detected_phase": "production" if escaped else random.choice(["spec review", "developer QA", "BA testing", "UAT"]),
                "escaped_to_production": escaped,
                "opened_date": f"2026-07-{np.random.randint(1, 15):02d}",
                "resolution_hours": int(np.random.gamma(2.5, 9) + (22 if severity in ["high", "critical"] else 0)),
                "owner": random.choice(OWNERS),
                "status": random.choice(STATUS),
            }
        )

    tables = {
        "report_inventory": pd.DataFrame(report_rows),
        "data_collection_profile": pd.DataFrame(data_collection_rows),
        "change_requests": pd.DataFrame(change_request_rows),
        "report_requirements": pd.DataFrame(requirement_rows),
        "uat_test_cases": pd.DataFrame(test_rows),
        "report_defects": pd.DataFrame(defect_rows),
    }

    for name, frame in tables.items():
        frame.to_csv(DATA / f"{name}.csv", index=False)

    return tables


def build_outputs(tables: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    req = tables["report_requirements"]
    tests = tables["uat_test_cases"]
    defects = tables["report_defects"]
    reports = tables["report_inventory"]
    collections = tables["data_collection_profile"]

    test_summary = tests.groupby("requirement_id").agg(
        test_cases=("test_case_id", "count"),
        passed_tests=("execution_status", lambda s: int((s == "passed").sum())),
        failed_or_blocked=("execution_status", lambda s: int(s.isin(["failed", "blocked"]).sum())),
    ).reset_index()
    traceability = req.merge(test_summary, on="requirement_id", how="left").fillna({"test_cases": 0, "passed_tests": 0, "failed_or_blocked": 0})
    traceability["has_test_coverage"] = traceability["test_cases"] > 0
    traceability["coverage_status"] = np.where(
        (traceability["spec_status"].isin(["approved", "reviewed"])) & (traceability["test_cases"] >= 2),
        "covered",
        np.where(traceability["spec_status"].eq("needs SME answer"), "blocked", "needs QA depth"),
    )
    traceability["uat_pass_rate"] = (traceability["passed_tests"] / traceability["test_cases"].replace(0, np.nan)).fillna(0).round(3)

    defect_summary = defects.groupby("report_id").agg(
        defects=("defect_id", "count"),
        high_critical_defects=("severity", lambda s: int(s.isin(["high", "critical"]).sum())),
        escaped_defects=("escaped_to_production", lambda s: int(s.astype(str).str.lower().eq("true").sum())),
        median_resolution_hours=("resolution_hours", "median"),
    ).reset_index()
    req_summary = traceability.groupby("report_id").agg(
        requirements=("requirement_id", "count"),
        covered_requirements=("coverage_status", lambda s: int((s == "covered").sum())),
        blocked_requirements=("coverage_status", lambda s: int((s == "blocked").sum())),
        avg_uat_pass_rate=("uat_pass_rate", "mean"),
    ).reset_index()
    profiling = collections.groupby("report_id").agg(
        profiled_fields=("collection_id", "count"),
        avg_profiling_issue_rate=("profiling_issue_rate", "mean"),
    ).reset_index()

    coverage_summary = reports.merge(req_summary, on="report_id", how="left").merge(defect_summary, on="report_id", how="left").merge(profiling, on="report_id", how="left")
    coverage_summary = coverage_summary.fillna(0)
    coverage_summary["requirements_coverage_rate"] = (coverage_summary["covered_requirements"] / coverage_summary["requirements"].replace(0, np.nan)).fillna(0).round(3)
    coverage_summary["escaped_defect_rate"] = (coverage_summary["escaped_defects"] / coverage_summary["defects"].replace(0, np.nan)).fillna(0).round(3)
    coverage_summary["report_accuracy_rate"] = (1 - ((coverage_summary["high_critical_defects"] * 0.012) + (coverage_summary["avg_profiling_issue_rate"] * 0.7))).clip(lower=0.82, upper=0.997).round(3)
    coverage_summary["risk_score"] = (
        (1 - coverage_summary["requirements_coverage_rate"]) * 35
        + (1 - coverage_summary["avg_uat_pass_rate"]) * 25
        + coverage_summary["escaped_defect_rate"] * 30
        + coverage_summary["avg_profiling_issue_rate"] * 120
        + np.where(coverage_summary["business_criticality"].eq("high"), 8, 3)
    ).round(1)

    risk_register = coverage_summary.sort_values("risk_score", ascending=False)[
        [
            "report_id",
            "report_name",
            "business_domain",
            "source_system",
            "requirements_coverage_rate",
            "avg_uat_pass_rate",
            "report_accuracy_rate",
            "escaped_defects",
            "median_resolution_hours",
            "risk_score",
        ]
    ].copy()
    risk_register["recommended_action"] = risk_register.apply(recommend_action, axis=1)

    uat_readiness = coverage_summary.groupby("business_domain").agg(
        reports=("report_id", "count"),
        requirements=("requirements", "sum"),
        coverage_rate=("requirements_coverage_rate", "mean"),
        uat_pass_rate=("avg_uat_pass_rate", "mean"),
        escaped_defects=("escaped_defects", "sum"),
        avg_risk_score=("risk_score", "mean"),
    ).reset_index().round(3).sort_values("avg_risk_score", ascending=False)

    traceability.to_csv(OUTPUTS / "requirements_traceability_matrix.csv", index=False)
    coverage_summary.to_csv(OUTPUTS / "coverage_summary_by_report.csv", index=False)
    risk_register.to_csv(OUTPUTS / "report_risk_register.csv", index=False)
    uat_readiness.to_csv(OUTPUTS / "uat_readiness_by_domain.csv", index=False)

    write_markdown_outputs(risk_register, uat_readiness, traceability)

    return {
        "traceability": traceability,
        "coverage_summary": coverage_summary,
        "risk_register": risk_register,
        "uat_readiness": uat_readiness,
    }


def recommend_action(row: pd.Series) -> str:
    if row["escaped_defects"] >= 5:
        return "Run defect replay against production-like extracts before signoff."
    if row["avg_uat_pass_rate"] < 0.62:
        return "Add focused UAT cases for failed business rules and prompts."
    if row["requirements_coverage_rate"] < 0.55:
        return "Close traceability gaps before developer build starts."
    if row["avg_uat_pass_rate"] < 0.72:
        return "Add focused UAT cases for failed business rules and prompts."
    if row["escaped_defects"] >= 3:
        return "Run defect replay against production-like extracts before signoff."
    if row["report_accuracy_rate"] < 0.93:
        return "Reconcile source-field transformations against Cognos output."
    return "Keep in release train with standard BA signoff controls."


def write_markdown_outputs(risk_register: pd.DataFrame, uat_readiness: pd.DataFrame, traceability: pd.DataFrame) -> None:
    top_risks = risk_register.head(5)
    lines = [
        "# Generated Executive QA Summary",
        "",
        "This file is generated by `scripts/generate_analysis.py` from the source-style CSV tables.",
        "",
        "## Highest-Risk Reports",
        "",
        top_risks.to_markdown(index=False),
        "",
        "## UAT Readiness By Domain",
        "",
        uat_readiness.to_markdown(index=False),
        "",
        "## Traceability Snapshot",
        "",
        traceability[["requirement_id", "report_id", "requirement_type", "spec_status", "test_cases", "coverage_status", "uat_pass_rate"]].head(20).to_markdown(index=False),
        "",
    ]
    (OUTPUTS / "generated_executive_qa_summary.md").write_text("\n".join(lines))


def render_images(outputs: dict[str, pd.DataFrame]) -> None:
    coverage = outputs["coverage_summary"].copy().sort_values("risk_score", ascending=False)
    readiness = outputs["uat_readiness"].copy()
    risk = outputs["risk_register"].head(8).copy()

    plt.style.use("seaborn-v0_8-whitegrid")

    fig, ax = plt.subplots(figsize=(12, 7))
    x = np.arange(len(coverage))
    ax.bar(x - 0.22, coverage["requirements_coverage_rate"], width=0.22, label="Requirements coverage", color="#2f6f73")
    ax.bar(x, coverage["avg_uat_pass_rate"], width=0.22, label="UAT pass rate", color="#d08c3c")
    ax.bar(x + 0.22, coverage["report_accuracy_rate"], width=0.22, label="Report accuracy", color="#6956a5")
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Rate")
    ax.set_title("Report QA Coverage, UAT Pass Rate, and Accuracy by Legacy Report")
    ax.set_xticks(x)
    ax.set_xticklabels(coverage["report_id"], rotation=45, ha="right")
    ax.legend(loc="lower left")
    ax.text(0.01, -0.18, "Generated from source-style report inventory, requirements, test cases, defects, and profiling tables.", transform=ax.transAxes, fontsize=9)
    fig.tight_layout()
    fig.savefig(IMAGES / "report_qa_coverage_rates.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(11, 6.5))
    scatter = ax.scatter(
        coverage["requirements_coverage_rate"],
        coverage["escaped_defect_rate"],
        s=(coverage["risk_score"] + 15) * 11,
        c=coverage["avg_uat_pass_rate"],
        cmap="viridis",
        alpha=0.82,
        edgecolor="#1f2933",
        linewidth=0.6,
    )
    for _, row in coverage.iterrows():
        ax.annotate(row["report_id"], (row["requirements_coverage_rate"], row["escaped_defect_rate"]), xytext=(5, 3), textcoords="offset points", fontsize=8)
    ax.set_xlabel("Requirements coverage rate")
    ax.set_ylabel("Escaped defect rate")
    ax.set_title("Traceability Gaps Versus Escaped Report Defects")
    ax.axvline(0.75, color="#aa3a3a", linestyle="--", linewidth=1)
    ax.axhline(0.12, color="#aa3a3a", linestyle="--", linewidth=1)
    colorbar = fig.colorbar(scatter, ax=ax)
    colorbar.set_label("Average UAT pass rate")
    fig.tight_layout()
    fig.savefig(IMAGES / "traceability_vs_escaped_defects.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(12, 4.8))
    ax.axis("off")
    display = risk[["report_id", "business_domain", "source_system", "risk_score", "recommended_action"]].copy()
    display["risk_score"] = display["risk_score"].map(lambda value: f"{value:.1f}")
    display["recommended_action"] = display["recommended_action"].map(lambda value: fill(value, width=38))
    table = ax.table(
        cellText=display.values,
        colLabels=display.columns,
        loc="center",
        cellLoc="left",
        colLoc="left",
        colWidths=[0.12, 0.14, 0.16, 0.11, 0.47],
    )
    table.auto_set_font_size(False)
    table.set_fontsize(8.2)
    table.scale(1, 2.0)
    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_facecolor("#20343b")
            cell.set_text_props(color="white", weight="bold")
        elif row % 2 == 0:
            cell.set_facecolor("#eef3f2")
        else:
            cell.set_facecolor("#ffffff")
    ax.set_title("Programmer-Ready Report Risk Queue", fontsize=15, weight="bold", pad=16)
    fig.tight_layout()
    fig.savefig(IMAGES / "report_risk_queue.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    readiness = readiness.sort_values("avg_risk_score")
    ax.barh(readiness["business_domain"], readiness["avg_risk_score"], color=["#547c8c", "#8567a8", "#d89a44", "#b85c5c", "#3f7f65"][: len(readiness)])
    ax.set_xlabel("Average risk score")
    ax.set_title("Domain Readiness for Report Modernization Release")
    for i, row in readiness.reset_index(drop=True).iterrows():
        ax.text(row["avg_risk_score"] + 0.3, i, f"coverage {row['coverage_rate']:.0%} | UAT {row['uat_pass_rate']:.0%}", va="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(IMAGES / "domain_uat_readiness.png", dpi=180)
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    tables = generate_source_tables()
    outputs = build_outputs(tables)
    render_images(outputs)
    print("Generated source tables:")
    for name, frame in tables.items():
        print(f"- data/{name}.csv: {len(frame):,} rows")
    print("Generated analysis outputs:")
    for path in sorted(OUTPUTS.iterdir()):
        print(f"- {path.relative_to(ROOT)}")
    print("Generated rendered evidence:")
    for path in sorted(IMAGES.iterdir()):
        print(f"- {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
