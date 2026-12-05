"""
Check your setup (run me right after SETUP.md)

This lesson checks that your computer is ready for the course: Python is new
enough, you are inside a virtual environment, and the course files are where
the lessons expect them. Do SETUP.md first. If a check below says to fix
something, the "It did not work" part of SETUP.md has the steps.
"""

import sys
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Which Python is running this?
# ===========================================================================
section("1. Which Python is running this?")

# The course needs Python 3.12 or newer, because some lessons use syntax that
# older versions do not know. `sys.version_info` holds the version as numbers.
demo("sys.version_info[:3]")
demo("sys.version_info >= (3, 12)")

# `sys.executable` is the program that is running this file. If you made a
# virtual environment, the path should point inside it (look for `.venv`).
demo("sys.executable")

# ===========================================================================
# 2. Are you inside a virtual environment?
# ===========================================================================
section("2. Are you inside a virtual environment?")

# A virtual environment is a private copy of Python for one project, so what
# you install for the course cannot break anything else on your computer.
# Python tells you about it with two paths: `sys.prefix` is where the Python
# you are using lives, and `sys.base_prefix` is where the original lives.
# Inside a virtual environment they are different.
demo("sys.prefix")
demo("sys.base_prefix")
inside_venv = sys.prefix != sys.base_prefix
demo("inside_venv")

if inside_venv:
    note("Good: you are inside a virtual environment.")
else:
    note("You are NOT inside a virtual environment. The course still runs,",
         "but SETUP.md step 5 shows how to make and turn on one.")

# ===========================================================================
# 3. Can the lessons find the course files?
# ===========================================================================
section("3. Can the lessons find the course files?")

# `Path(__file__)` is this file. Its parent is `00_start_here`, and the
# parent of that is the course folder, which should hold `learn.py` and
# `toolkit.py` next to the chapter folders.
course_folder = Path(__file__).resolve().parent.parent
demo("course_folder.name")
demo("(course_folder / 'learn.py').exists()")
demo("(course_folder / 'toolkit.py').exists()")
demo("len(list(course_folder.glob('[0-9][0-9]_*')))")

note("The last number is how many chapter folders were found.",
     "If it is 0, you are in the wrong folder: see SETUP.md, 'It did not work'.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_new_enough(version: tuple) -> bool:
    """Return True if the (major, minor, ...) tuple is 3.12 or newer.

    ex_new_enough((3, 13, 1)) -> True
    ex_new_enough((3, 11, 9)) -> False
    """
    todo()


def ex_in_venv(prefix: str, base_prefix: str) -> bool:
    """Return True if the two paths differ, which means a virtual environment.

    ex_in_venv("/home/me/course/.venv", "/usr") -> True
    """
    todo()


def ex_lesson_files(names: list) -> list:
    """Return only the lesson file names, sorted. A lesson file name starts
    with two digits and an underscore and ends with .py.

    ex_lesson_files(["README.md", "02_b.py", "01_a.py"]) -> ["01_a.py", "02_b.py"]
    Hint: str.startswith, str.endswith, str.isdigit.
    """
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("new_enough yes", ex_new_enough, True, (3, 13, 1))
check("new_enough no", ex_new_enough, False, (3, 11, 9))
check("new_enough edge", ex_new_enough, True, (3, 12, 0))
check("in_venv yes", ex_in_venv, True, "/home/me/course/.venv", "/usr")
check("in_venv no", ex_in_venv, False, "/usr", "/usr")
check("lesson_files", ex_lesson_files, ["01_a.py", "02_b.py"], ["README.md", "02_b.py", "01_a.py"])
check("lesson_files none", ex_lesson_files, [], ["_solutions.md", "toolkit.py"])

summary()
