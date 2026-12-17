"""
Protocols: duck typing with a name (structural typing)

Python has always cared about what an object CAN DO, not what it inherits
from. `Protocol` lets you write that down: "anything with a .ping() method".
You should know ABCs (Chapter 09) and lesson 02. In real code Protocols
let you type third-party or builtin objects you can't subclass, and keep
your functions accepting the widest sensible set of inputs.
"""

from collections.abc import Callable, Iterable, Iterator, Sequence
from typing import Protocol, runtime_checkable, SupportsFloat, SupportsIndex, SupportsAbs

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Duck typing, the informal version
# ===========================================================================
section("1. Duck typing, the informal version")

class Storage01:
    def ping(self) -> str: return "storage-01: 1 ms"

class Printer:                      # unrelated class, same method
    def ping(self) -> str: return "printer: 40 ms"

class Rock:
    pass

def check_all(devices):
    return [d.ping() for d in devices]

demo("check_all([Storage01(), Printer()])")
demo("check_all([Rock()])")         # AttributeError at the point of use
note("Works, but nothing TELLS the reader or a checker what `devices` needs.")

# ===========================================================================
# 2. Protocol: write the duck down
# ===========================================================================
section("2. Protocol: write the duck down")

# A Protocol lists the methods/attributes required. Classes don't inherit
# from it; they conform by having the right members. This is *structural*
# typing (vs *nominal*: 'is a subclass of').
class Pingable(Protocol):
    def ping(self) -> str: ...      # body is literally `...`

def check_typed(devices: Iterable[Pingable]) -> list[str]:
    return [d.ping() for d in devices]

demo("check_typed([Storage01(), Printer()])")
note("A checker now rejects check_typed([Rock()]) before you run it.",
     "Storage01 never mentions Pingable -- that is the point.")

# ===========================================================================
# 3. runtime_checkable: isinstance against a Protocol
# ===========================================================================
section("3. runtime_checkable: isinstance against a Protocol")

# By default Protocols are for checkers only. @runtime_checkable enables
# isinstance(), which checks that the member NAMES exist (not signatures).
@runtime_checkable
class Closable(Protocol):
    def close(self) -> None: ...

import io
demo("isinstance(io.StringIO(), Closable)")
demo("isinstance(Storage01(), Closable)")
demo("isinstance(Pingable, type)")
demo("isinstance(Storage01(), Pingable)")        # TypeError: not runtime_checkable

# It only checks presence. This 'close' takes an argument: still passes.
class Sloppy:
    def close(self, force): ...
demo("isinstance(Sloppy(), Closable)")

# Protocols with data members work with isinstance but NOT issubclass:
@runtime_checkable
class HasName(Protocol):
    name: str

demo("isinstance(Storage01, HasName)")           # the class object has no .name
demo("issubclass(Storage01, HasName)")           # TypeError for non-method protocols
demo("isinstance(type('X', (), {'name': 'x'})(), HasName)")

# ===========================================================================
# 4. Callable, Iterable, Iterator, Sequence
# ===========================================================================
section("4. Callable, Iterable, Iterator, Sequence")

# Callable[[arg types], return type]. Import from collections.abc (3.9+).
Handler = Callable[[str, int], bool]

def run(handler: Handler, host: str) -> bool:
    return handler(host, 3)

demo("run(lambda h, n: len(h) > n, 'app-01')")
# Callable[..., bool] means 'any arguments'. Callable alone means any callable.

# Pick the least demanding input type:
#   Iterable[T]  you only loop over it once (lists, sets, generators, files)
#   Iterator[T]  you call next() on it / it is already a generator
#   Sequence[T]  you index or len() it (list, tuple, str, range)
def count_up(items: Iterable[float]) -> int:        # accepts a generator too
    return sum(1 for x in items if x > 0)

def peek(items: Iterator[float]) -> float | None:   # consumes one element
    return next(items, None)

def middle(items: Sequence[float]) -> float:        # needs len + indexing
    return items[len(items) // 2]

gen = (t for t in [71.5, -1.0, 48.0])
demo("count_up([71.5, -1.0, 48.0])")
demo("peek(gen)")
demo("middle((1, 2, 3))")
demo("middle(gen)")                       # a generator can't be indexed: TypeError
note("Return the NARROW type you actually build (list[str]) and accept the",
     "WIDE one you actually need (Iterable[str]). Callers thank you.")

# ===========================================================================
# 5. SupportsX: the stdlib's own tiny protocols
# ===========================================================================
section("5. SupportsX: the stdlib's own tiny protocols")

# typing ships Protocols for dunder-based abilities: SupportsInt, SupportsFloat,
# SupportsIndex, SupportsAbs, SupportsRound, SupportsBytes, SupportsComplex.
demo("isinstance(3.5, SupportsFloat)")
demo("isinstance('3.5', SupportsFloat)")   # str has no __float__
demo("isinstance(True, SupportsIndex)")    # bool -> int -> __index__
demo("isinstance(-2, SupportsAbs)")

class Celsius:
    def __init__(self, c): self.c = c
    def __float__(self): return float(self.c)

def as_float(x: SupportsFloat) -> float:
    return float(x)

demo("as_float(Celsius(21.5))")
demo("isinstance(Celsius(0), SupportsFloat)")

# ===========================================================================
# 6. Protocol or ABC?
# ===========================================================================
section("6. Protocol or ABC?")

note("Protocol: you don't control the classes (builtins, other libraries),",
     "  you want zero coupling, and the contract is 1-3 methods.",
     "ABC: you own the hierarchy, want to SHARE implementation (mixins),",
     "  need register(), or want instantiation of incomplete classes to fail.",
     "Both can be combined: an ABC can also be a Protocol's conformant.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_protocol():
    """
    Define and return a @runtime_checkable Protocol class requiring a method
    `describe(self) -> str`. isinstance(obj, P) must be True for any object
    with a describe method and False otherwise.
    """
    todo()


def ex_total(items: Iterable[SupportsFloat]) -> float:
    """
    Sum float(x) over items. Must work for a one-shot generator and for
    objects like Celsius that define __float__. Empty -> 0.0.
    ex_total([1, 2.5, Celsius(0.5)]) -> 4.0
    """
    todo()


def ex_apply_all(funcs: Iterable[Callable[[int], int]], x: int) -> list[int]:
    """Return [f(x) for each f in funcs], in order. ex_apply_all([abs, lambda v: v * 2], -3) -> [3, -6]."""
    todo()


def ex_implements(obj, *names: str) -> bool:
    """
    Structural check by hand: True if obj has ALL the given attribute names
    and each one is callable. ex_implements(Storage01(), "ping") -> True;
    ex_implements(Storage01(), "ping", "close") -> False; no names -> True.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _protocol_ok():
    P = ex_make_protocol()
    class Good:
        def describe(self): return "ok"
    return (isinstance(Good(), P), isinstance(Rock(), P), getattr(P, "_is_protocol", False)) == (True, False, True)


check("make_protocol structural isinstance", _protocol_ok, True)
check("total mixed", ex_total, 4.0, [1, 2.5, Celsius(0.5)])
check("total generator", ex_total, 3.0, (x for x in [1, 2]))
check("total empty", ex_total, 0.0, [])
check("apply_all", ex_apply_all, [3, -6], [abs, lambda v: v * 2], -3)
check("implements one", ex_implements, True, Storage01(), "ping")
check("implements missing", ex_implements, False, Storage01(), "ping", "close")
check("implements non-callable attr", ex_implements, False, Celsius(1), "c")
check("implements no names", ex_implements, True, Rock())

summary()
