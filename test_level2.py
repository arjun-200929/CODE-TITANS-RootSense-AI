import unittest

from remediation_agent import recommend_remediation
from risk_assessment import assess_risk
from approval_package import create_approval_package
from human_approval import review_approval_package


class TestLevel2(unittest.TestCase):

    def test_remediation(self):
        result = recommend_remediation("HIGH_CPU")
        self.assertEqual(result["status"], "RECOMMENDATION_READY")
        self.assertTrue(result["approval_required"])

    def test_unknown_incident(self):
        result = recommend_remediation("UNKNOWN")
        self.assertEqual(result["status"], "MANUAL_REVIEW_REQUIRED")

    def test_risk_assessment(self):
        result = assess_risk("HIGH_CPU")
        self.assertEqual(result["risk_level"], "MEDIUM")
        self.assertFalse(result["execution_allowed"])

    def test_high_risk(self):
        result = assess_risk("DB_CONNECTION_TIMEOUT")
        self.assertEqual(result["risk_level"], "HIGH")

    def test_approval_package(self):
        package = create_approval_package("HIGH_CPU")
        self.assertEqual(
            package["approval_status"],
            "PENDING_HUMAN_REVIEW"
        )
        self.assertFalse(package["execution_allowed"])

    def test_human_approval(self):
        package = create_approval_package("HIGH_CPU")

        reviewed = review_approval_package(
            package,
            reviewer="Test Engineer",
            decision="APPROVE"
        )

        self.assertEqual(
            reviewed["approval_status"],
            "APPROVED_BY_HUMAN"
        )
        self.assertFalse(reviewed["execution_allowed"])

    def test_rejection(self):
        package = create_approval_package("HIGH_CPU")

        reviewed = review_approval_package(
            package,
            reviewer="Test Engineer",
            decision="REJECT"
        )

        self.assertEqual(
            reviewed["approval_status"],
            "REJECTED_BY_HUMAN"
        )

    def test_invalid_decision(self):
        package = create_approval_package("HIGH_CPU")

        with self.assertRaises(ValueError):
            review_approval_package(
                package,
                reviewer="Test Engineer",
                decision="INVALID"
            )

    def test_duplicate_review(self):
        package = create_approval_package("HIGH_CPU")

        reviewed = review_approval_package(
            package,
            reviewer="Test Engineer",
            decision="APPROVE"
        )

        with self.assertRaises(ValueError):
            review_approval_package(
                reviewed,
                reviewer="Test Engineer",
                decision="APPROVE"
            )


if __name__ == "__main__":
    unittest.main()