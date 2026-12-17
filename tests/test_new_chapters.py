"""Metrics gate for chapters 10, 16 and 19. Plain Python, no dependencies.

Run from the course folder:  python3 tests/test_new_chapters.py   (3.12+)
Add --measure 20 to print p50/p95 times from 20 runs of every lesson.

Each lesson runs twice: as shipped (every exercise TODO) and with the code
from _solutions.md placed above the CHECKS line (every exercise passing).

Budgets per lesson run (counts are stable, time is noisy, so time is loose):
  - exit 0, ends with the scoreboard box, under the seconds in BUDGET
  - threads started, processes started and subprocesses started stay at or
    under the numbers in BUDGET; never more than 2 worker processes alive
  - the chapter 16 README table states the same thread and process numbers
"""
import re
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = ["10_iterators_and_generators", "16_concurrency", "19_idioms_and_hacks"]
MAX_ALIVE = 2

# lesson -> (max seconds, threads, processes, subprocesses); unlisted: DEFAULT
DEFAULT = (2.0, 0, 0, 0)
BUDGET = {
    "16_concurrency/01_threads_and_locks": (3.0, 30, 0, 0),
    "16_concurrency/02_queues_and_pools": (3.0, 30, 0, 0),
    "16_concurrency/03_the_gil": (10.0, 20, 0, 0),
    "16_concurrency/04_processes": (10.0, 16, 12, 0),
    "16_concurrency/05_asyncio": (3.0, 6, 0, 0),
    "16_concurrency/06_choosing": (3.0, 30, 0, 0),
    "19_idioms_and_hacks/05_debugging_shortcuts": (4.0, 0, 0, 4),
}

# Runs a lesson in-process and counts what it starts.
WRAPPER = """
import multiprocessing, runpy, subprocess, sys, threading
from multiprocessing.process import BaseProcess
n = {"threads": 0, "processes": 0, "popen": 0, "alive": 0}
def counted(cls, method, key):
    orig = getattr(cls, method)
    def wrapper(self, *a, **k):
        n[key] += 1
        result = orig(self, *a, **k)
        if key == "processes":
            n["alive"] = max(n["alive"], len(multiprocessing.active_children()))
        return result
    setattr(cls, method, wrapper)
counted(threading.Thread, "start", "threads")
counted(BaseProcess, "start", "processes")
counted(subprocess.Popen, "__init__", "popen")
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
print("COUNTS", n["threads"], n["processes"], n["popen"], n["alive"], file=sys.stderr)
"""


def lessons():
    return [p for c in CHAPTERS for p in sorted((ROOT / c).glob("[0-9][0-9]_*.py"))]


def solutions(lesson):
    text = (lesson.parent / "_solutions.md").read_text(encoding="utf-8")
    for part in text.split("\n## ")[1:]:
        if part.startswith(lesson.name):
            return re.search(r"```python\n(.*?)```", part, re.S).group(1)
    raise AssertionError(f"no solutions for {lesson.name}")


def run(path):
    env = {"PYTHONPATH": str(ROOT), "PATH": "/usr/bin:/bin", "PYTHONIOENCODING": "utf-8"}
    if sys.platform == "win32":
        import os
        env = {**os.environ, **env, "PATH": os.environ["PATH"]}
    t0 = time.perf_counter()
    r = subprocess.run([sys.executable, "-c", WRAPPER, str(path)], cwd=ROOT, env=env,
                       capture_output=True, text=True, encoding="utf-8",
                       stdin=subprocess.DEVNULL, timeout=60)
    return r, time.perf_counter() - t0


def check_run(label, path, key, solved):
    r, secs = run(path)
    assert r.returncode == 0, f"{label}: {r.stderr[-2000:]}"
    box = re.search(r"exercises: (\d+)/(\d+) passing\n(?:  all done.*\n)?-+\s*$", r.stdout)
    assert box, f"{label}: does not end with the scoreboard\n{r.stdout[-1500:]}"
    passed, total = map(int, box.groups())
    assert passed == (total if solved else 0), f"{label}: {passed}/{total}\n{r.stdout[-2500:]}\n{r.stderr[-1500:]}"
    threads, procs, popen, alive = map(int, re.search(r"COUNTS (\d+) (\d+) (\d+) (\d+)", r.stderr).groups())
    max_s, max_t, max_p, max_sub = BUDGET.get(key, DEFAULT)
    print(f"{label:<62} {secs:5.2f}s/{max_s:<4} threads {threads:>2}/{max_t:<2} "
          f"processes {procs}/{max_p} subprocesses {popen}/{max_sub} ex {passed}/{total}")
    assert secs < max_s, f"{label}: {secs:.2f}s over {max_s}s"
    assert threads <= max_t and procs <= max_p and popen <= max_sub, f"{label}: over count budget"
    assert alive <= MAX_ALIVE, f"{label}: {alive} processes alive at once"


def key_of(lesson):
    return f"{lesson.parent.name}/{lesson.stem}"


def test_lessons_as_shipped():
    for lesson in lessons():
        check_run(key_of(lesson), lesson, key_of(lesson), solved=False)


def test_solutions_pass():
    with tempfile.TemporaryDirectory() as tmp:
        for lesson in lessons():
            head, mark, tail = lesson.read_text(encoding="utf-8").partition("# --- CHECKS")
            assert mark, f"{lesson.name}: no CHECKS divider"
            copy = Path(tmp) / lesson.name
            copy.write_text(f"{head}\n{solutions(lesson)}\n\n{mark}{tail}", encoding="utf-8")
            check_run(key_of(lesson) + " (solved)", copy, key_of(lesson), solved=True)


def test_readme_states_the_budget():
    text = (ROOT / "16_concurrency" / "README.md").read_text(encoding="utf-8")
    stated = {n: (int(t), int(p)) for n, t, p in re.findall(r"^\| (\d\d) \| (\d+) \| (\d+) \|", text, re.M)}
    want = {k.split("/")[1][:2]: v[1:3] for k, v in BUDGET.items() if k.startswith("16_")}
    assert stated == want, f"README says {stated}, budget says {want}"


def measure(runs):
    print("| lesson | p50 s | p95 s | budget s |\n|---|---|---|---|")
    for lesson in lessons():
        times = [run(lesson)[1] for _ in range(runs)]
        p95 = statistics.quantiles(times, n=20, method="inclusive")[-1]
        print(f"| {key_of(lesson)} | {statistics.median(times):.2f} | {p95:.2f} "
              f"| {BUDGET.get(key_of(lesson), DEFAULT)[0]} |")


if __name__ == "__main__":
    if "--measure" in sys.argv:
        measure(int(sys.argv[sys.argv.index("--measure") + 1]))
    else:
        for fn in (test_lessons_as_shipped, test_solutions_pass, test_readme_states_the_budget):
            fn()
            print("ok", fn.__name__)
