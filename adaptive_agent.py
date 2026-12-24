import json

from audit_trail import record_investigation
from log_investigator import find_logs_by_error_code
from investigator import collect_system_evidence


# ==========================================
# SELECT INVESTIGATION TOOLS
# ==========================================

def select_investigation_tools(incident_type):

    tools = {
        "HIGH_RAM": [
            "memory_metrics",
            "process_memory"
        ],
        "HIGH_CPU": [
            "cpu_metrics",
            "process_cpu"
        ],
        "DB_CONNECTION_TIMEOUT": [
            "application_logs"
        ],
        "HTTP_429": [
            "application_logs"
        ],
        "SCHEMA_VALIDATION_FAILED": [
            "application_logs"
        ]
    }

    return tools.get(
        incident_type,
        ["application_logs"]
    )


# ==========================================
# ADAPTIVE INVESTIGATION AGENT
# ==========================================

def run_adaptive_investigation(incident_type):

    selected_tools = select_investigation_tools(
        incident_type
    )

    result = {
        "incident_type": incident_type,
        "selected_tools": selected_tools,
        "evidence": {}
    }

    # CPU and RAM investigation
    system_tools = [
        "memory_metrics",
        "process_memory",
        "cpu_metrics",
        "process_cpu"
    ]

    if any(
        tool in selected_tools
        for tool in system_tools
    ):

        result["evidence"]["system"] = (
            collect_system_evidence()
        )

    # Application log investigation
    if "application_logs" in selected_tools:

        result["evidence"]["application"] = (
            find_logs_by_error_code(
                incident_type
            )
        )

    return result


# ==========================================
# RUN AGENT AND RECORD AUDIT
# ==========================================

if __name__ == "__main__":

    incident_type = "DB_CONNECTION_TIMEOUT"

    result = run_adaptive_investigation(
        incident_type
    )

    audit = record_investigation(result)

    print("\nINVESTIGATION RESULT")
    print(json.dumps(result, indent=4))

    print("\nAUDIT TRAIL")
    print(json.dumps(audit, indent=4))