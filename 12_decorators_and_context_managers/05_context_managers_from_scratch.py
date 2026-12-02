"""
Context managers from scratch: __enter__ and __exit__

`with` is a protocol, not a keyword tied to files. Any object that defines
__enter__ and __exit__ can be used in a with-statement, and __exit__ runs
no matter how the block ends. You should know exceptions (Chapter 07) and
`with open(...)` (Chapter 06). In real code you write context managers for
timers, temporary settings, locks, transactions and "restore this when done".
"""

import os
import tempfile
import time

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The protocol
# ===========================================================================
section("1. The protocol")

# with EXPR as NAME:   is roughly:
#     mgr = EXPR
#     NAME = mgr.__enter__()
#     try:      <block>
#     finally:  mgr.__exit__(exc_type, exc, tb)
class Door:
    def __enter__(self):
        print("    __enter__: door opens")
        return "key"                      # whatever __enter__ returns is bound by `as`

    def __exit__(self, exc_type, exc, tb):
        print("    __exit__: door closes")

with Door() as got:
    print(f"    inside the block, got {got!r}")

demo("Door().__enter__()")                # nothing stops you calling them yourself

# ===========================================================================
# 2. What __exit__ receives
# ===========================================================================
section("2. What __exit__ receives")

# On a clean exit all three are None. On an exception they describe it,
# and __exit__ runs BEFORE the exception propagates further.
class Report:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        print(f"    __exit__ got type={exc_type and exc_type.__name__} exc={exc!r} tb={'yes' if tb else None}")

with Report():
    pass

def raise_inside():
    with Report():
        raise KeyError("missing host")

demo("raise_inside()")                     # __exit__ printed, then the error escaped

# ===========================================================================
# 3. Swallow or propagate: the return value of __exit__
# ===========================================================================
section("3. Swallow or propagate: the return value of __exit__")

# Return True  -> "handled", the exception is suppressed.
# Return False/None -> the exception continues. Default is propagate.
class Quiet:
    def __init__(self, *kinds):
        self.kinds = kinds
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        return exc_type is not None and issubclass(exc_type, self.kinds)

def protected(kinds, error):
    with Quiet(*kinds):
        raise error
    return "block finished quietly"

demo("protected((ValueError,), ValueError('bad reading'))")   # swallowed
demo("protected((ValueError,), KeyError('nope'))")            # propagates
note("Swallow narrowly, like an except clause. `return True` for everything",
     "hides bugs. When swallowed, execution resumes AFTER the with-block.")

# ===========================================================================
# 4. Reentrant or not?
# ===========================================================================
section("4. Reentrant or not?")

# Many context managers can't be entered twice at once. A file closed on
# exit is the obvious case; a one-shot flag is another:
class Session:
    def __init__(self):
        self.open = False
    def __enter__(self):
        if self.open:
            raise RuntimeError("already inside this session")
        self.open = True
        return self
    def __exit__(self, *exc):
        self.open = False

def nest_session():
    s = Session()
    with s:
        with s:                            # same object twice
            return "nested ok"

demo("nest_session()")
note("A depth counter instead of a flag makes a manager *reentrant*:",
     "threading.RLock works that way; threading.Lock does not.")

# ===========================================================================
# 5. A timer
# ===========================================================================
section("5. A timer")

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self                        # so `as t` gives access to .elapsed later
    def __exit__(self, *exc):
        self.elapsed = time.perf_counter() - self.start

with Timer() as t:
    total = sum(range(200_000))
demo("t.elapsed >= 0")                     # `as t` works because __enter__ returned self

# ===========================================================================
# 6. Temporarily change directory, always change back
# ===========================================================================
section("6. Temporarily change directory, always change back")

class cd:                                   # lower-case: it reads like a verb in `with cd(...)`
    def __init__(self, path):
        self.path = path
    def __enter__(self):
        self.previous = os.getcwd()
        os.chdir(self.path)
        return self.path
    def __exit__(self, *exc):
        os.chdir(self.previous)              # restore even if the block raised

before = os.getcwd()
with tempfile.TemporaryDirectory() as tmp:  # a context manager itself: deletes the dir
    with cd(tmp):
        demo("os.path.realpath(os.getcwd()) == os.path.realpath(tmp)")
    demo("os.getcwd() == before")

def cd_then_crash(tmp):
    with cd(tmp):
        raise OSError("disk on fire")

with tempfile.TemporaryDirectory() as tmp:
    demo("cd_then_crash(tmp)")
    demo("os.getcwd() == before")            # restored despite the exception
note("Python 3.11+ ships this as contextlib.chdir. Next lesson: contextlib.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_tracker():
    """
    Return a context manager OBJECT with a list attribute `events`. Entering
    appends "enter"; a clean exit appends "exit"; an exit caused by an
    exception appends "exit:<ExceptionName>" and lets it propagate.
    with ex_make_tracker() as t: pass      -> t.events == ["enter", "exit"]
    """
    todo()


def ex_make_suppressor(*kinds):
    """
    Return a context manager object that swallows exceptions of the given
    types (and their subclasses) and lets every other exception propagate.
    with ex_make_suppressor(ValueError): raise ValueError  -> no error
    with ex_make_suppressor(ValueError): raise KeyError    -> KeyError
    """
    todo()


def ex_make_env(name: str, value: str):
    """
    Return a context manager that sets os.environ[name] = value inside the
    block and restores the previous state afterwards -- deleting the key
    if it did not exist before. Must restore even if the block raises.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _tracker_ok():
    with ex_make_tracker() as t:
        pass
    t2 = ex_make_tracker()
    try:
        with t2:
            raise ValueError("x")
    except ValueError:
        pass
    return t.events == ["enter", "exit"] and t2.events == ["enter", "exit:ValueError"]


def _suppressor_ok():
    with ex_make_suppressor(ValueError, TypeError):
        raise TypeError("swallowed")
    try:
        with ex_make_suppressor(ValueError):
            raise KeyError("not swallowed")
    except KeyError:
        return True
    return False


def _env_ok():
    key = "PYLEARN_TEST_VAR"
    os.environ.pop(key, None)
    with ex_make_env(key, "1"):
        inside = os.environ.get(key)
    restored_missing = key not in os.environ
    os.environ[key] = "orig"
    try:
        with ex_make_env(key, "2"):
            raise RuntimeError
    except RuntimeError:
        pass
    restored_value = os.environ.pop(key, None) == "orig"
    return inside == "1" and restored_missing and restored_value


check("tracker records enter/exit", _tracker_ok, True)
check("suppressor is selective", _suppressor_ok, True)
check("env restores previous state", _env_ok, True)

summary()
