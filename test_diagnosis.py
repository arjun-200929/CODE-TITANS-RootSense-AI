import unittest
from diagnosis import diagnose


class TestDiagnosisAgent(unittest.TestCase):

    def test_high_ram(self):
        investigation = {
            "status": "INVESTIGATION_COMPLETED",
            "evidence": {
                "system_cpu": 10,
                "system_ram": 90,
                "available_ram_gb": 0.72,
                "top_processes": []
            }
        }

        result = diagnose(investigation)

        self.assertEqual(
            result["status"],
            "DIAGNOSIS_COMPLETED"
        )

        self.assertIn(
            "Memory pressure",
            result["root_cause"]
        )

    def test_high_cpu(self):
        investigation = {
            "status": "INVESTIGATION_COMPLETED",
            "evidence": {
                "system_cpu": 95,
                "system_ram": 50,
                "top_processes": []
            }
        }

        result = diagnose(investigation)

        self.assertIn(
            "CPU utilization",
            result["root_cause"]
        )

    def test_no_incident(self):
        investigation = {
            "status": "NO_INCIDENT",
            "evidence": None
        }

        result = diagnose(investigation)

        self.assertEqual(
            result["status"],
            "NO_DIAGNOSIS"
        )


if __name__ == "__main__":
    unittest.main()