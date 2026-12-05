"""
Pure functions, immutability and lazy pipelines

A *pure* function returns a value that depends only on its arguments and
changes nothing outside itself. Pure functions over immutable data are
trivial to test, cache and run in parallel. You should know mutability
(Chapter 00/03) and generators (Chapter 10). In real code you won't make
everything pure — Python isn't built for that — but keeping the core logic
pure and pushing side effects to the edges is the single best habit for
testable code.
"""

import copy
import operator
from types import MappingProxyType

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Pure vs impure
# ===========================================================================
section("1. Pure vs impure")

# IMPURE: mutates its argument. The caller's list changes behind their back,
# and calling it twice gives a different result each time.
def add_tag_impure(tags, tag):
    tags.append(tag)
    return tags

# PURE: builds and returns a new value. Input untouched. Same input -> same output.
def add_tag(tags, tag):
    return [*tags, tag]

mine = ["lab"]
add_tag_impure(mine, "storage-01")
demo("mine")                               # caller's list was changed
demo("add_tag(mine, 'app-01')")
demo("mine")                               # unchanged
demo("add_tag(mine, 'x') == add_tag(mine, 'x')")

# ===========================================================================
# 2. Hidden side effects make tests flaky
# ===========================================================================
section("2. Hidden side effects make tests flaky")

import random
import time

# Anything that reads the outside world is impure: time, randomness, files,
# globals, network, print. Each of these is hard to assert on.
def stamp():
    return f"backup-{int(time.time())}"

def roll():
    return random.randint(1, 6)

demo("stamp() == stamp()")                  # usually True, but not guaranteed
demo("roll() == roll()")                    # who knows

# The fix is *dependency injection*: pass the impure bit in as an argument,
# with a default for production. Tests pass a fixed value.
def stamp_pure(now=None):
    now = time.time() if now is None else now
    return f"backup-{int(now)}"

demo("stamp_pure(now=1700000000)")          # deterministic -> easy to test
note("Keep I/O, clocks and randomness at the edges; pass results inward.")

# ===========================================================================
# 3. Immutable containers
# ===========================================================================
section("3. Immutable containers")

# tuple: an immutable sequence. frozenset: an immutable set (so it can be a
# dict key or live inside another set).
services = ("ssh", "docker", "nfs")
demo("services[0]")
demo("services.append('smb')")              # AttributeError: tuples can't grow
demo("(*services, 'smb')")                  # make a NEW tuple instead

ports = frozenset({22, 80, 443})
demo("ports | {8080}")                      # new frozenset
demo("{ports: 'web-stack'}")                # hashable -> usable as a key
demo("{frozenset({1, 2}), frozenset({2, 1})}")   # equal sets collapse to one

# MappingProxyType: a read-only VIEW of a dict. The dict itself can still
# change (and the view sees it); the view just refuses writes.
config = {"host": "storage-01", "port": 2049}
frozen = MappingProxyType(config)
demo("frozen['host']")
# (demo() evaluates expressions, so the assignment is spelled via operator.setitem)
demo("operator.setitem(frozen, 'host', 'gateway-01')")   # TypeError: read-only
config["port"] = 111                        # ... but the underlying dict can change
demo("frozen['port']")
note("MappingProxyType is how class.__dict__ is exposed. To get a truly",
     "frozen snapshot: MappingProxyType(dict(config)) -- copy, then wrap.")

# ===========================================================================
# 4. Copying vs sharing
# ===========================================================================
section("4. Copying vs sharing")

# 'Immutable' tuple containing a mutable list: the tuple can't rebind its
# slots, but the list inside is still a list.
row = ("storage-01", [22, 80])
row[1].append(443)                          # mutating the inner list: fine
demo("row")
demo("operator.setitem(row, 1, [])")        # TypeError: the SLOT is immutable

# Shallow copy shares nested objects; deepcopy duplicates them.
inventory = {"storage-01": [22, 80], "gateway-01": [22]}
shallow = copy.copy(inventory)              # same as inventory.copy() / dict(inventory)
deep = copy.deepcopy(inventory)
inventory["storage-01"].append(443)
demo("shallow['storage-01']")                      # saw the change: shared inner list
demo("deep['storage-01']")                         # independent
demo("shallow['storage-01'] is inventory['storage-01']")

# ===========================================================================
# 5. Functional pipelines with generators
# ===========================================================================
section("5. Functional pipelines with generators")

# Pure stages, chained lazily. Nothing runs until something consumes the
# end of the pipeline; each stage is independently testable.
lines = ["storage-01 71.5", "gateway-01 55.2", "bad-line", "app-01 48.0", "storage-01 73.0"]

def parse(lines):
    for line in lines:
        host, _, temp = line.partition(" ")
        if temp:
            yield host, float(temp)

def only(host, pairs):
    return ((h, t) for h, t in pairs if h == host)

def temps(pairs):
    return (t for _, t in pairs)

pipeline = temps(only("storage-01", parse(lines)))
demo("pipeline")                            # a generator: nothing computed yet
demo("max(pipeline)")
demo("sum(temps(parse(lines))) / sum(1 for _ in parse(lines))")
note("Compare with a loop that mutates `total` and `count` -- the pipeline",
     "version has no state to get wrong and each piece has one job.")

# ===========================================================================
# 6. Python is not a pure functional language. That's fine.
# ===========================================================================
section("6. Python is not a pure functional language. That's fine.")

note("No tail-call optimisation: deep recursion hits RecursionError (~1000).",
     "lambda is a single expression; statements need def.",
     "Lists/dicts are mutable by default; `for` loops are idiomatic, not a smell.",
     "What Python DOES give you: first-class functions, closures, generators,",
     "comprehensions, itertools, functools, and immutable builtins.",
     "Use them to keep the CORE pure; let the edges be plain imperative code.")

demo("(lambda: (x := 1))()")                # even lambda allows a walrus (3.8+)...
demo("sum(range(10**6))")                   # ...but a C-speed builtin beats recursion

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_with_tag(tags: tuple, tag: str) -> tuple:
    """
    PURE: return a new tuple = tags plus tag at the end, unless tag is
    already present (then return tags unchanged). Never mutate anything.
    ex_with_tag(("a", "b"), "c") -> ("a", "b", "c")
    ex_with_tag(("a", "b"), "a") -> ("a", "b")
    """
    todo()


def ex_frozen_snapshot(d: dict) -> MappingProxyType:
    """
    Return a read-only MappingProxyType over a COPY of d, so later changes
    to d do not show through. snap = ex_frozen_snapshot({"a": 1});
    snap["a"] -> 1; and `snap["a"] = 2` raises TypeError.
    """
    todo()


def ex_mean_temp(lines: list[str]) -> float:
    """
    Each line is "host temp" (e.g. "storage-01 71.5"). Skip malformed lines (no
    space, or temp not a number). Return the mean of the valid temps, or
    0.0 if there are none. Build it as a generator pipeline, not a loop
    with counters. ex_mean_temp(["storage-01 70", "bad", "gateway-01 50"]) -> 60.0
    """
    todo()


def ex_deep_freeze(obj):
    """
    Recursively convert lists into tuples (nested lists included). Any
    non-list value is returned as-is.
    ex_deep_freeze([[1, 2], [3, [4]]]) -> ((1, 2), (3, (4,)))
    ex_deep_freeze("x") -> "x"
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("with_tag appends", ex_with_tag, ("a", "b", "c"), ("a", "b"), "c")
check("with_tag no duplicate", ex_with_tag, ("a", "b"), ("a", "b"), "a")


def _snapshot_ok():
    src = {"a": 1}
    snap = ex_frozen_snapshot(src)
    src["a"] = 99
    try:
        snap["a"] = 2
        return False
    except TypeError:
        pass
    return isinstance(snap, MappingProxyType) and snap["a"] == 1


check("frozen_snapshot is independent and read-only", _snapshot_ok, True)
check("mean_temp", ex_mean_temp, 60.0, ["storage-01 70", "bad", "gateway-01 50", "x notanumber"])
check("mean_temp empty", ex_mean_temp, 0.0, ["bad"])
check("deep_freeze nested", ex_deep_freeze, ((1, 2), (3, (4,))), [[1, 2], [3, [4]]])
check("deep_freeze scalar", ex_deep_freeze, "x", "x")
check("deep_freeze empty", ex_deep_freeze, (), [])

summary()
