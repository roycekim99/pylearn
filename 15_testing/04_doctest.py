"""
doctest: examples in docstrings that are also tests

A doctest is a REPL session pasted into a docstring. `doctest` re-runs it
and compares the output. This lesson shows how to write them, run them
from inside a lesson, the ELLIPSIS and NORMALIZE_WHITESPACE flags, testing
exceptions, and when doctests are the right tool. You should know
docstrings and have done lesson 01.
Why it matters: a docstring with a doctest is documentation that cannot
silently rot.
"""

import doctest

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A docstring with examples
# ===========================================================================
section("1. A docstring with examples")

def celsius_to_f(c: float) -> float:
    """
    Convert Celsius to Fahrenheit.

    >>> celsius_to_f(0)
    32.0
    >>> celsius_to_f(100)
    212.0
    >>> celsius_to_f(-40)
    -40.0
    """
    return c * 9 / 5 + 32

# Lines starting with >>> are run; the lines after them are the expected
# output, compared as TEXT (the repr of the value). A blank line ends an example.
def run_doctests(obj, **options) -> doctest.TestResults:
    """Run the doctests in `obj`'s docstring and return (failed, attempted)."""
    finder = doctest.DocTestFinder()
    runner = doctest.DocTestRunner(optionflags=options.get("optionflags", 0), verbose=False)
    for test in finder.find(obj, obj.__name__, globs=globals()):
        runner.run(test)
    return doctest.TestResults(runner.failures, runner.tries)

demo("run_doctests(celsius_to_f)")

# ===========================================================================
# 2. What a failure looks like
# ===========================================================================
section("2. What a failure looks like")

def mean(values):
    """
    >>> mean([1, 2, 3])
    2.0
    >>> mean([1, 2])
    1.0
    """
    return sum(values) / len(values)

print("  --- doctest's own report follows ---")
demo("run_doctests(mean)")
note("The report shows the file, the line, 'Expected' and 'Got'. The second",
     "example claimed 1.0 but mean([1, 2]) is 1.5 — the DOCS were wrong, and",
     "the test caught it. That is the whole point of doctests.")

# ===========================================================================
# 3. Output is compared as text: the traps
# ===========================================================================
section("3. Output is compared as text: the traps")

def show_hosts():
    """
    >>> show_hosts()
    ['storage-01', 'gateway-01']
    >>> {"b": 1, "a": 2}
    {'b': 1, 'a': 2}
    >>> 0.1 + 0.2
    0.30000000000000004
    >>> print("tabs\\tand   spaces")
    tabs	and   spaces
    """
    return ["storage-01", "gateway-01"]

demo("run_doctests(show_hosts)")
note("Quotes must match repr ('single'), dicts print in insertion order, floats",
     "print all their digits, and whitespace must match EXACTLY by default.",
     "The tab example failed on purpose: doctest runs expandtabs() on the",
     "docstring, so a REAL tab in the output can never match. Print the repr,",
     "or use NORMALIZE_WHITESPACE (next section).")

# ===========================================================================
# 4. Flags: ELLIPSIS and NORMALIZE_WHITESPACE
# ===========================================================================
section("4. Flags: ELLIPSIS and NORMALIZE_WHITESPACE")

def uptime_report():
    """
    With ELLIPSIS, `...` in the expected output matches anything:

    >>> uptime_report()  # doctest: +ELLIPSIS
    'storage-01 up ... days'

    With NORMALIZE_WHITESPACE, any run of whitespace equals any other run:

    >>> print("a   b\\n  c")  # doctest: +NORMALIZE_WHITESPACE
    a b c

    Object addresses are the classic ELLIPSIS use case:

    >>> object()  # doctest: +ELLIPSIS
    <object object at 0x...>
    """
    return "storage-01 up 137 days"

demo("run_doctests(uptime_report)")
# Flags can also be set globally for a run instead of per example:
FLAGS = doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE
demo("run_doctests(uptime_report, optionflags=FLAGS)")
note("Other flags: +SKIP (don't run this example), +IGNORE_EXCEPTION_DETAIL,",
     "+FAIL_FAST. Put '# doctest: +FLAG' after the >>> line that needs it.")

# ===========================================================================
# 5. Testing exceptions in a doctest
# ===========================================================================
section("5. Testing exceptions in a doctest")

def safe_div(a, b):
    """
    >>> safe_div(1, 0)
    Traceback (most recent call last):
        ...
    ZeroDivisionError: division by zero
    """
    return a / b

# The header line and the last line matter; the middle is replaced by '...'.
demo("run_doctests(safe_div)")

# ===========================================================================
# 6. Running them for real, and when to use them
# ===========================================================================
section("6. Running them for real, and when to use them")

# In a module:  if __name__ == "__main__": doctest.testmod()
# From a shell: python -m doctest -v mymodule.py     (also works on .txt/.md files)
# We don't call testmod() here because it would scan every docstring in this
# lesson, including the exercises, and that's the checker's job below.
note("Doctests SHINE for: pure functions, small outputs, README/tutorial files",
     "(doctest.testfile), and keeping docstring examples honest.",
     "Doctests HURT for: anything needing setup/teardown, files, time, randomness,",
     "big or unstable outputs, and anything you'd want a fixture for. Use",
     "unittest/pytest there, and keep ONE pretty example in the docstring.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_normalize(text: str) -> str:
    """
    Do what NORMALIZE_WHITESPACE does: collapse every run of whitespace
    (spaces, tabs, newlines) into a single space and strip the ends.
    ex_normalize("a   b\\n  c ") -> 'a b c'
    """
    todo()


def ex_doctest_results(obj) -> tuple:
    """
    Run the doctests in obj's docstring QUIETLY and return (failed, attempted)
    as a plain tuple. An object with no examples gives (0, 0).
    Hint: doctest.DocTestFinder().find(obj) and doctest.DocTestRunner(verbose=False);
    pass a dummy `out=lambda s: None` to runner.run to silence the report.
    ex_doctest_results(celsius_to_f) -> (0, 3)
    """
    todo()


def ex_median(values: list) -> float:
    """
    Return the median of a non-empty list as a float. Then ADD AT LEAST TWO
    doctest examples (>>> lines) to THIS docstring, including an even-length
    list. The checker runs your examples; they must all pass.
    ex_median([3, 1, 2]) -> 2.0 ; ex_median([1, 2, 3, 4]) -> 2.5
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _median_examples_ok() -> bool:
    ex_median([1])                      # raises Todo while unsolved -> TODO on the board
    tests = doctest.DocTestFinder().find(ex_median, "ex_median", globs=globals())
    runner = doctest.DocTestRunner(verbose=False)
    for t in tests:
        runner.run(t, out=lambda s: None)
    return runner.tries >= 2 and runner.failures == 0


check("normalize", ex_normalize, "a b c", "a   b\n  c ")
check("normalize empty", ex_normalize, "", "   ")
check("doctest_results good", ex_doctest_results, (0, 3), celsius_to_f)
check("doctest_results bad", ex_doctest_results, (1, 2), mean)
check("doctest_results none", ex_doctest_results, (0, 0), ex_normalize)
check("median odd", ex_median, 2.0, [3, 1, 2])
check("median even", ex_median, 2.5, [1, 2, 3, 4])
check("median docstring has passing doctests", _median_examples_ok, True)

summary()
