"""
Generator expressions and lazy pipelines

Chain small generators and data flows through them one item at a time.
You should have done lesson 02 and seen the generator expression preview
in Chapter 03. In real code this is how you process a file far bigger than
your memory, and stop reading as soon as you have your answer.
"""

import io
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Brackets build, parentheses wait
# ===========================================================================
section("1. Brackets build, parentheses wait")

built = [n * n for n in range(100_000)]
waiting = (n * n for n in range(100_000))

# The list holds 100,000 results. The generator holds only its position.
demo("sys.getsizeof(built) > 500_000")
demo("sys.getsizeof(waiting) < 500")
demo("sum(waiting) == sum(built)")
demo("sum(waiting)")                # 0: a second pass finds nothing

# ===========================================================================
# 2. When does the work happen?
# ===========================================================================
section("2. When does the work happen?")

def loud_upper(s):
    print(f"    upper({s!r})")
    return s.upper()

shouted = (loud_upper(s) for s in ["a", "b", "c"])
note("Nothing has been printed yet: no item has been asked for.")
demo("next(shouted)")

# The source on the far left is evaluated at once. The rest waits, and reads
# variables when it runs, not when it was written.
limit = 10
small = (n for n in [5, 15, 25] if n < limit)
limit = 20
demo("list(small)")                 # uses limit == 20

# ===========================================================================
# 3. A pipeline, stage by stage
# ===========================================================================
section("3. A pipeline, stage by stage")

LOG = """\
app-01 200 12
build-01 500 340
app-01 200 9
storage-01 503 1200
app-01 500 77
"""

# Each stage takes an iterable and returns a lazy one. None of them knows
# where the lines come from, so you can test each with a plain list.
def parse(lines):
    for line in lines:
        host, status, ms = line.split()
        yield {"host": host, "status": int(status), "ms": int(ms)}

def failures(records):
    return (r for r in records if r["status"] >= 500)

def traced(label, items):
    for item in items:
        print(f"    {label}: {item['host']} {item['status']}")
        yield item

source = io.StringIO(LOG)           # behaves like an open file
pipeline = traced("failed", failures(traced("read", parse(source))))
note("The pipeline is built. Not one line has been read.")
demo("next(pipeline)['host']")
note("Look at the trace: one item went all the way through, then it stopped.")

# ===========================================================================
# 4. Consumers pull the data
# ===========================================================================
section("4. Consumers pull the data")

def fresh():
    return parse(io.StringIO(LOG))

demo("sum(r['ms'] for r in fresh())")
demo("max(fresh(), key=lambda r: r['ms'])['host']")
demo("sorted({r['host'] for r in failures(fresh())})")

# any(), all() and next() stop early. The rest of the input is never read.
reading = fresh()
demo("any(r['status'] == 500 for r in reading)")
demo("sum(1 for _ in reading)")     # records that any() did not need
demo("next((r['host'] for r in fresh() if r['ms'] > 1000), None)")

# ===========================================================================
# 5. When a list is the better choice
# ===========================================================================
section("5. When a list is the better choice")

lazy = (r for r in fresh())
demo("len(lazy)")                   # no length: it has not produced anything
demo("lazy[0]")                     # no indexing either
note("Make a list when you need len(), indexing, sorting in place or a second",
     "pass. Otherwise a generator is enough. Convert once, at the end.")

# A pipeline over an open file must be consumed while the file is open.
def open_lines():
    with io.StringIO(LOG) as fh:
        return (line for line in fh)

demo("list(open_lines())")          # ValueError: the file is already closed

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_total_length(words) -> int:
    """
    Total number of characters in all words, using a generator expression
    inside sum(). ex_total_length(["ab", "cde"]) -> 5.
    """
    todo()


def ex_first_over(numbers, limit: int):
    """
    Return the first number greater than limit, or None. Stop reading as soon
    as you find it. Use next() with a generator expression and a default.
    ex_first_over([3, 9, 12], 5) -> 9.
    """
    todo()


def ex_error_hosts(lines):
    """
    Return a LAZY iterable of host names for lines whose status is 500 or
    higher. Lines look like "app-01 500 77".
    list(ex_error_hosts(["a 200 1", "b 503 2"])) -> ["b"].
    """
    todo()


def ex_numbered(lines):
    """
    Generator: skip blank lines, number the others from 1, and yield strings
    like "1: text" with whitespace stripped.
    list(ex_numbered(["x", "", " y "])) -> ["1: x", "2: y"].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _then_boom(*items):
    yield from items
    raise RuntimeError("read too far: not lazy")


check("total_length", ex_total_length, 5, ["ab", "cde"])
check("total_length empty", ex_total_length, 0, [])
check("first_over", ex_first_over, 9, [3, 9, 12], 5)
check("first_over none", ex_first_over, None, [1, 2], 5)
check("first_over stops early", lambda: ex_first_over(_then_boom(1, 8), 5), 8)
check("error_hosts", lambda: list(ex_error_hosts(["a 200 1", "b 503 2", "c 500 3"])), ["b", "c"])
check("error_hosts lazy", lambda: next(iter(ex_error_hosts(_then_boom("z 500 1")))), "z")
check("numbered", lambda: list(ex_numbered(["x", "", " y "])), ["1: x", "2: y"])

summary()
