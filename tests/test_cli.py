import contextlib
import io
import unittest

from leitstand import cli
from tests.helpers import ORDERS, write_csv, write_plant


def run_cli(*argv: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main(list(argv))
    return code, out.getvalue(), err.getvalue()


class CliTests(unittest.TestCase):
    def test_list_prints_one_line_per_order(self):
        code, out, _ = run_cli("--data", write_plant(), "list")
        self.assertEqual(code, 0)
        self.assertEqual([line.split()[0] for line in out.splitlines()], ["ORD-001", "ORD-002", "ORD-003"])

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

    def test_show_lists_the_runs_of_the_order(self):
        code, out, _ = run_cli("--data", write_plant(), "show", "ORD-001")
        self.assertEqual(code, 0)
        self.assertIn("RUN-001", out)
        self.assertIn("RUN-002", out)

    def test_show_unknown_order_exits_with_1(self):
        code, _, err = run_cli("--data", write_plant(), "show", "ORD-999")
        self.assertEqual(code, 1)
        self.assertIn("ORD-999", err)

    def test_invalid_data_file_exits_with_2(self):
        path = write_plant(orders=[ORDERS[0], ORDERS[0]], runs=[])
        code, _, err = run_cli("--data", path, "list")
        self.assertEqual(code, 2)
        self.assertIn("duplicate order id", err)

    def test_import_runs_saves_and_reports_counts(self):
        path = write_plant()
        code, out, _ = run_cli("--data", path, "import-runs", write_csv(["RUN-002,ok"]))
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "1 runs updated, 0 rows skipped")
        _, shown, _ = run_cli("--data", path, "show", "ORD-001")
        self.assertRegex(shown, r"RUN-002\s+mill-1\s+ok")
