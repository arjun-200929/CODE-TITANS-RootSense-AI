import unittest
from unittest.mock import patch

from investigator import investigate


class TestInvestigationAgent(unittest.TestCase):

    def test_no_incident(self):

        alert = {
            "incident": False,
            "alerts": []
        }

        result = investigate(alert)

        self.assertEqual(
            result["status"],
            "NO_INCIDENT"
        )

    @patch("investigator.collect_system_evidence")
    def test_high_cpu_incident(self, mock_evidence):

        mock_evidence.return_value = {
            "system_cpu": 95,
            "system_ram": 60,
            "top_processes": [
                {
                    "pid": 1234,
                    "name": "test.exe",
                    "cpu_percent": 80,
                    "memory_mb": 250
                }
            ]
        }

        alert = {
            "incident": True,
            "timestamp": "2026-01-01T10:00:00Z",
            "cpu": 95,
            "ram": 60,
            "alerts": [
                {
                    "type": "HIGH_CPU",
                    "message": "High CPU usage"
                }
            ]
        }

        result = investigate(alert)

        self.assertEqual(
            result["status"],
            "INVESTIGATION_COMPLETED"
        )

        self.assertEqual(
            result["evidence"]["system_cpu"],
            95
        )

    @patch("investigator.collect_system_evidence")
    def test_high_ram_incident(self, mock_evidence):

        mock_evidence.return_value = {
            "system_cpu": 10,
            "system_ram": 90,
            "available_ram_gb": 0.72,
            "top_processes": []
        }

        alert = {
            "incident": True,
            "timestamp": "2026-01-01T10:00:00Z",
            "cpu": 10,
            "ram": 90,
            "alerts": [
                {
                    "type": "HIGH_RAM",
                    "message": "High RAM usage detected",
                    "value": 90
                }
            ]
        }

        result = investigate(alert)

        self.assertEqual(
            result["status"],
            "INVESTIGATION_COMPLETED"
        )

        self.assertEqual(
            result["evidence"]["system_ram"],
            90
        )


if __name__ == "__main__":
    unittest.main()