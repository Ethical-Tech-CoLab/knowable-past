"""Checks for snapshot_test.py. They use a stand-in for Tavily, so they cost nothing.

    python -m unittest discover tools
"""
import contextlib
import io
import json
import os
import tempfile
import threading
import unittest
from datetime import timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

import snapshot_test as tool

SECRET = "tvly-stand-in-key"


class StandInTavily(BaseHTTPRequestHandler):
    def log_message(self, *arguments):
        pass

    def reply(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        used = 0 if self.server.hides_prices else sum(self.server.charges.values())
        account = {"current_plan": "Bootstrap", "plan_usage": self.server.used_by_others + used, "plan_limit": 1000}
        self.reply(200, {"account": account, "key": {"usage": used, "limit": 300}})

    def do_POST(self):
        server, body = self.server, json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/logs":
            charges = {} if server.hides_prices else server.charges
            return self.reply(200, {"logs": [{"request_id": name, "credits": cost} for name, cost in charges.items()]})
        server.calls.append(body)
        if server.refusal:
            return self.reply(403, {"detail": {"error": server.refusal}})
        if len(server.calls) == server.broken_call:
            return self.reply(500, {})
        request_id = f"request-{len(server.calls)}"
        server.charges[request_id] = server.search_price if self.path == "/search" else server.pages_price
        if self.path == "/search":
            results = [{"url": f"https://example.org/{rank}", "content": body["query"]} for rank in range(3)]
            return self.reply(200, {"request_id": request_id, "results": results})
        # One page never has a copy, and one page's text changes between the two dates.
        missing = [url for url in body["urls"] if "zh-CN" in url]
        results = [
            {"url": url.rstrip("/"), "raw_content": f"Policy {body['snapshot_id'] if 'legal/aup' in url else ''}"}
            for url in body["urls"] if url not in missing
        ]
        failed = [{"url": url, "error": "URL not found in snapshot."} for url in missing]
        return self.reply(200, {"request_id": request_id, "results": results, "failed_results": failed})


class SnapshotTest(unittest.TestCase):
    def setUp(self):
        self.tavily = HTTPServer(("127.0.0.1", 0), StandInTavily)
        self.tavily.calls, self.tavily.charges = [], {}
        self.tavily.search_price = self.tavily.pages_price = 2
        self.tavily.used_by_others, self.tavily.broken_call = 100, None
        self.tavily.refusal, self.tavily.hides_prices = None, False
        threading.Thread(target=self.tavily.serve_forever, daemon=True).start()
        folder = tempfile.TemporaryDirectory()
        self.private, self.today = Path(folder.name), tool.now()
        for patch in (
            mock.patch.object(tool, "API", f"http://127.0.0.1:{self.tavily.server_port}"),
            mock.patch.object(tool, "PRIVATE", self.private),
            mock.patch.object(tool, "now", lambda: self.today),
            mock.patch.object(tool.time, "sleep"),
            mock.patch.dict(os.environ, {tool.KEY_NAME: SECRET}),
        ):
            patch.start()
            self.addCleanup(patch.stop)
        self.addCleanup(folder.cleanup)
        self.addCleanup(self.tavily.server_close)
        self.addCleanup(self.tavily.shutdown)

    def run_tool(self, *arguments):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            code = tool.main(arguments)
        return code, output.getvalue()

    def total(self):
        return tool.spent(tool.read_log())

    def test_whole_test_costs_114_credits_and_repeats_after_a_week(self):
        code, output = self.run_tool()
        self.assertEqual((code, self.tavily.calls), (0, []))
        self.assertIn("29 calls, about 58 credits", output)

        self.run_tool("--spend")
        self.assertEqual((len(self.tavily.calls), self.total()), (29, 58))
        self.assertIn("repeat can start after", self.run_tool("--spend")[1])
        self.assertEqual(len(self.tavily.calls), 29)

        self.today += timedelta(days=7, minutes=1)
        self.assertIn("The test is finished.", self.run_tool("--spend")[1])
        self.assertEqual((len(self.tavily.calls), self.total()), (57, 114))
        report = (self.private / "snapshot-test" / "report.md").read_text(encoding="utf-8")
        for count in ("2026-10-24:** 19 of 20", "1 of the 19 returned", "repeat:** 40 of 40", "repeat:** 20 of 20", "57 of 57 calls"):
            self.assertIn(count, report)
        for file in self.private.rglob("*.*"):
            self.assertNotIn(SECRET, file.read_text(encoding="utf-8"))

    def test_skips_searches_that_would_break_the_cap(self):
        self.tavily.search_price = 5
        self.run_tool("--spend")
        self.assertEqual((len(self.tavily.calls), self.total()), (1 + 8, 5 + 16))

    def test_stops_if_pages_alone_would_break_the_cap(self):
        self.tavily.pages_price = 20
        code, output = self.run_tool("--spend")
        self.assertEqual((code, self.total()), (1, 22))
        self.assertIn("would pass its cap", output)

    def test_a_refusal_costs_nothing_and_ends_the_run(self):
        self.tavily.refusal = "Snapshot needs a paid plan."
        code, output = self.run_tool("--spend")
        self.assertEqual((code, len(self.tavily.calls), self.total()), (1, 1, 0))
        self.assertIn("Snapshot needs a paid plan.", output)

    def test_interrupted_run_counts_the_lost_call_and_carries_on(self):
        self.tavily.broken_call = 10
        self.assertEqual(self.run_tool("--spend")[0], 1)
        self.assertEqual(self.run_tool("--spend")[0], 0)
        self.assertEqual((len(self.tavily.calls), self.total()), (30, 60))
        saved = [row["saved_file"] for row in tool.read_log() if row["saved_file"]]
        self.assertEqual(len(saved), len(set(saved)))

    def test_makes_one_call_if_the_price_stays_unknown(self):
        self.tavily.hides_prices = True
        for attempt in range(2):
            code, output = self.run_tool("--spend")
            self.assertEqual((code, len(self.tavily.calls)), (1, 1))
            self.assertIn("hasn't said what the first search cost", output)

    def test_makes_no_calls_the_account_cannot_cover(self):
        self.tavily.used_by_others = 950
        code, output = self.run_tool("--spend")
        self.assertEqual((code, self.tavily.calls), (1, []))
        self.assertIn("aren't that many left", output)

    def test_inputs_cannot_change_between_runs(self):
        self.run_tool("--spend")
        frozen = self.private / "snapshot-test" / "inputs.json"
        frozen.write_text(frozen.read_text(encoding="utf-8").replace("2026-12-19", "2026-12-18"), encoding="utf-8")
        self.today += timedelta(days=8)
        code, output = self.run_tool("--spend")
        self.assertEqual((code, len(self.tavily.calls)), (1, 29))
        self.assertIn("changed after the test began", output)


if __name__ == "__main__":
    unittest.main()
