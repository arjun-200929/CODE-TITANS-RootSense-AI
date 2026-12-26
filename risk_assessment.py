# risk_assessment.py
# Level 2: Risk assessment for proposed remediation

from remediation_agent import recommend_remediation


def assess_risk(incident_type):
    remediation = recommend_remediation(incident_type)

    if remediation["status"] != "RECOMMENDATION_READY":
        risk_level = "UNKNOWN"
        decision = "MANUAL_REVIEW_REQUIRED"
    elif remediation["incident_type"] in {
        "DB_CONNECTION_TIMEOUT",
        "SCHEMA_VALIDATION_FAILED",
    }:
        risk_level = "HIGH"
        decision = "ENGINEER_REVIEW_REQUIRED"
    else:
        risk_level = "MEDIUM"
        decision = "ENGINEER_REVIEW_REQUIRED"

    return {
        "incident_type": remediation["incident_type"],
        "risk_level": risk_level,
        "risk_description": remediation["risk"],
        "expected_impact": remediation["impact"],
        "validation_plan": remediation["validation"],
        "rollback_plan": remediation["rollback"],
        "decision": decision,
        "approval_required": True,
        "execution_allowed": False,
    }


if __name__ == "__main__":
    result = assess_risk("HIGH_CPU")

    for key, value in result.items():
        print(f"{key}: {value}")
        