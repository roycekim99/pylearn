"""
The course's own tests. Run from the repo root:  python3.12 -m unittest -v

tests/problems.json lists which problem belongs in which chapter. The checks
here run the worked solutions against the same cases the learner runs.
"""
import contextlib
import io
import json
import os
import runpy
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import learn
import toolkit

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "tests" / "problems.json").read_text())
CHALLENGE = "37_challenge"
SUITE_BUDGET_SECONDS = float(os.environ.get("PYLEARN_SUITE_BUDGET", "60"))


def expected_problems():
    return [(chapter, slug, number)
            for chapter, found in MANIFEST.items() for slug, number in found.items()]


def results_for(tests, solve):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        results = learn.run_tests(tests, solve)
    return results, out.getvalue()


def no_subprocess(*args, **kwargs):
    raise AssertionError("a problem test run started a subprocess")


class Counts(unittest.TestCase):
    def test_75_required_and_75_challenge(self):
        required = sum(len(v) for c, v in MANIFEST.items() if c != CHALLENGE)
        self.assertEqual(required, 75)
        self.assertEqual(len(MANIFEST[CHALLENGE]), 75)

    def test_folders_match_the_manifest(self):
        for kind in ("problems", "solutions"):
            on_disk = {(p.parent.parent.name, p.stem) for p in ROOT.glob(f"*/{kind}/*.py")}
            wanted = {(c, s) for c, s, _ in expected_problems()}
            self.assertEqual(on_disk, wanted, kind)

    def test_each_problem_names_its_leetcode_number(self):
        for chapter, slug, number in expected_problems():
            title = learn.problem_title(ROOT / chapter / "problems" / f"{slug}.py")
            self.assertTrue(title.endswith(f"(LeetCode {number})"), f"{slug}: {title}")


class Solutions(unittest.TestCase):
    def test_every_solution_passes_and_every_stub_does_not(self):
        started = time.perf_counter()
        with mock.patch.object(subprocess, "Popen", no_subprocess), \
                mock.patch.object(os, "system", no_subprocess):
            for chapter, slug, _ in expected_problems():
                with self.subTest(problem=f"{chapter}/{slug}"):
                    problem = ROOT / chapter / "problems" / f"{slug}.py"
                    tests, stub = learn.load_problem(problem)
                    answer = runpy.run_path(str(learn.worked_solution(problem)))[stub.__name__]
                    results, output = results_for(tests, answer)
                    self.assertGreaterEqual(len(results), 5, "too few test cases")
                    self.assertEqual({s for _, s in results}, {"PASS"}, output)
                    self.assertEqual(len({n for n, _ in results}), len(results),
                                     "two tests share a name")
                    stub_results, output = results_for(tests, stub)
                    self.assertNotIn("PASS", {s for _, s in stub_results}, output)
        self.assertLess(time.perf_counter() - started, SUITE_BUDGET_SECONDS)


class TimeLimit(unittest.TestCase):
    def test_a_slow_answer_fails_and_says_why(self):
        def slow():
            while True:
                pass

        toolkit._results.clear()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            toolkit.check_fast("spin", slow, 1, limit=0.05)
        self.assertEqual(toolkit._results, [("spin", "FAIL")])
        self.assertIn("too slow", out.getvalue())


class Scoreboard(unittest.TestCase):
    def problem(self, body):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / "half_done.py"
        path.write_text('"""Half done.\n\nPattern: Stack\n"""\n'
                        "from toolkit import check, run_problem\n" + body)
        return path

    def test_unfinished_files_count_as_unsolved_within_the_limit(self):
        tail = "def tests(solve):\n    check('a', solve, None)\nrun_problem(tests, f)\n"
        bodies = {
            "loop": "def f():\n    while True:\n        pass\n" + tail,
            "loop at import": "while True:\n    pass\n",
            "exit": "def f():\n    raise SystemExit\n" + tail,
            "input": "def f():\n    input()\n" + tail,
            "syntax": "def f():\n    # todo\n" + tail,
        }
        with mock.patch.object(learn, "PROBLEM_SECONDS", 1.0, create=True):
            for name, body in bodies.items():
                with self.subTest(name):
                    path = self.problem(body)
                    started = time.perf_counter()
                    self.assertFalse(learn.solved(path))
                    self.assertLess(time.perf_counter() - started, 3.0)
                    self.assertEqual(learn.problem_pattern(path), "Stack")

    TAIL = "def tests(solve):\n    check('a', solve, 1)\nrun_problem(tests, f)\n"

    def test_a_sleeping_answer_is_stopped_by_the_clock_with_one_subprocess(self):
        path = self.problem("import time\ndef f():\n    time.sleep(30)\n" + self.TAIL)
        with mock.patch.object(learn, "PROBLEM_SECONDS", 2.0, create=True), \
                mock.patch.object(subprocess, "Popen", wraps=subprocess.Popen) as popen:
            started = time.perf_counter()
            self.assertFalse(learn.solved(path))
        self.assertLess(time.perf_counter() - started, 4.0)
        self.assertEqual(popen.call_count, 1)

    def test_a_solved_problem_counts_and_its_globals_stay_in_its_own_process(self):
        path = self.problem("import sys\nsys.setrecursionlimit(5000)\n"
                            "sys.modules['leaked_by_problem'] = sys\n"
                            "def f():\n    return 1\n" + self.TAIL)
        limit = sys.getrecursionlimit()
        self.addCleanup(sys.setrecursionlimit, limit)
        self.addCleanup(sys.modules.pop, "leaked_by_problem", None)
        self.assertTrue(learn.solved(path))
        self.assertEqual(sys.getrecursionlimit(), limit)
        self.assertNotIn("leaked_by_problem", sys.modules)


class Next(unittest.TestCase):
    def test_a_sleeping_lesson_is_unfinished_after_one_subprocess(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        lesson = Path(folder.name) / "01_sleeps.py"
        lesson.write_text("import time\ntime.sleep(30)\n"
                          "print('exercises: 1/1 passing')\n")
        with mock.patch.object(learn, "LESSON_SECONDS", 1.0), \
                mock.patch.object(subprocess, "Popen", wraps=subprocess.Popen) as popen:
            started = time.perf_counter()
            self.assertEqual(learn.score(lesson), (0, 1))
        self.assertLess(time.perf_counter() - started, 3.0)
        self.assertEqual(popen.call_count, 1)

    def test_next_stops_at_a_lesson_that_crashes_before_its_scoreboard(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        (root / "00_start").mkdir()
        broken = root / "00_start" / "01_broken.py"
        broken.write_text("def oops(:\n")
        (root / "00_start" / "02_next.py").write_text(
            "print('exercises: 0/1 passing')\n")
        real, shown = learn.run_lesson, []

        def run_lesson(lesson, quiet=False):
            if quiet:
                return real(lesson, quiet=True)
            shown.append(lesson.name)
            return ""

        with mock.patch.object(learn, "ROOT", root), \
                mock.patch.object(learn, "run_lesson", run_lesson):
            learn.cmd_next()
        self.assertEqual(shown, [broken.name])


if __name__ == "__main__":
    unittest.main()
