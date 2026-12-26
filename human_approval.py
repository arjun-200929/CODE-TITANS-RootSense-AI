# human_approval.py
# Level 2: Human approval gate
# Records decisions without executing remediation.

from datetime import datetime, timezone


VALID_DECISIONS = {
    "APPROVE",
    "REJECT",
    "REQUEST_CHANGES",
}


def review_approval_package(package, reviewer, decision, comments=""):
    if not isinstance(package, dict):
        raise TypeError("Approval package must be a dictionary")

    if not reviewer or not str(reviewer).strip():
        raise ValueError("Reviewer name is required")

    decision = str(decision).strip().upper()

    if decision not in VALID_DECISIONS:
        raise ValueError("Invalid approval decision")

    if package.get("approval_status") != "PENDING_HUMAN_REVIEW":
        raise ValueError("Package is not pending human review")

    if not package.get("package_id"):
        raise ValueError("Package ID is required")

    status_map = {
        "APPROVE": "APPROVED_BY_HUMAN",
        "REJECT": "REJECTED_BY_HUMAN",
        "REQUEST_CHANGES": "CHANGES_REQUESTED",
    }

    updated_package = package.copy()

    updated_package["approval_status"] = status_map[decision]
    updated_package["review"] = {
        "reviewer": str(reviewer).strip(),
        "decision": decision,
        "comments": comments,
        "reviewed_at": datetime.now(timezone.utc).isoformat(),
    }

    # Safety: Approval never authorizes automatic execution.
    updated_package["execution_allowed"] = False

    return updated_package


if __name__ == "__main__":
    import json
    from approval_package import create_approval_package

    package = create_approval_package(
        incident_type="HIGH_CPU",
        evidence=["CPU usage exceeded configured threshold"],
        diagnosis="Possible CPU-intensive process",
    )

    reviewed = review_approval_package(
        package=package,
        reviewer="Demo Engineer",
        decision="APPROVE",
        comments="Recommendation reviewed. No changes executed.",
    )

    print(json.dumps(reviewed, indent=2))