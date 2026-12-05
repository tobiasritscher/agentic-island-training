import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

from tools import ticket_server


class TicketServerTests(unittest.TestCase):
    def setUp(self):
        path = os.path.join(tempfile.mkdtemp(), "tickets.json")
        shutil.copyfile("data/tickets.seed.json", path)
        patcher = mock.patch.object(ticket_server, "DATA", path)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.path = path

    def call(self, name, arguments):
        request = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": arguments}}
        return ticket_server.handle(request)["result"]

    def test_comment_is_stored_under_the_calling_user(self):
        with mock.patch.dict(os.environ, {"TICKET_USER": "learner"}):
            result = self.call("add_comment", {"id": "TCK-2", "text": "Works on my machine."})
        self.assertFalse(result["isError"])
        with open(self.path, encoding="utf-8") as handle:
            ticket = json.load(handle)["tickets"][1]
        self.assertEqual(ticket["comments"][-1]["author"], "learner")

    def test_unknown_ticket_is_reported_as_tool_error(self):
        result = self.call("get_ticket", {"id": "TCK-99"})
        self.assertTrue(result["isError"])
        self.assertIn("TCK-99", result["content"][0]["text"])

    def test_status_filter_lists_only_matching_tickets(self):
        text = self.call("list_tickets", {"status": "done"})["content"][0]["text"]
        self.assertEqual(text.splitlines(), ["TCK-5  done  Typo on the web page"])
