import psutil
from datetime import datetime, timezone


CPU_THRESHOLD = 85
RAM_THRESHOLD = 85


def collect_metrics():
    """Collect live CPU and RAM usage."""

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent

    return {
        "cpu": cpu,
        "ram": ram
    }


def detect_anomaly(metrics):
    """Detect abnormal system usage."""

    cpu = metrics["cpu"]
    ram = metrics["ram"]

    alerts = []

    if cpu >= CPU_THRESHOLD:
        alerts.append({
            "type": "HIGH_CPU",
            "message": "High CPU usage detected",
            "value": cpu
        })

    if ram >= RAM_THRESHOLD:
        alerts.append({
            "type": "HIGH_RAM",
            "message": "High RAM usage detected",
            "value": ram
        })

    incident = len(alerts) > 0

    return {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "incident": incident,
        "cpu": cpu,
        "ram": ram,
        "alerts": alerts
    }


def run_detection():

    metrics = collect_metrics()

    result = detect_anomaly(metrics)

    return result


if __name__ == "__main__":

    result = run_detection()

    print("\nROOTSENSE AI - DETECTION AGENT")

    print("CPU Usage:", result["cpu"], "%")
    print("RAM Usage:", result["ram"], "%")

    if result["incident"]:

        print("\nINCIDENT DETECTED!")

        for alert in result["alerts"]:
            print(alert["message"])

    else:
        print("\nSystem Normal")