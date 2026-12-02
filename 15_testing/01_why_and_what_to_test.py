"""
Why test, what to test, and the shape of one test

A test is code that calls your code and complains if the answer is wrong.
This lesson builds the habit from scratch: plain `assert`, the
arrange/act/assert shape, naming, one behaviour per test, and the first look
at `unittest` running inside the lesson. You should know functions and
exceptions (Chapters 04, 07).
Why it matters: tests let you change code without fear, and they are the
most honest documentation a function can have.
"""

import sys
import unittest

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. assert: the smallest possible test
# ===========================================================================
section("1. assert: the smallest possible test")

# `assert expr, message` raises AssertionError when expr is falsy.
# It is a statement, not a function — no parentheses around the pair!
def parse_duration(text: str) -> int:
    """'1h30m' -> 5400 seconds. Supports h, m, s suffixes in any combination."""
    total, number = 0, ""
    for ch in text:
        if ch.isdigit():
            number += ch
        else:
            total += int(number) * {"h": 3600, "m": 60, "s": 1}[ch]
            number = ""
    if number:                          # trailing digits with no unit = seconds
        total += int(number)
    return total

assert parse_duration("1h30m") == 5400
assert parse_duration("45s") == 45
print("  two asserts passed silently — that's what success looks like")
demo("parse_duration('2h') == 7200")
try:
    assert parse_duration("1m") == 61, "a minute is 60 seconds"
except AssertionError as exc:
    print(f"  a failing assert says: AssertionError: {exc}")
note("Caveat: `python -O` strips asserts entirely. Fine for tests, which never",
     "run with -O; never use assert for input validation in production code.")

# ===========================================================================
# 2. Arrange, act, assert
# ===========================================================================
section("2. Arrange, act, assert")

# Every good test has three parts, in this order, often separated by a blank
# line. Arrange = set up inputs. Act = call the thing ONCE. Assert = check.
def test_parse_duration_hours_and_minutes():
    text = "1h30m"                      # arrange

    seconds = parse_duration(text)      # act

    assert seconds == 5400              # assert

test_parse_duration_hours_and_minutes()
print("  test_parse_duration_hours_and_minutes passed")
note("If you need two 'act' lines you probably have two tests.")

# ===========================================================================
# 3. Naming and one behaviour per test
# ===========================================================================
section("3. Naming and one behaviour per test")

# Name = test_<unit>_<scenario>_<expected>. When it fails at 3am, the name
# alone should tell you what broke. Compare:
note("bad:  test1, test_parse, test_it_works",
     "good: test_parse_duration_empty_string_is_zero",
     "      test_parse_duration_unknown_unit_raises_keyerror")

def test_parse_duration_empty_string_is_zero():
    assert parse_duration("") == 0

def test_parse_duration_bare_number_is_seconds():
    assert parse_duration("90") == 90

def test_parse_duration_unknown_unit_raises_keyerror():
    try:
        parse_duration("5d")
    except KeyError:
        return                          # expected
    raise AssertionError("expected KeyError for unit 'd'")

for fn in (test_parse_duration_empty_string_is_zero,
           test_parse_duration_bare_number_is_seconds,
           test_parse_duration_unknown_unit_raises_keyerror):
    fn()
    print(f"  {fn.__name__} passed")
note("Each test checks ONE behaviour, so one failure points at one cause.",
     "The 'raises' test also documents a decision: unknown units are an error.")

# ===========================================================================
# 4. What to test
# ===========================================================================
section("4. What to test")

note("1. the happy path (the example in the docstring)",
     "2. edges: empty, zero, one, the maximum, negative, unicode, None",
     "3. errors: the wrong input raises the RIGHT exception",
     "4. every bug you ever fix — write the failing test first, then fix",
     "Don't test: the language, the stdlib, private helpers, or exact log text.")

# ===========================================================================
# 5. The same tests, run by unittest
# ===========================================================================
section("5. The same tests, run by unittest")

# unittest (built in) finds methods named test_* in TestCase subclasses, runs
# each in isolation, and reports. The output goes to stderr by default; here
# we route it to stdout so it lands in order with the lesson text.
class TestParseDuration(unittest.TestCase):
    def test_hours_and_minutes(self):
        self.assertEqual(parse_duration("1h30m"), 5400)

    def test_empty_string_is_zero(self):
        self.assertEqual(parse_duration(""), 0)

    def test_unknown_unit_raises(self):
        with self.assertRaises(KeyError):
            parse_duration("5d")

    def test_deliberately_wrong(self):              # watch what a FAILURE looks like
        self.assertEqual(parse_duration("1m"), 61, "left in on purpose")

# argv=[...] stops unittest from reading the real command line; exit=False
# stops it from calling sys.exit() when done (which would kill the lesson).
runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=2)
unittest.main(argv=["lesson"], exit=False, defaultTest="TestParseDuration", testRunner=runner)
note("Read the FAIL block above: test name, the assertion, expected vs actual.",
     "'Ran 4 tests ... FAILED (failures=1)' is the summary. Lesson 02 goes deeper.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_is_leap(year: int) -> bool:
    """
    Gregorian leap year: divisible by 4, except centuries, except every 400.
    ex_is_leap(2024) -> True; ex_is_leap(1900) -> False; ex_is_leap(2000) -> True
    """
    todo()


def ex_leap_test_cases() -> list:
    """
    Return a list of (year, expected_bool) pairs that would catch a WRONG
    implementation of is_leap. It must include at least one of each: a plain
    leap year, a plain non-leap year, a century that is NOT leap, and a
    400-century that IS leap. Every expected value must be correct.
    ex_leap_test_cases() -> [(2024, True), (2023, False), (1900, False), (2000, True), ...]
    """
    todo()


def ex_slugify(title: str) -> str:
    """
    Make a URL slug: lowercase; runs of anything that is not a-z or 0-9 become
    ONE hyphen; no leading/trailing hyphens.
    ex_slugify("Hello, World!") -> 'hello-world'
    ex_slugify("  Jetson   Orin  (2026) ") -> 'jetson-orin-2026'
    ex_slugify("") -> ''
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _covers_all_cases(cases) -> bool:
    import calendar
    kinds = set()
    for year, expected in cases:
        if calendar.isleap(year) != expected:
            return False                # a wrong expectation is worse than no test
        if year % 400 == 0:
            kinds.add("400-century")
        elif year % 100 == 0:
            kinds.add("century")
        elif year % 4 == 0:
            kinds.add("leap")
        else:
            kinds.add("plain")
    return kinds == {"400-century", "century", "leap", "plain"}


check("is_leap 2024", ex_is_leap, True, 2024)
check("is_leap 2023", ex_is_leap, False, 2023)
check("is_leap 1900 (century)", ex_is_leap, False, 1900)
check("is_leap 2000 (400-century)", ex_is_leap, True, 2000)
check("leap_test_cases cover all four kinds", ex_leap_test_cases, _covers_all_cases)
check("slugify", ex_slugify, "hello-world", "Hello, World!")
check("slugify messy", ex_slugify, "jetson-orin-2026", "  Jetson   Orin  (2026) ")
check("slugify empty", ex_slugify, "", "")
check("slugify only punctuation", ex_slugify, "", "!!!")

summary()
