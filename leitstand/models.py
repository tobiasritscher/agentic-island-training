import re
from dataclasses import dataclass

ORDER_ID = re.compile(r"^ORD-\d{3}$")
RUN_ID = re.compile(r"^RUN-\d{3}$")
STATUSES = ("open", "running", "done", "cancelled")
RESULTS = ("pending", "ok", "failed")


class DataError(ValueError):
    """Raised when plant data violates the rules in REQUIREMENTS.md."""


@dataclass
class Order:
    id: str
    title: str
    priority: int
    status: str

    @classmethod
    def from_dict(cls, raw: dict) -> "Order":
        order_id = raw.get("id", "")
        if not ORDER_ID.match(order_id):
            raise DataError(f"invalid order id: {order_id!r}")
        if not str(raw.get("title", "")).strip():
            raise DataError(f"order {order_id} has no title")
        if raw.get("priority") not in (1, 2, 3):
            raise DataError(f"order {order_id} has invalid priority: {raw.get('priority')!r}")
        if raw.get("status") not in STATUSES:
            raise DataError(f"order {order_id} has invalid status: {raw.get('status')!r}")
        return cls(order_id, raw["title"], raw["priority"], raw["status"])

    def to_dict(self) -> dict:
        return {"id": self.id, "title": self.title, "priority": self.priority, "status": self.status}


@dataclass
class Run:
    id: str
    order_id: str
    machine: str
    result: str

    @classmethod
    def from_dict(cls, raw: dict) -> "Run":
        run_id = raw.get("id", "")
        if not RUN_ID.match(run_id):
            raise DataError(f"invalid run id: {run_id!r}")
        if raw.get("result") not in RESULTS:
            raise DataError(f"run {run_id} has invalid result: {raw.get('result')!r}")
        return cls(run_id, raw.get("order_id", ""), raw.get("machine", ""), raw["result"])

    def to_dict(self) -> dict:
        return {"id": self.id, "order_id": self.order_id, "machine": self.machine, "result": self.result}
