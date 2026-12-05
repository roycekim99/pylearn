"""
Decorators with arguments and class-based decorators

`@retry(times=3)` is not a decorator: it is a CALL that returns one. That
one extra level of nesting is the whole secret. You should have done
lessons 01-02 and know `functools.partial` (11/03). In real code you'll
write decorator factories for timeouts, retries, permissions, and you'll
hit the classmethod/staticmethod ordering rule the first time you decorate
a method.
"""

import functools
from functools import partial, wraps

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Three levels: factory -> decorator -> wrapper
# ===========================================================================
section("1. Three levels: factory -> decorator -> wrapper")

# repeat(n) is a FACTORY: it builds and returns a decorator configured by n.
def repeat(n):
    def decorator(fn):                     # the real decorator
        @wraps(fn)
        def wrapper(*args, **kwargs):      # the replacement function
            result = None
            for _ in range(n):
                result = fn(*args, **kwargs)
            return result
        return wrapper
    return decorator

# @repeat(3) runs in two steps: first repeat(3) is CALLED, then the result
# is applied to the function. Identical to: blink = repeat(3)(blink)
@repeat(3)
def blink(led):
    print(f"    blink {led}")
    return led

demo("blink('green')")

# ===========================================================================
# 2. The classic mistake: forgetting the parentheses
# ===========================================================================
section("2. The classic mistake: forgetting the parentheses")

# @repeat with no () passes the FUNCTION as n. No error yet ...
@repeat
def oops():
    return "never"

demo("oops")                                # it's the inner `decorator`, waiting for fn
demo("oops()")                              # TypeError: missing argument 'fn'
note("Lesson: a factory used without () silently returns the wrong layer.")

# ===========================================================================
# 3. A decorator that works both as @dec and @dec(args)
# ===========================================================================
section("3. A decorator that works both as @dec and @dec(args)")

# Pattern: fn is None when called with arguments only. Return a partial of
# ourselves with the options bound; Python then calls that with fn.
# Make the options keyword-only (the `*`) so a function can never be
# mistaken for an option.
def tagged(fn=None, *, tag="INFO"):
    if fn is None:                          # called as @tagged(tag=...)
        return partial(tagged, tag=tag)
    @wraps(fn)                              # called as @tagged  (fn is the function)
    def wrapper(*args, **kwargs):
        return f"[{tag}] {fn(*args, **kwargs)}"
    return wrapper

@tagged
def plain():
    return "disk ok"

@tagged(tag="WARN")
def warned():
    return "disk 91%"

demo("plain()")
demo("warned()")
demo("tagged(tag='X')")                     # the intermediate partial object

# ===========================================================================
# 4. Class-based decorators: __call__ gives you state
# ===========================================================================
section("4. Class-based decorators: __call__ gives you state")

# Any object with __call__ can decorate. A class is handy when the wrapper
# needs state you want to inspect from outside (counts, history, a cache).
class CountCalls:
    def __init__(self, fn):
        functools.update_wrapper(self, fn)  # wraps() for objects
        self.fn = fn
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        return self.fn(*args, **kwargs)

@CountCalls
def poll(host):
    return f"{host} up"

poll("storage-01"); poll("gateway-01"); poll("storage-01")
demo("poll.count")
demo("poll.__name__")                       # thanks to update_wrapper
demo("type(poll).__name__")                 # poll is now a CountCalls instance

# A class-based FACTORY takes the arguments in __init__ and the function in
# __call__ (returning a wrapper), e.g. @Prefix(">> "). Same shape as section 1.
note("Gotcha: a CountCalls INSTANCE on a method won't receive self, because",
     "it lacks __get__ (plain functions have one). Chapter 17 (descriptors).")

# ===========================================================================
# 5. Decorating methods, classmethod and staticmethod
# ===========================================================================
section("5. Decorating methods, classmethod and staticmethod")

# A function decorator works on methods unchanged: `self` is just args[0].
def logged(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print(f"    call {fn.__qualname__} args={args[1:]}")
        return fn(*args, **kwargs)
    return wrapper

class Storage01:
    def __init__(self, name):
        self.name = name

    @logged
    def mount(self, share):
        return f"{self.name}:/{share}"

    # RULE: @classmethod / @staticmethod go OUTERMOST. They return descriptor
    # objects, not functions; the function decorator must sit underneath.
    @classmethod
    @logged
    def default(cls):
        return cls("storage-01")

demo("Storage01('backup').mount('media')")
demo("Storage01.default().name")

# The wrong order: logged receives a classmethod OBJECT, which is not callable.
def try_wrong_order():
    class Bad:
        @logged
        @classmethod
        def make(cls):
            return cls()
    return Bad.make()

demo("try_wrong_order()")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_repeat(n: int):
    """
    Decorator FACTORY: ex_repeat(n) returns a decorator whose wrapper calls
    the function n times and returns the list of results.
    ex_repeat(3)(lambda: 1)() -> [1, 1, 1].  n == 0 -> [].
    """
    todo()


def ex_clamp(lo: float, hi: float):
    """
    Decorator factory: the wrapped function's numeric result is clamped into
    [lo, hi]. ex_clamp(0, 100)(lambda: 150)() -> 100;  (lambda: -5) -> 0;
    42 stays 42. Keep the function's __name__ (use wraps).
    """
    todo()


def ex_prefix(fn=None, *, text="> "):
    """
    Dual-use decorator. Both forms must work:
        @ex_prefix              -> result becomes "> " + result
        @ex_prefix(text="## ")  -> result becomes "## " + result
    Hint: fn is None in the second form; return a partial of ex_prefix.
    """
    todo()


def ex_make_call_counter():
    """
    Return a CLASS (not an instance) usable as a decorator: Cls(fn) is
    callable, forwards arguments and return value to fn, and has an
    attribute `count` with the number of calls so far. Keep fn's __name__
    (hint: functools.update_wrapper(self, fn)).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _clamp_ok():
    def temp(x):
        return x
    c = ex_clamp(0, 100)(temp)
    return (c(150), c(-5), c(42), c.__name__) == (100, 0, 42, "temp")


def _prefix_ok():
    @ex_prefix
    def a():
        return "a"

    @ex_prefix(text="## ")
    def b():
        return "b"
    return (a(), b()) == ("> a", "## b")


def _counter_class_ok():
    Cls = ex_make_call_counter()
    def add(a, b):
        return a + b
    f = Cls(add)
    f(1, 2)
    return isinstance(f, Cls) and f(2, b=3) == 5 and f.count == 2 and f.__name__ == "add"


check("repeat 3 times", lambda: ex_repeat(3)(lambda: 1)(), [1, 1, 1])
check("repeat zero times", lambda: ex_repeat(0)(lambda: 1)(), [])
check("clamp both ends, keeps name", _clamp_ok, True)
check("prefix works with and without ()", _prefix_ok, True)
check("make_call_counter class decorator", _counter_class_ok, True)

summary()
