import unittest
from unittest.mock import patch

from safe_gemini import safe_ai_analysis


class TestSafeGemini(unittest.TestCase):

    @patch("safe_gemini.analyze_with_gemini")
    def test_success(self, mock_ai):

        mock_ai.return_value = "Diagnosis completed"

        result = safe_ai_analysis({}, {})

        self.assertEqual(result["status"], "SUCCESS")
        self.assertEqual(
            result["report"],
            "Diagnosis completed"
        )

    @patch("safe_gemini.analyze_with_gemini")
    def test_api_failure(self, mock_ai):

        mock_ai.side_effect = ConnectionError(
            "Simulated connection failure"
        )

        result = safe_ai_analysis({}, {})

        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(
            result["error"],
            "ConnectionError"
        )

    @patch("safe_gemini.analyze_with_gemini")
    def test_empty_response(self, mock_ai):

        mock_ai.return_value = ""

        result = safe_ai_analysis({}, {})

        self.assertEqual(
            result["status"],
            "EMPTY_RESPONSE"
        )


if __name__ == "__main__":
    unittest.main()