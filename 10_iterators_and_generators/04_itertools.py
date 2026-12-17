"""
itertools: ready-made iterator tools

The stdlib already has the pieces most pipelines need: slicing, chaining,
grouping, running totals and combinations. You should have done lesson 03.
In real code, looking in itertools before writing a loop saves you from
the off-by-one bugs these functions have already solved.
"""

import itertools as it
import operator

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Endless sources, and islice to cut them
# ===========================================================================
section("1. Endless sources, and islice to cut them")

# islice is slicing for any iterator: islice(x, stop) or (x, start, stop).
demo("list(it.islice(it.count(100, 5), 4))")
demo("list(it.islice(it.cycle(['blue', 'green']), 5))")
demo("list(it.repeat('ping', 3))")
demo("list(zip(['app-01', 'build-01'], it.count(1)))")

# islice consumes what it skips. There is no going back.
letters = iter("abcdefg")
demo("list(it.islice(letters, 3))")
demo("list(letters)")

# ===========================================================================
# 2. Joining and cutting streams
# ===========================================================================
section("2. Joining and cutting streams")

monday, tuesday = ["boot", "backup"], ["backup", "reboot"]
demo("list(it.chain(monday, tuesday))")
demo("list(it.chain.from_iterable([[1, 2], [3], []]))")     # flatten one level

temps = [41, 45, 52, 71, 48, 80]
demo("list(it.takewhile(lambda t: t < 60, temps))")   # stop at the first failure
demo("list(it.dropwhile(lambda t: t < 60, temps))")   # skip until the first failure
demo("list(it.filterfalse(lambda t: t < 60, temps))") # the opposite of filter
demo("list(it.compress('abcd', [1, 0, 1, 0]))")
demo("list(it.zip_longest('abc', '12', fillvalue='-'))")

# ===========================================================================
# 3. Neighbours and chunks
# ===========================================================================
section("3. Neighbours and chunks")

# pairwise (3.10) gives overlapping pairs. batched (3.12) gives chunks.
readings = [10, 12, 19, 18]
demo("list(it.pairwise(readings))")
demo("[b - a for a, b in it.pairwise(readings)]")
demo("list(it.batched('ABCDEFG', 3))")      # the last chunk may be short
demo("list(it.accumulate(readings))")       # running total
demo("list(it.accumulate(readings, max))")  # highest so far
demo("list(it.accumulate([1, 2, 3], operator.mul, initial=10))")

# ===========================================================================
# 4. groupby: only neighbours are grouped
# ===========================================================================
section("4. groupby: only neighbours are grouped")

events = [("app-01", "start"), ("db", "start"), ("app-01", "stop")]
host_of = operator.itemgetter(0)

# Unsorted input gives 'app-01' twice. This is the surprise.
demo("[key for key, _ in it.groupby(events, key=host_of)]")
# Sort by the same key first.
demo("{k: [e for _, e in g] for k, g in it.groupby(sorted(events, key=host_of), key=host_of)}")

# Each group is itself an iterator that dies when you move to the next one.
groups = [g for _, g in it.groupby("aabccc")]
demo("[list(g) for g in groups]")           # lost
demo("[(k, len(list(g))) for k, g in it.groupby('aabccc')]")   # run lengths

# ===========================================================================
# 5. Combinations
# ===========================================================================
section("5. Combinations")

demo("list(it.product(['web', 'db'], [1, 2]))")      # two nested loops
demo("list(it.permutations('abc', 2))")              # ab and ba both listed
demo("list(it.combinations('abc', 2))")              # only ab
demo("list(it.combinations_with_replacement('ab', 2))")
note("These grow fast: permutations of 10 items is over 3 million tuples.",
     "They are lazy, so building them is free and looping over them is not.")

# ===========================================================================
# 6. tee: two readers for one iterator
# ===========================================================================
section("6. tee: two readers for one iterator")

source = (n * n for n in range(4))
left, right = it.tee(source)
demo("list(left)")
demo("list(right)")
note("tee remembers every item one reader has seen and the other has not.",
     "If one reader runs far ahead, a list is the simpler choice.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_take(n: int, iterable) -> list:
    """
    The first n items of any iterable (even an endless one) as a list.
    ex_take(3, itertools.count()) -> [0, 1, 2].
    """
    todo()


def ex_biggest_jump(readings: list) -> int:
    """
    Largest increase between two neighbouring readings, or 0 if there are
    fewer than two readings or it never goes up. Use pairwise.
    ex_biggest_jump([10, 12, 19, 18]) -> 7.
    """
    todo()


def ex_group_by_ext(files: list) -> dict:
    """
    Map extension -> sorted list of file names, using sorted() and groupby.
    The extension is the text after the last "."; every name has one.
    ex_group_by_ext(["b.py", "a.md", "a.py"]) -> {"md": ["a.md"], "py": ["a.py", "b.py"]}.
    """
    todo()


def ex_pairs_summing_to(numbers: list, target: int) -> list:
    """
    All pairs (a, b) from different positions where a + b == target, in the
    order itertools.combinations produces them.
    ex_pairs_summing_to([1, 4, 3, 2], 5) -> [(1, 4), (3, 2)].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("take from endless", ex_take, [0, 1, 2], 3, it.count())
check("take more than there is", ex_take, [1], 5, [1])
check("biggest_jump", ex_biggest_jump, 7, [10, 12, 19, 18])
check("biggest_jump falling", ex_biggest_jump, 0, [9, 5, 1])
check("biggest_jump single", ex_biggest_jump, 0, [4])
check("group_by_ext", ex_group_by_ext, {"md": ["a.md"], "py": ["a.py", "b.py"]},
      ["b.py", "a.md", "a.py"])
check("pairs_summing_to", ex_pairs_summing_to, [(1, 4), (3, 2)], [1, 4, 3, 2], 5)
check("pairs_summing_to none", ex_pairs_summing_to, [], [5], 5)

summary()
