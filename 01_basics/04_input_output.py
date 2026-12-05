"""
Input and output: print() options and reading input safely

print() has more knobs than most people know, and input() has one big trap:
it always returns a string. You'll also meet sys.stdin/sys.stderr, which is
how real tools talk to the terminal and to other programs.
"""

import sys
from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. print() keyword arguments
# ===========================================================================
section("1. print() keyword arguments")

print("a", "b", "c")                  # default sep=' ', end='\n'
print("a", "b", "c", sep=", ")        # sep goes BETWEEN items
print("a", "b", "c", sep="")          # no separator
print("no newline here...", end=" ")  # end replaces the trailing newline
print("same line")
print("col1", "col2", sep="\t")       # tabs make rough columns
print(*["storage-01", "gateway-01", "app-01"], sep=" | ")   # * unpacks a list into args
print(1, 2.5, None, True, [1, 2])     # print calls str() on anything

# ===========================================================================
# 2. Where output goes: stdout vs stderr
# ===========================================================================
section("2. Where output goes: stdout vs stderr")

# Every process has two output streams. Normal results go to stdout; messages
# for the human (warnings, progress, errors) go to stderr. When someone pipes
# your script's output into another tool, only stdout is captured.
print("this is a normal result line")                     # -> stdout
print("warning: this goes to stderr", file=sys.stderr)    # -> stderr
note("Try: PYTHONPATH=. python3 01_basics/04_input_output.py 2>/dev/null",
     "The stderr line disappears; stdout stays.")

# Output is buffered. flush=True forces it out now (progress bars, logs):
print("flushed immediately", flush=True)

# ===========================================================================
# 3. input() returns a STRING, always
# ===========================================================================
section("3. input() returns a STRING, always")

# input(prompt) waits for the user to type a line and press Enter. The
# learner-killer: it returns str, so '5' + '5' == '55'.
#
# This lesson may be run by the course runner with no terminal attached, so
# we only call input() when a real human is on the other end.
if sys.stdin.isatty():
    raw = input("Type a number (or just press Enter): ")
else:
    raw = ""                          # non-interactive: pretend they pressed Enter
    note("(no terminal attached -> skipping the real input() call)")

raw = raw.strip() or "21"             # empty -> default. `or` picks the first truthy value
demo("raw")
demo("type(raw)")
demo("raw + raw")                     # string concatenation, NOT addition
number = int(raw)                     # convert explicitly
demo("number + number")
note("Always validate: int('abc') raises ValueError. Chapter 07 shows try/except.")

# ===========================================================================
# 4. Reading all of stdin (how CLI filters work)
# ===========================================================================
section("4. Reading all of stdin (how CLI filters work)")

# `cat file | python3 script.py` feeds the file to sys.stdin. You can read it
# like a file. Here we don't block: if stdin is a terminal we skip reading.
if not sys.stdin.isatty():
    data = sys.stdin.read()
    demo("len(data)")
else:
    note("stdin is a terminal; skipping read. Try: echo hi | PYTHONPATH=. python3 01_basics/04_input_output.py")

# ===========================================================================
# 5. Building output lines the readable way
# ===========================================================================
section("5. Building output lines the readable way")

rows = [("storage-01", "10.0.0.5", 99.1), ("gateway-01", "10.0.0.3", 100.0), ("app-01", "10.0.0.31", 97.25)]
print(f"{'HOST':<12}{'IP':<14}{'UPTIME':>8}")
print("-" * 34)
for host, ip, up in rows:             # a for loop (chapter 02) over tuples (chapter 03)
    print(f"{host:<12}{ip:<14}{up:>7.1f}%")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_join_with_pipes(items: list) -> str:
    """Return the items joined by ' | ' as print(*items, sep=' | ') would show.
    ex_join_with_pipes(['a', 'b']) -> 'a | b'. Items may be non-strings: [1, 2] -> '1 | 2'."""
    todo()


def ex_parse_int_or_default(raw: str, default: int) -> int:
    """
    Simulate safe input handling: strip whitespace; if the result is all
    digits, return it as an int, otherwise return default.
    ex_parse_int_or_default(' 42 ', 0) -> 42    ex_parse_int_or_default('x', 7) -> 7
    """
    todo()


def ex_progress_bar(done: int, total: int, width: int = 10) -> str:
    """
    Return a text bar like '[####......] 40%' for done=4,total=10,width=10.
    Filled = round(done / total * width) '#' characters, rest '.'; then a
    space and the integer percent. total is never 0.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("join_with_pipes", ex_join_with_pipes, "a | b", ["a", "b"])
check("join_with_pipes ints", ex_join_with_pipes, "1 | 2", [1, 2])
check("parse_int ok", ex_parse_int_or_default, 42, " 42 ", 0)
check("parse_int bad", ex_parse_int_or_default, 7, "x", 7)
check("parse_int empty", ex_parse_int_or_default, 7, "", 7)
check("progress_bar 40%", ex_progress_bar, "[####......] 40%", 4, 10)
check("progress_bar full", ex_progress_bar, "[##########] 100%", 10, 10)
check("progress_bar width", ex_progress_bar, "[##...] 40%", 2, 5, 5)

summary()
