"""
Debugging shortcuts and tools you already have

Python ships with helpers for looking at big data, formatting numbers and
poking at a running program. You should know f-strings (Chapter 05). In real
code these save you from writing throwaway scripts.
"""

import pprint
import reprlib
import subprocess
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Big values, short output
# ===========================================================================
section("1. Big values, short output")

readings = list(range(1000))
demo("reprlib.repr(readings)")
demo("reprlib.repr('x' * 500)")

config = {"hosts": [{"name": f"node{i}", "tags": ["web", "lan"]} for i in range(3)]}
pprint.pprint(config, width=60)         # one item per line when it gets wide
demo("pprint.pformat([[1, [2, [3, [4]]]]], depth=2)")

# ===========================================================================
# 2. Number formats worth remembering
# ===========================================================================
section("2. Number formats worth remembering")

n = 1234567
demo("f'{n:,}'")
demo("f'{n:_}'")                        # underscores, like in source code
demo("f'{255:#04x}'")                   # hex with prefix, padded
demo("f'{5:08b}'")                      # 8 bits
demo("f'{0.8734:.1%}'")
demo("f'{-3:+d} {3:+d}'")
demo("f'{n:.2e}'")

# ===========================================================================
# 3. `_`, `...` and `__debug__`
# ===========================================================================
section("3. `_`, `...` and `__debug__`")

# `_` as a name means "I will not use this".
host, _, port = "app-01:8080".partition(":")
demo("host, port")
# In the interactive prompt only, `_` also holds the last result.

# `...` is a real object. People use it for "not written yet".
def later():
    ...

demo("later()")
demo("... is Ellipsis")

# __debug__ is True normally and False under `python -O`, which also removes
# every assert. So never use assert to check input from users.
demo("__debug__")
probe = "assert False, 'checked'; print(__debug__)"

def run_python(*args):
    done = subprocess.run([sys.executable, *args], capture_output=True,
                          text=True, timeout=30)
    lines = (done.stdout + done.stderr).strip().splitlines()
    return done.returncode, lines[-1]

demo("run_python('-c', probe)")
demo("run_python('-O', '-c', probe)")

# ===========================================================================
# 4. breakpoint()
# ===========================================================================
section("4. breakpoint()")

# Put breakpoint() on any line and the program stops there in the debugger,
# pdb. Type p name to print, n for next line, c to continue, q to quit.
# The PYTHONBREAKPOINT environment variable changes what it does; "0" turns
# every breakpoint() off. This child process shows that without stopping.
import os
quiet = subprocess.run([sys.executable, "-c", "breakpoint(); print('ran past')"],
                       env={**os.environ, "PYTHONBREAKPOINT": "0"},
                       capture_output=True, text=True, timeout=30)
demo("quiet.stdout.strip()")

# ===========================================================================
# 5. `python -m` tools
# ===========================================================================
section("5. `python -m` tools")

note("python3 -m http.server 8000    share the current folder on your machine",
     "python3 -m json.tool data.json pretty-print and check a JSON file",
     "python3 -m timeit 'sum(range(100))'   time a snippet",
     "python3 -m calendar 2027       a year on one screen",
     "python3 -m zipfile -l a.zip    list a zip file",
     "python3 -i script.py           run, then stay at the prompt",
     "On Windows type python or py instead of python3.",
     "http.server shows your files to anyone who can reach the port.")

done = subprocess.run([sys.executable, "-m", "json.tool"], input='{"up":true}',
                      capture_output=True, text=True, timeout=30)
print(done.stdout)

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_thousands(n: int) -> str:
    """ex_thousands(1234567) -> "1,234,567"."""
    todo()


def ex_bits(n: int) -> str:
    """n as at least 8 binary digits. ex_bits(5) -> "00000101"."""
    todo()


def ex_preview(value) -> str:
    """A short repr of any value, however big it is."""
    todo()


def ex_require_positive(n: int) -> int:
    """
    Return n if it is above 0, otherwise raise ValueError. It must still
    work under python -O, so do not use assert.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _rejects():
    try:
        ex_require_positive(0)
    except ValueError:
        return True
    return False


check("thousands", ex_thousands, "1,234,567", 1234567)
check("bits", ex_bits, "00000101", 5)
check("bits wide", ex_bits, "100000000", 256)
check("preview is short", ex_preview, lambda s: isinstance(s, str) and "..." in s and len(s) < 100,
      list(range(10_000)))
check("require_positive ok", ex_require_positive, 3, 3)
check("require_positive rejects", _rejects, True)

summary()
