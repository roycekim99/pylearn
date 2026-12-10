"""
Greedy: taking the best step now

Algorithms that make one choice at a time and never undo it.
You should know sorting with a key and simple loops.
It matters in real code because greedy solutions are short and fast, and
also wrong when the choice is not safe.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why this is worth learning
# ===========================================================================
section("1. Why this is worth learning")

# A greedy algorithm takes what looks best right now and moves on. When that
# is safe, you get a short fast program. The skill is telling when it is safe,
# so you will see one case that works and one that fails.

note("Before you trust a greedy rule, try to break it with a small input.")

# ===========================================================================
# 2. A rule that works
# ===========================================================================
section("2. A rule that works")

# You want as many files as possible on a drive. Taking the smallest first is
# safe: swapping a chosen file for a smaller one never uses more room.
sizes = [700, 120, 450, 80, 300]
room = 600
chosen = []
for size in sorted(sizes):
    if size <= room:
        chosen.append(size)
        room -= size

demo("chosen")
demo("room")

# ===========================================================================
# 3. A rule that fails
# ===========================================================================
section("3. A rule that fails")

# Now you want the highest total score instead. Taking the highest score
# first fills the drive with one big file and misses a better pair.
files = [(600, 10), (300, 6), (300, 6)]          # (size, score)
room, total = 600, 0
for size, score in sorted(files, key=lambda f: f[1], reverse=True):
    if size <= room:
        room -= size
        total += score

demo("total")
note("The two 300s would score 12. One counterexample is enough to drop a rule.")

# ===========================================================================
# 4. Carrying one value along
# ===========================================================================
section("4. Carrying one value along")

# Many greedy loops keep a single running value. Here it is the highest water
# level seen so far, and each reading is compared with it.
levels = [3, 5, 2, 6, 4]
highest = levels[0]
records = []
for level in levels:
    highest = max(highest, level)
    records.append(highest)

demo("records")

# itertools.accumulate does the same thing in one call.
from itertools import accumulate
demo("list(accumulate(levels, max))")

# ===========================================================================
# 5. Looking from both ends
# ===========================================================================
section("5. Looking from both ends")

# After sorting, you can match the largest item with the smallest one. Here
# two chores are paired so that the day totals are even.
minutes = sorted([50, 10, 40, 20])
days = [minutes[i] + minutes[-1 - i] for i in range(len(minutes) // 2)]
demo("days")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_max_songs(lengths: list, minutes: int) -> int:
    """
    Return the largest number of songs that fit in the given minutes.
    ex_max_songs([5, 3, 4, 2], 9) -> 3
    """
    todo()


def ex_boats(weights: list, limit: int) -> int:
    """
    Each boat carries at most two people and at most `limit` weight. Every
    weight is at most limit. Return the fewest boats.
    ex_boats([3, 2, 2, 1], 3) -> 3
    """
    todo()


def ex_can_give_change(bills: list) -> bool:
    """
    A stall sells tea for 5. Customers pay in order with a 5, 10 or 20 and you
    start with no money. Return True if you can give correct change every time.
    ex_can_give_change([5, 5, 10, 20]) -> True
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("songs", ex_max_songs, 3, [5, 3, 4, 2], 9)
check("songs, none fit", ex_max_songs, 0, [10], 9)
check("boats", ex_boats, 3, [3, 2, 2, 1], 3)
check("boats, everyone alone", ex_boats, 4, [5, 5, 5, 5], 5)
check("boats, pairs", ex_boats, 2, [1, 4, 2, 3], 5)
check("change works", ex_can_give_change, True, [5, 5, 10, 20])
check("change fails at once", ex_can_give_change, False, [10])
check("change: which notes you hand back matters", ex_can_give_change, True,
      [5, 5, 5, 10, 20, 10])

summary()
