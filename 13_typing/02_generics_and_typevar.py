"""
Generics: TypeVar, the 3.12 [T] syntax, bounds and variance

A generic function or class works for many types while keeping the LINK
between input and output types: "whatever goes in, that comes out". You
should have done lesson 01 and know classes (Chapter 09). In real code you
need generics for containers, caches, repositories and any helper like
`first(items)` whose return type depends on its argument type.
"""

from collections.abc import Sequence, Iterable
from typing import TypeVar, Generic

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The problem a TypeVar solves
# ===========================================================================
section("1. The problem a TypeVar solves")

# `-> object` loses information: a checker can't tell first_bad([1,2]) is int.
def first_bad(items: list) -> object:
    return items[0]

# A TypeVar is a placeholder type. Using the SAME T for input and output says
# "the element type of the input is the return type". Pre-3.12 spelling:
T = TypeVar("T")

def first_old(items: Sequence[T]) -> T:
    return items[0]

demo("first_old([1, 2, 3])")
demo("first_old('abc')")              # a str is a Sequence[str] -> returns str
demo("T")
demo("type(T).__name__")

# ===========================================================================
# 2. Python 3.12: type parameters in square brackets
# ===========================================================================
section("2. Python 3.12: type parameters in square brackets")

# Same meaning, no TypeVar import, T is scoped to the function. (3.12+)
def first[T](items: Sequence[T]) -> T:
    return items[0]

demo("first(['storage-01', 'gateway-01'])")
demo("first.__type_params__")         # the type parameters, as objects

# Generic CLASS, new syntax. Pre-3.12 you would write class Box(Generic[T]).
class Box[T]:
    def __init__(self, item: T) -> None:
        self.item = item
    def get(self) -> T:
        return self.item
    def map[U](self, fn) -> "Box[U]":   # a method can add its own type param
        return Box(fn(self.item))

b = Box(42)
demo("b.get()")
demo("Box[int]")                       # parameterising creates a GenericAlias
demo("Box[int](7).get()")
demo("Box[int]('not an int').get()")   # runtime does NOT check. Checkers do.
demo("Box.__type_params__")
demo("b.map(str).get()")

# The old way still works and you'll see it in libraries:
class OldBox(Generic[T]):
    def __init__(self, item: T) -> None:
        self.item = item

demo("OldBox[str]('x').item")
demo("OldBox.__parameters__")

# ===========================================================================
# 3. Bounds and constraints
# ===========================================================================
section("3. Bounds and constraints")

# Unbounded T accepts anything -- but then you can't call methods on it.
# A BOUND says "T is some subtype of this": you may use that type's methods.
class Named:
    def __init__(self, name: str) -> None:
        self.name = name
    def __repr__(self) -> str:
        return f"Named({self.name!r})"

class Host(Named):
    pass

def rename[N: Named](obj: N, new: str) -> N:    # returns the SAME subtype it got
    obj.name = new
    return obj

demo("rename(Host('storage-01'), 'backup')")
demo("rename(Host('storage-01'), 'backup').__class__.__name__")
demo("rename.__type_params__[0].__bound__")

# CONSTRAINTS: T must be exactly one of a fixed set (not subclasses mixed).
def concat[S: (str, bytes)](a: S, b: S) -> S:
    return a + b

demo("concat('storage-01', '.lan')")
demo("concat(b'10.', b'47')")
demo("concat.__type_params__[0].__constraints__")
demo("concat('a', b'b')")             # runtime: TypeError; checker: rejects at write time

# ===========================================================================
# 4. Sequence vs list in signatures (accept wide, return narrow)
# ===========================================================================
section("4. Sequence vs list in signatures (accept wide, return narrow)")

# `list[int]` as a PARAMETER rejects tuples, ranges, and -- for a checker --
# even list[bool]. Ask only for what you use: Sequence (indexing + len) or
# Iterable (just a for-loop).
def total_list(xs: list[int]) -> int:
    return sum(xs)

def total(xs: Iterable[int]) -> int:
    return sum(xs)

demo("total((1, 2, 3))")               # tuple: fine for Iterable
demo("total(range(4))")
demo("total({5, 6})")
note("Runtime accepts all of these for total_list too, but a checker would",
     "reject tuple/range/set for list[int]. Be liberal in what you accept.")

# ===========================================================================
# 5. Variance, the intuition
# ===========================================================================
section("5. Variance, the intuition")

# Is a list[Host] a list[Named]? Your gut says yes (every Host is Named).
# But if it were, this would be allowed -- and it puts a non-Host in a list
# of Hosts:
def add_default(items: list[Named]) -> None:
    items.append(Named("default"))

hosts: list[Host] = [Host("storage-01")]
add_default(hosts)                    # Python runs it ...
demo("[type(h).__name__ for h in hosts]")   # ... and now hosts lies about its contents
note("That is why list is INVARIANT: list[Host] is not a list[Named].",
     "Sequence is read-only, so it is COVARIANT: Sequence[Host] IS a",
     "Sequence[Named]. Another reason to accept Sequence/Iterable, not list.",
     "Callable is contravariant in its arguments -- same idea, mirrored.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_last[T](items: Sequence[T], default: T) -> T:
    """
    Return the last element of items, or `default` if empty. Keep the generic
    signature as written (it is correct): ex_last([1, 2], 0) -> 2;
    ex_last("", "?") -> "?".
    """
    todo()


def ex_make_stack():
    """
    Define and return a generic class Stack[T] (3.12 syntax) with methods
    push(item) -> None, pop() -> T (raises IndexError when empty), and
    __len__. The check verifies Stack.__type_params__ has one entry named "T".
    """
    todo()


def ex_type_param_names(obj) -> tuple[str, ...]:
    """
    Return the names of the type parameters of a generic function or class,
    as a tuple of strings. Non-generic objects -> ().
    ex_type_param_names(Box) -> ("T",); ex_type_param_names(len) -> ().
    Hint: __type_params__ (3.12+); use getattr with a default.
    """
    todo()


def ex_longest[S: Sequence](seqs: Iterable[S]) -> S | None:
    """
    Return the longest sequence from an iterable of sequences, or None if
    there are none. ex_longest(["app-01", "storage-01", "gateway-01"]) -> "storage-01".
    Must work on a one-shot iterator (a generator), so don't iterate twice.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _stack_ok():
    Stack = ex_make_stack()
    s = Stack()
    s.push("storage-01"); s.push("gateway-01")
    popped = s.pop()
    names = tuple(p.__name__ for p in getattr(Stack, "__type_params__", ()))
    try:
        Stack().pop()
        return False
    except IndexError:
        pass
    return names == ("T",) and popped == "gateway-01" and len(s) == 1


check("last", ex_last, 2, [1, 2], 0)
check("last empty uses default", ex_last, "?", "", "?")
check("make_stack is generic and works", _stack_ok, True)
check("type_param_names Box", ex_type_param_names, ("T",), Box)
check("type_param_names concat", ex_type_param_names, ("S",), concat)
check("type_param_names len", ex_type_param_names, (), len)
check("longest", ex_longest, "storage-01", ["app-01", "storage-01", "gateway-01"])
check("longest from generator", ex_longest, (1, 2, 3), (t for t in [(1,), (1, 2, 3), (9,)]))
check("longest empty", ex_longest, None, [])

summary()
