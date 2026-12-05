import json
import os
import tempfile

ORDERS = [
    {"id": "ORD-001", "title": "Housing", "priority": 1, "status": "done"},
    {"id": "ORD-002", "title": "Bracket", "priority": 2, "status": "open"},
    {"id": "ORD-003", "title": "Cover", "priority": 3, "status": "cancelled"},
]
RUNS = [
    {"id": "RUN-001", "order_id": "ORD-001", "machine": "mill-1", "result": "failed"},
    {"id": "RUN-002", "order_id": "ORD-001", "machine": "mill-1", "result": "pending"},
]


def write_plant(orders=None, runs=None) -> str:
    """Write a plant file to a temp dir and return its path."""
    directory = tempfile.mkdtemp()
    path = os.path.join(directory, "plant.json")
    with open(path, "w", encoding="utf-8") as handle:
        json.dump({"orders": ORDERS if orders is None else orders, "runs": RUNS if runs is None else runs}, handle)
    return path


def write_csv(lines: list[str]) -> str:
    directory = tempfile.mkdtemp()
    path = os.path.join(directory, "runs.csv")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write("\n".join(["run_id,result", *lines]) + "\n")
    return path
