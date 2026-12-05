"""
unittest: TestCase, fixtures, subTest, skips, assertRaises

unittest ships with Python and is modelled on JUnit. You get a TestCase
class with dozens of assert methods, setUp/tearDown fixtures, subTest for
loops, skip decorators and a runner. You should have done lesson 01.
Why it matters: even if you end up using pytest, unittest is everywhere
(stdlib, Django, legacy code) and `unittest.mock` is the mocking tool
everyone uses.
"""

import io
import sys
import tempfile
import unittest
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# The code under test: a small stack and a deliberately broken sibling.
class Stack:
    def __init__(self):
        self._items = []
    def push(self, x):
        self._items.append(x)
    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()
    def peek(self):
        return self._items[-1]
    def __len__(self):
        return len(self._items)


class BrokenStack(Stack):
    def pop(self):                      # bug: behaves like a queue
        return self._items.pop(0)


def run(testcase_cls, verbosity=2) -> unittest.TestResult:
    """Run one TestCase class, printing to stdout, and return the result object."""
    suite = unittest.TestLoader().loadTestsFromTestCase(testcase_cls)
    return unittest.TextTestRunner(stream=sys.stdout, verbosity=verbosity).run(suite)

# ===========================================================================
# 1. TestCase and the assert methods
# ===========================================================================
section("1. TestCase and the assert methods")

class TestStack(unittest.TestCase):
    def test_push_then_pop_returns_last_item(self):
        s = Stack()
        s.push("storage-01"); s.push("gateway-01")
        self.assertEqual(s.pop(), "gateway-01")

    def test_len_counts_items(self):
        s = Stack()
        s.push(1)
        self.assertEqual(len(s), 1)
        self.assertTrue(s)              # truthy because __len__ > 0

    def test_many_assert_flavours(self):
        self.assertIn("a", "storage-01")
        self.assertIsNone(None)
        self.assertIs(True, True)
        self.assertAlmostEqual(0.1 + 0.2, 0.3)          # 7 decimal places by default
        self.assertCountEqual([1, 2, 2], [2, 1, 2])     # same items, any order
        self.assertGreater(10, 2)
        self.assertRegex("app-01", r"^app-01")
        self.assertDictEqual({"a": 1}, {"a": 1})

result = run(TestStack)
demo("result.testsRun, result.wasSuccessful()")
note("Prefer assertEqual(a, b) over assertTrue(a == b): the failure message",
     "then shows BOTH values and a diff for strings, lists and dicts.")

# ===========================================================================
# 2. setUp / tearDown: fresh fixtures for every test
# ===========================================================================
section("2. setUp / tearDown: fresh fixtures for every test")

class TestWithTempDir(unittest.TestCase):
    @classmethod
    def setUpClass(cls):                # once per class — expensive shared setup
        cls.tmp = tempfile.TemporaryDirectory()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()               # the temp folder is deleted here

    def setUp(self):                    # before EACH test: a clean file
        self.path = Path(self.tmp.name) / "hosts.txt"
        self.path.write_text("storage-01\ngateway-01\n", encoding="utf-8")

    def tearDown(self):                 # after EACH test, even if it failed
        self.path.unlink(missing_ok=True)

    def test_file_has_two_lines(self):
        self.assertEqual(len(self.path.read_text().splitlines()), 2)

    def test_append_does_not_see_other_test(self):
        with self.path.open("a") as f:
            f.write("app-01\n")
        self.assertEqual(len(self.path.read_text().splitlines()), 3)

run(TestWithTempDir)
note("Tests must not depend on each other or on the order they run in.",
     "setUp gives each one a pristine world. addCleanup(fn) is the flexible cousin.")

# ===========================================================================
# 3. subTest: one test, many inputs
# ===========================================================================
section("3. subTest: one test, many inputs")

class TestDurations(unittest.TestCase):
    def test_minutes_table(self):
        cases = [("1m", 60), ("2m", 120), ("3m", 181)]     # last one is wrong on purpose
        for text, expected in cases:
            with self.subTest(text=text):               # each case reported separately
                self.assertEqual(int(text[:-1]) * 60, expected)

result = run(TestDurations)
demo("result.testsRun, len(result.failures)")
note("Without subTest the loop stops at the first failure and you learn nothing",
     "about the rest. With it you see ALL failing cases, labelled with their params.")

# ===========================================================================
# 4. Skipping and expected failures
# ===========================================================================
section("4. Skipping and expected failures")

class TestSkips(unittest.TestCase):
    @unittest.skip("demonstrating skip")
    def test_skipped_always(self):
        self.fail("never runs")

    @unittest.skipIf(sys.platform == "win32", "posix only")
    def test_posix_path_separator(self):
        self.assertEqual("/".join(["a", "b"]), "a/b")

    @unittest.skipUnless(sys.version_info >= (3, 12), "needs 3.12")
    def test_modern_feature(self):
        self.assertTrue(True)

    @unittest.expectedFailure
    def test_known_bug_42(self):        # documents a bug you haven't fixed yet
        self.assertEqual(BrokenStack().__class__.__name__, "Stack")

result = run(TestSkips)
demo("len(result.skipped), len(result.expectedFailures)")

# ===========================================================================
# 5. assertRaises as a context manager
# ===========================================================================
section("5. assertRaises as a context manager")

class TestErrors(unittest.TestCase):
    def test_pop_empty_raises_indexerror(self):
        with self.assertRaises(IndexError) as ctx:
            Stack().pop()
        self.assertIn("empty", str(ctx.exception))     # inspect the exception afterwards

    def test_assertRaisesRegex(self):
        with self.assertRaisesRegex(ValueError, r"invalid literal"):
            int("storage-01")

    def test_broken_stack_is_caught(self):             # the bug from the top of the file
        s = BrokenStack()
        s.push(1); s.push(2)
        self.assertEqual(s.pop(), 2)

run(TestErrors)
note("Keep ONLY the raising line inside the `with` block. If setup code raises",
     "the same exception type, the test passes for the wrong reason.")

# ===========================================================================
# 6. Running from the command line
# ===========================================================================
section("6. Running from the command line")

note("python -m unittest                      # discover test*.py in the current dir",
     "python -m unittest tests.test_stack     # one module",
     "python -m unittest -k pop -v            # only tests whose name contains 'pop'",
     "python -m unittest discover -s tests    # discovery in a folder")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_count_assert_methods() -> int:
    """
    Return how many PUBLIC attributes of unittest.TestCase start with 'assert'
    (hint: dir()). The answer is well over 20.
    """
    todo()


def ex_run_tests(testcase_cls) -> dict:
    """
    Run `testcase_cls` with a TextTestRunner that writes into an io.StringIO
    (so nothing is printed) and return
    {"run": n, "failed": n, "errors": n, "skipped": n}.
    ex_run_tests(_Sample) -> {'run': 3, 'failed': 1, 'errors': 0, 'skipped': 1}
    """
    todo()


def ex_make_stack_tests(stack_cls) -> type:
    """
    Build and RETURN a unittest.TestCase subclass with at least three test
    methods for `stack_cls` (push/pop order, len, pop-on-empty raises
    IndexError). All of them must pass for Stack, and at least one must FAIL
    for BrokenStack. Hint: define the class inside this function so it can
    close over stack_cls.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

class _Sample(unittest.TestCase):
    def test_pass(self):
        self.assertEqual(1, 1)
    def test_fail(self):
        self.assertEqual(1, 2)
    @unittest.skip("x")
    def test_skip(self):
        pass


class _Empty(unittest.TestCase):
    pass


def _outcome(cls) -> dict:
    """Checker's own runner: run `cls` silently and count outcomes."""
    suite = unittest.TestLoader().loadTestsFromTestCase(cls)
    r = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
    return {"run": r.testsRun, "failed": len(r.failures), "errors": len(r.errors)}


check("count_assert_methods", ex_count_assert_methods, lambda n: n > 20)
check("run_tests sample", ex_run_tests, {"run": 3, "failed": 1, "errors": 0, "skipped": 1}, _Sample)
check("run_tests empty class", ex_run_tests, {"run": 0, "failed": 0, "errors": 0, "skipped": 0}, _Empty)
check("stack tests pass on Stack", lambda: _outcome(ex_make_stack_tests(Stack)),
      lambda o: o["run"] >= 3 and o["failed"] == 0 and o["errors"] == 0)
check("stack tests catch BrokenStack", lambda: _outcome(ex_make_stack_tests(BrokenStack)),
      lambda o: o["failed"] + o["errors"] >= 1)

summary()
