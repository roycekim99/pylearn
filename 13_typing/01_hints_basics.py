"""
Type hints: documentation Python stores but never enforces

A hint like `def f(x: int) -> str` records what you INTEND. The interpreter
stores it and otherwise does nothing with it. You should know functions
(Chapter 04) and the builtin collections (Chapter 03). In real code hints
pay for themselves through editor autocompletion, catching None bugs with
a checker, and making a signature readable without opening the body.
"""

import inspect
import sys
from typing import Any, Optional

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Annotating parameters, returns and variables
# ===========================================================================
section("1. Annotating parameters, returns and variables")

# `name: type` after a parameter, `-> type` before the colon for the return.
def ping(host: str, count: int = 3) -> bool:
    return count > 0 and host != ""

demo("ping('storage-01')")
# The annotations are stored on the function object as a dict:
demo("ping.__annotations__")
# (3.14+: this dict is built lazily on first access -- see lesson 05.)

# Variables can be annotated too. A bare annotation creates NO variable:
uptime: float = 99.9
cpu_temp: float                # declared, not assigned
demo("uptime")
demo("cpu_temp")               # NameError: annotation alone assigns nothing
demo("inspect.get_annotations(sys.modules[__name__])")

# ===========================================================================
# 2. Hints are NOT enforced
# ===========================================================================
section("2. Hints are NOT enforced")

# Python does not check hints when you call the function. Wrong types go
# straight through and fail (or worse, succeed) somewhere inside.
def double(n: int) -> int:
    return n * 2

demo("double(21)")
demo("double('ab')")           # no error: str * 2 works
demo("double([1])")            # a list! Still no error
demo("double(None)")           # TypeError -- from the *, not from the hint
note("A type CHECKER (lesson 05) flags all three bad calls without running",
     "the code. The interpreter never will. Hints are documentation + tooling.")

# ===========================================================================
# 3. Builtin generics: list[int], dict[str, float], tuple[...]
# ===========================================================================
section("3. Builtin generics: list[int], dict[str, float], tuple[...]")

# Since 3.9 the builtin types accept [] for their contents. No import needed.
def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0

def load(readings: dict[str, float]) -> list[tuple[str, float]]:
    return sorted(readings.items(), key=lambda kv: kv[1])

demo("mean([71.5, 48.0])")
demo("load({'storage-01': 71.5, 'app-01': 48.0})")

# tuple is special: fixed shape vs any length of the same type.
coords: tuple[float, float] = (37.5, 127.0)       # exactly two floats
ports: tuple[int, ...] = (22, 80, 443)             # any number of ints
demo("coords, ports")
demo("list[int]")              # the hint itself is an object: a GenericAlias
demo("list[int] == list[int]")
demo("isinstance([1], list[int])")   # TypeError: can't isinstance a parameterised type
note("typing.List, typing.Dict etc. are the pre-3.9 spellings. Don't write",
     "them in new code; you will still SEE them in older libraries.")

# ===========================================================================
# 4. Optional values: X | None
# ===========================================================================
section("4. Optional values: X | None")

# "Either a str or None". Since 3.10 write it with |. Optional[str] is the
# older spelling and means exactly the same (it is NOT 'optional argument').
def find_ip(host: str) -> str | None:
    table = {"storage-01": "10.20.1.5", "gateway-01": "10.20.1.3"}
    return table.get(host)

demo("find_ip('storage-01')")
demo("find_ip('toaster')")
demo("Optional[str] == (str | None)")
demo("str | None")             # a types.UnionType object at runtime
demo("isinstance(None, str | None)")   # unions DO work with isinstance (3.10+)

# A union is the common bug-finder: a checker forces you to handle None.
def ip_len(host: str) -> int:
    ip = find_ip(host)
    return len(ip)             # checker: "ip may be None" -- and it's right:

demo("ip_len('toaster')")

# ===========================================================================
# 5. Any, object, and type aliases
# ===========================================================================
section("5. Any, object, and type aliases")

# Any switches checking OFF for that value: anything goes in, anything goes
# out. object is the opposite: anything goes in, but you can't do much.
def log(msg: Any) -> None:
    print("   ", msg)

log("text"); log(42)

# An alias gives a long hint a name. Plain assignment works everywhere;
# the `type` statement (3.12+) is the explicit, lazily-evaluated form.
HostTable = dict[str, list[int]]                      # plain alias
type Reading = tuple[str, float]                      # 3.12+ `type` statement

def open_ports(table: HostTable, host: str) -> list[int]:
    return table.get(host, [])

demo("open_ports({'storage-01': [22, 2049]}, 'storage-01')")
demo("HostTable")
demo("Reading")                # a TypeAliasType object
demo("Reading.__value__")      # evaluated on demand
note("Use aliases for hints you write more than twice, or that encode a",
     "domain idea ('Reading') rather than a shape ('tuple[str, float]').")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_mean(values: list[float]) -> float:
    """Return the arithmetic mean of values; 0.0 for an empty list.
    ex_mean([1.0, 2.0, 6.0]) -> 3.0"""
    todo()


def ex_first_or_none(items: list[str]) -> str | None:
    """Return the first item, or None if the list is empty."""
    todo()


def ex_parse_kv(text: str) -> dict[str, int]:
    """
    Parse "a=1,b=2" into {"a": 1, "b": 2}. Empty string -> {}. Whitespace
    around keys/values is stripped: "x = 5" -> {"x": 5}.
    """
    todo()


def ex_annotations_of(fn) -> dict[str, Any]:
    """
    Return fn's annotations as a dict (parameter names and "return" mapped
    to the annotation objects). For a function with no annotations -> {}.
    ex_annotations_of(ping) -> {"host": str, "count": int, "return": bool}
    Hint: inspect.get_annotations(fn) or fn.__annotations__.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("mean", ex_mean, 3.0, [1.0, 2.0, 6.0])
check("mean empty", ex_mean, 0.0, [])
check("first_or_none", ex_first_or_none, "storage-01", ["storage-01", "gateway-01"])
check("first_or_none empty", ex_first_or_none, None, [])
check("parse_kv", ex_parse_kv, {"a": 1, "b": 2}, "a=1,b=2")
check("parse_kv spaces", ex_parse_kv, {"x": 5}, "x = 5")
check("parse_kv empty", ex_parse_kv, {}, "")
check("annotations_of ping", ex_annotations_of, {"host": str, "count": int, "return": bool}, ping)
check("annotations_of plain", ex_annotations_of, {}, lambda a, b: a)

summary()
