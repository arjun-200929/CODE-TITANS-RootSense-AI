import unittest

from history_monitor import analyze_memory_trend


class TestHistory(unittest.TestCase):

    def test_increasing_memory(self):

        records = [
            {"ram_percent": 70},
            {"ram_percent": 80}
        ]

        result = analyze_memory_trend(records)

        self.assertEqual(
            result["trend"],
            "INCREASING"
        )

    def test_decreasing_memory(self):

        records = [
            {"ram_percent": 90},
            {"ram_percent": 80}
        ]

        result = analyze_memory_trend(records)

        self.assertEqual(
            result["trend"],
            "DECREASING"
        )

    def test_stable_memory(self):

        records = [
            {"ram_percent": 85},
            {"ram_percent": 86}
        ]

        result = analyze_memory_trend(records)

        self.assertEqual(
            result["trend"],
            "RELATIVELY_STABLE"
        )

    def test_insufficient_data(self):

        result = analyze_memory_trend([])

        self.assertEqual(
            result["trend"],
            "INSUFFICIENT_DATA"
        )


if __name__ == "__main__":
    unittest.main()