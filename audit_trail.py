import json
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4

AUDIT_FILE = Path("investigation_audit.jsonl")


def record_investigation(result):

    audit = {
        "investigation_id": str(uuid4()),
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "incident_type": result.get("incident_type"),
        "selected_tools": result.get(
            "selected_tools", []
        ),
        "evidence_ids": [
            log["event_id"]
            for log in result.get(
                "evidence", {}
            ).get(
                "application", {}
            ).get("matching_logs", [])
            if log.get("event_id")
        ],
        "status": "INVESTIGATION_RECORDED"
    }

    with AUDIT_FILE.open(
        "a",
        encoding="utf-8"
    ) as file:
        file.write(json.dumps(audit) + "\n")

    return audit
