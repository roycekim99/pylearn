"""
Type hints: a first look

Annotations on parameters, returns and variables; why Python ignores them
at runtime; `list[int]`, `dict[str, float]`, `X | None`; where they are
stored; and why editors and type checkers love them. You should know
lesson 01 and the collection types. Hints are the single cheapest way to
make code self-documenting and catch bugs before running — chapter 13
goes deep.
"""

import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Annotations are metadata, not enforcement
# ===========================================================================
section("1. Annotations are metadata, not enforcement")

# `name: type` after a parameter and `-> type` before the colon are HINTS.
# Python stores them and otherwise ignores them completely.
def ping(host: str, count: int = 3) -> str:
    return f"ping -c {count} {host}"

demo("ping('storage-01')")
demo("ping(12345, count='many')")    # wrong types, no error — hints don't check
demo("ping.__annotations__")         # where the hints live (a plain dict)
note("Nothing checks hints at runtime unless YOU do. Tools like mypy and",
     "pyright check them statically; editors use them for autocompletion.")

# ===========================================================================
# 2. Basic hints
# ===========================================================================
section("2. Basic hints")

# Builtin types are hints. Since 3.9 the collection types take parameters
# directly: list[int], dict[str, float], tuple[int, str], set[str].
def mean(values: list[float]) -> float:
    return sum(values) / len(values)

def ip_table(hosts: list[str]) -> dict[str, str]:
    return {h: f"10.20.1.{i}" for i, h in enumerate(hosts, start=10)}

def endpoint() -> tuple[str, int]:            # fixed-shape tuple
    return "storage-01", 22

def all_ports() -> tuple[int, ...]:           # variable-length tuple
    return (22, 80, 443)

demo("mean([1, 2, 3])")
demo("ip_table(['storage-01', 'build-01'])")
demo("endpoint.__annotations__")
demo("all_ports.__annotations__['return']")

# Variables can be annotated too. An annotation WITHOUT a value declares
# the name for the checker but does NOT create the variable:
retries: int = 3
pending: list[str]                   # annotation only
demo("retries")
demo("pending")                      # NameError — it was never assigned
demo("sys.modules[__name__].__annotations__['pending']")   # ...but the hint is recorded

# ===========================================================================
# 3. Optional values: X | None
# ===========================================================================
section("3. Optional values: X | None")

# A function that might return nothing says so. `str | None` (3.10+) reads
# as "a str, or None". Older code writes Optional[str] from typing.
def find_ip(hosts: dict[str, str], name: str) -> str | None:
    return hosts.get(name)

demo("find_ip({'storage-01': '10.20.1.5'}, 'storage-01')")
demo("find_ip({'storage-01': '10.20.1.5'}, 'hv-01')")
demo("find_ip.__annotations__['return']")
demo("int | None")                   # the union is itself an object (types.UnionType)
demo("isinstance(None, int | None)") # and isinstance understands it
note("A `-> X | None` return is a promise that callers must handle None.",
     "Checkers flag `find_ip(...).upper()` as a possible None error.")

# ===========================================================================
# 4. Return hints: None, no return, and procedures
# ===========================================================================
section("4. Return hints: None, no return, and procedures")

def restart(service: str) -> None:   # "returns nothing" — a procedure
    print(f"  restarting {service}")

def noop(service: str):              # unannotated return = checker assumes Any
    pass

restart("immich")
demo("restart.__annotations__")
demo("noop.__annotations__")
demo("restart('x') is None")

# ===========================================================================
# 5. Why hints pay off
# ===========================================================================
section("5. Why hints pay off")

# 1. Documentation that can't go stale as easily as a comment.
# 2. Autocompletion: the editor knows `.upper()` exists on a str param.
# 3. Static checking: this line is a bug a checker finds BEFORE running:
#        mean("1,2,3")      # Argument 1 has incompatible type "str"
# 4. Refactoring safety: change a return type, see every broken caller.

# You can still check types yourself when input comes from outside:
def port_from_env(value: str) -> int | None:
    return int(value) if value.isdigit() else None

demo("port_from_env('8080')")
demo("port_from_env('eighty')")

# ===========================================================================
# 6. Aliases, and what is coming
# ===========================================================================
section("6. Aliases, and what is coming")

# 3.12+: the `type` statement names a complex hint.
type HostMap = dict[str, list[int]]          # Python 3.12+ syntax
# Pre-3.12 you'd write:  HostMap = dict[str, list[int]]
open_ports: HostMap = {"storage-01": [22, 443]}
demo("open_ports")
demo("HostMap")                      # a TypeAliasType object, lazily evaluated
demo("HostMap.__value__")

note("Chapter 13 covers: Callable, TypedDict, Protocol, generics with",
     "TypeVar / the 3.12 `def f[T]` syntax, Literal, and running mypy.",
     "Also: `from __future__ import annotations` makes hints into strings;",
     "3.14 defers evaluation of annotations natively (PEP 649).")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_annotated_add(a, b):
    """
    Add type hints so that the annotations dict is exactly
    {'a': int, 'b': int, 'return': int}, and return a + b.
    (Change the def line too, not just the body.)
    ex_annotated_add(2, 3) -> 5.
    """
    todo()


def ex_first_or_none(items):
    """
    Return the first item of a list of strings, or None when empty.
    Hint the parameter as list[str] and the return as str | None.
    ex_first_or_none(['storage-01', 'build-01']) -> 'storage-01'; ex_first_or_none([]) -> None.
    """
    todo()


def ex_param_hints(fn) -> dict:
    """
    Return fn's parameter annotations WITHOUT the 'return' entry.
    ex_param_hints(ping) -> {'host': str, 'count': int}. A function with
    no annotations -> {}.
    """
    todo()


def ex_parse_port(text):
    """
    Return int(text) if text is all digits and 1 <= value <= 65535, else
    None. Hint it as (text: str) -> int | None.
    ex_parse_port('8080') -> 8080; ex_parse_port('0') -> None;
    ex_parse_port('ssh') -> None.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("annotated_add value", ex_annotated_add, 5, 2, 3)
check("annotated_add hints", lambda: (ex_annotated_add(1, 1), ex_annotated_add.__annotations__)[1],
      {"a": int, "b": int, "return": int})
check("first_or_none", ex_first_or_none, "storage-01", ["storage-01", "build-01"])
check("first_or_none empty", ex_first_or_none, None, [])
check("first_or_none hints", lambda: (ex_first_or_none([]), ex_first_or_none.__annotations__)[1],
      {"items": list[str], "return": str | None})
check("param_hints ping", ex_param_hints, {"host": str, "count": int}, ping)
check("param_hints none", ex_param_hints, {}, lambda x: x)
check("parse_port ok", ex_parse_port, 8080, "8080")
check("parse_port zero", ex_parse_port, None, "0")
check("parse_port text", ex_parse_port, None, "ssh")
check("parse_port hints", lambda: (ex_parse_port("1"), ex_parse_port.__annotations__)[1],
      {"text": str, "return": int | None})

summary()
