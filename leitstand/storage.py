import json
from dataclasses import dataclass, field

from leitstand.models import DataError, Order, Run


@dataclass
class Plant:
    orders: list[Order] = field(default_factory=list)
    runs: list[Run] = field(default_factory=list)


def load(path: str) -> Plant:
    with open(path, encoding="utf-8") as handle:
        raw = json.load(handle)

    orders = [Order.from_dict(item) for item in raw.get("orders", [])]
    seen: set[str] = set()
    for order in orders:
        if order.id in seen:
            raise DataError(f"duplicate order id: {order.id}")
        seen.add(order.id)

    runs = [Run.from_dict(item) for item in raw.get("runs", [])]
    for run in runs:
        if run.order_id not in seen:
            raise DataError(f"run {run.id} references unknown order: {run.order_id}")

    return Plant(sorted(orders, key=lambda o: o.id), sorted(runs, key=lambda r: r.id))


def save(plant: Plant, path: str) -> None:
    raw = {
        "orders": [order.to_dict() for order in plant.orders],
        "runs": [run.to_dict() for run in plant.runs],
    }
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(raw, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
