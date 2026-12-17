"""
functools: partial, lru_cache, singledispatch, cmp_to_key

functools is a small module of higher-order helpers you will use weekly.
You should know closures exist (lesson 01) and how dunder methods work
(Chapter 09). In real code: partial pre-fills arguments so a callback fits
an API; lru_cache turns a slow pure function into a fast one with one line;
singledispatch gives you type-based overloading without an if/elif chain.
"""

import functools
from functools import partial, lru_cache, cache, singledispatch, cmp_to_key, total_ordering

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. partial: pre-fill some arguments
# ===========================================================================
section("1. partial: pre-fill some arguments")

# int(text, base) with base fixed to 2 becomes a one-argument function.
from_binary = partial(int, base=2)
demo("from_binary('1011')")
demo("from_binary('11111111')")

# Positional arguments are filled left to right.
def power(base, exp):
    return base ** exp

square = partial(power, exp=2)
two_to = partial(power, 2)           # fills `base`
demo("square(9)")
demo("two_to(10)")
# A partial object remembers what it wraps.
demo("square.func is power")
demo("two_to.args, square.keywords")
note("Why not a lambda? partial is introspectable, picklable and slightly",
     "faster. lambda x: power(x, 2) is fine too; both are idiomatic.")

# partialmethod is the same idea inside a class body:
#     on = functools.partialmethod(set_state, True)

# ===========================================================================
# 2. lru_cache / cache: remember results of pure functions
# ===========================================================================
section("2. lru_cache / cache: remember results of pure functions")

calls = 0

@lru_cache(maxsize=128)
def fib(n):
    global calls
    calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)

demo("fib(30)")
demo("calls")                         # 31 calls instead of ~2.7 million
demo("fib.cache_info()")              # hits, misses, maxsize, currsize
fib(30)                               # a second call is a pure cache hit
demo("fib.cache_info().hits")
fib.cache_clear()                     # forget everything

# @cache (3.9+) is lru_cache(maxsize=None): unbounded, slightly faster.
@cache
def slow_lookup(host):
    return f"{host} -> 10.20.1.x"

demo("slow_lookup('storage-01')")

# Arguments become dict keys, so they must be hashable:
demo("slow_lookup(['storage-01', 'gateway-01'])")
note("Only cache PURE functions (same args -> same result). Caching a sensor",
     "read would freeze it forever. maxsize evicts Least Recently Used entries.")

# ===========================================================================
# 3. wraps: a preview
# ===========================================================================
section("3. wraps: a preview")

# Decorators (Chapter 12) replace a function with a wrapper. Without
# functools.wraps the wrapper loses the original's name and docstring:
def noisy(fn):
    @functools.wraps(fn)              # copies __name__, __doc__, etc. onto wrapper
    def wrapper(*args, **kwargs):
        return fn(*args, **kwargs)
    return wrapper

@noisy
def restart(service):
    """Restart a systemd service."""
    return f"restarting {service}"

demo("restart.__name__")
demo("restart.__doc__")
note("Lesson 12/02 shows exactly what breaks without wraps.")

# ===========================================================================
# 4. singledispatch: pick an implementation by argument type
# ===========================================================================
section("4. singledispatch: pick an implementation by argument type")

# One generic function; register specialised versions per type of the FIRST
# argument. Cleaner than isinstance chains, and extensible from other modules.
@singledispatch
def describe(obj):
    return f"something: {obj!r}"

@describe.register
def _(obj: int):                      # type is read from the annotation (3.7+)
    return f"int with {obj.bit_length()} bits"

@describe.register(list)              # or passed explicitly
def _(obj):
    return f"list of {len(obj)}"

@describe.register
def _(obj: str):
    return f"str {obj!r} ({len(obj)} chars)"

demo("describe(255)")
demo("describe(['storage-01', 'gateway-01'])")
demo("describe('app-01')")
demo("describe(3.5)")                 # no float handler -> falls back to the base
demo("describe(True)")                # bool subclasses int -> int handler
demo("sorted(t.__name__ for t in describe.registry)")
note("functools.singledispatchmethod does the same for methods in a class.")

# ===========================================================================
# 5. cmp_to_key and total_ordering
# ===========================================================================
section("5. cmp_to_key and total_ordering")

# Old-style comparison functions return negative / zero / positive.
# sorted() wants a key function, so cmp_to_key adapts one to the other.
def by_version(a, b):
    pa = [int(x) for x in a.split(".")]
    pb = [int(x) for x in b.split(".")]
    return (pa > pb) - (pa < pb)     # -1, 0 or 1

versions = ["1.10.0", "1.2.3", "1.9.12", "1.2.10"]
demo("sorted(versions)")              # string order: '1.10' < '1.2' -- wrong!
demo("sorted(versions, key=cmp_to_key(by_version))")
note("Usually a key function is simpler: key=lambda v: [int(x) for x in v.split('.')]",
     "cmp_to_key is for when you are HANDED a comparison function.")

# total_ordering (Chapter 09 recap): define __eq__ + ONE of < <= > >=; it fills in the rest.
@total_ordering
class Version:
    def __init__(self, text):
        self.parts = tuple(int(x) for x in text.split("."))
    def __eq__(self, other):
        return self.parts == other.parts
    def __lt__(self, other):
        return self.parts < other.parts
    def __repr__(self):
        return "v" + ".".join(map(str, self.parts))

demo("Version('1.10') > Version('1.9')")     # __gt__ was generated
demo("sorted([Version('2.0'), Version('1.10'), Version('1.9')])")
note("functools.reduce lives here too -- lesson 02 covered it.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_greeter(greeting: str):
    """
    Use functools.partial to build a one-argument function from `template`
    (defined below) with `greeting` pre-filled, and return that partial.
    ex_make_greeter("Hi")("Admin") -> "Hi, Admin!"
    The check verifies the result really IS a functools.partial object.
    """
    todo()


def template(greeting: str, name: str) -> str:
    return f"{greeting}, {name}!"


def ex_cached_square():
    """
    Return a function that squares its argument AND is wrapped in lru_cache
    (or cache). Calling it twice with the same argument must register a
    cache hit: fn(4) == 16, then fn(4) again -> fn.cache_info().hits == 1.
    """
    todo()


def ex_make_describer():
    """
    Build and return a singledispatch function `kind(obj)` that returns
    "int" for ints, "text" for strs, "seq" for lists AND tuples, and
    "other" for anything else. kind(3) -> "int", kind((1,)) -> "seq".
    Hint: a tuple handler and a list handler can share one function body.
    """
    todo()


def ex_sort_versions(versions: list[str]) -> list[str]:
    """
    Sort dotted version strings numerically: ["1.10", "1.9", "1.2"] ->
    ["1.2", "1.9", "1.10"]. Use cmp_to_key with a compare function OR a key
    function returning a tuple of ints — both are valid. Empty list -> [].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("make_greeter is a partial",
      lambda: isinstance(ex_make_greeter("Hi"), functools.partial), True)
check("make_greeter result",
      lambda: ex_make_greeter("Hi")("Admin"), "Hi, Admin!")


def _cached_ok():
    fn = ex_cached_square()
    first = fn(4)
    second = fn(4)
    return first == second == 16 and fn.cache_info().hits == 1


check("cached_square caches", _cached_ok, True)


def _describer_ok():
    kind = ex_make_describer()
    return ([kind(3), kind("x"), kind([1]), kind((1,)), kind(2.5)]
            == ["int", "text", "seq", "seq", "other"]
            and hasattr(kind, "register"))


check("make_describer dispatches", _describer_ok, True)
check("sort_versions", ex_sort_versions, ["1.2", "1.9", "1.10"], ["1.10", "1.9", "1.2"])
check("sort_versions mixed depth", ex_sort_versions, ["0.9", "1.0.1", "1.2"], ["1.2", "0.9", "1.0.1"])
check("sort_versions empty", ex_sort_versions, [], [])

summary()
