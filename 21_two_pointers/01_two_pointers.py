"""
Two pointers: two indexes, one pass

You will walk a list with two indexes at once, either from both ends or both
in the same direction. You should know lists, indexing and `while` loops.

It matters because a nested loop over a list of 100,000 items takes billions
of steps, and two indexes can often do the same job in one pass.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why bother
# ===========================================================================
section("1. Why bother")

# A nested loop looks at every pair. The number of pairs grows with the square
# of the length, so ten times more data means a hundred times more work.
def pair_count(n):
    return n * (n - 1) // 2

demo("pair_count(10)")
demo("pair_count(1_000)")
demo("pair_count(100_000)")
note("Two indexes that only move forwards (or inwards) take about n steps.")

# ===========================================================================
# 2. From both ends
# ===========================================================================
section("2. From both ends")

# One index starts at the left, one at the right, and they walk to the middle.
# Here they swap items to reverse the list without making a second one.
playlist = ["intro", "verse", "chorus", "bridge", "outro"]
left, right = 0, len(playlist) - 1
while left < right:                  # stop when they meet or cross
    playlist[left], playlist[right] = playlist[right], playlist[left]
    left += 1
    right -= 1
demo("playlist")

# With `left <= right` the middle item of an odd list would swap with itself.
# That is harmless here, but in other problems it counts one item twice.

# ===========================================================================
# 3. Reader and writer
# ===========================================================================
section("3. Reader and writer")

# Both indexes start at the left. `read` visits every item. `write` marks where
# the next item you keep should go, so it never gets ahead of `read`.
readings = [21, -1, 22, -1, -1, 23]       # -1 means the sensor failed
write = 0
for read in range(len(readings)):
    if readings[read] != -1:
        readings[write] = readings[read]
        write += 1
demo("readings")                     # the tail still holds old values
del readings[write:]
demo("readings")

# Deleting inside the loop instead is a classic bug: the items shift left
# and the loop skips the one that moved into the gap.
broken = [21, -1, -1, 23]
for value in broken:
    if value == -1:
        broken.remove(value)
demo("broken")

# ===========================================================================
# 4. One pointer per sorted list
# ===========================================================================
section("4. One pointer per sorted list")

# When two lists are sorted, keep one index in each and always advance the one
# that points at the smaller value. Here you find hosts that are in both.
monday = ["ant", "bee", "elk", "fox"]
friday = ["bee", "cat", "fox", "owl"]
i = j = 0
both = []
while i < len(monday) and j < len(friday):
    if monday[i] < friday[j]:
        i += 1                       # monday[i] cannot appear later in friday
    elif monday[i] > friday[j]:
        j += 1
    else:
        both.append(monday[i])
        i += 1
        j += 1
demo("both")
note("The sorted order is what lets you throw a value away for good.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_keep_positive(numbers: list[int]) -> int:
    """
    Move the numbers greater than 0 to the front of the same list, in their
    original order, and return how many there are. Do not build a new list.
    ex_keep_positive([3, -1, 4, 0]) -> 2, and the list now starts with 3, 4.
    """
    todo()


def ex_squares_sorted(numbers: list[int]) -> list[int]:
    """
    `numbers` is sorted and may hold negatives. Return the squares, sorted,
    in one pass and without calling sorted().
    ex_squares_sorted([-4, -1, 3]) -> [1, 9, 16]
    Hint: the largest square is at one of the two ends.
    """
    todo()


def ex_closest_gap(a: list[int], b: list[int]) -> int:
    """
    Both lists are sorted and not empty. Return the smallest difference between
    an item of a and an item of b, as a positive number or 0.
    ex_closest_gap([1, 8, 20], [4, 11]) -> 3
    """
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def _kept(numbers):
    count = ex_keep_positive(numbers)
    return numbers[:count]


check("keep_positive", _kept, [3, 4], [3, -1, 4, 0])
check("keep_positive none", _kept, [], [-2, 0])
check("squares_sorted", ex_squares_sorted, [1, 9, 16], [-4, -1, 3])
check("squares_sorted all negative", ex_squares_sorted, [4, 25], [-5, -2])
check("closest_gap", ex_closest_gap, 3, [1, 8, 20], [4, 11])
check("closest_gap shared value", ex_closest_gap, 0, [2, 9], [9])
summary()
