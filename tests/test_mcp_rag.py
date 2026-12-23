"""
Metrics gate for chapters 48 (MCP) and 49 (RAG). Run from the repo root:

    python3.12 -m unittest -v tests.test_mcp_rag

Budgets, as counts of the calls that cost time or money:
  - index(): 1 embed call for all chunks
  - retrieve(): 1 embed call, 1 SELECT
  - answer(): 1 model call, or 0 when nothing in the handbook fits
  - load_chunks(): heading lines are never part of a chunk
  - running rag.py: 1 live model call when PYLEARN_LIVE and a key are set
    (mocked here), otherwise 0
  - network connections: 0
The lessons' thread and subprocess budgets are in test_fde_track.py.
"""
import asyncio
import contextlib
import importlib.util
import io
import os
import runpy
import socket
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
for folder in (ROOT, ROOT / "48_mcp_server", ROOT / "49_simple_rag"):
    sys.path.insert(0, str(folder))

import rag  # noqa: E402
from offline_model import OfflineModel  # noqa: E402

MAX_SECONDS = 1.0          # loose: index and three questions over 7 chunks


def no_network(*args, **kwargs):
    raise AssertionError("opened a network connection")


class Rag(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(socket.socket, "connect", no_network)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.batches = []

    def embed(self, texts):
        self.batches.append(len(texts))
        return rag.embed(texts)

    def test_call_counts(self):
        started = time.perf_counter()
        chunks = rag.load_chunks()
        db = rag.index(chunks, embed=self.embed)
        self.assertEqual(self.batches, [len(chunks)])

        statements = []
        db.set_trace_callback(statements.append)
        model = OfflineModel()
        for question, source, calls in [("how long does a refund take", "billing.md", 1),
                                        ("my account is locked", "access.md", 1),
                                        ("do you sell boats", None, 0)]:
            with self.subTest(question):
                self.batches.clear()
                statements.clear()
                model.requests.clear()
                reply = rag.answer(db, question, model, embed=self.embed)
                self.assertEqual((self.batches, len(statements), len(model.requests)),
                                 ([1], 1, calls))
                self.assertIn(source or "I do not know", reply)
        self.assertLess(time.perf_counter() - started, MAX_SECONDS)

    def test_headings_are_dropped_and_their_text_is_kept(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "a.md").write_text("# Title\none\n\n\n## Empty\n\ntwo\n",
                                            encoding="utf-8")
            self.assertEqual(rag.load_chunks(Path(folder)),
                             [("a.md", "one"), ("a.md", "two")])

    def test_script_calls_the_live_model_only_with_the_switch_and_a_key(self):
        for env, calls in [({"PYLEARN_LIVE": "1", "ANTHROPIC_API_KEY": "test"}, 1),
                           ({"PYLEARN_LIVE": "1"}, 0),
                           ({"ANTHROPIC_API_KEY": "test"}, 0),
                           ({}, 0)]:
            with self.subTest(env=sorted(env)):
                live = OfflineModel()
                package = mock.Mock()
                package.Anthropic.return_value = live
                with mock.patch.dict(os.environ, env, clear=True), \
                        mock.patch.dict(sys.modules, {"anthropic": package}), \
                        mock.patch.object(sys, "argv", ["rag.py"]), \
                        contextlib.redirect_stdout(io.StringIO()) as out:
                    runpy.run_path(str(ROOT / "49_simple_rag" / "rag.py"), run_name="__main__")
                self.assertEqual((package.Anthropic.call_count, len(live.requests)),
                                 (calls, calls))
                self.assertIn("billing.md", out.getvalue())

    def test_indexing_twice_does_not_double_the_rows(self):
        chunks = rag.load_chunks()
        db = rag.index(chunks)
        db.execute("SELECT 1")
        with mock.patch.object(rag.sqlite3, "connect", return_value=db):
            rag.index(chunks)
        self.assertEqual(db.execute("SELECT count(*) FROM chunks").fetchone()[0], len(chunks))


@unittest.skipUnless(importlib.util.find_spec("mcp"), 'needs: pip install "mcp>=2"')
class Server(unittest.TestCase):
    def test_two_tools_and_a_readable_error(self):
        import shop_server
        from mcp import Client

        async def visit():
            async with Client(shop_server.mcp) as client:
                names = [t.name for t in (await client.list_tools()).tools]
                bad = await client.call_tool("stock_level", {"item": "car"})
                return names, bad.is_error, bad.content[0].text

        with mock.patch.object(socket.socket, "connect", no_network):
            names, failed, message = asyncio.run(visit())
        self.assertEqual(names, ["stock_level", "low_stock"])
        self.assertTrue(failed)
        self.assertIn("unknown item 'car'", message)


if __name__ == "__main__":
    unittest.main()
