import json
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path("application_logs.jsonl")

scenarios = [
    {
        "service": "orders-api",
        "status": "ERROR",
        "error_code": "DB_CONNECTION_TIMEOUT",
        "message": "Database connection timed out"
    },
    {
        "service": "payment-api",
        "status": "ERROR",
        "error_code": "HTTP_429",
        "message": "API rate limit exceeded"
    },
    {
        "service": "orders-api",
        "status": "ERROR",
        "error_code": "SCHEMA_VALIDATION_FAILED",
        "message": "Invalid request schema"
    },
    {
        "service": "orders-api",
        "status": "SUCCESS",
        "error_code": None,
        "message": "Request processed successfully"
    }
]

with LOG_FILE.open("a", encoding="utf-8") as file:
    for index, event in enumerate(scenarios, start=1):
        record = {
            "event_id": f"DEMO-{index}",
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),
            **event
        }

        file.write(json.dumps(record) + "\n")

print("4 synthetic test logs generated successfully!")