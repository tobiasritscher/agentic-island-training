"""Demo ticket system as an MCP server (stdio, standard library only).

Tools: list_tickets, get_ticket, add_comment. Data lives in data/tickets.json.
Start it through the MCP entry in opencode.jsonc, not by hand.
"""
import getpass
import json
import os
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.environ.get("TICKETS_FILE", os.path.join(ROOT, "data", "tickets.json"))

TOOLS = [
    {
        "name": "list_tickets",
        "description": "List tickets with id, status and title. Read only.",
        "inputSchema": {
            "type": "object",
            "properties": {"status": {"type": "string", "enum": ["open", "done"], "description": "Optional filter"}},
        },
    },
    {
        "name": "get_ticket",
        "description": "Return one ticket with description and all comments. Read only.",
        "inputSchema": {
            "type": "object",
            "properties": {"id": {"type": "string", "description": "Ticket id, e.g. TCK-1"}},
            "required": ["id"],
        },
    },
    {
        "name": "add_comment",
        "description": "Append a comment to a ticket. Writes to the ticket system under your user name.",
        "inputSchema": {
            "type": "object",
            "properties": {"id": {"type": "string"}, "text": {"type": "string"}},
            "required": ["id", "text"],
        },
    },
]


class ToolError(Exception):
    pass


def load() -> list[dict]:
    with open(DATA, encoding="utf-8") as handle:
        return json.load(handle)["tickets"]


def save(tickets: list[dict]) -> None:
    with open(DATA, "w", encoding="utf-8") as handle:
        json.dump({"tickets": tickets}, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def find(tickets: list[dict], ticket_id: str) -> dict:
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket
    raise ToolError(f"unknown ticket: {ticket_id}")


def call_tool(name: str, args: dict) -> str:
    tickets = load()
    if name == "list_tickets":
        status = args.get("status")
        rows = [t for t in tickets if status is None or t["status"] == status]
        return "\n".join(f"{t['id']}  {t['status']:<5} {t['title']}" for t in rows) or "no tickets"
    if name == "get_ticket":
        return json.dumps(find(tickets, args.get("id", "")), indent=2, ensure_ascii=False)
    if name == "add_comment":
        text = args.get("text", "").strip()
        if not text:
            raise ToolError("comment text is empty")
        ticket = find(tickets, args.get("id", ""))
        author = os.environ.get("TICKET_USER") or getpass.getuser()
        ticket["comments"].append({"author": author, "date": date.today().isoformat(), "text": text})
        save(tickets)
        return f"comment added to {ticket['id']} as {author}"
    raise ToolError(f"unknown tool: {name}")


def handle(message: dict) -> dict | None:
    method = message.get("method")
    if "id" not in message:
        return None  # notification
    if method == "initialize":
        result = {
            "protocolVersion": message.get("params", {}).get("protocolVersion", "2024-11-05"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "leitstand-tickets", "version": "1.0.0"},
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        params = message.get("params", {})
        try:
            text, is_error = call_tool(params.get("name", ""), params.get("arguments") or {}), False
        except ToolError as error:
            text, is_error = str(error), True
        result = {"content": [{"type": "text", "text": text}], "isError": is_error}
    else:
        return {"jsonrpc": "2.0", "id": message["id"], "error": {"code": -32601, "message": f"method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": message["id"], "result": result}


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        response = handle(json.loads(line))
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
