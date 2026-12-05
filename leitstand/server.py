import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from leitstand import report, storage

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Leitstand</title>
<style>
  body { font-family: system-ui, sans-serif; margin: 2rem; color: #222; }
  h1 { color: #FA9400; }
  table { border-collapse: collapse; }
  td, th { padding: 0.3rem 0.8rem; border-bottom: 1px solid #ddd; text-align: left; }
</style>
</head>
<body>
<h1>Leitstand</h1>
<p id="summary"></p>
<table id="orders"><tr><th>ID</th><th>Priority</th><th>Status</th><th>Title</th></tr></table>
<script>
  fetch("/api/summary").then(r => r.json()).then(s => {
    document.getElementById("summary").textContent =
      s.orders + " orders, " + s.runs + " runs, " + s.failed_runs + " failed";
  });
  fetch("/api/orders").then(r => r.json()).then(orders => {
    const table = document.getElementById("orders");
    for (const o of orders) {
      const row = table.insertRow();
      for (const value of [o.id, "P" + o.priority, o.status, o.title]) {
        row.insertCell().textContent = value;
      }
    }
  });
</script>
</body>
</html>
"""


def make_handler(data_path: str) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path == "/":
                self._send(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
                return
            plant = storage.load(data_path)
            if self.path == "/api/orders":
                self._send_json([order.to_dict() for order in plant.orders])
            elif self.path == "/api/summary":
                self._send_json(report.summary(plant))
            else:
                self._send(404, b'{"error": "not found"}', "application/json")

        def _send_json(self, payload: object) -> None:
            self._send(200, json.dumps(payload).encode("utf-8"), "application/json")

        def _send(self, status: int, body: bytes, content_type: str) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: object) -> None:
            pass

    return Handler


def serve(data_path: str, port: int) -> None:
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(data_path))
    print(f"Leitstand running on http://127.0.0.1:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
