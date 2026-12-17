"""
Sorting and picking: one line instead of a loop

Key functions can do far more than "sort by this field". You should know
`sorted(key=...)` (Chapter 04). In real code this covers most reporting
jobs: top item, ties, mixed sort directions and missing readings.
"""

import operator

from toolkit import section, note, demo, todo, check, summary, exercises_block

SERVERS = [
    ("app-01", "web", 71),
    ("build-01", "ci", 93),
    ("storage-01", "disk", 71),
    ("gateway-01", "web", 12),
]

# ===========================================================================
# 1. Tuples as keys: several rules at once
# ===========================================================================
section("1. Tuples as keys: several rules at once")

# Tuples compare item by item, so a tuple key means "by this, then by that".
demo("sorted(SERVERS, key=lambda s: (s[1], s[0]))")
# Negate a NUMBER to flip just that part.
demo("sorted(SERVERS, key=lambda s: (-s[2], s[0]))[:3]")
demo("sorted(SERVERS, key=operator.itemgetter(1, 2))[0]")

# ===========================================================================
# 2. Mixed directions for strings: sort twice
# ===========================================================================
section("2. Mixed directions for strings: sort twice")

# You cannot negate a string. Sorting is *stable*, so sort by the least
# important rule first and the most important rule last.
rows = sorted(SERVERS, key=operator.itemgetter(0))                  # name A to Z
rows = sorted(rows, key=operator.itemgetter(1), reverse=True)       # role Z to A
demo("[(role, name) for name, role, _ in rows]")
note("reverse=True keeps equal items in their old order, which is why this works.")

# ===========================================================================
# 3. None goes last
# ===========================================================================
section("3. None goes last")

readings = [21, None, 18, None, 25]
demo("sorted(readings)")                # TypeError: None and int do not compare
# False sorts before True, so "is it None?" pushes the gaps to the end.
demo("sorted(readings, key=lambda r: (r is None, r or 0))")

# ===========================================================================
# 4. True is 1
# ===========================================================================
section("4. True is 1")

demo("sum(load > 70 for _, _, load in SERVERS)")    # how many are over 70
demo("['ok', 'HOT'][93 > 70]")                      # you will see this; prefer if/else
demo("isinstance(True, int)")

# ===========================================================================
# 5. Winners, and all the winners
# ===========================================================================
section("5. Winners, and all the winners")

load = {"app-01": 71, "build-01": 93, "storage-01": 71, "gateway-01": 12}
demo("max(load, key=load.get)")                     # the key with the biggest value
demo("min(load, key=load.get)")
demo("sorted(load, key=load.get, reverse=True)[:2]")

# On a tie, max returns the first one it saw.
demo("max(['bb', 'aa', 'c'], key=len)")

# All of them: find the best value once, then filter.
best = max(load.values())
demo("[h for h, v in load.items() if v == best]")

# ===========================================================================
# 6. Natural order and case
# ===========================================================================
section("6. Natural order and case")

names = ["node10", "Node2", "node1"]
demo("sorted(names)")                               # text order: capitals first, 10 < 2
demo("sorted(names, key=str.casefold)")
demo("sorted(names, key=lambda n: int(n[4:]))")     # the number part as a number

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_ranking(scores: dict) -> list:
    """
    Names ordered by score from high to low, ties by name A to Z.
    ex_ranking({"bo": 2, "al": 2, "cy": 9}) -> ["cy", "al", "bo"].
    """
    todo()


def ex_none_last(values: list) -> list:
    """
    The numbers in ascending order, followed by the None entries.
    """
    todo()


def ex_all_longest(words: list) -> list:
    """
    Every word that has the maximum length, in input order. [] for [].
    """
    todo()


def ex_version_sort(versions: list) -> list:
    """
    Sort version strings like "3.9" and "3.12" by their numbers.
    ex_version_sort(["3.12", "3.9"]) -> ["3.9", "3.12"].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("ranking", ex_ranking, ["cy", "al", "bo"], {"bo": 2, "al": 2, "cy": 9})
check("none_last", ex_none_last, [0, 3, 8, None, None], [8, None, 0, None, 3])
check("all_longest", ex_all_longest, ["abc", "xyz"], ["abc", "a", "xyz"])
check("all_longest empty", ex_all_longest, [], [])
check("version_sort", ex_version_sort, ["3.9", "3.12", "10.0"], ["10.0", "3.12", "3.9"])

summary()
