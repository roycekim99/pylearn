"""
Binary search: halve the problem

You will find things in sorted data by cutting the search range in half again
and again. You should know lists, `while` loops and `//`.

It matters because a million sorted items take about 20 steps to search, and
the same idea finds the first bad commit in `git bisect`.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. How fast halving is
# ===========================================================================
section("1. How fast halving is")

# Say you guess a number and the only answer you get is "higher" or "lower".
# If you guess the middle, each answer removes half of what was left.
def halvings(n):
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps

demo("halvings(1_000)")
demo("halvings(1_000_000)")
demo("halvings(1_000_000_000)")

# ===========================================================================
# 2. The first place where something becomes true
# ===========================================================================
section("2. The first place where something becomes true")

# A log is in time order. You want the first entry at or after 12:00.
# The answers to "is it 12:00 or later?" look like False False True True,
# and you are looking for the first True.
times = ["08:15", "09:40", "11:59", "12:30", "17:05"]
lo, hi = 0, len(times)               # the answer is somewhere in lo..hi
while lo < hi:
    mid = (lo + hi) // 2             # rounds down, so mid < hi
    if times[mid] >= "12:00":
        hi = mid                     # mid could be the answer, keep it
    else:
        lo = mid + 1                 # mid is too early, drop it
demo("lo, times[lo]")

# hi starts at len(times), so "nothing is late enough" has a result too.
# Writing `lo = mid` here would loop forever once hi == lo + 1.

# ===========================================================================
# 3. The bisect module
# ===========================================================================
section("3. The bisect module")

# The standard library already has that loop. The data must be sorted.
from bisect import bisect_left, bisect_right, insort

scores = [10, 20, 20, 20, 35]
demo("bisect_left(scores, 20)")      # first position of 20
demo("bisect_right(scores, 20)")     # just past the last 20
demo("bisect_left(scores, 25)")      # where 25 would go
insort(scores, 25)                   # insert and stay sorted
demo("scores")

# ===========================================================================
# 4. Searching answers instead of lists
# ===========================================================================
section("4. Searching answers instead of lists")

# You do not need a list. A range works, and so does any yes/no question that
# stays "yes" after it first turns "yes". `key=` maps each item to the answer
# (the `key` argument of bisect needs Python 3.10 or newer).
need_gb = 700
disk = bisect_left(range(1, 100), True, key=lambda n: n * 128 >= need_gb)
demo("range(1, 100)[disk]")          # fewest 128 GB disks that hold it all
note("False sorts before True, so bisect_left finds the first True.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_count_between(sorted_values: list[int], low: int, high: int) -> int:
    """
    Return how many items are >= low and <= high. low <= high. Use bisect.
    ex_count_between([1, 3, 3, 5, 9], 3, 5) -> 3
    """
    todo()


def ex_first_bad_build(builds: int, is_bad) -> int:
    """
    Builds are numbered 1..builds. is_bad(n) is False up to some build and True
    from then on. The last build is bad. Return the first bad number, and call
    is_bad as few times as you can (write the loop yourself).
    """
    todo()


def ex_integer_sqrt(n: int) -> int:
    """
    Return the largest whole number whose square is at most n, for n >= 0.
    Do not use math or ** 0.5. ex_integer_sqrt(17) -> 4
    """
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def _bad_build(builds, first):
    calls = []

    def is_bad(n):
        calls.append(n)
        return n >= first

    found = ex_first_bad_build(builds, is_bad)
    return found, len(calls) <= 32


check("count_between", ex_count_between, 3, [1, 3, 3, 5, 9], 3, 5)
check("count_between none", ex_count_between, 0, [1, 9], 2, 8)
check("first_bad_build", _bad_build, (700_001, True), 1_000_000, 700_001)
check("first_bad_build first", _bad_build, (1, True), 50, 1)
check("integer_sqrt", ex_integer_sqrt, 4, 17)
check("integer_sqrt small", lambda: [ex_integer_sqrt(n) for n in (0, 1, 4)], [0, 1, 2])
check("integer_sqrt huge", ex_integer_sqrt, 10**15, 10**30)
summary()
