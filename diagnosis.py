import json

from detector import run_detection
from investigator import investigate


def diagnose(investigation):

    if investigation.get("status") != "INVESTIGATION_COMPLETED":

        return {
            "status": "NO_DIAGNOSIS",
            "root_cause": "Unknown",
            "confidence": "Insufficient evidence",
            "possible_causes": [],
            "evidence": [],
            "explanation": "No completed investigation available."
        }

    evidence = investigation.get("evidence") or {}

    cpu = evidence.get("system_cpu")
    ram = evidence.get("system_ram")

    available_ram = evidence.get("available_ram_gb")
    total_ram = evidence.get("total_ram_gb")

    process_analysis = evidence.get(
        "process_analysis"
    ) or {}

    top_cpu_processes = process_analysis.get(
        "top_cpu_processes",
        evidence.get("top_processes") or []
    )

    top_memory_processes = process_analysis.get(
        "top_memory_processes",
        []
    )

    findings = []
    possible_causes = []

    # MEMORY INVESTIGATION

    if ram is not None and ram >= 85:

        findings.append(
            f"System RAM usage is high: {ram}%"
        )

        if available_ram is not None:

            findings.append(
                f"Available RAM: {available_ram} GB"
            )

        if total_ram is not None:

            findings.append(
                f"Total RAM: {total_ram} GB"
            )

        possible_causes.append(
            "High memory consumption by running applications"
        )

        possible_causes.append(
            "Insufficient available system memory"
        )

    # CPU INVESTIGATION

    if cpu is not None and cpu >= 85:

        findings.append(
            f"System CPU usage is high: {cpu}%"
        )

        possible_causes.append(
            "High computational workload"
        )

    # TOP CPU PROCESS EVIDENCE

    if top_cpu_processes:

        top_cpu = top_cpu_processes[0]

        findings.append(
            "Highest sampled CPU process: "
            f"{top_cpu.get('name', 'Unknown')} "
            f"({top_cpu.get('cpu_percent', 0)}%)"
        )

    # TOP RAM PROCESS EVIDENCE

    if top_memory_processes:

        top_memory = top_memory_processes[0]

        findings.append(
            "Highest sampled RAM process: "
            f"{top_memory.get('name', 'Unknown')} "
            f"({top_memory.get('memory_mb', 0)} MB)"
        )

    # PRELIMINARY DIAGNOSIS

    if ram is not None and ram >= 85:

        root_cause = (
            "Memory pressure detected; "
            "underlying cause not yet confirmed"
        )

        confidence = (
            "High for observed memory pressure"
        )

        explanation = (
            "System RAM utilization is elevated. "
            "The highest-memory processes have been "
            "identified when process evidence is available. "
            "However, a single snapshot cannot confirm "
            "which process caused the memory pressure. "
            "Historical memory measurements and application "
            "logs are required for stronger diagnosis."
        )

    elif cpu is not None and cpu >= 85:

        root_cause = (
            "High CPU utilization detected; "
            "underlying cause not yet confirmed"
        )

        confidence = (
            "High for observed CPU utilization"
        )

        explanation = (
            "System CPU usage is elevated. "
            "Process-level measurements provide supporting "
            "evidence, but additional workload history "
            "is required to confirm the underlying cause."
        )

    else:

        root_cause = (
            "No current resource bottleneck confirmed"
        )

        confidence = "Insufficient evidence"

        explanation = (
            "Current system measurements do not confirm "
            "a CPU or RAM bottleneck. "
            "The original incident may have been temporary."
        )

    return {
        "status": "DIAGNOSIS_COMPLETED",

        "root_cause": root_cause,

        "confidence": confidence,

        "possible_causes": possible_causes,

        "evidence": findings,

        "explanation": explanation,

        "note": (
            "Preliminary evidence-based diagnosis. "
            "The exact root cause is not confirmed."
        )
    }


if __name__ == "__main__":

    print("\nROOTSENSE AI")
    print("ROOT CAUSE DIAGNOSIS AGENT\n")

    alert = run_detection()

    investigation = investigate(alert)

    result = diagnose(investigation)

    print(
        json.dumps(
            result,
            indent=4
        )
    )