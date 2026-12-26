#!/usr/bin/env python3
"""
learn.py — the chapter runner for pylearn.

    python learn.py                 list all chapters
    python learn.py 03              list the lessons inside chapter 03
    python learn.py 03 2            run lesson 2 of chapter 03
    python learn.py 03 all          run every lesson in chapter 03
    python learn.py next            run the first lesson with unfinished exercises
    python learn.py progress        scoreboard across the whole course

The main quest is chapters 00-20, then 38-49. Chapters 21-37 are an optional
side quest: interview practice that `next` never sends you into.

Interview problems:

    python learn.py problems            list every problem and whether you solved it
    python learn.py problems 03         list the problems in chapter 03
    python learn.py test 03 two_sum     run your tests for one problem
    python learn.py solution 03 two_sum print the worked solution (spoiler)

This file is itself a lesson: it uses pathlib, argparse-free argv parsing,
subprocess, ast, and f-strings. Read it after Chapter 08 (modules) and again
after Chapter 14 (stdlib tour).
"""

from __future__ import annotations

import ast
import contextlib
import io
import os
import re
import runpy
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MIN_PYTHON = (3, 12)


def ensure_supported_python() -> None:
    """
    The lessons use 3.12+ syntax. If learn.py was started with an older
    interpreter (a common pyenv/system default), re-launch under the newest
    python3.1x found on PATH; otherwise stop with a clear message instead of
    letting lessons die with confusing SyntaxErrors.
    """
    if sys.version_info >= MIN_PYTHON:
        return
    import shutil
    if not os.environ.get("PYLEARN_NO_REEXEC"):
        for name in ("python3.14", "python3.13", "python3.12"):
            exe = shutil.which(name)
            if exe:
                os.execve(exe, [exe, *sys.argv], {**os.environ, "PYLEARN_NO_REEXEC": "1"})
    want = ".".join(map(str, MIN_PYTHON))
    have = ".".join(map(str, sys.version_info[:3]))
    sys.exit(f"pylearn needs Python {want}+ but this is {have} ({sys.executable}).\n"
             f"Install a newer Python (e.g. `brew install python@3.13`) and run "
             f"`python3.13 learn.py` instead of `python3 learn.py`.")


ensure_supported_python()

# toolkit echoes a lesson's source as it runs; the runner is not a lesson.
_echo_setting = os.environ.get("PYLEARN_ECHO")
os.environ["PYLEARN_ECHO"] = "0"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import toolkit  # noqa: E402

if _echo_setting is None:
    del os.environ["PYLEARN_ECHO"]
else:
    os.environ["PYLEARN_ECHO"] = _echo_setting

CHAPTER_RE = re.compile(r"^(\d{2})_")          # folders like 03_collections
LESSON_RE = re.compile(r"^(\d{2})_.*\.py$")    # files   like 02_dicts.py


# ------------------------------------------------------------ discovery ---

def chapters() -> list[Path]:
    """Every folder in ROOT whose name starts with two digits + underscore."""
    return sorted(p for p in ROOT.iterdir() if p.is_dir() and CHAPTER_RE.match(p.name))


def lessons(chapter: Path) -> list[Path]:
    return sorted(p for p in chapter.iterdir() if LESSON_RE.match(p.name))


def chapter_title(chapter: Path) -> str:
    """First markdown heading of the chapter's README, or the folder name."""
    readme = chapter / "README.md"
    if readme.exists():
        for line in readme.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    return chapter.name


def lesson_title(lesson: Path) -> str:
    """First line of the module docstring — found WITHOUT executing the file."""
    try:
        tree = ast.parse(lesson.read_text(encoding="utf-8"))
        doc = ast.get_docstring(tree) or ""
        return doc.strip().splitlines()[0] if doc.strip() else lesson.stem
    except SyntaxError:
        return f"{lesson.stem}  (syntax error — open it and fix!)"


def find_chapter(number: str) -> Path:
    for ch in chapters():
        if ch.name.startswith(number.zfill(2) + "_"):
            return ch
    sys.exit(f"no chapter {number!r}. Run `python learn.py` to list them.")


def find_lesson(chapter: Path, number: str) -> Path:
    for ls in lessons(chapter):
        if ls.name.startswith(number.zfill(2) + "_"):
            return ls
    sys.exit(f"no lesson {number!r} in {chapter.name}. Run `python learn.py {chapter.name[:2]}`.")


# Interview practice. The folders keep their numbers; only the order differs.
SIDE_QUEST = range(21, 38)
SIDE_TITLE = "Side quest (optional): interview practice, chapters 21-37"


def is_side_quest(chapter: Path) -> bool:
    return int(chapter.name[:2]) in SIDE_QUEST


def quests() -> list[tuple[str, list[Path]]]:
    """[(heading, chapters)] in the order to show them: main quest first."""
    found = chapters()
    return [("Main quest", [c for c in found if not is_side_quest(c)]),
            (SIDE_TITLE, [c for c in found if is_side_quest(c)])]


# ------------------------------------------------------------- running ---

LESSON_SECONDS = 30.0          # quiet runs only; running a lesson yourself has no limit


def run_lesson(lesson: Path, quiet: bool = False) -> str:
    """
    Run one lesson in a fresh interpreter so lessons can't leak state into
    each other. PYTHONPATH=ROOT makes `from toolkit import ...` work.
    Returns the captured output when quiet, else streams it live. A quiet run
    that outlasts LESSON_SECONDS is stopped and returns nothing.
    """
    env = {**os.environ, "PYTHONPATH": str(ROOT)}
    if quiet:
        # stdin=DEVNULL: lessons that *would* call input() see a non-tty
        # and fall back to defaults instead of hanging the scoreboard.
        try:
            proc = subprocess.run([sys.executable, str(lesson)], env=env,
                                  capture_output=True, text=True,
                                  stdin=subprocess.DEVNULL, timeout=LESSON_SECONDS)
        except subprocess.TimeoutExpired:
            return ""
        return proc.stdout + proc.stderr
    print(f"\n>>> {lesson.relative_to(ROOT)}  —  {lesson_title(lesson)}")
    subprocess.run([sys.executable, str(lesson)], env=env)
    return ""


SCORE_RE = re.compile(r"exercises: (\d+)/(\d+) passing")


def score(lesson: Path) -> tuple[int, int]:
    """
    (passed, total) for a lesson, by running it quietly and parsing. A lesson
    that dies or times out before its scoreboard counts as one unfinished exercise.
    """
    out = run_lesson(lesson, quiet=True)
    m = SCORE_RE.search(out)
    return (int(m.group(1)), int(m.group(2))) if m else (0, 1)


# ------------------------------------------------------------ problems ---
#
# The scoreboard runs each problem in its own interpreter, so one that sleeps,
# loops or patches something global cannot hold up or change the others.

CHALLENGE = "challenge"        # the chapter folder suffix for the optional 75
PROBLEM_SECONDS = 10.0         # scoreboard only; a stuck problem counts as unsolved
SOLVED_EXIT = 10               # not 0, so an early exit(0) does not count


def problems(chapter: Path) -> list[Path]:
    return sorted((chapter / "problems").glob("*.py"))


def find_problem(chapter: Path, name: str) -> Path:
    path = chapter / "problems" / f"{name}.py"
    if not path.is_file():
        sys.exit(f"no problem {name!r} in {chapter.name}. "
                 f"Run `python learn.py problems {chapter.name[:2]}`.")
    return path


def load_problem(problem: Path) -> tuple:
    """(tests, your_solution) from a problem file, without running the tests."""
    toolkit._problem = None
    runpy.run_path(str(problem), run_name="pylearn_problem")
    if toolkit._problem is None:
        raise RuntimeError(f"{problem} does not call run_problem()")
    return toolkit._problem


def worked_solution(problem: Path) -> Path:
    return problem.parent.parent / "solutions" / problem.name


def run_tests(tests, solve) -> list[tuple[str, str]]:
    """[(test name, PASS/FAIL/TODO/ERROR), ...], printing as check() does."""
    toolkit._results.clear()
    tests(solve)
    return list(toolkit._results)


def passes(problem: Path) -> bool:
    """The child's half of solved(): run the tests here, quietly."""
    quiet = io.StringIO()
    try:
        with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
            results = run_tests(*load_problem(problem))
    except (Exception, SystemExit):  # unfinished work is not solved
        return False
    return bool(results) and all(status == "PASS" for _, status in results)


def solved(problem: Path) -> bool:
    """Run passes() in a fresh interpreter, with a wall-clock limit."""
    try:
        proc = subprocess.run([sys.executable, str(ROOT / "learn.py"), "_solved", str(problem)],
                              stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL, timeout=PROBLEM_SECONDS)
    except subprocess.TimeoutExpired:
        return False
    return proc.returncode == SOLVED_EXIT


def solved_all(found: list[Path]) -> list[bool]:
    """solved() for each problem, a few at a time. Threads only wait here."""
    # half the cores, so check_fast() in one child is not slowed by the others
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        return list(pool.map(solved, found))


def problem_title(problem: Path) -> str:
    return lesson_title(problem)


def problem_pattern(problem: Path) -> str:
    """Read from the raw text, so a half-edited file keeps its group."""
    found = re.search(r"^Pattern: (.*)$", problem.read_text(encoding="utf-8"), re.M)
    return found.group(1) if found else ""


def cmd_problems(wanted: list[Path]) -> None:
    for ch in wanted:
        found = problems(ch)
        if not found:
            continue
        print(f"\n{ch.name[:2]}  {chapter_title(ch)}")
        group = None
        found = sorted(found, key=lambda p: (problem_pattern(p), p.name))
        for pr, done in zip(found, solved_all(found)):
            if ch.name.endswith(CHALLENGE) and problem_pattern(pr) != group:
                group = problem_pattern(pr)
                print(f"\n  {group}")
            mark = "x" if done else " "
            print(f"  [{mark}] {pr.stem:<48} {problem_title(pr)}")
    print("\nRun one: python learn.py test <nn> <name>")


def cmd_test_problem(problem: Path) -> None:
    print(f"\n>>> {problem.relative_to(ROOT)}  -  {problem_title(problem)}")
    try:
        results = run_tests(*load_problem(problem))
    except SyntaxError as exc:
        sys.exit(f"syntax error in your file, line {exc.lineno}: {exc.msg}")
    toolkit.summary()
    if any(status != "PASS" for _, status in results):
        sys.exit(1)


def cmd_solution(problem: Path) -> None:
    print(worked_solution(problem).read_text(encoding="utf-8"))


def problem_progress() -> None:
    totals = {"required (Blind 75)": [0, 0], "challenge (rest of NeetCode 150)": [0, 0]}
    rows = []
    for ch in chapters():
        found = problems(ch)
        if not found:
            continue
        done = sum(solved_all(found))
        key = list(totals)[ch.name.endswith(CHALLENGE)]
        totals[key][0] += done
        totals[key][1] += len(found)
        bar = "#" * done + "." * (len(found) - done)
        rows.append(f"  {ch.name[:2]}  {chapter_title(ch):<40} {done:>3}/{len(found):<3} {bar}")
    print("\nproblems (all optional, part of the side quest)")
    print("\n".join(rows))
    print()
    for label, (done, total) in totals.items():
        print(f"  {label}: {done}/{total} solved")


# ------------------------------------------------------------ commands ---

def cmd_list_chapters() -> None:
    print("pylearn — chapters  (run one with: python learn.py <nn>)")
    for heading, found in quests():
        print(f"\n{heading}")
        for ch in found:
            n = len(lessons(ch))
            count = len(problems(ch))
            extra = f"  {count:>2} problems" if count else ""
            print(f"  {ch.name[:2]}  {chapter_title(ch):<44} {n:>2} lessons{extra}")
    print("\nOther commands: next, progress, problems, test <nn> <name>, solution <nn> <name>")


def cmd_list_lessons(chapter: Path) -> None:
    print(f"{chapter.name} — {chapter_title(chapter)}")
    print(f"(run one with: python learn.py {chapter.name[:2]} <n>, or 'all')\n")
    for ls in lessons(chapter):
        print(f"  {ls.name[:2]}  {lesson_title(ls)}")
    if problems(chapter):
        print("\nProblems (python learn.py test " + chapter.name[:2] + " <name>):")
        for pr in problems(chapter):
            print(f"  {pr.stem:<48} {problem_title(pr)}")
    readme = chapter / "README.md"
    if readme.exists():
        print(f"\nRead first: {readme.relative_to(ROOT)}")


def cmd_progress() -> None:
    print("pylearn — progress (this runs every lesson quietly; be patient)\n")
    for heading, found in quests():
        print(f"\n{heading}")
        grand_p = grand_t = 0
        for ch in found:
            p = t = 0
            for ls in lessons(ch):
                a, b = score(ls)
                p, t = p + a, t + b
            grand_p, grand_t = grand_p + p, grand_t + t
            if not t and not lessons(ch):
                continue
            bar = "#" * p + "." * (t - p)
            print(f"  {ch.name[:2]}  {chapter_title(ch):<40} {p:>3}/{t:<3} {bar}")
        print(f"\n  total: {grand_p}/{grand_t}")
    problem_progress()


def cmd_next() -> None:
    for ch in quests()[0][1]:             # main quest only
        for ls in lessons(ch):
            p, t = score(ls)
            if p < t:
                run_lesson(ls)
                return
    print("Main quest complete. Go build something!")
    print("For interview practice, the side quest starts at: python learn.py 21")


def main(argv: list[str]) -> None:
    if not argv:
        cmd_list_chapters()
    elif argv[0] == "_solved":           # used by solved(), not by people
        sys.exit(SOLVED_EXIT if passes(Path(argv[1])) else 1)
    elif argv[0] == "progress":
        cmd_progress()
    elif argv[0] == "next":
        cmd_next()
    elif argv[0] == "problems":
        cmd_problems([find_chapter(argv[1])] if len(argv) > 1 else chapters())
    elif argv[0] in ("test", "solution") and len(argv) == 3:
        problem = find_problem(find_chapter(argv[1]), argv[2])
        (cmd_test_problem if argv[0] == "test" else cmd_solution)(problem)
    elif argv[0].isdigit():
        chapter = find_chapter(argv[0])
        if len(argv) == 1:
            cmd_list_lessons(chapter)
        elif argv[1] == "all":
            for ls in lessons(chapter):
                run_lesson(ls)
        else:
            run_lesson(find_lesson(chapter, argv[1]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
