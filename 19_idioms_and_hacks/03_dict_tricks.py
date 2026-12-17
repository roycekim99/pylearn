"""
Dict tricks: __missing__, trees and key math

Dicts can do more than get and set. You should have done Chapter 03 (dicts
and sets), Chapter 09 (classes) and met defaultdict in Chapter 14, or be
ready to look it up. In real code these shorten config diffs, nested
counters and lookup tables.
"""

from collections import defaultdict

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. __missing__: your own answer for an absent key
# ===========================================================================
section("1. __missing__: your own answer for an absent key")

# A dict subclass may define __missing__. d[key] calls it when the key is
# not there. Unlike defaultdict, it is told WHICH key.
class Unknown(dict):
    def __missing__(self, key):
        return f"unknown({key})"

ports = Unknown({22: "ssh", 80: "http"})
demo("ports[22]")
demo("ports[9999]")
demo("9999 in ports")                   # False: nothing was stored
demo("ports.get(9999)")                 # None: get() does not call __missing__

# Handy with format_map: unfilled fields stay visible.
class Keep(dict):
    def __missing__(self, key):
        return "{" + key + "}"

demo("'{user}@{host}'.format_map(Keep(host='app-01'))")

# ===========================================================================
# 2. A tree that builds itself
# ===========================================================================
section("2. A tree that builds itself")

def tree():
    return defaultdict(tree)

net = tree()
net["lan"]["rack1"]["app-01"] = "up"    # no setup of the middle levels
demo("net['lan']['rack1']['app-01']")
demo("list(net['lan'])")
net["typo"]                             # just LOOKING creates the entry
demo("list(net)")
note("Turn it back into plain dicts, or use .get, before you hand it on.")

def plain(node):
    return {k: plain(v) for k, v in node.items()} if isinstance(node, dict) else node

demo("plain(net)")

# ===========================================================================
# 3. keys() and items() behave like sets
# ===========================================================================
section("3. keys() and items() behave like sets")

old = {"app-01": "10", "build-01": "12", "storage-01": "9"}
new = {"app-01": "10", "build-01": "13", "gateway-01": "1"}

demo("sorted(new.keys() - old.keys())")             # added
demo("sorted(old.keys() - new.keys())")             # removed
demo("sorted(old.keys() & new.keys())")             # in both
demo("sorted(dict(new.items() - old.items()))")     # added or changed
demo("sorted(old.keys() ^ new.keys())")             # in exactly one

# ===========================================================================
# 4. Inverting a dict
# ===========================================================================
section("4. Inverting a dict")

role_of = {"app-01": "web", "gateway-01": "web", "build-01": "ci"}
demo("{role: host for host, role in role_of.items()}")  # one web host is lost
by_role = defaultdict(list)
for host, role in role_of.items():
    by_role[role].append(host)
demo("dict(by_role)")

# ===========================================================================
# 5. Order as a feature
# ===========================================================================
section("5. Order as a feature")

# Dicts remember insertion order, so the first and last keys are easy.
demo("next(iter(role_of))")
demo("next(reversed(role_of))")
# Popping and putting back moves a key to the end.
role_of["app-01"] = role_of.pop("app-01")
demo("list(role_of)")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_squares_cache():
    """
    Return a dict (your own subclass, with __missing__) where d[n] gives
    n * n and STORES it, so that n in d is True afterwards.
    """
    todo()


def ex_diff(old: dict, new: dict) -> tuple:
    """
    Return (added keys, removed keys, changed keys), each a sorted list.
    """
    todo()


def ex_invert(d: dict) -> dict:
    """
    Map each value to the list of keys that had it, keys in input order.
    ex_invert({"a": 1, "b": 1}) -> {1: ["a", "b"]}.  Return a plain dict.
    """
    todo()


def ex_count_tree(paths: list) -> dict:
    """
    paths look like "lan/rack1/app-01". Build nested plain dicts, one level
    per part, where the last part maps to an empty dict.
    ex_count_tree(["a/b", "a/c"]) -> {"a": {"b": {}, "c": {}}}.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _cache():
    d = ex_squares_cache()
    return (isinstance(d, dict), 4 in d, d[4], 4 in d)


check("squares_cache", _cache, (True, False, 16, True))
check("diff", ex_diff, (["c"], ["a"], ["b"]), {"a": 1, "b": 2}, {"b": 3, "c": 4})
check("invert", ex_invert, {1: ["a", "b"], 2: ["c"]}, {"a": 1, "b": 1, "c": 2})
check("count_tree", ex_count_tree, {"a": {"b": {}, "c": {}}, "d": {}}, ["a/b", "a/c", "d"])
check("count_tree empty", ex_count_tree, {}, [])

summary()
