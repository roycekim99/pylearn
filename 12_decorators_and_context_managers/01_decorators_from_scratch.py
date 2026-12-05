"""
Decorators from scratch: a function that takes a function

A decorator is nothing more than a function that receives a function and
returns a (usually new) function. The `@` line is syntax sugar for calling
it. You should know closures (11/04). In real code decorators add timing,
logging, caching, retries, access checks and registration without touching
the function they wrap — which is why every web framework is full of them.
"""

import time

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Wrapping by hand, no @ in sight
# ===========================================================================
section("1. Wrapping by hand, no @ in sight")

def say_hi(name):
    return f"hi {name}"

# `loud` takes a function and returns a NEW function that calls the old one
# and post-processes its result. That's the whole trick.
def loud(fn):
    def wrapper(name):
        result = fn(name)          # fn is remembered by the closure
        return result.upper() + "!"
    return wrapper

shout_hi = loud(say_hi)
demo("say_hi('admin')")
demo("shout_hi('admin')")
demo("shout_hi.__name__")          # it's `wrapper` -- lesson 02 fixes that

# Rebinding the original name is what @ does for you:
say_hi = loud(say_hi)
demo("say_hi('storage-01')")

# ===========================================================================
# 2. The @ syntax
# ===========================================================================
section("2. The @ syntax")

# These two are IDENTICAL:
#     @loud                     def greet(name): ...
#     def greet(name): ...      greet = loud(greet)
@loud
def greet(name):
    return f"welcome {name}"

demo("greet('app-01')")
note("'decorate' = pass the function through the decorator at def time",
     "and bind the result to the same name. Nothing else happens.")

# ===========================================================================
# 3. A general wrapper: *args, **kwargs, and the return value
# ===========================================================================
section("3. A general wrapper: *args, **kwargs, and the return value")

# `loud` only works for one-argument functions. A reusable decorator
# forwards whatever it receives and returns whatever it gets back.
def traced(fn):
    def wrapper(*args, **kwargs):
        print(f"    -> calling {fn.__name__}{args} {kwargs or ''}")
        result = fn(*args, **kwargs)
        print(f"    <- {fn.__name__} returned {result!r}")
        return result              # FORGET THIS and every call returns None
    return wrapper

@traced
def add(a, b=0):
    return a + b

demo("add(2, 3)")
demo("add(10, b=5)")

# The classic bug: a wrapper that forgets to return.
def swallow(fn):
    def wrapper(*args, **kwargs):
        fn(*args, **kwargs)        # result thrown away
    return wrapper

@swallow
def mul(a, b):
    return a * b

demo("mul(6, 7)")                  # None! The decorator ate the value.

# ===========================================================================
# 4. A timing decorator
# ===========================================================================
section("4. A timing decorator")

def timed(fn):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:                   # runs even if fn raises
            ms = (time.perf_counter() - start) * 1000
            print(f"    {fn.__name__} took {ms:.2f} ms")
    return wrapper

@timed
def busy(n):
    return sum(i * i for i in range(n))

demo("busy(50_000)")

# ===========================================================================
# 5. A logging decorator with testable output
# ===========================================================================
section("5. A logging decorator with testable output")

# Printing is hard to assert on. Collect calls into a list instead.
CALLS = []

def logged(fn):
    def wrapper(*args, **kwargs):
        CALLS.append((fn.__name__, args, kwargs))
        return fn(*args, **kwargs)
    return wrapper

@logged
def restart(service, force=False):
    return f"{service} restarted"

restart("docker")
restart("nfs", force=True)
demo("CALLS")

# ===========================================================================
# 6. Decorators run at definition time, once
# ===========================================================================
section("6. Decorators run at definition time, once")

# The decorator body executes when `def` is reached -- not when you call
# the function. Watch the order of these prints.
def announce(fn):
    print(f"    decorating {fn.__name__} now")
    return fn                      # a decorator may return the SAME function

print("  before def")
@announce
def ping():
    return "pong"
print("  after def, before call")
demo("ping.__name__")              # unchanged: announce returned the original
note("Returning fn unchanged is how registration decorators work (lesson 04).")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_uppercase_result(fn):
    """
    Decorator: return a wrapper that calls fn with any arguments and returns
    its string result upper-cased.
    @ex_uppercase_result def host(): return "storage-01"   ->  host() == "STORAGE-01"
    """
    todo()


def ex_count_calls(fn):
    """
    Decorator: the returned wrapper has an attribute `calls` (starts at 0)
    that increases by 1 on every call, and still returns fn's result.
    w = ex_count_calls(lambda x: x + 1); w(1); w(2) -> 3 and w.calls == 2.
    """
    todo()


def ex_twice(fn):
    """
    Decorator: the wrapper calls fn TWICE with the same arguments and
    returns the second result. Side effects must happen twice.
    """
    todo()


def ex_retry(fn):
    """
    Decorator: call fn; if it raises ValueError try again, up to 3 attempts
    total. Return the first successful result. If all 3 attempts raise,
    let the last ValueError propagate. Other exception types propagate
    immediately (no retry).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _upper_ok():
    w = ex_uppercase_result(lambda a, b="": a + b)
    return w("na", b="s") == "STORAGE-01"


def _count_ok():
    w = ex_count_calls(lambda x: x + 1)
    first = w(1)
    second = w(2)
    return (first, second, w.calls) == (2, 3, 2)


def _twice_ok():
    hits = []
    w = ex_twice(lambda tag: hits.append(tag) or len(hits))
    return w("x") == 2 and hits == ["x", "x"]


def _retry_recovers():
    attempts = []
    def flaky():
        attempts.append(1)
        if len(attempts) < 3:
            raise ValueError("not yet")
        return "ok"
    return ex_retry(flaky)() == "ok" and len(attempts) == 3


def _retry_gives_up():
    attempts = []
    def hopeless():
        attempts.append(1)
        raise ValueError("never")
    try:
        ex_retry(hopeless)()
    except ValueError:
        return len(attempts) == 3
    return False


check("uppercase_result forwards args", _upper_ok, True)
check("count_calls counts and returns", _count_ok, True)
check("twice runs side effects twice", _twice_ok, True)
check("retry recovers on third try", _retry_recovers, True)
check("retry gives up after 3", _retry_gives_up, True)

summary()
