import unittest

from leitstand import report, storage
from tests.helpers import write_plant


class SummaryTests(unittest.TestCase):
    def setUp(self):
        self.plant = storage.load(write_plant())

    def test_counts_orders_per_status_including_empty_ones(self):
        self.assertEqual(
            report.summary(self.plant)["by_status"],
            {"open": 1, "running": 0, "done": 1, "cancelled": 1},
        )

    def test_counts_only_failed_runs_as_failed(self):
        data = report.summary(self.plant)
        self.assertEqual((data["runs"], data["failed_runs"]), (2, 1))

    def test_runs_for_returns_only_runs_of_that_order(self):
        self.assertEqual([r.id for r in report.runs_for(self.plant, "ORD-001")], ["RUN-001", "RUN-002"])
        self.assertEqual(report.runs_for(self.plant, "ORD-002"), [])
