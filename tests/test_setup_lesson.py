"""Metrics gate for the setup lesson. Plain Python, no dependencies.

Run from the course folder:  python3 tests/test_setup_lesson.py   (3.12+)

Budgets (counts are stable, time is noisy, so time gets a loose budget):
  - setup lesson: exit 0, under 2 seconds, 0 subprocesses started by the lesson
  - `learn.py` chapter list: 38 chapters, lesson total = BASE + 1 + 16 + 16
  - `learn.py progress`: exercise total = BASE + 7 (setup lesson) + 102 (10, 16, 19)
    + 117 (the pattern chapters 21 to 36; chapter 37 is problems only)
"""
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSON = ROOT / "00_start_here" / "01_check_your_setup.py"

BASE_CHAPTERS, BASE_LESSONS, BASE_EXERCISES = 18, 88, 725   # before the setup lesson
ADDED_LESSONS, ADDED_EXERCISES = 1, 7
NEW_CHAPTERS, NEW_LESSONS, NEW_EXERCISES = 3, 16, 102  # chapters 10, 16 and 19
PATTERN_CHAPTERS, PATTERN_LESSONS, PATTERN_EXERCISES = 17, 16, 117  # 21 to 37
CHAPTERS = BASE_CHAPTERS + NEW_CHAPTERS + PATTERN_CHAPTERS
MAX_SECONDS, MAX_SUBPROCESSES = 2.0, 0

# Runs the lesson in-process with subprocess.Popen counted (run, call and
# check_output all go through Popen, so this sees every one).
WRAPPER = """
import runpy, subprocess, sys
n = 0
orig = subprocess.Popen.__init__
def counting(self, *a, **k):
    global n
    n += 1
    orig(self, *a, **k)
subprocess.Popen.__init__ = counting
runpy.run_path(sys.argv[1], run_name="__main__")
print("POPEN_COUNT", n, file=sys.stderr)
"""


def run(args, **kw):
    env = {"PYTHONPATH": str(ROOT), "PATH": "/usr/bin:/bin"}
    return subprocess.run(args, cwd=ROOT, env=env, capture_output=True,
                          text=True, stdin=subprocess.DEVNULL, **kw)


def test_lesson_budget():
    t0 = time.perf_counter()
    r = run([sys.executable, "-c", WRAPPER, str(LESSON)])
    secs = time.perf_counter() - t0
    assert r.returncode == 0, r.stderr
    assert "exercises: 0/7 passing" in r.stdout, "scoreboard box missing"
    count = int(re.search(r"POPEN_COUNT (\d+)", r.stderr).group(1))
    print(f"setup lesson: {secs:.2f}s (budget {MAX_SECONDS}s), subprocesses {count} (budget {MAX_SUBPROCESSES})")
    assert secs < MAX_SECONDS, f"{secs:.2f}s over budget"
    assert count <= MAX_SUBPROCESSES, f"{count} subprocesses started"


def test_course_listing():
    out = run([sys.executable, "learn.py"]).stdout
    rows = re.findall(r"^\s+\d\d\s+.*?(\d+) lessons(?:\s+\d+ problems)?$", out, re.M)
    print(f"learn.py: {len(rows)} chapters, {sum(map(int, rows))} lessons "
          f"(was {BASE_CHAPTERS}, {BASE_LESSONS})")
    assert len(rows) == CHAPTERS
    assert sum(map(int, rows)) == BASE_LESSONS + ADDED_LESSONS + NEW_LESSONS + PATTERN_LESSONS


def test_progress_lists_everything():
    out = run([sys.executable, "learn.py", "progress"]).stdout
    total = int(re.search(r"total: \d+/(\d+)", out).group(1))
    chapters = len(re.findall(r"^\s+\d\d\s", out.split("\nproblems\n")[0], re.M))
    print(f"learn.py progress: {chapters} chapters, {total} exercises "
          f"(was {BASE_CHAPTERS}, {BASE_EXERCISES})")
    assert chapters == CHAPTERS - 1  # no scoreboard row without lessons
    assert total == BASE_EXERCISES + ADDED_EXERCISES + NEW_EXERCISES + PATTERN_EXERCISES


if __name__ == "__main__":
    for fn in (test_lesson_budget, test_course_listing, test_progress_lists_everything):
        fn()
        print("ok", fn.__name__)
