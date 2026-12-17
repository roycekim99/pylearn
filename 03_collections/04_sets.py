"""
Sets: unique, unordered, fast membership

Deduplicating, O(1) membership tests, set algebra (union, intersection,
difference), operators vs methods, frozenset, and the `{}`-is-a-dict trap.
You should know lists and dicts. Sets are the right answer whenever you
catch yourself writing `if x not in seen_list` or comparing two lists of
names to find what's missing.
"""

import time

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Creating sets and deduplicating
# ===========================================================================
section("1. Creating sets and deduplicating")

demo("{3, 1, 2, 3, 1}")              # duplicates vanish
demo("set('mississippi')")           # any iterable -> set of its items
demo("set()")                        # the ONLY way to write an empty set
demo("type({})")                     # {} is an empty DICT
demo("len(set([1, 1, 1]))")

# Sets are unordered: no indexing, no slicing, and the iteration order is
# whatever the hash table happens to be. Don't rely on it.
tags = {"iot", "lan", "wifi", "lan"}
demo("tags")
demo("tags[0]")                      # TypeError: not subscriptable
demo("sorted(tags)")                 # want order? sort into a list

# Dedupe but KEEP original order: dict keys are unique AND ordered.
hosts = ["storage-01", "gateway-01", "storage-01", "build-01", "gateway-01"]
demo("list(set(hosts))")             # order lost (may even look right by luck)
demo("list(dict.fromkeys(hosts))")   # order kept

# ===========================================================================
# 2. Membership is the point
# ===========================================================================
section("2. Membership is the point")

# `in` on a list scans every item. `in` on a set hashes the item and looks
# it up directly — roughly constant time regardless of size.
big_list = list(range(200_000))
big_set = set(big_list)

t0 = time.perf_counter()
for _ in range(20):
    -1 in big_list                   # worst case: not there, scans all 200k
list_time = time.perf_counter() - t0

t0 = time.perf_counter()
for _ in range(20):
    -1 in big_set
set_time = time.perf_counter() - t0
print(f"  20 lookups: list {list_time * 1000:.1f} ms, set {set_time * 1000:.3f} ms")
note("The gap grows with size. Checking many items against a big list is",
     "the #1 accidental O(n^2) in beginner code — convert to a set first.")

# ===========================================================================
# 3. Set algebra
# ===========================================================================
section("3. Set algebra")

lan = {"storage-01", "gateway-01", "build-01", "app-01"}
monitored = {"storage-01", "app-01", "kiosk"}
demo("lan | monitored")              # union: in either
demo("lan & monitored")              # intersection: in both
demo("lan - monitored")              # difference: in lan but not monitored
demo("monitored - lan")              # (not symmetric!)
demo("lan ^ monitored")              # symmetric difference: in exactly one
demo("lan.union(monitored)")         # method spellings exist too ...
demo("lan.intersection(['storage-01', 'x'])")   # ... and accept ANY iterable
demo("lan & ['storage-01', 'x']")           # operators require both sides to be sets
note("Operators: readable, strict. Methods: accept lists/tuples/generators.")

# ===========================================================================
# 4. Subset, superset, disjoint
# ===========================================================================
section("4. Subset, superset, disjoint")

core = {"storage-01", "app-01"}
demo("core <= lan")                  # subset
demo("core < lan")                   # PROPER subset (not equal)
demo("lan >= core")                  # superset
demo("core.issubset(lan)")
demo("lan.isdisjoint({'hv-01', 'kvm'})")   # no elements in common
demo("{1, 2} == {2, 1}")             # equality ignores order

# ===========================================================================
# 5. Mutating a set
# ===========================================================================
section("5. Mutating a set")

s = {"storage-01"}
s.add("build-01")
s.add("storage-01")                         # already there: silently ignored
demo("s")
s.update(["hv-01", "kvm"], "ab")       # update takes several iterables (note 'ab' -> 'a','b')
demo("sorted(s)")
demo("s.discard('zzz')")             # missing: no error
demo("s.remove('zzz')")              # missing: KeyError
demo("s.pop() in s")                 # pop removes an ARBITRARY element
s -= {"a", "b"}                      # in-place difference (also |=, &=, ^=)
demo("sorted(s)")

# ===========================================================================
# 6. What can go in a set: hashable things only
# ===========================================================================
section("6. What can go in a set: hashable things only")

demo("{(0, 0), (0, 1), (0, 0)}")     # tuples: fine
demo("{[0, 0]}")                     # lists: TypeError (unhashable)
demo("{{1, 2}}")                     # sets aren't hashable either, so ...
demo("{frozenset({1, 2}), frozenset({2, 1})}")   # ... use frozenset for sets-of-sets
fs = frozenset(["storage-01", "build-01"])
demo("fs | {'hv-01'}")                 # all the read-only operations work
demo("fs.add('hv-01')")                # but no mutation: AttributeError
note("frozenset = immutable set. Use it for dict keys and set members.")

# ===========================================================================
# 7. Common bugs
# ===========================================================================
section("7. Common bugs")

# 1. {} is a dict. 2. Order isn't stable across runs for strings.
# 3. Changing a set while iterating over it:
def grow_while_iterating(st):
    for x in st:
        st.add(x * 10)
demo("grow_while_iterating({1, 2})")  # RuntimeError
# 4. Expecting set(str) to keep the string whole:
demo("set('storage-01')")                   # characters, not the word
demo("{'storage-01'}")                      # what you meant

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_common(a: list, b: list) -> list:
    """Return the sorted list of items present in BOTH lists, no duplicates.
    ex_common(['storage-01', 'build-01', 'storage-01'], ['build-01', 'hv-01', 'storage-01']) -> ['build-01', 'storage-01']."""
    todo()


def ex_missing_from(expected: list, present: list) -> set:
    """Return the set of items in `expected` that are not in `present`.
    ex_missing_from(['storage-01', 'build-01', 'hv-01'], ['build-01']) -> {'storage-01', 'hv-01'}."""
    todo()


def ex_has_duplicates(items: list) -> bool:
    """True if any value appears more than once. One line is enough.
    ex_has_duplicates([1, 2, 1]) -> True; ex_has_duplicates([]) -> False."""
    todo()


def ex_count_unordered_pairs(pairs: list) -> int:
    """
    pairs is a list of 2-tuples where (a, b) and (b, a) mean the same
    link. Return how many DISTINCT links there are.
    ex_count_unordered_pairs([('storage-01', 'build-01'), ('build-01', 'storage-01'), ('storage-01', 'hv-01')]) -> 2.
    Hint: a set of frozensets.
    """
    todo()


def ex_first_seen_dupe(items: list):
    """
    Return the first item that is a repeat of an earlier one (or None),
    scanning once with a `seen` SET. ex_first_seen_dupe([3, 1, 4, 1, 5, 3])
    -> 1. (You did this with a list in chapter 02 — compare the speed idea.)
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("common", ex_common, ["build-01", "storage-01"], ["storage-01", "build-01", "storage-01"], ["build-01", "hv-01", "storage-01"])
check("common none", ex_common, [], ["a"], ["b"])
check("missing_from", ex_missing_from, {"storage-01", "hv-01"}, ["storage-01", "build-01", "hv-01"], ["build-01"])
check("missing_from nothing", ex_missing_from, set(), ["storage-01"], ["storage-01", "build-01"])
check("has_duplicates yes", ex_has_duplicates, True, [1, 2, 1])
check("has_duplicates no", ex_has_duplicates, False, [1, 2, 3])
check("has_duplicates empty", ex_has_duplicates, False, [])
check("count_unordered_pairs", ex_count_unordered_pairs, 2,
      [("storage-01", "build-01"), ("build-01", "storage-01"), ("storage-01", "hv-01")])
check("count_unordered_pairs self-link", ex_count_unordered_pairs, 1, [("a", "a"), ("a", "a")])
check("first_seen_dupe", ex_first_seen_dupe, 1, [3, 1, 4, 1, 5, 3])
check("first_seen_dupe none", ex_first_seen_dupe, None, [1, 2, 3])

summary()
