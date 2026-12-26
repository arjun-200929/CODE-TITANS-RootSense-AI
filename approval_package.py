# approval_package.py
# Level 2: Human approval package generator

import json
from datetime import datetime, timezone

from remediation_agent import recommend_remediation
from risk_assessment import assess_risk


def create_approval_package(incident_type, evidence=None, diagnosis=None):
    remediation = recommend_remediation(incident_type)
    risk = assess_risk(incident_type)

    package = {
        "package_id": f"APPROVAL-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S%f')}",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "incident_type": remediation["incident_type"],
        "evidence": evidence or [],
        "diagnosis": diagnosis or "Diagnosis not provided",
        "proposed_remediation": remediation["recommendation"],
        "risk_level": risk["risk_level"],
        "risk_description": risk["risk_description"],
        "expected_impact": risk["expected_impact"],
        "validation_plan": risk["validation_plan"],
        "rollback_plan": risk["rollback_plan"],
        "approval_status": "PENDING_HUMAN_REVIEW",
        "execution_allowed": False,
    }

    return package


if __name__ == "__main__":
    sample = create_approval_package(
        incident_type="HIGH_CPU",
        evidence=["CPU usage exceeded configured threshold"],
        diagnosis="Possible CPU-intensive process",
    )

    print(json.dumps(sample, indent=2))