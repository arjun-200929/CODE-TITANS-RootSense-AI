# remediation_agent.py
# Level 2: Read-only remediation recommendation agent

REMEDIATION_CATALOG = {
    "HIGH_CPU": {
        "recommendation": "Investigate and optimize CPU-intensive processes.",
        "risk": "Restarting a process may interrupt active requests.",
        "impact": "Potential improvement in CPU availability.",
        "validation": "Monitor CPU usage and application response times.",
        "rollback": "Restore the previous application configuration.",
    },
    "HIGH_RAM": {
        "recommendation": "Investigate memory leaks and optimize memory usage.",
        "risk": "Restarting services may interrupt active sessions.",
        "impact": "Potential reduction in memory pressure.",
        "validation": "Monitor memory usage and application stability.",
        "rollback": "Restore the previous stable deployment.",
    },
    "DB_CONNECTION_TIMEOUT": {
        "recommendation": "Review database connectivity and connection pool settings.",
        "risk": "Changing pool settings may affect database load.",
        "impact": "Potential improvement in database connectivity.",
        "validation": "Measure connection failures and query latency.",
        "rollback": "Restore the previous connection pool configuration.",
    },
    "HTTP_429": {
        "recommendation": "Review request rate, retry policy and API quotas.",
        "risk": "Reducing request rates may increase processing latency.",
        "impact": "Potential reduction in rate-limit errors.",
        "validation": "Monitor HTTP 429 frequency and request latency.",
        "rollback": "Restore the previous retry and rate-limit settings.",
    },
    "SCHEMA_VALIDATION_FAILED": {
        "recommendation": "Review schema changes and validate incoming payloads.",
        "risk": "Schema modifications may break downstream consumers.",
        "impact": "Potential reduction in schema validation failures.",
        "validation": "Run schema compatibility and integration tests.",
        "rollback": "Restore the last compatible schema version.",
    },
}


def recommend_remediation(incident_type):
    incident_type = str(incident_type).upper()

    recommendation = REMEDIATION_CATALOG.get(incident_type)

    if recommendation is None:
        return {
            "incident_type": incident_type,
            "status": "MANUAL_REVIEW_REQUIRED",
            "recommendation": "Investigate the incident before proposing changes.",
            "risk": "Unknown",
            "impact": "Unknown",
            "validation": "Define validation criteria after investigation.",
            "rollback": "Define a rollback plan before approval.",
            "approval_required": True,
        }

    return {
        "incident_type": incident_type,
        "status": "RECOMMENDATION_READY",
        **recommendation,
        "approval_required": True,
    }


if __name__ == "__main__":
    result = recommend_remediation("HIGH_CPU")

    for key, value in result.items():
        print(f"{key}: {value}")