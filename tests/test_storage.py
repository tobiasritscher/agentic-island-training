import unittest

from leitstand import storage
from leitstand.models import DataError
from tests.helpers import ORDERS, RUNS, write_plant


class LoadTests(unittest.TestCase):
    def test_orders_are_sorted_by_id(self):
        path = write_plant(orders=list(reversed(ORDERS)))
        self.assertEqual([o.id for o in storage.load(path).orders], ["ORD-001", "ORD-002", "ORD-003"])

    def test_duplicate_order_id_names_the_id(self):
        path = write_plant(orders=[ORDERS[0], ORDERS[0]], runs=[])
        with self.assertRaisesRegex(DataError, "ORD-001"):
            storage.load(path)

    def test_run_for_unknown_order_is_rejected(self):
        orphan = {**RUNS[0], "order_id": "ORD-999"}
        with self.assertRaisesRegex(DataError, "ORD-999"):
            storage.load(write_plant(runs=[orphan]))


class SaveTests(unittest.TestCase):
    def test_changed_result_survives_save_and_load(self):
        path = write_plant()
        plant = storage.load(path)
        plant.runs[1].result = "ok"
        storage.save(plant, path)
        self.assertEqual(storage.load(path).runs[1].result, "ok")
