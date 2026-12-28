# approval_report.py
# Converts an approval package into a readable report.
# No remediation is executed.

from pathlib import Path

from approval_package import create_approval_package


def generate_report(package):
    if not isinstance(package, dict):
        raise TypeError("Package must be a dictionary")

    def value(key):
        return str(package.get(key, "Not provided"))

    evidence = package.get("evidence") or []

    if isinstance(evidence, dict):
        evidence_text = "\n".join(
            f"- {key}: {item}"
            for key, item in evidence.items()
        )
    elif isinstance(evidence, list):
        evidence_text = "\n".join(
            f"- {item}" for item in evidence
        )
    else:
        evidence_text = str(evidence)

    return f"""# CODEXON RootSense AI
## Human Approval Report

**Team:** CODE TITANS

### Incident Information
- Package ID: {value("package_id")}
- Incident Type: {value("incident_type")}
- Created At: {value("created_at")}

### Investigation Evidence
{evidence_text or "No evidence provided"}

### Diagnosis
{value("diagnosis")}

### Proposed Remediation
{value("proposed_remediation")}

### Risk Assessment
- Risk Level: {value("risk_level")}
- Risk Description: {value("risk_description")}
- Expected Impact: {value("expected_impact")}

### Validation Plan
{value("validation_plan")}

### Rollback Plan
{value("rollback_plan")}

### Human Approval
- Status: {value("approval_status")}
- Execution Allowed: False

### Safety
This is an advisory-only recommendation.
No code, configuration, or infrastructure changes are executed.
"""


if __name__ == "__main__":
    package = create_approval_package(
        incident_type="DB_CONNECTION_TIMEOUT",
        evidence=[
            "Synthetic application log indicates database timeout"
        ],
        diagnosis=(
            "Database timeout observed. "
            "Root cause remains unconfirmed."
        ),
    )

    # Do not present uncertain diagnosis as approved.
    package["approval_status"] = "ADDITIONAL_EVIDENCE_REQUIRED"

    report = generate_report(package)

    output = Path("Level2_Approval_Report.md")
    output.write_text(report, encoding="utf-8")

    print(f"Report generated: {output}")