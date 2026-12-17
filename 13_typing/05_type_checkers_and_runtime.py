"""
Type checkers, and what typing looks like at runtime

mypy and pyright read your hints and report contradictions WITHOUT running
the code. Python meanwhile keeps the hints around for you to inspect. You
should have done lessons 01-04. In real code: run a checker in CI, use
get_type_hints when you build tools on annotations, and know the handful
of escape hatches (cast, TYPE_CHECKING, # type: ignore) and when NOT to
reach for them.
"""

import dataclasses
import inspect
import shutil
import sys
from contextlib import redirect_stderr
from dataclasses import dataclass
from typing import TYPE_CHECKING, cast, get_type_hints, reveal_type

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. What a type checker does
# ===========================================================================
section("1. What a type checker does")

# This function has a bug a checker finds and the interpreter does not:
# dict.get returns `int | None`, but the hint promises `int`.
def port_of(cfg: dict[str, int]) -> int:
    return cfg.get("port")            # mypy: Incompatible return value type

demo("port_of({'port': 22})")
demo("port_of({})")                   # None slipped out as an 'int'

note("Nothing is installed by these lessons. If you want a checker:",
     "    python3 -m pip install mypy      then   python3 -m mypy 13_typing/05_type_checkers_and_runtime.py",
     "    python3 -m pip install pyright   then   pyright 13_typing/05_type_checkers_and_runtime.py",
     "Both would point at the `return cfg.get(\"port\")` line above.",
     "pyright is what VS Code's Pylance uses, so you may already be seeing it.")
demo("shutil.which('mypy') is not None")      # is one on PATH right now?
demo("shutil.which('pyright') is not None")

# ===========================================================================
# 2. Reading hints back: __annotations__ vs get_type_hints
# ===========================================================================
section("2. Reading hints back: __annotations__ vs get_type_hints")

class Host:
    def __init__(self, name: str) -> None:
        self.name = name

# A hint may be a STRING ("Host") -- a forward reference or the effect of
# `from __future__ import annotations`. __annotations__ gives you the raw
# string; get_type_hints evaluates it to the real class.
def clone(src: "Host", times: int) -> "list[Host]":
    return [Host(src.name) for _ in range(times)]

demo("clone.__annotations__")
demo("get_type_hints(clone)")
demo("get_type_hints(clone)['return'] == list[Host]")

# 3.14+: annotations are evaluated LAZILY (PEP 649/749). Forward references
# no longer need quotes, and the `annotationlib` module can give you the
# annotations as strings, as ForwardRef objects, or as values.
try:
    import annotationlib                   # 3.14+ only
    demo("annotationlib.get_annotations(clone, format=annotationlib.Format.STRING)")
    demo("annotationlib.Format.VALUE.name, annotationlib.Format.FORWARDREF.name")
except ImportError:                        # 3.12 / 3.13
    note("annotationlib not available before 3.14; inspect.get_annotations works everywhere 3.10+.")
demo("inspect.get_annotations(clone)")
note("Rule: for tooling use get_type_hints() (or inspect.get_annotations with",
     "eval_str=True). Only touch __annotations__ directly if you want strings.")

# ===========================================================================
# 3. cast: tell the checker, change nothing
# ===========================================================================
section("3. cast: tell the checker, change nothing")

# cast(T, value) returns value unchanged. It exists only to override what
# the checker inferred. It performs NO conversion and NO check.
raw = cast(int, "definitely not an int")
demo("raw")
demo("type(raw).__name__")
demo("cast(list[str], None)")
note("Use cast when YOU know more than the checker (after a validation it",
     "can't follow). If you find yourself casting a lot, fix the types instead.")

# ===========================================================================
# 4. TYPE_CHECKING and reveal_type
# ===========================================================================
section("4. TYPE_CHECKING and reveal_type")

# TYPE_CHECKING is False at runtime and True inside a checker. Use it to
# import names needed only for hints (avoids import cycles and slow imports).
if TYPE_CHECKING:
    from decimal import Decimal            # never executed by Python

demo("TYPE_CHECKING")
demo("'Decimal' in globals()")             # the import really didn't happen

def price(x: "Decimal") -> str:            # quoted: the name only exists for the checker
    return f"{x:.2f}"

# reveal_type(x) asks a checker to print the inferred type of x. At runtime
# (3.11+) typing.reveal_type prints the runtime type to stderr and returns x.
with redirect_stderr(sys.stdout):          # only so the message lands in order here
    value = reveal_type(port_of({"port": 22}))
demo("value")

# ===========================================================================
# 5. Gradual typing: a strategy, and common false positives
# ===========================================================================
section("5. Gradual typing: a strategy, and common false positives")

note("Strategy: 1) hint new code and public signatures first;",
     "2) run the checker, fix real bugs, silence the rest with `# type: ignore[code]`;",
     "3) tighten settings over time (--strict, disallow-untyped-defs).",
     "A function with NO hints is treated as Any-in / Any-out: not checked.")

# Things a checker complains about that are not bugs -- and the idiomatic fix:
def false_positives() -> None:
    values: dict[str, int | None] = {"port": 22}
    port = values["port"]
    # len(port) -> 'int | None' has no len. FIX: narrow first.
    if port is not None:
        _ = port + 1                       # narrowed to int inside the if

    rows = []                              # "Need type annotation for 'rows'"
    rows.append(1)                         # FIX: rows: list[int] = []

    x = "text"
    x = 5                                  # "Incompatible types in assignment"  FIX: new name, or x: str | int

false_positives()
note("Also: list[bool] passed to list[int] (invariance, lesson 02); and",
     "optional attributes set in __init__ as None then assigned later.")

# ===========================================================================
# 6. dataclass + typing: annotations become fields
# ===========================================================================
section("6. dataclass + typing: annotations become fields")

# dataclass reads the class annotations to create fields, so the hints do
# real work here: they decide the __init__ signature and field order.
@dataclass(frozen=True)
class Reading:
    host: str
    temp: float
    unit: str = "C"

r = Reading("storage-01", 71.5)
demo("r")
demo("[(f.name, f.type) for f in dataclasses.fields(Reading)]")
demo("get_type_hints(Reading)")
demo("Reading('storage-01', 'hot')")              # no enforcement -- a checker would catch it
note("Tip: frozen=True + slots=True gives you immutable, memory-light records",
     "whose typed fields a checker can verify at every construction site.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_resolve_hints(fn) -> dict:
    """
    Return fn's type hints with any string annotations RESOLVED to real
    objects (forward references like "Host" become the Host class).
    ex_resolve_hints(clone) -> {"src": Host, "times": int, "return": list[Host]}
    """
    todo()


def ex_field_types(cls) -> dict[str, type]:
    """
    For a dataclass, return {field name: field type} in field order.
    ex_field_types(Reading) -> {"host": str, "temp": float, "unit": str}
    Hint: dataclasses.fields(cls) and f.type; or get_type_hints(cls).
    """
    todo()


def ex_untyped_params(fn) -> list[str]:
    """
    Return the names of fn's parameters that have NO annotation, in order
    (a gradual-typing audit helper). Fully annotated -> [].
    def f(a, b: int, c): ...  -> ex_untyped_params(f) == ["a", "c"]
    Hint: inspect.signature(fn).parameters; compare to inspect.Parameter.empty.
    """
    todo()


def ex_checker_command(tool: str, path: str) -> list[str]:
    """
    Return the argv list to type-check `path` with `tool`:
    "mypy"    -> ["python3", "-m", "mypy", path]
    "pyright" -> ["pyright", path]
    anything else -> raise ValueError.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _f(a, b: int, c, *, d: str = "x"):
    return a


def _checker_raises():
    try:
        ex_checker_command("flake8", "x.py")
    except ValueError:
        return True
    return False


check("resolve_hints clone", ex_resolve_hints, {"src": Host, "times": int, "return": list[Host]}, clone)
check("resolve_hints no hints", ex_resolve_hints, {}, lambda q: q)
check("field_types Reading", ex_field_types, {"host": str, "temp": float, "unit": str}, Reading)
check("untyped_params mixed", ex_untyped_params, ["a", "c"], _f)
check("untyped_params all typed", ex_untyped_params, [], clone)
check("checker_command mypy", ex_checker_command, ["python3", "-m", "mypy", "x.py"], "mypy", "x.py")
check("checker_command pyright", ex_checker_command, ["pyright", "x.py"], "pyright", "x.py")
check("checker_command unknown raises", _checker_raises, True)

summary()
