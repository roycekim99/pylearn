"""
TypedDict, Literal, Final, overload, NewType, Annotated

These describe the SHAPE of data more precisely than dict/str/int: which
keys a dict has, which exact strings are allowed, which int is an ID and
not a port. You should have done lessons 01-03. In real code TypedDict is
how you type JSON from an API, Literal replaces stringly-typed modes, and
overload tells a checker how a flexible function's return type depends on
its arguments.
"""

from typing import (TypedDict, Required, NotRequired, Literal, Final,
                    overload, get_overloads, NewType, Annotated,
                    get_args, get_type_hints)

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. TypedDict: a dict with known keys
# ===========================================================================
section("1. TypedDict: a dict with known keys")

# Looks like a class, IS a plain dict at runtime. A checker knows h["ip"]
# is a str and that h["ipp"] is a typo.
class Host(TypedDict):
    name: str
    ip: str
    port: NotRequired[int]          # may be absent (3.11+)

storage_01: Host = {"name": "storage-01", "ip": "10.20.1.5"}
demo("storage_01")
demo("type(storage_01)")                   # just dict
demo("Host.__required_keys__")
demo("Host.__optional_keys__")
demo("Host(name='x', ip='y')")      # calling it builds a dict, nothing more
# Nothing is enforced at runtime -- missing or extra keys sail through:
demo("Host(name='only-name')")

# total=False flips the default: all keys optional unless marked Required.
class Patch(TypedDict, total=False):
    name: Required[str]
    ip: str

demo("Patch.__required_keys__")
note("Use TypedDict for data you RECEIVE as dicts (json.loads, APIs).",
     "For data you create, a dataclass is usually nicer.")

# ===========================================================================
# 2. Literal: only these exact values
# ===========================================================================
section("2. Literal: only these exact values")

Status = Literal["up", "down", "degraded"]

def set_status(host: str, status: Status) -> str:
    return f"{host} -> {status}"

demo("set_status('storage-01', 'up')")
demo("set_status('storage-01', 'UP')")     # runtime happily accepts; checker rejects
# get_args() turns the Literal into a tuple you can validate against:
demo("get_args(Status)")
demo("'UP' in get_args(Status)")
note("Pattern: define the Literal once, use it for hints AND runtime checks.")

# ===========================================================================
# 3. Final: don't reassign (says the checker)
# ===========================================================================
section("3. Final: don't reassign (says the checker)")

MAX_RETRIES: Final = 3
MAX_RETRIES = 99                    # Python does not care at all
demo("MAX_RETRIES")

class Config:
    TIMEOUT: Final[int] = 30

Config.TIMEOUT = 5                  # again: no runtime error
demo("Config.TIMEOUT")
note("Final is purely for the checker (and readers). For real immutability",
     "use a frozen dataclass or a MappingProxyType (11/05).")

# ===========================================================================
# 4. overload: one function, several signatures
# ===========================================================================
section("4. overload: one function, several signatures")

# A checker reads the @overload stubs to learn: str in -> str out, bytes in
# -> bytes out. The LAST, undecorated def is the only one that runs.
@overload
def normalise(host: str) -> str: ...
@overload
def normalise(host: bytes) -> bytes: ...

forgot_impl = normalise             # what the name holds if you stop here (a dummy)

def normalise(host):
    return host.strip().lower()

demo("normalise('  STORAGE-01 ')")
demo("normalise(b' GATEWAY-01')")
demo("len(get_overloads(normalise))")     # the stubs are kept (3.11+)
demo("[str(o.__annotations__['host']) for o in get_overloads(normalise)]")

# Forget the implementation and the name holds a dummy that refuses to run:
demo("forgot_impl('x')")                   # NotImplementedError
demo("get_overloads(normalise)[0]('x')")   # a bare stub just returns None (body is ...)
note("Use overload when the RETURN type depends on the ARGUMENT type.",
     "If all overloads return the same type, a union parameter is simpler.")

# ===========================================================================
# 5. NewType: distinct names for the same runtime type
# ===========================================================================
section("5. NewType: distinct names for the same runtime type")

# UserId is an int to Python, but a different type to a checker, so you
# can't pass a port where a user id is expected.
UserId = NewType("UserId", int)
Port = NewType("Port", int)

uid = UserId(1000)
demo("uid")
demo("type(uid)")                          # plain int at runtime
demo("UserId")
demo("isinstance(uid, UserId)")            # TypeError: NewType isn't a class
demo("UserId(5) + Port(22)")               # runtime: 27. Checker: error.

# ===========================================================================
# 6. Annotated: attach metadata to a type
# ===========================================================================
section("6. Annotated: attach metadata to a type")

# Annotated[T, meta...] is T to a checker; the metadata is for YOUR tools
# (validation, docs, CLI parsers). Libraries like pydantic and FastAPI use it.
Seconds = Annotated[float, "unit:s"]
Percent = Annotated[float, "unit:%", "range:0-100"]

def wait(timeout: Seconds, load: Percent) -> str:
    return f"wait {timeout}s at {load}%"

demo("get_type_hints(wait)")                        # metadata stripped
demo("get_type_hints(wait, include_extras=True)")   # metadata kept
demo("get_type_hints(wait, include_extras=True)['load'].__metadata__")
demo("Percent.__origin__")

# ===========================================================================
# 7. TypeGuard and TypeIs, briefly
# ===========================================================================
section("7. TypeGuard and TypeIs, briefly")

# A function returning TypeGuard[X] (3.10) / TypeIs[X] (3.13) tells a
# checker: "if I return True, treat the argument as X from here on".
# TypeIs also narrows the False branch; prefer it when available.
from typing import TypeGuard
try:
    from typing import TypeIs               # 3.13+
except ImportError:                          # pragma: no cover (3.12)
    TypeIs = None

def is_str_list(val: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(x, str) for x in val)

demo("is_str_list(['storage-01', 'gateway-01'])")
demo("is_str_list(['storage-01', 5])")
demo("TypeIs is not None")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_is_status(value) -> bool:
    """True if value is one of the allowed Status literals ("up", "down",
    "degraded"), using get_args(Status) rather than retyping the strings.
    ex_is_status("up") -> True; ex_is_status("UP") -> False; ex_is_status(1) -> False."""
    todo()


def ex_make_host(name: str, ip: str, port: int | None = None) -> Host:
    """
    Build a Host TypedDict. Include the "port" key ONLY when port is given.
    ex_make_host("storage-01", "10.20.1.5") -> {"name": "storage-01", "ip": "10.20.1.5"}
    ex_make_host("storage-01", "10.20.1.5", 2049) -> {..., "port": 2049}
    """
    todo()


def ex_overload_count(fn) -> int:
    """Return how many @overload stubs are registered for fn (0 for a plain
    function). ex_overload_count(normalise) -> 2. Hint: typing.get_overloads."""
    todo()


def ex_unit_of(fn, param: str) -> str | None:
    """
    Return the FIRST piece of Annotated metadata attached to parameter
    `param` of fn, or None if that parameter has no Annotated metadata.
    ex_unit_of(wait, "timeout") -> "unit:s"; ex_unit_of(set_status, "host") -> None.
    Hint: get_type_hints(fn, include_extras=True)[param].__metadata__
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("is_status up", ex_is_status, True, "up")
check("is_status wrong case", ex_is_status, False, "UP")
check("is_status non-str", ex_is_status, False, 1)
check("make_host without port", ex_make_host, {"name": "storage-01", "ip": "10.20.1.5"}, "storage-01", "10.20.1.5")
check("make_host with port", ex_make_host, {"name": "storage-01", "ip": "10.20.1.5", "port": 2049}, "storage-01", "10.20.1.5", 2049)
check("overload_count normalise", ex_overload_count, 2, normalise)
check("overload_count plain", ex_overload_count, 0, set_status)
check("unit_of timeout", ex_unit_of, "unit:s", wait, "timeout")
check("unit_of load", ex_unit_of, "unit:%", wait, "load")
check("unit_of none", ex_unit_of, None, set_status, "host")

summary()
