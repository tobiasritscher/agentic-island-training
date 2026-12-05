import unittest

from leitstand import storage
from leitstand.importer import import_runs
from tests.helpers import write_csv, write_plant


class ImportRunsTests(unittest.TestCase):
    def test_known_runs_get_the_result_from_the_file(self):
        plant = storage.load(write_plant())
        result = import_runs(plant, write_csv(["RUN-001,ok", "RUN-002,failed"]))
        self.assertEqual([r.result for r in plant.runs], ["ok", "failed"])
        self.assertEqual((result.updated, result.skipped), (2, 0))
