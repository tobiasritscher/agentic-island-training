import unittest

from tests.helpers import ORDERS, write_plant
from tests.test_cli import run_cli


class ListStatusTests(unittest.TestCase):
    def test_list_with_status_prints_only_orders_with_that_status(self):
        orders = [ORDERS[0], ORDERS[1], {**ORDERS[2], "status": "open"}]
        code, out, _ = run_cli("--data", write_plant(orders=orders), "list", "--status", "open")
        self.assertEqual(code, 0)
        self.assertEqual([line.split()[0] for line in out.splitlines()], ["ORD-002", "ORD-003"])

    def test_list_with_status_without_match_prints_nothing(self):
        orders = [{**order, "status": "open"} for order in ORDERS]
        code, out, _ = run_cli("--data", write_plant(orders=orders), "list", "--status", "done")
        self.assertEqual((code, out), (0, ""))

    def test_list_with_unknown_status_exits_with_2(self):
        with self.assertRaises(SystemExit) as raised:
            run_cli("--data", write_plant(), "list", "--status", "paused")
        self.assertEqual(raised.exception.code, 2)
