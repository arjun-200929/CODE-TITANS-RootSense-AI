import json
import time
from pathlib import Path
from datetime import datetime, timezone

import psutil


HISTORY_FILE = Path("system_history.jsonl")


def collect_snapshot():

    memory = psutil.virtual_memory()

    return {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),

        "cpu_percent": psutil.cpu_percent(
            interval=1
        ),

        "ram_percent": memory.percent,

        "available_ram_gb": round(
            memory.available / (1024 ** 3),
            2
        )
    }


def save_snapshot(snapshot):

    with HISTORY_FILE.open(
        "a",
        encoding="utf-8"
    ) as file:

        file.write(
            json.dumps(snapshot) + "\n"
        )


def read_history(limit=100):

    if not HISTORY_FILE.exists():
        return []

    records = []

    with HISTORY_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:

            try:
                records.append(
                    json.loads(line)
                )

            except json.JSONDecodeError:
                continue

    return records[-limit:]


def analyze_memory_trend(records):

    if len(records) < 2:

        return {
            "trend": "INSUFFICIENT_DATA",
            "change_percent_points": 0
        }

    first = records[0]["ram_percent"]
    last = records[-1]["ram_percent"]

    change = round(last - first, 2)

    if change >= 5:
        trend = "INCREASING"

    elif change <= -5:
        trend = "DECREASING"

    else:
        trend = "RELATIVELY_STABLE"

    return {
        "trend": trend,
        "change_percent_points": change,
        "samples": len(records)
    }


if __name__ == "__main__":

    print("ROOTSENSE AI - HISTORY MONITOR")

    try:

        while True:

            snapshot = collect_snapshot()

            save_snapshot(snapshot)

            print(snapshot)

            time.sleep(4)

    except KeyboardInterrupt:

        print("\nHistory monitoring stopped.")
from datetime import datetime, timezone


def check_history_freshness(records, max_age_minutes=10):

    if not records:
        return {
            "status": "NO_HISTORY",
            "age_minutes": None
        }

    latest = records[-1].get("timestamp")

    if not latest:
        return {
            "status": "INVALID_TIMESTAMP",
            "age_minutes": None
        }

    try:
        timestamp = datetime.fromisoformat(latest)

        if timestamp.tzinfo is None:
            return {
                "status": "INVALID_TIMESTAMP",
                "age_minutes": None
            }

        now = datetime.now(timezone.utc)

        age = (now - timestamp).total_seconds() / 60

        if age < 0:
            status = "FUTURE_TIMESTAMP"

        elif age <= max_age_minutes:
            status = "FRESH"

        else:
            status = "STALE"

        return {
            "status": status,
            "age_minutes": round(age, 2)
        }

    except (ValueError, TypeError):
        return {
            "status": "INVALID_TIMESTAMP",
            "age_minutes": None
        }