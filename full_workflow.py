import json

from agent_orchestrator import run_agent
from level2_orchestrator import run_level2


def run_full_workflow(incident_type):

    # LEVEL 1: Detection, investigation and diagnosis
    level1 = run_agent(incident_type)

    result = {
        "incident_type": incident_type,
        "level1": level1,
        "level2": None,
        "execution_allowed": False,
    }

    # Stop if Level 1 investigation is unsuccessful
    if level1.get("status") != "COMPLETED":
        result["status"] = "STOPPED_FOR_MANUAL_REVIEW"
        return result

    # LEVEL 2: Generate remediation recommendation
    level2 = run_level2(
        incident_type=incident_type,
        evidence=level1.get("investigation", {}).get("evidence", {}),
        diagnosis=str(
            level1.get("ai_report") or "Diagnosis unavailable"
        ),
    )

    result["level2"] = level2

    # SAFETY CHECK: Evaluate diagnosis confidence
    diagnosis_text = str(
        level1.get("ai_report") or ""
    ).lower()

    if (
        "insufficient evidence" in diagnosis_text
        or "root cause remains unconfirmed" in diagnosis_text
        or "confidence: low" in diagnosis_text
    ):

        level2["approval_status"] = "ADDITIONAL_EVIDENCE_REQUIRED"
        level2["execution_allowed"] = False

        result["status"] = "NEEDS_MORE_INVESTIGATION"

    else:

        level2["approval_status"] = "PENDING_HUMAN_REVIEW"
        level2["execution_allowed"] = False

        result["status"] = "AWAITING_HUMAN_APPROVAL"

    return result


if __name__ == "__main__":

    output = run_full_workflow("DB_CONNECTION_TIMEOUT")

    print(json.dumps(output, indent=2, default=str))