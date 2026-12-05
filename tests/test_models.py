import unittest

from leitstand.models import DataError, Order, Run

VALID = {"id": "ORD-001", "title": "Housing", "priority": 1, "status": "open"}


class OrderValidationTests(unittest.TestCase):
    def test_valid_order_is_accepted(self):
        self.assertEqual(Order.from_dict(VALID).id, "ORD-001")

    def test_id_with_two_digits_is_rejected(self):
        with self.assertRaises(DataError):
            Order.from_dict({**VALID, "id": "ORD-01"})

    def test_blank_title_is_rejected(self):
        with self.assertRaises(DataError):
            Order.from_dict({**VALID, "title": "  "})

    def test_priority_outside_range_is_rejected(self):
        with self.assertRaises(DataError):
            Order.from_dict({**VALID, "priority": 4})

    def test_unknown_status_is_rejected(self):
        with self.assertRaises(DataError):
            Order.from_dict({**VALID, "status": "paused"})


class RunValidationTests(unittest.TestCase):
    def test_unknown_result_is_rejected(self):
        with self.assertRaises(DataError):
            Run.from_dict({"id": "RUN-001", "order_id": "ORD-001", "machine": "mill-1", "result": "done"})

    def test_malformed_run_id_is_rejected(self):
        with self.assertRaises(DataError):
            Run.from_dict({"id": "R-1", "order_id": "ORD-001", "machine": "mill-1", "result": "ok"})
