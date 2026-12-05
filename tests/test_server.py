import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

from leitstand.server import make_handler
from tests.helpers import write_plant


class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(write_plant()))
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get_json(self, path: str):
        with urllib.request.urlopen(self.base + path) as response:
            return json.load(response)

    def test_orders_endpoint_returns_all_orders(self):
        self.assertEqual([o["id"] for o in self.get_json("/api/orders")], ["ORD-001", "ORD-002", "ORD-003"])

    def test_summary_endpoint_matches_the_data(self):
        self.assertEqual(self.get_json("/api/summary")["failed_runs"], 1)

    def test_unknown_path_returns_404(self):
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(self.base + "/api/nope")
        self.assertEqual(caught.exception.code, 404)
