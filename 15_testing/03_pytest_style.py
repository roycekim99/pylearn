"""
pytest style: plain functions, plain asserts, fixtures, parametrize

pytest is a third-party test runner that most Python projects use. Its
trick: tests are plain functions, assertions are plain `assert`, and it
rewrites the assert to show you the values when one fails. This lesson
explains the conventions, runs pytest if it happens to be installed, and
builds a toy version of its collector so you see there is no magic. You
should have done lessons 01–02.
Why it matters: open any Python repo on GitHub and this is what tests look like.
"""

import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The conventions
# ===========================================================================
section("1. The conventions")

note("files:      test_*.py or *_test.py, usually under tests/",
     "functions:  def test_<what>(): with plain `assert`",
     "classes:    class Test<Thing>: grouping, no base class needed",
     "fixtures:   def fixture_name(): decorated with @pytest.fixture; a test",
     "            asks for it by naming a PARAMETER with the same name",
     "parametrize: @pytest.mark.parametrize('a,b', [(1, 2), ...]) runs one test per row",
     "raises:     with pytest.raises(ValueError): ...",
     "tmp_path:   a built-in fixture giving a fresh pathlib.Path per test",
     "run:        python -m pytest  (add -q quiet, -v verbose, -k name, -x stop at first)")

# ===========================================================================
# 2. What a pytest file looks like
# ===========================================================================
section("2. What a pytest file looks like")

# This is a real pytest file, kept as a string so the lesson doesn't need
# pytest to import. Read it line by line.
PYTEST_FILE = '''
import pytest

def parse_duration(text):
    units = {"h": 3600, "m": 60, "s": 1}
    total, number = 0, ""
    for ch in text:
        if ch.isdigit():
            number += ch
        else:
            total += int(number) * units[ch]
            number = ""
    return total + (int(number) if number else 0)

def test_hours_and_minutes():
    assert parse_duration("1h30m") == 5400

@pytest.mark.parametrize("text,expected", [("", 0), ("45s", 45), ("2h", 7200), ("90", 90)])
def test_table(text, expected):
    assert parse_duration(text) == expected

def test_unknown_unit():
    with pytest.raises(KeyError):
        parse_duration("5d")

@pytest.fixture
def hosts_file(tmp_path):
    p = tmp_path / "hosts.txt"
    p.write_text("storage-01\\ngateway-01\\n")
    return p

def test_fixture_gives_fresh_file(hosts_file):
    assert hosts_file.read_text().splitlines() == ["storage-01", "gateway-01"]

def test_this_one_fails_on_purpose():
    readings = [21.5, 22.0]
    assert sum(readings) / len(readings) == 22.0
'''
print(PYTEST_FILE)

# ===========================================================================
# 3. Run it, if pytest is installed
# ===========================================================================
section("3. Run it, if pytest is installed")

# importlib.util.find_spec tells us whether a module is importable WITHOUT
# importing it. Never `pip install` from inside a lesson.
HAVE_PYTEST = importlib.util.find_spec("pytest") is not None
demo("HAVE_PYTEST")

if HAVE_PYTEST:
    with tempfile.TemporaryDirectory() as tmp:          # cleaned up on exit
        test_file = Path(tmp) / "test_duration.py"
        test_file.write_text(PYTEST_FILE, encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(test_file)],
            capture_output=True, text=True, timeout=60,
        )
        print(proc.stdout[-2500:])                     # tail, in case it's long
        demo("proc.returncode")                        # 1 = some test failed (expected here)
    note("Look at the failure: pytest shows `sum(readings) / len(readings)` AND the",
         "intermediate values. That's assertion rewriting — no assertEqual needed.")
else:
    note("pytest is not installed in this interpreter. To try it:",
         "    python3 -m venv .venv && . .venv/bin/activate && pip install pytest",
         "then: python -m pytest -q test_duration.py. The output would look like:")
    print("""
.......F                                                                 [100%]
=================================== FAILURES ===================================
______________________ test_this_one_fails_on_purpose __________________________

    def test_this_one_fails_on_purpose():
        readings = [21.5, 22.0]
>       assert sum(readings) / len(readings) == 22.0
E       assert (43.5 / 2) == 22.0
E        +  where 43.5 = sum([21.5, 22.0])
E        +  and   2 = len([21.5, 22.0])

test_duration.py:33: AssertionError
========================= 1 failed, 7 passed in 0.03s ==========================
""")

# ===========================================================================
# 4. No magic: a 30-line pytest
# ===========================================================================
section("4. No magic: a 30-line pytest")

# pytest's core loop is: import the module, find callables named test_*, call
# each, catch AssertionError (fail) or any other exception (error). Here is
# that loop over THIS file's namespace, applied to in-file pytest-style tests.
def test_upper_is_idempotent():
    assert "storage-01".upper().upper() == "STORAGE-01"

def test_sorted_is_stable_on_ties():
    pairs = [("a", 2), ("b", 1), ("c", 2)]
    assert sorted(pairs, key=lambda p: p[1]) == [("b", 1), ("a", 2), ("c", 2)]

def test_fails_to_show_the_report():
    assert [1, 2] == [1, 2, 3]

def tiny_pytest(namespace: dict) -> dict:
    report = {"passed": [], "failed": [], "errors": []}
    for name, obj in list(namespace.items()):
        if name.startswith("test_") and callable(obj):
            try:
                obj()
                report["passed"].append(name); print(".", end="")
            except AssertionError:
                report["failed"].append(name); print("F", end="")
            except Exception as exc:
                report["errors"].append((name, type(exc).__name__)); print("E", end="")
    print()
    return report

demo("tiny_pytest(globals())")
note("Real pytest adds: discovery across files, fixtures by parameter name,",
     "assert rewriting, parametrize, markers, plugins. The loop is the same.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_module_available(name: str) -> bool:
    """
    True if `name` can be imported, WITHOUT importing it.
    ex_module_available("json") -> True; ex_module_available("no_such_mod_xyz") -> False
    """
    todo()


def ex_collect_tests(namespace: dict) -> list:
    """
    Return the names in `namespace` that pytest would collect: callables whose
    name starts with 'test_', in dict order. Non-callables and names like
    'testing_helper' are excluded.
    ex_collect_tests({"test_a": f, "helper": g, "test_b": 3, "testing_x": h}) -> ['test_a']
    """
    todo()


def ex_run_collected(namespace: dict) -> dict:
    """
    Run every collected test (see ex_collect_tests) and return
    {"passed": [names], "failed": [names]} where failed includes tests that
    raised AssertionError OR any other exception.
    """
    todo()


def ex_parametrize(cases: list):
    """
    A decorator factory. ex_parametrize([(1, 2), (2, 3)]) applied to
    `def test_x(a, b): assert a + 1 == b` returns a zero-arg function that
    calls the body once per tuple and RETURNS the list of tuples that failed
    (AssertionError), instead of raising. Empty list means all passed.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _t_ok():
    assert True
def _t_bad():
    assert 1 == 2
def _t_err():
    raise ValueError("boom")

_ns = {"test_ok": _t_ok, "helper": len, "test_bad": _t_bad, "testing_x": _t_ok, "test_err": _t_err, "test_data": 3}

check("module_available json", ex_module_available, True, "json")
check("module_available missing", ex_module_available, False, "no_such_mod_xyz")
check("collect_tests", ex_collect_tests, ["test_ok", "test_bad", "test_err"], _ns)
check("collect_tests empty", ex_collect_tests, [], {"helper": len})
check("run_collected", ex_run_collected, {"passed": ["test_ok"], "failed": ["test_bad", "test_err"]}, _ns)


def _param_demo():
    @ex_parametrize([(1, 2), (2, 4), (3, 4)])
    def test_x(a, b):
        assert a + 1 == b
    return test_x()


check("parametrize reports failing rows", _param_demo, [(2, 4)])

summary()
