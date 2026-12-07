import argparse
import sys

from leitstand import report, storage
from leitstand.importer import import_runs
from leitstand.models import STATUSES, DataError

DEFAULT_DATA = "data/plant.json"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="leitstand", description="Work orders and machine runs")
    parser.add_argument("--data", default=DEFAULT_DATA, help="path to the plant data file")
    commands = parser.add_subparsers(dest="command", required=True)

    listing = commands.add_parser("list", help="list all orders")
    listing.add_argument("--status", choices=STATUSES, help="only orders with this status")
    show = commands.add_parser("show", help="show one order with its runs")
    show.add_argument("order_id")
    commands.add_parser("summary", help="count orders and runs")
    imp = commands.add_parser("import-runs", help="apply run results from a CSV machine log")
    imp.add_argument("csv_path")
    serve = commands.add_parser("serve", help="start the web UI and API")
    serve.add_argument("--port", type=int, default=8080)
    return parser


def cmd_list(plant: storage.Plant, status: str | None = None) -> int:
    for order in plant.orders:
        if status is not None and order.status != status:
            continue
        print(f"{order.id}  P{order.priority}  {order.status:<9}  {order.title}")
    return 0


def cmd_show(plant: storage.Plant, order_id: str) -> int:
    order = next((o for o in plant.orders if o.id == order_id), None)
    if order is None:
        print(f"unknown order: {order_id}", file=sys.stderr)
        return 1
    print(f"{order.id}  P{order.priority}  {order.status}  {order.title}")
    for run in report.runs_for(plant, order.id):
        print(f"  {run.id}  {run.machine:<8}  {run.result}")
    return 0


def cmd_summary(plant: storage.Plant) -> int:
    data = report.summary(plant)
    print(f"orders: {data['orders']}")
    for status, count in data["by_status"].items():
        print(f"  {status}: {count}")
    print(f"runs: {data['runs']} ({data['failed_runs']} failed)")
    return 0


def cmd_import_runs(plant: storage.Plant, data_path: str, csv_path: str) -> int:
    result = import_runs(plant, csv_path)
    storage.save(plant, data_path)
    print(f"{result.updated} runs updated, {result.skipped} rows skipped")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        plant = storage.load(args.data)
    except DataError as error:
        print(f"invalid plant data: {error}", file=sys.stderr)
        return 2

    if args.command == "list":
        return cmd_list(plant, args.status)
    if args.command == "show":
        return cmd_show(plant, args.order_id)
    if args.command == "summary":
        return cmd_summary(plant)
    if args.command == "import-runs":
        return cmd_import_runs(plant, args.data, args.csv_path)

    from leitstand.server import serve

    serve(args.data, args.port)
    return 0
