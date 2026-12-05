from leitstand.models import STATUSES, Run
from leitstand.storage import Plant


def runs_for(plant: Plant, order_id: str) -> list[Run]:
    return [run for run in plant.runs if run.order_id == order_id]


def summary(plant: Plant) -> dict:
    by_status = {status: 0 for status in STATUSES}
    for order in plant.orders:
        by_status[order.status] += 1
    return {
        "orders": len(plant.orders),
        "by_status": by_status,
        "runs": len(plant.runs),
        "failed_runs": sum(1 for run in plant.runs if run.result == "failed"),
    }
