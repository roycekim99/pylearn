"""
functools.wraps: keeping a function's identity

A wrapper is a different function, so without help it has a different
__name__, __doc__ and signature. That breaks help(), debuggers, tracebacks,
pickling, and documentation tools. You should have done lesson 01. In real
code: every decorator you write gets @wraps, and when you stack decorators
you need to know which one runs first.
"""

import functools
import inspect

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. What breaks without wraps
# ===========================================================================
section("1. What breaks without wraps")

def naive(fn):
    def wrapper(*args, **kwargs):
        return fn(*args, **kwargs)
    return wrapper

@naive
def reboot(host: str, delay: int = 0) -> str:
    """Reboot `host` after `delay` seconds."""
    return f"rebooting {host} in {delay}s"

demo("reboot.__name__")                 # 'wrapper' -- the original name is gone
demo("reboot.__doc__")                  # None -- docstring gone
demo("reboot.__qualname__")
demo("str(inspect.signature(reboot))")  # (*args, **kwargs): useless to a reader
note("help(reboot) would show 'wrapper(*args, **kwargs)' with no docs.",
     "Tracebacks and logging that print fn.__name__ all say 'wrapper'.")

# ===========================================================================
# 2. @wraps copies the metadata across
# ===========================================================================
section("2. @wraps copies the metadata across")

def proper(fn):
    @functools.wraps(fn)                # <- decorate the WRAPPER with wraps(fn)
    def wrapper(*args, **kwargs):
        return fn(*args, **kwargs)
    return wrapper

@proper
def shutdown(host: str, delay: int = 0) -> str:
    """Shut down `host` after `delay` seconds."""
    return f"shutting down {host} in {delay}s"

demo("shutdown.__name__")
demo("shutdown.__doc__")
demo("str(inspect.signature(shutdown))")  # the ORIGINAL signature appears
demo("shutdown('storage-01', delay=5)")

# What exactly gets copied? These two tuples:
demo("functools.WRAPPER_ASSIGNMENTS")    # replaced on the wrapper
demo("functools.WRAPPER_UPDATES")        # merged (the __dict__ of attributes)

# Because __dict__ is merged, function attributes survive too:
def tagged(host):
    return host
tagged.owner = "admin"
demo("proper(tagged).owner")

# ===========================================================================
# 3. __wrapped__: a pointer back to the original
# ===========================================================================
section("3. __wrapped__: a pointer back to the original")

# wraps also sets wrapper.__wrapped__ = fn. That is how tools reach through.
demo("shutdown.__wrapped__")
demo("shutdown.__wrapped__ is not shutdown")
demo("shutdown.__wrapped__('storage-01')")      # call the undecorated version directly
demo("hasattr(reboot, '__wrapped__')")   # the naive one has no breadcrumb

# inspect.unwrap follows the chain of __wrapped__ to the very bottom.
@proper
@proper
def layered():
    return "core"

demo("inspect.unwrap(layered) is layered.__wrapped__.__wrapped__")

# ===========================================================================
# 4. inspect.signature follows __wrapped__
# ===========================================================================
section("4. inspect.signature follows __wrapped__")

# This is why the signature looked right in section 2: inspect.signature
# follows __wrapped__ by default. Pass follow_wrapped=False to see the truth.
demo("str(inspect.signature(shutdown, follow_wrapped=False))")
demo("[p.name for p in inspect.signature(shutdown).parameters.values()]")
demo("inspect.signature(shutdown).parameters['delay'].default")
note("The runtime call still goes through wrapper(*args, **kwargs);",
     "wraps only fixes what tools SEE. That is almost always enough.")

# ===========================================================================
# 5. Stacking: which decorator runs first?
# ===========================================================================
section("5. Stacking: which decorator runs first?")

def outer(fn):
    print("    applying outer")
    @functools.wraps(fn)
    def wrapper(*a, **k):
        print("    outer: before")
        result = fn(*a, **k)
        print("    outer: after")
        return result
    return wrapper

def inner(fn):
    print("    applying inner")
    @functools.wraps(fn)
    def wrapper(*a, **k):
        print("    inner: before")
        result = fn(*a, **k)
        print("    inner: after")
        return result
    return wrapper

# @outer @inner def f  ==  f = outer(inner(f))
# So `inner` is APPLIED first (bottom-up at def time) ...
@outer
@inner
def target():
    print("    target runs")
    return 42

# ... but `outer` RUNS first at call time, because it is the outermost layer.
demo("target()")
note("Mnemonic: decorators apply bottom-up, execute top-down, like an onion.",
     "Order matters when one decorator changes the type/signature, e.g.",
     "@classmethod must be outermost over @property-like decorators (lesson 03).")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_preserve(fn):
    """
    A pass-through decorator that calls fn unchanged BUT keeps fn's __name__,
    __doc__ and __wrapped__ (use functools.wraps). w = ex_preserve(greet);
    w.__name__ == "greet"; w.__wrapped__ is greet; w("x") == greet("x").
    """
    todo()


def ex_original(fn):
    """
    Given a function decorated any number of times with wraps-based
    decorators, return the innermost original function. For an undecorated
    function return it unchanged. Hint: inspect.unwrap, or loop on __wrapped__.
    """
    todo()


def ex_param_names(fn) -> list[str]:
    """
    Return the parameter names of fn, in order, seen THROUGH any wraps-based
    decorators. ex_param_names(shutdown) -> ["host", "delay"]. A function
    with no parameters -> []. Hint: inspect.signature(fn).parameters.
    """
    todo()


def ex_call_order() -> list[str]:
    """
    Define two decorators, `a` and `b`, each of which appends its own name
    to a list `trace` before calling the wrapped function, and a function
    `go` that appends "go". Stack them so that calling go() once produces
    trace == ["a", "b", "go"]. Return `trace` after that one call.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def greet(who: str) -> str:
    """Say hello."""
    return f"hello {who}"


def _preserve_ok():
    w = ex_preserve(greet)
    return (w.__name__, w.__doc__, w.__wrapped__ is greet, w("x")) == \
           ("greet", "Say hello.", True, "hello x")


check("preserve keeps metadata", _preserve_ok, True)
check("original through two layers", ex_original, lambda f: f() == "core" and f.__name__ == "layered"
      and not hasattr(f, "__wrapped__"), layered)
check("original of plain function", ex_original, greet, greet)
check("param_names through wraps", ex_param_names, ["host", "delay"], shutdown)
check("param_names no params", ex_param_names, [], layered)
check("call_order a, b, go", ex_call_order, ["a", "b", "go"])

summary()
