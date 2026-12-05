import csv
from dataclasses import dataclass

from leitstand.storage import Plant


@dataclass
class ImportResult:
    updated: int = 0
    skipped: int = 0


def import_runs(plant: Plant, csv_path: str) -> ImportResult:
    """Apply run results from a machine log (columns: run_id, result)."""
    by_id = {run.id: run for run in plant.runs}
    result = ImportResult()
    with open(csv_path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            run_id = row["run_id"]
            run = by_id[run_id]
            run.result = row["result"]
            result.updated += 1
    return result
