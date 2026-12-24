import json

from safe_gemini import safe_ai_analysis
from adaptive_agent import run_adaptive_investigation
from audit_trail import record_investigation


def run_agent(incident_type):

    # STEP 1: Select tools and collect evidence
    investigation = run_adaptive_investigation(
        incident_type
    )

    investigation["status"] = "INVESTIGATION_COMPLETED"

    # STEP 2: Record investigation audit
    audit = record_investigation(investigation)

    # STEP 3: Prepare preliminary diagnosis
    preliminary = {
        "status": "DIAGNOSIS_COMPLETED",
        "root_cause": "Not yet confirmed",
        "confidence": "Insufficient evidence",
        "possible_causes": [],
        "evidence": [],
        "explanation": (
            "Preliminary evidence review completed. "
            "The underlying root cause remains unconfirmed."
        )
    }

    # STEP 4: Check evidence availability
    evidence = investigation.get("evidence", {})

    application = evidence.get("application", {})

    if "application" in evidence:
        has_evidence = bool(
            application.get("matching_logs", [])
        )
    else:
        has_evidence = bool(
            evidence.get("system")
        )

    if not has_evidence:
        return {
            "status": "INSUFFICIENT_EVIDENCE",
            "investigation": investigation,
            "audit": audit,
            "ai_status": "SKIPPED",
            "ai_error": None,
            "ai_report": None
        }

    # STEP 5: Safe Gemini AI analysis
    ai_result = safe_ai_analysis(
        investigation,
        preliminary
    )

    ai_report = ai_result["report"]

    # STEP 6: Determine final status
    if ai_result["status"] == "SUCCESS":
        final_status = "COMPLETED"

    elif ai_result["status"] == "EMPTY_RESPONSE":
        final_status = "AI_EMPTY_RESPONSE"

    else:
        final_status = "AI_ANALYSIS_FAILED"

    # STEP 7: Return complete result
    return {
        "status": final_status,
        "investigation": investigation,
        "audit": audit,
        "ai_status": ai_result["status"],
        "ai_error": ai_result["error"],
        "ai_report": ai_report
    }


if __name__ == "__main__":

    incident_type = "DB_CONNECTION_TIMEOUT"

    result = run_agent(incident_type)

    print(
        json.dumps(
            result,
            indent=4
        )
    )
