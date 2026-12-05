"""
Test design: edges, invariants, doubles for files, logs, and TDD

Knowing the tools is half of testing; choosing WHAT to assert is the other
half. This lesson covers an edge-case checklist, property-based thinking
without extra libraries (random inputs + invariants), tempfile and StringIO
as file doubles, asserting on exceptions and logging, what coverage means,
and one red-green-refactor loop. You should have done lessons 01–05.
Why it matters: a test suite that only checks the happy path gives you
confidence without safety.
"""

import io
import logging
import random
import tempfile
import unittest
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The edge-case checklist
# ===========================================================================
section("1. The edge-case checklist")

note("For every input ask: empty? one item? many? the boundary value and one",
     "past it? zero / negative / huge? unicode and whitespace? None? duplicates?",
     "already sorted / reversed? For every output: can it be empty? aliased",
     "with the input (mutation!)? For every error: which exception, exactly?")

def first_word(s: str) -> str:
    return s.split()[0]

demo("first_word('storage-01 gateway-01')")
demo("first_word('')")                  # IndexError: the empty case was never considered
demo("first_word('   ')")               # same bug, less obvious input

# ===========================================================================
# 2. Properties: random inputs + invariants
# ===========================================================================
section("2. Properties: random inputs + invariants")

# Instead of hand-picking (input, output) pairs, state what must ALWAYS hold
# and hammer the function with random data. Libraries like `hypothesis` do
# this well; the idea needs nothing but `random`.
def my_sort(xs):
    return sorted(xs)

def buggy_sort(xs):
    return sorted(set(xs))              # drops duplicates — a classic

def sort_invariants_hold(fn, trials=200, seed=0) -> bool:
    rng = random.Random(seed)           # seeded: a failure is reproducible
    for _ in range(trials):
        xs = [rng.randint(-5, 5) for _ in range(rng.randint(0, 8))]
        out = fn(list(xs))
        if len(out) != len(xs):                         # same length
            return False
        if sorted(out) != sorted(xs):                   # same multiset
            return False
        if any(a > b for a, b in zip(out, out[1:])):    # ordered
            return False
    return True

demo("sort_invariants_hold(my_sort)")
demo("sort_invariants_hold(buggy_sort)")
note("Classic properties: round-trip (decode(encode(x)) == x), idempotence",
     "(f(f(x)) == f(x)), oracle (fast_f(x) == slow_but_obvious_f(x)), size.",
     "Small random values (-5..5) find duplicate bugs; huge ranges rarely do.")

# ===========================================================================
# 3. Doubles for files: StringIO and tempfile
# ===========================================================================
section("3. Doubles for files: StringIO and tempfile")

# Code that accepts a FILE-LIKE object instead of a path is trivial to test.
def count_nonblank(lines_source) -> int:
    return sum(1 for line in lines_source if line.strip())

demo("count_nonblank(io.StringIO('storage-01\\n\\ngateway-01\\n   \\n'))")   # no disk touched
demo("count_nonblank(['a', '', 'b'])")                          # a list works too

# When the code insists on a path, tempfile gives a real file that vanishes.
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "hosts.txt"
    p.write_text("storage-01\ngateway-01\n\napp-01\n", encoding="utf-8")
    with p.open(encoding="utf-8") as f:
        demo("count_nonblank(f)")
demo("p.exists()")                      # gone with the directory
note("Design for testability: take `lines_source` (any iterable of str), not",
     "`path: str`. Then production passes an open file and tests pass a list.")

# ===========================================================================
# 4. Asserting on exceptions and on logging
# ===========================================================================
section("4. Asserting on exceptions and on logging")

log = logging.getLogger("pylearn.disk")

def check_disk(pct: int) -> None:
    if not 0 <= pct <= 100:
        raise ValueError(f"percent out of range: {pct}")
    if pct > 90:
        log.warning("disk at %d%%", pct)

class TestCheckDisk(unittest.TestCase):
    def test_out_of_range_raises_with_value_in_message(self):
        with self.assertRaises(ValueError) as ctx:
            check_disk(140)
        self.assertIn("140", str(ctx.exception))

    def test_high_usage_logs_a_warning(self):
        with self.assertLogs("pylearn.disk", level="WARNING") as captured:
            check_disk(95)
        self.assertEqual(len(captured.records), 1)
        self.assertIn("95%", captured.output[0])

    def test_normal_usage_logs_nothing(self):
        with self.assertNoLogs("pylearn.disk", level="WARNING"):    # 3.10+
            check_disk(50)

suite = unittest.TestLoader().loadTestsFromTestCase(TestCheckDisk)
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
demo("result.testsRun, result.wasSuccessful()")
note("Assert on the LEVEL and a key fact in the message, not the exact text —",
     "exact-text assertions break every time someone fixes a typo.")

# ===========================================================================
# 5. Coverage: what did the tests even execute?
# ===========================================================================
section("5. Coverage: what did the tests even execute?")

note("Coverage measures which lines ran during the tests. Untested lines are",
     "certain blind spots; 100% covered lines can still be wrong.",
     "    python -m pip install coverage          (a dev tool, not a dependency)",
     "    python -m coverage run -m pytest        (or: -m unittest)",
     "    python -m coverage report -m            (-m lists Missing line numbers)",
     "Aim to cover branches you care about, not to hit a number.")

# ===========================================================================
# 6. TDD: red, green, refactor
# ===========================================================================
section("6. TDD: red, green, refactor")

# Goal: parse_size("10K") -> 10240. Write the test FIRST and watch it fail.
def run_quietly(fn):
    try:
        fn(); return "green"
    except Exception as exc:                        # AssertionError or anything else
        return f"red ({type(exc).__name__})"

def test_parse_size_kilobytes():
    assert parse_size("10K") == 10240

def parse_size(s):                      # step 0: nothing yet
    raise NotImplementedError

print("  RED:     ", run_quietly(test_parse_size_kilobytes))

def parse_size(s):                      # step 1: the SIMPLEST thing that passes
    return 10240

print("  GREEN:   ", run_quietly(test_parse_size_kilobytes))

def test_parse_size_plain_bytes():      # step 2: a new test forces real logic
    assert parse_size("512") == 512

print("  RED:     ", run_quietly(test_parse_size_plain_bytes))

def parse_size(s):                      # step 3: generalise...
    if s.endswith("K"):
        return int(s[:-1]) * 1024
    return int(s)

print("  GREEN:   ", run_quietly(test_parse_size_kilobytes), run_quietly(test_parse_size_plain_bytes))

UNITS = {"K": 1024, "M": 1024 ** 2, "G": 1024 ** 3}

def parse_size(s):                      # step 4: REFACTOR with the tests as a net
    s = s.strip().upper()
    if s and s[-1] in UNITS:
        return int(s[:-1]) * UNITS[s[-1]]
    return int(s)

print("  REFACTOR:", run_quietly(test_parse_size_kilobytes), run_quietly(test_parse_size_plain_bytes))
demo("parse_size('2M'), parse_size(' 1g ')")
note("The loop: write a failing test (red), make it pass as cheaply as possible",
     "(green), clean up without changing behaviour (refactor). Repeat. Tests",
     "written first describe behaviour; tests written after describe the code.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_properties_hold(sort_fn, trials: int = 200) -> bool:
    """
    Property test a sorting function with a seeded random.Random: random
    int lists of length 0..8 (MUST include the empty list at least once —
    force it on the first trial). Return True only if for every trial the
    output has the same length, the same elements (as a multiset) and is in
    non-decreasing order; return False on the first violation or exception.
    ex_properties_hold(sorted) -> True ; ex_properties_hold(lambda xs: xs) -> False
    """
    todo()


def ex_count_lines(lines_source) -> int:
    """
    Count NON-BLANK lines in any iterable of strings (list, open file,
    io.StringIO). A line of only whitespace is blank.
    ex_count_lines(io.StringIO("a\\n\\n b\\n")) -> 2 ; ex_count_lines([]) -> 0
    """
    todo()


def ex_format_size(n: int) -> str:
    """
    Inverse of parse_size, do it TDD-style: 0 -> '0B', 512 -> '512B',
    1536 -> '1.5K', 10240 -> '10K', 1048576 -> '1M', 1610612736 -> '1.5G'.
    One decimal place, dropped when it is .0. n >= 0.
    """
    todo()


def ex_warns(fn) -> bool:
    """
    Call fn() and return True if it emitted at least one WARNING-or-higher
    log record on ANY logger, else False. Hint: unittest.TestCase().assertLogs
    raises AssertionError when nothing was logged; or attach your own handler
    to the root logger and remove it afterwards.
    ex_warns(lambda: logging.getLogger("x").warning("hi")) -> True
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _crashes_on_empty(xs):
    return sorted(xs) if xs else None

def _reverses(xs):
    return sorted(xs, reverse=True)


check("properties_hold sorted", ex_properties_hold, True, sorted)
check("properties_hold dedup bug", ex_properties_hold, False, lambda xs: sorted(set(xs)))
check("properties_hold reversed", ex_properties_hold, False, _reverses)
check("properties_hold crashes on empty", ex_properties_hold, False, _crashes_on_empty)
check("count_lines StringIO", ex_count_lines, 2, io.StringIO("a\n\n b\n"))
check("count_lines list with blanks", ex_count_lines, 1, ["", "  ", "\t", "x"])
check("count_lines empty", ex_count_lines, 0, [])
with tempfile.TemporaryDirectory() as _tmp:
    _p = Path(_tmp) / "f.txt"
    _p.write_text("storage-01\n\ngateway-01\n", encoding="utf-8")
    with _p.open(encoding="utf-8") as _f:
        check("count_lines real file", ex_count_lines, 2, _f)
check("format_size bytes", lambda: [ex_format_size(n) for n in (0, 512)], ["0B", "512B"])
check("format_size K", lambda: [ex_format_size(n) for n in (1536, 10240)], ["1.5K", "10K"])
check("format_size M and G", lambda: [ex_format_size(n) for n in (1048576, 1610612736)], ["1M", "1.5G"])
check("warns: warning logged", ex_warns, True, lambda: logging.getLogger("pylearn.t").warning("hi"))
check("warns: error counts too", ex_warns, True, lambda: logging.getLogger("pylearn.t").error("bad"))
check("warns: info is not enough", ex_warns, False, lambda: logging.getLogger("pylearn.t").info("fine"))
check("warns: silent", ex_warns, False, lambda: None)

summary()
