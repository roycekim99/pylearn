"""
The FDE track (chapters 38-49) and the main quest / side quest order.

Run from the repo root:  python3.12 -m unittest -v tests.test_fde_track

Each lesson runs as shipped (nothing solved) and with the code from
_solutions.md above the CHECKS line (everything passing), first with every
optional package blocked and then, if any are installed, with them.

Budgets per lesson run (counts are stable, time is noisy, so time is loose):
  - exit 0, nothing on stderr, ends with the scoreboard
  - threads and subprocesses at or under BUDGET
  - no connection to any address other than this machine
"""
import contextlib
import importlib.util
import io
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import learn

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = [c for c in learn.chapters() if int(c.name[:2]) >= 38]
PACKAGES = ["anthropic", "fastapi", "httpx", "mcp", "numpy", "opentelemetry", "psycopg",
            "pydantic", "redis"]
MAX_SECONDS = 20.0
# lesson -> most threads it may start; unlisted: 0. The HTTP lessons start one
# server thread plus one per request. The FastAPI and tracing numbers only apply
# when those packages are installed. OpenTelemetry's own thread pool starts 3 or
# 4 depending on timing, so its number is the higher one.
THREADS = {
    "38_http_and_json_apis/02_requests_and_status_codes": 7,
    "38_http_and_json_apis/03_retries_and_paging": 16,
    "40_async_and_httpx/01_async_basics": 2,
    "41_fastapi/01_routes": 11,
    "41_fastapi/02_models_and_validation": 3,
    "41_fastapi/03_dependencies_and_errors": 8,
    "46_logging_and_tracing/03_tracing": 4,
    "48_mcp_server/02_your_first_server": 4,     # worker threads; 1 to 3 seen
}
# lesson -> most subprocesses; unlisted: 0. Lesson 48/02 starts its own server,
# the way an MCP host does.
PROCESSES = {"48_mcp_server/02_your_first_server": 1}

# Runs a lesson in-process, optionally hiding packages, and counts what it starts.
WRAPPER = """
import runpy, socket, subprocess, sys, threading
report, blocked, lesson = sys.argv[1:4]
for name in filter(None, blocked.split(",")):
    sys.modules[name] = None
n = {"threads": 0, "popen": 0, "remote": 0}
def counted(cls, method, key, when=lambda a: True):
    original = getattr(cls, method)
    def wrapper(self, *a, **k):
        n[key] += bool(when(a))
        return original(self, *a, **k)
    setattr(cls, method, wrapper)
remote = lambda a: isinstance(a[0], tuple) and a[0][0] not in ("127.0.0.1", "::1")
counted(threading.Thread, "start", "threads")
counted(subprocess.Popen, "__init__", "popen")
counted(socket.socket, "connect", "remote", remote)
counted(socket.socket, "connect_ex", "remote", remote)
sys.argv = [lesson]
sys.path.insert(0, str(__import__("pathlib").Path(lesson).parent))
runpy.run_path(lesson, run_name="__main__")
open(report, "w").write(f"{n['threads']} {n['popen']} {n['remote']}")
"""


def lessons():
    return [p for c in CHAPTERS for p in learn.lessons(c)]


def solution(lesson: Path) -> str:
    text = (lesson.parent / "_solutions.md").read_text(encoding="utf-8")
    for part in text.split("\n## ")[1:]:
        if part.startswith(lesson.name):
            return re.search(r"```python\n(.*?)```", part, re.S).group(1)
    raise AssertionError(f"no solutions for {lesson}")


def installed() -> bool:
    return any(importlib.util.find_spec(name) for name in PACKAGES)


class Lessons(unittest.TestCase):
    def run_lesson(self, path, folder, tmp, blocked, solved):
        report = Path(tmp) / "counts"
        report.unlink(missing_ok=True)
        env = {"PYTHONPATH": f"{ROOT}:{folder}", "PATH": "/usr/bin:/bin",
               "PYTHONIOENCODING": "utf-8"}          # no keys or server URLs
        run = subprocess.run(
            [sys.executable, "-c", WRAPPER, str(report), ",".join(blocked), str(path)],
            cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8",
            stdin=subprocess.DEVNULL, timeout=MAX_SECONDS)
        self.assertEqual((run.returncode, run.stderr), (0, ""), run.stdout[-1500:])
        box = re.search(r"exercises: (\d+)/(\d+) passing\n(?:  all done.*\n)?-+\s*$", run.stdout)
        self.assertIsNotNone(box, run.stdout[-1500:])
        passed, total = map(int, box.groups())
        self.assertGreaterEqual(total, 2)
        self.assertEqual(passed, total if solved else 0, run.stdout[-3000:])
        threads, popen, remote = map(int, report.read_text().split())
        key = f"{folder.name}/{Path(path).stem}"
        self.assertLessEqual(threads, THREADS.get(key, 0), f"{key}: threads")
        self.assertLessEqual(popen, PROCESSES.get(key, 0), f"{key}: subprocesses")
        self.assertEqual(remote, 0, f"{key}: remote connections")

    def check_all(self, blocked):
        with tempfile.TemporaryDirectory() as tmp:
            for lesson in lessons():
                with self.subTest(lesson=str(lesson.relative_to(ROOT))):
                    self.run_lesson(lesson, lesson.parent, tmp, blocked, solved=False)
                    head, mark, tail = lesson.read_text(encoding="utf-8").partition("# --- CHECKS")
                    self.assertTrue(mark, "no CHECKS divider")
                    copy = Path(tmp) / lesson.name
                    copy.write_text(f"{head}\n{solution(lesson)}\n\n{mark}{tail}", encoding="utf-8")
                    self.run_lesson(copy, lesson.parent, tmp, blocked, solved=True)

    def test_without_any_package(self):
        self.check_all(PACKAGES)

    @unittest.skipUnless(installed(), "no optional package installed: pip install " +
                         "anthropic fastapi httpx mcp numpy opentelemetry-sdk psycopg redis")
    def test_with_the_installed_packages(self):
        self.check_all([])

    def test_twelve_chapters_of_three_lessons(self):
        self.assertEqual([c.name[:2] for c in CHAPTERS], [str(n) for n in range(38, 50)])
        for chapter in CHAPTERS:
            self.assertEqual(len(learn.lessons(chapter)), 3, chapter.name)
            self.assertIn("Feeds:", (chapter / "README.md").read_text(encoding="utf-8"))


def numbers(found):
    return [int(c.name[:2]) for c in found]


def shown(command, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        command(*args)
    return out.getvalue()


class QuestOrder(unittest.TestCase):
    def test_side_quest_is_21_to_37_and_nothing_else(self):
        (_, main), (_, side) = learn.quests()
        self.assertEqual(numbers(side), list(range(21, 38)))
        self.assertEqual(numbers(main), sorted(set(numbers(learn.chapters())) - set(range(21, 38))))

    def test_listing_shows_21_to_37_only_under_side_quest(self):
        with mock.patch.object(subprocess, "Popen", side_effect=AssertionError("subprocess")):
            text = shown(learn.cmd_list_chapters)
        main, side = text.split(learn.SIDE_TITLE)
        listed = lambda part: [int(n) for n in re.findall(r"^  (\d\d)  ", part, re.M)]
        self.assertEqual(listed(side), list(range(21, 38)))
        self.assertFalse(set(listed(main)) & set(range(21, 38)))
        self.assertEqual(listed(main)[-13:], [20, *range(38, 50)])

    def test_next_goes_from_20_to_38_and_never_into_the_side_quest(self):
        visited = []

        def score(lesson):
            visited.append(int(lesson.parent.name[:2]))
            return (0, 1) if visited[-1] >= 38 else (1, 1)

        with mock.patch.object(learn, "score", score), \
                mock.patch.object(learn, "run_lesson") as run:
            learn.cmd_next()
        self.assertEqual(run.call_args.args[0].parent.name[:2], "38")
        self.assertFalse(set(visited) & set(range(21, 38)))

    def test_progress_scores_each_quest_and_runs_each_lesson_once(self):
        with mock.patch.object(learn, "score", return_value=(0, 1)) as score, \
                mock.patch.object(learn, "problem_progress"):
            text = shown(learn.cmd_progress)
        self.assertEqual(score.call_count, sum(len(learn.lessons(c)) for c in learn.chapters()))
        self.assertEqual(text.count("total:"), 2)


if __name__ == "__main__":
    unittest.main()
