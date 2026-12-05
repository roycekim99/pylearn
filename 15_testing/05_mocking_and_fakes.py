"""
unittest.mock: Mock, patch, side_effect, and when to use a fake instead

Real code talks to clocks, random numbers, files, networks and databases.
Tests shouldn't. This lesson covers Mock/MagicMock, return_value and
side_effect, call assertions, spec=, patch as decorator/context manager,
patch.object, and the vocabulary (stub, fake, mock). You should have done
lesson 02 and know decorators/context managers (Chapter 12).
Why it matters: without test doubles your tests are slow, flaky, and need
the internet.
"""

import random
import time
from unittest.mock import MagicMock, Mock, call, patch

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Mock: an object that accepts anything and remembers everything
# ===========================================================================
section("1. Mock: an object that accepts anything and remembers everything")

m = Mock()
demo("m.anything")                      # attributes spring into existence
demo("m.connect('storage-01', port=22)")       # calls return another Mock...
demo("m.connect.called")                # ...and are recorded
demo("m.connect.call_args")
demo("m.connect.call_count")
m.connect.assert_called_once_with("storage-01", port=22)
print("  assert_called_once_with passed")
demo("m.connect.assert_called_with('gateway-01')")     # AssertionError with a diff

# return_value: what a call gives back.
fetch = Mock(return_value={"ok": True})
demo("fetch('http://storage-01/health')")
demo("fetch.return_value")

# ===========================================================================
# 2. side_effect: raise, iterate, or compute
# ===========================================================================
section("2. side_effect: raise, iterate, or compute")

flaky = Mock(side_effect=[ConnectionError("down"), ConnectionError("down"), "pong"])
for attempt in range(3):
    try:
        print(f"  attempt {attempt}: {flaky()}")
    except ConnectionError as exc:
        print(f"  attempt {attempt}: raised {exc}")
demo("flaky()")                         # StopIteration: the list ran out

boom = Mock(side_effect=TimeoutError("no route"))
demo("boom()")
square = Mock(side_effect=lambda x: x * x)   # a function: computed per call
demo("square(7)")
demo("flaky.mock_calls")                # the full history, as `call(...)` objects
demo("flaky.mock_calls == [call(), call(), call(), call()]")

# ===========================================================================
# 3. MagicMock and spec=
# ===========================================================================
section("3. MagicMock and spec=")

# MagicMock also implements the dunder protocols (len, iter, with, ...).
mm = MagicMock()
mm.__len__.return_value = 3
demo("len(mm)")
demo("list(mm)")                        # empty iterator by default
with mm as ctx:                         # __enter__/__exit__ exist
    pass
demo("mm.__exit__.called")
demo("len(Mock())")                     # plain Mock: TypeError

# The #1 mock bug: asserting on a typo. spec= makes mocks strict.
class Conn:
    def send(self, data): ...
    def close(self): ...

strict = Mock(spec=Conn)
demo("strict.send(b'x')")
demo("strict.sned(b'x')")               # AttributeError: not on Conn
demo("Mock().assert_caled_once()")      # typos in assert_* names raise too (3.5+)
note("Use spec=TheRealClass (or autospec=True in patch) so a renamed method",
     "breaks the test instead of silently passing.")

# ===========================================================================
# 4. patch: swap a name for the duration of a test
# ===========================================================================
section("4. patch: swap a name for the duration of a test")

# Code under test that depends on time and randomness:
def backoff_seconds(attempt: int) -> float:
    return 2 ** attempt + random.random()

def stamp() -> str:
    return time.strftime("%H:%M", time.gmtime(time.time()))

# Rule: patch WHERE THE NAME IS LOOKED UP. These functions call random.random
# and time.time via their modules, so patching the module attribute works.
with patch("random.random", return_value=0.5):      # context manager form
    demo("backoff_seconds(3)")
demo("backoff_seconds(3) != 8.5")       # restored after the block

@patch("time.time", return_value=0.0)  # decorator form: the mock is passed in
def check_stamp(mock_time):
    return stamp(), mock_time.call_count

demo("check_stamp()")                   # 1970-01-01 00:00 UTC
demo("stamp() == '00:00'")              # almost certainly False now

# patch.object: patch an attribute on an object you already hold.
with patch.object(random, "randint", return_value=4) as fake_randint:
    demo("random.randint(1, 6)")
    demo("fake_randint.call_args")
note("If your module did `from time import time`, you must patch",
     "`yourmodule.time`, not `time.time`. Patch the name the code reads.")

# ===========================================================================
# 5. Stubs, fakes, mocks — and where to put them
# ===========================================================================
section("5. Stubs, fakes, mocks — and where to put them")

# stub: returns canned answers (Mock(return_value=...)).
# mock: a stub that also VERIFIES how it was called (assert_called_with).
# fake: a real, simplified implementation (dict as a DB, StringIO as a file).
class FakeClock:
    """A fake: deterministic, controllable, no patching needed."""
    def __init__(self, start=0.0):
        self.t = start
    def now(self):
        return self.t
    def advance(self, s):
        self.t += s

def seconds_since(clock, started):
    return clock.now() - started

clock = FakeClock(100.0)
clock.advance(2.5)
demo("seconds_since(clock, 100.0)")
note("Prefer fakes at the boundaries you own (pass a clock/fetcher IN as a",
     "parameter — dependency injection). Reach for patch() when the code",
     "reaches out to a global you can't inject. Never mock what you don't own",
     "deeper than one layer: fake `requests.get`, not the socket.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_fetch_status(fetch, host: str) -> str:
    """
    Call fetch(host) exactly once; it returns a dict with an 'ok' bool.
    Return 'UP' if ok else 'DOWN'. (The checker passes a Mock as fetch and
    verifies the call.)  ex_fetch_status(lambda h: {"ok": True}, "storage-01") -> 'UP'
    """
    todo()


def ex_retry(fn, attempts: int):
    """
    Call fn() up to `attempts` times. Return the first result that doesn't
    raise. If every attempt raises, re-raise the LAST exception.
    ex_retry(Mock(side_effect=[OSError, "ok"]), 3) -> 'ok'  (called twice)
    """
    todo()


def ex_with_fixed_time(fn, fixed: float):
    """
    Call fn() while time.time() is patched to return `fixed`, and return
    fn's result. time.time must be back to normal afterwards.
    ex_with_fixed_time(lambda: time.time(), 1234.5) -> 1234.5
    (the lambda matters: it looks up time.time at CALL time, after the patch;
    passing the bare `time.time` object would capture the real clock first).
    """
    todo()


def ex_make_fake_clock(start: int):
    """
    Return a hand-rolled fake (NO Mock): an object whose .now() returns
    start, start+1, start+2, ... on successive calls.
    c = ex_make_fake_clock(100); [c.now(), c.now(), c.now()] -> [100, 101, 102]
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _fetch_status_check():
    fetch = Mock(return_value={"ok": True})
    result = ex_fetch_status(fetch, "storage-01")
    fetch.assert_called_once_with("storage-01")
    return result


def _retry_counts():
    fn = Mock(side_effect=[OSError("a"), OSError("b"), "ok"])
    return ex_retry(fn, 5), fn.call_count


def _retry_exhausted():
    fn = Mock(side_effect=OSError("always"))
    try:
        ex_retry(fn, 3)
    except OSError as exc:
        return str(exc), fn.call_count
    return "did not raise", fn.call_count


check("fetch_status UP and called once", _fetch_status_check, "UP")
check("fetch_status DOWN", ex_fetch_status, "DOWN", Mock(return_value={"ok": False}), "gateway-01")
check("retry succeeds on third call", _retry_counts, ("ok", 3))
check("retry re-raises after attempts", _retry_exhausted, ("always", 3))
check("with_fixed_time", ex_with_fixed_time, 1234.5, lambda: time.time(), 1234.5)
check("with_fixed_time restores", lambda: (ex_with_fixed_time(time.time, 1.0), time.time() > 1e9)[1], True)
check("fake_clock ticks", lambda: (lambda c: [c.now(), c.now(), c.now()])(ex_make_fake_clock(100)), [100, 101, 102])
check("fake_clock is not a Mock", lambda: isinstance(ex_make_fake_clock(0), Mock), False)

summary()
