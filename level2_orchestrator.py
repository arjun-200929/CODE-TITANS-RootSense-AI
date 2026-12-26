# level2_orchestrator.py
# Level 2: Recommendation and human approval workflow

import json

from approval_package import create_approval_package
from human_approval import review_approval_package


def run_level2(incident_type, evidence=None, diagnosis=None):
    """
    Creates an approval package for a diagnosed incident.
    Never executes remediation.
    """
    package = create_approval_package(
        incident_type=incident_type,
        evidence=evidence,
        diagnosis=diagnosis,
    )

    return package


def human_review(package, reviewer, decision, comments=""):
    """
    Records a human decision without executing changes.
    """
    return review_approval_package(
        package=package,
        reviewer=reviewer,
        decision=decision,
        comments=comments,
    )


if __name__ == "__main__":
    package = run_level2(
        incident_type="HIGH_CPU",
        evidence=[
            "CPU usage exceeded configured threshold",
            "CPU-intensive process observed",
        ],
        diagnosis="Possible CPU saturation",
    )

    print("LEVEL 2 APPROVAL PACKAGE")
    print(json.dumps(package, indent=2))

    print("\nHUMAN REVIEW DEMO")

    reviewed = human_review(
        package=package,
        reviewer="Demo Engineer",
        decision="APPROVE",
        comments="Reviewed recommendation. No execution authorized.",
    )

    print(json.dumps(reviewed, indent=2))