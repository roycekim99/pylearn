"""
How this course works

This lesson explains the mechanics: the runner, the toolkit helpers, and the
exercise scoreboard. Read the file, then run it with

    python3 learn.py 00 2

and match every printed line back to the code that produced it.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ---------------------------------------------------------------------------
# A lesson is a plain Python script. Python executes it top to bottom. There
# is no magic: every `print` you see below runs in the order written.
# ---------------------------------------------------------------------------

section("1. Output helpers")

# `print` is Python's built-in way to write text to the screen.
print("plain print() looks like this")

# `note()` comes from toolkit.py. It just prints with an indent and a bar so
# explanations stand apart from results when you scan the output.
note("note() is for one-line explanations that should appear in the output.")

# `demo()` takes a Python expression AS A STRING, evaluates it, and prints
# both the expression and its value. This is the workhorse of the course.
demo("2 + 2")
demo("'py' * 3")
demo("len('lab')")

# demo() can see variables you define in the lesson:
hosts = ["storage-01", "gateway-01", "app-01"]
demo("hosts[0]")
demo("hosts[-1]")                    # negative index counts from the end

# Look at the output just above: before `hosts[0] -> 'storage-01'` you saw a line
#     > hosts = ["storage-01", "gateway-01", "app-01"]
# Lines starting with `>` are NOT printed by the lesson. The toolkit echoes
# the lesson's own statements as they are reached, so you can always see which
# statement produced which result without flipping back to the source.
# (Set PYLEARN_ECHO=0 to turn that off once you no longer need it.)
hosts.append("build-01")
demo("hosts")
note("The `> hosts.append(\"build-01\")` line above is why hosts grew. Statements",
     "are echoed; expressions in demo() show their value after an arrow.")

# demo() also catches errors and shows them instead of crashing:
demo("hosts[99]")
note("That IndexError was caught by demo() so the lesson keeps going.")

# ===========================================================================
# 2. Read, run, break, fix
# ===========================================================================
section("2. Read, run, break, fix")

note("The loop you should repeat for every lesson:",
     "  1. read the .py file in your editor (comments are the textbook)",
     "  2. run it and map output lines back to source lines",
     "  3. change something, re-run, see what happens",
     "  4. solve the EXERCISES at the bottom until the scoreboard is green")

# ===========================================================================
# 3. Running things
# ===========================================================================
section("3. Running things")

note("python3 learn.py            -> list chapters",
     "python3 learn.py 03         -> list lessons in chapter 03",
     "python3 learn.py 03 2       -> run lesson 2 of chapter 03",
     "python3 learn.py next       -> first lesson with unsolved exercises",
     "python3 learn.py progress   -> whole-course scoreboard",
     "PYTHONPATH=. python3 03_collections/02_dicts.py  -> run a file directly")

# ===========================================================================
# 4. The REPL is your friend
# ===========================================================================
section("4. The REPL is your friend")

note("Type `python3` in a terminal to get an interactive prompt (the REPL).",
     "Paste any line from any lesson into it. Use these three constantly:",
     "  type(x)   what kind of thing is x?",
     "  dir(x)    what can x do? (its attributes and methods)",
     "  help(x)   read the docs for x right there",
     "Exit with Ctrl-D (or exit()).")

# ---------------------------------------------------------------------------
# EXERCISES. Every lesson ends like this. Each exercise is a function whose
# body is `todo()`. Replace `todo()` with real code. Re-run. Watch the
# scoreboard flip from TODO to PASS (or FAIL, with expected vs got shown).
# ---------------------------------------------------------------------------

exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_greeting() -> str:
    """Return exactly the string 'hello, pylearn'."""
    todo()


def ex_double(n: int) -> int:
    """Return n multiplied by two. ex_double(21) -> 42."""
    todo()


def ex_last_host(hosts: list) -> str:
    """Return the LAST element of the list. Hint: negative indexes."""
    todo()


# check(name, function, expected_value, *arguments_to_pass)

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("greeting", ex_greeting, "hello, pylearn")
check("double", ex_double, 42, 21)
check("double zero", ex_double, 0, 0)
check("last_host", ex_last_host, "app-01", ["storage-01", "gateway-01", "app-01"])

summary()
