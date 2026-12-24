import json
from pathlib import Path


LOG_FILE = Path("application_logs.jsonl")


def read_application_logs(limit=100):

    if not LOG_FILE.exists():
        return []

    records = []

    with LOG_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:

            try:
                record = json.loads(line)
                records.append(record)

            except json.JSONDecodeError:
                continue

    return records[-limit:]


def investigate_logs():

    logs = read_application_logs()

    errors = [
        log for log in logs
        if log.get("status") == "ERROR"
    ]

    return {
        "total_logs": len(logs),
        "error_count": len(errors),
        "error_logs": errors[-10:]
    }


if __name__ == "__main__":

    result = investigate_logs()

    print(json.dumps(result, indent=4))
def find_logs_by_error_code(error_code):

    if not LOG_FILE.exists():
        return {
            "incident_type": error_code,
            "matching_error_count": 0,
            "matching_logs": []
        }

    matching_logs = []

    with LOG_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:

            try:
                log = json.loads(line)

                if (
                    log.get("status") == "ERROR"
                    and log.get("error_code") == error_code
                ):
                    matching_logs.append(log)

            except json.JSONDecodeError:
                continue

    return {
        "incident_type": error_code,
        "matching_error_count": len(matching_logs),
        "matching_logs": matching_logs[-100:]
    }