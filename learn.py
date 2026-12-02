#!/usr/bin/env python3
"""
learn.py — the chapter runner for pylearn.

    python learn.py                 list all chapters
    python learn.py 03              list the lessons inside chapter 03
    python learn.py 03 2            run lesson 2 of chapter 03
    python learn.py 03 all          run every lesson in chapter 03
    python learn.py next            run the first lesson with unfinished exercises
    python learn.py progress        scoreboard across the whole course

This file is itself a lesson: it uses pathlib, argparse-free argv parsing,
subprocess, ast, and f-strings. Read it after Chapter 08 (modules) and again
after Chapter 14 (stdlib tour).
"""

from __future__ import annotations

import ast
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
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


# ------------------------------------------------------------- running ---

def run_lesson(lesson: Path, quiet: bool = False) -> str:
    """
    Run one lesson in a fresh interpreter so lessons can't leak state into
    each other. PYTHONPATH=ROOT makes `from toolkit import ...` work.
    Returns the captured output when quiet, else streams it live.
    """
    env = {**os.environ, "PYTHONPATH": str(ROOT)}
    if quiet:
        # stdin=DEVNULL: lessons that *would* call input() see a non-tty
        # and fall back to defaults instead of hanging the scoreboard.
        proc = subprocess.run([sys.executable, str(lesson)], env=env,
                              capture_output=True, text=True,
                              stdin=subprocess.DEVNULL)
        return proc.stdout + proc.stderr
    print(f"\n>>> {lesson.relative_to(ROOT)}  —  {lesson_title(lesson)}")
    subprocess.run([sys.executable, str(lesson)], env=env)
    return ""


SCORE_RE = re.compile(r"exercises: (\d+)/(\d+) passing")


def score(lesson: Path) -> tuple[int, int]:
    """(passed, total) for a lesson, by running it quietly and parsing."""
    out = run_lesson(lesson, quiet=True)
    m = SCORE_RE.search(out)
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


# ------------------------------------------------------------ commands ---

def cmd_list_chapters() -> None:
    print("pylearn — chapters  (run one with: python learn.py <nn>)\n")
    for ch in chapters():
        n = len(lessons(ch))
        print(f"  {ch.name[:2]}  {chapter_title(ch):<44} {n:>2} lessons")
    print("\nOther commands: next, progress")


def cmd_list_lessons(chapter: Path) -> None:
    print(f"{chapter.name} — {chapter_title(chapter)}")
    print(f"(run one with: python learn.py {chapter.name[:2]} <n>, or 'all')\n")
    for ls in lessons(chapter):
        print(f"  {ls.name[:2]}  {lesson_title(ls)}")
    readme = chapter / "README.md"
    if readme.exists():
        print(f"\nRead first: {readme.relative_to(ROOT)}")


def cmd_progress() -> None:
    print("pylearn — progress (this runs every lesson quietly; be patient)\n")
    grand_p = grand_t = 0
    for ch in chapters():
        p = t = 0
        for ls in lessons(ch):
            a, b = score(ls)
            p, t = p + a, t + b
        grand_p, grand_t = grand_p + p, grand_t + t
        bar = "#" * p + "." * (t - p)
        print(f"  {ch.name[:2]}  {chapter_title(ch):<40} {p:>3}/{t:<3} {bar}")
    print(f"\n  total: {grand_p}/{grand_t}")


def cmd_next() -> None:
    for ch in chapters():
        for ls in lessons(ch):
            p, t = score(ls)
            if p < t:
                run_lesson(ls)
                return
    print("Everything passes. Go build something!")


def main(argv: list[str]) -> None:
    if not argv:
        cmd_list_chapters()
    elif argv[0] == "progress":
        cmd_progress()
    elif argv[0] == "next":
        cmd_next()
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
