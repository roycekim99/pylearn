"""
streams and exit codes: how tools talk to other tools

A tool has three streams (stdin, stdout, stderr) and one number it leaves
behind, the exit code. You should know files (Chapter 06) and exceptions
(Chapter 07). Get these right and your tool works in pipes, cron jobs and CI.
"""

import contextlib
import io
import json
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Results go to stdout, messages go to stderr
# ===========================================================================
section("1. Results go to stdout, messages go to stderr")

# If someone runs `tool > out.json`, only stdout lands in the file.
out, err = io.StringIO(), io.StringIO()
with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
    print("reading 3 files...", file=sys.stderr)
    print(json.dumps({"files": 3}))
demo("out.getvalue()")
demo("err.getvalue()")

# ===========================================================================
# 2. Reading from a pipe
# ===========================================================================
section("2. Reading from a pipe")


# Take the stream as an argument. A test can then pass a StringIO.
def count_errors(stream) -> int:
    return sum(1 for line in stream if "ERROR" in line)


fake_stdin = io.StringIO("ok\nERROR disk full\nok\nERROR timeout\n")
demo("count_errors(fake_stdin)")
note("In the real tool you would call count_errors(sys.stdin).",
     "sys.stdin.isatty() is True when nothing was piped in.")

# ===========================================================================
# 3. Exit codes
# ===========================================================================
section("3. Exit codes")


# 0 = success, anything else = failure. By habit 1 is "it failed" and 2 is
# "you called it wrong". Scripts decide what to do next from this number.
def run(argv: list) -> int:
    if not argv:
        print("usage: check FILE", file=sys.stderr)
        return 2
    return 0 if argv[0].endswith(".json") else 1


demo("run(['data.json'])")
demo("run(['data.txt'])")
note("End a real script with:  sys.exit(run(sys.argv[1:]))")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_filter_lines(source, sink, word: str) -> int:
    """
    Copy to `sink` each line of `source` that contains `word`. Return how many
    lines you copied. Both are file-like objects.
    """
    todo()


def ex_total(source, out, err) -> int:
    """
    Each line of `source` should be a whole number. Write the sum to `out` as
    one line and return 0. For a line that is not a number write
    "bad line: <line>" to `err`, write nothing to `out`, and return 1.
    Blank lines are ignored.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def filtered(text, word):
    sink = io.StringIO()
    return ex_filter_lines(io.StringIO(text), sink, word), sink.getvalue()


def totalled(text):
    o, e = io.StringIO(), io.StringIO()
    return ex_total(io.StringIO(text), o, e), o.getvalue(), e.getvalue().strip()


check("filter_lines", filtered, (2, "a1\na2\n"), "a1\nb\na2\n", "a")
check("filter_lines none", filtered, (0, ""), "b\n", "a")
check("total", totalled, (0, "7\n", ""), "3\n\n4\n")
check("total bad line", totalled, (1, "", "bad line: x"), "3\nx\n")
summary()
