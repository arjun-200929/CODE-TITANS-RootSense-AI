import unittest

from adaptive_agent import select_investigation_tools


class TestAdaptiveAgent(unittest.TestCase):

    def test_high_ram(self):
        tools = select_investigation_tools("HIGH_RAM")
        self.assertIn("memory_metrics", tools)

    def test_high_cpu(self):
        tools = select_investigation_tools("HIGH_CPU")
        self.assertIn("cpu_metrics", tools)

    def test_database_timeout(self):
        tools = select_investigation_tools(
            "DB_CONNECTION_TIMEOUT"
        )
        self.assertIn("application_logs", tools)

    def test_api_rate_limit(self):
        tools = select_investigation_tools("HTTP_429")
        self.assertIn("application_logs", tools)

    def test_schema_error(self):
        tools = select_investigation_tools(
            "SCHEMA_VALIDATION_FAILED"
        )
        self.assertIn("application_logs", tools)


if __name__ == "__main__":
    unittest.main()