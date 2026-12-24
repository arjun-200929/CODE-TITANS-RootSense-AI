import time
import json
import os
import psutil

from datetime import datetime, timezone

from history_monitor import (
    read_history,
    analyze_memory_trend,
    check_history_freshness
)


# ==========================================
# TOP CPU AND RAM PROCESS INVESTIGATION
# ==========================================

def get_top_processes(sample_seconds=1.0):

    processes = []

    for proc in psutil.process_iter():

        if proc.pid == 0:
            continue

        try:
            proc.cpu_percent(interval=None)
            processes.append(proc)

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            continue

    time.sleep(sample_seconds)

    process_data = []

    for proc in processes:

        try:
            cpu = proc.cpu_percent(interval=None)
            memory = proc.memory_info().rss

            process_data.append({
                "pid": proc.pid,
                "name": proc.name(),
                "cpu_percent": round(cpu, 2),
                "memory_mb": round(
                    memory / (1024 * 1024),
                    2
                )
            })

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            continue

    top_cpu = sorted(
        process_data,
        key=lambda x: x["cpu_percent"],
        reverse=True
    )[:10]

    top_memory = sorted(
        process_data,
        key=lambda x: x["memory_mb"],
        reverse=True
    )[:10]

    return {
        "top_cpu_processes": top_cpu,
        "top_memory_processes": top_memory
    }


# ==========================================
# COLLECT LIVE + HISTORICAL EVIDENCE
# ==========================================

def collect_system_evidence():

    # Current system measurements
    memory = psutil.virtual_memory()

    cpu = psutil.cpu_percent(interval=1)

    disk_path = "C:\\" if os.name == "nt" else "/"

    disk = psutil.disk_usage(disk_path)

    # CPU and RAM process analysis
    process_analysis = get_top_processes()

    # Historical monitoring data
    history = read_history(limit=30)

    # Historical RAM trend analysis
    memory_trend = analyze_memory_trend(history)

    # Check historical data freshness
    history_freshness = check_history_freshness(
        history
    )

    # Complete evidence
    evidence = {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),

        "system_cpu": cpu,

        "system_ram": memory.percent,

        "total_ram_gb": round(
            memory.total / (1024 ** 3),
            2
        ),

        "available_ram_gb": round(
            memory.available / (1024 ** 3),
            2
        ),

        "disk_usage": disk.percent,

        # Process evidence
        "process_analysis": process_analysis,

        # Compatibility with existing diagnosis.py
        "top_processes": process_analysis[
            "top_cpu_processes"
        ],

        # Historical evidence
        "historical_metrics": history,

        # Historical trend
        "memory_trend": memory_trend,

        # Historical freshness
        "history_freshness": history_freshness
    }

    return evidence


# ==========================================
# INVESTIGATION AGENT
# ==========================================

def investigate(alert):

    if not alert.get("incident", False):

        return {
            "status": "NO_INCIDENT",
            "message": "No active incident detected",
            "evidence": None
        }

    evidence = collect_system_evidence()

    investigation = {
        "status": "INVESTIGATION_COMPLETED",

        "incident_timestamp": alert.get(
            "timestamp"
        ),

        "alerts": alert.get(
            "alerts", []
        ),

        "detection_metrics": {
            "cpu": alert.get("cpu"),
            "ram": alert.get("ram")
        },

        "evidence": evidence,

        "note": (
            "Read-only evidence collected successfully. "
            "Historical trends and freshness included. "
            "Exact root cause not yet confirmed."
        )
    }

    return investigation


# ==========================================
# DIRECT EXECUTION
# ==========================================

if __name__ == "__main__":

    from detector import run_detection

    print("\nROOTSENSE AI")
    print("INVESTIGATION AGENT\n")

    alert = run_detection()

    result = investigate(alert)

    print(
        json.dumps(
            result,
            indent=4
        )
    )