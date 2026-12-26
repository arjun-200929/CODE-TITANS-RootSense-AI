import unittest
from unittest.mock import patch

from full_workflow import run_full_workflow


class TestFullWorkflow(unittest.TestCase):

    @patch("full_workflow.run_agent")
    def test_insufficient_evidence(self, mock_agent):
        mock_agent.return_value = {
            "status": "INSUFFICIENT_EVIDENCE",
            "investigation": {"evidence": {}},
            "ai_report": None,
        }

        result = run_full_workflow("HIGH_CPU")

        self.assertEqual(
            result["status"],
            "STOPPED_FOR_MANUAL_REVIEW"
        )
        self.assertIsNone(result["level2"])
        self.assertFalse(result["execution_allowed"])

    @patch("full_workflow.run_agent")
    @patch("full_workflow.run_level2")
    def test_low_confidence(self, mock_level2, mock_agent):
        mock_agent.return_value = {
            "status": "COMPLETED",
            "investigation": {"evidence": {"system": {}}},
            "ai_report": "Confidence: Insufficient evidence",
        }

        mock_level2.return_value = {
            "approval_status": "PENDING_HUMAN_REVIEW",
            "execution_allowed": False,
        }

        result = run_full_workflow("HIGH_CPU")

        self.assertEqual(
            result["status"],
            "NEEDS_MORE_INVESTIGATION"
        )
        self.assertEqual(
            result["level2"]["approval_status"],
            "ADDITIONAL_EVIDENCE_REQUIRED"
        )
        self.assertFalse(result["execution_allowed"])

    @patch("full_workflow.run_agent")
    @patch("full_workflow.run_level2")
    def test_successful_diagnosis(self, mock_level2, mock_agent):
        mock_agent.return_value = {
            "status": "COMPLETED",
            "investigation": {
                "evidence": {"system": {"cpu": 95}}
            },
            "ai_report": "Root cause: CPU saturation. Confidence: High",
        }

        mock_level2.return_value = {
            "approval_status": "PENDING_HUMAN_REVIEW",
            "execution_allowed": False,
        }

        result = run_full_workflow("HIGH_CPU")

        self.assertEqual(
            result["status"],
            "AWAITING_HUMAN_APPROVAL"
        )
        self.assertFalse(result["execution_allowed"])


if __name__ == "__main__":
    unittest.main()