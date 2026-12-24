import unittest

from detector import detect_anomaly


class TestDetectionAgent(unittest.TestCase):

    def test_normal_system(self):

        metrics = {
            "cpu": 30,
            "ram": 40
        }

        result = detect_anomaly(metrics)

        self.assertFalse(result["incident"])

    def test_high_cpu(self):

        metrics = {
            "cpu": 95,
            "ram": 40
        }

        result = detect_anomaly(metrics)

        self.assertTrue(result["incident"])
        self.assertEqual(
            result["alerts"][0]["type"],
            "HIGH_CPU"
        )

    def test_high_ram(self):

        metrics = {
            "cpu": 30,
            "ram": 95
        }

        result = detect_anomaly(metrics)

        self.assertTrue(result["incident"])


if __name__ == "__main__":
    unittest.main()