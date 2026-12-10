"""
Sliding window: reuse the work you did

You will keep a running answer about a stretch of neighbouring items while the
stretch moves along a list. You should know loops, slicing and dicts.

It matters because logs, sensor readings and traffic graphs all ask about
"the last N things", and recomputing every stretch from scratch is slow.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why not slice every time
# ===========================================================================
section("1. Why not slice every time")

# You want the total of every 3 days in a row. Slicing works, but each sum
# reads all 3 items again. With windows of 10,000 items that adds up.
downloads = [5, 2, 8, 1, 9, 4, 3]
demo("[sum(downloads[i:i + 3]) for i in range(len(downloads) - 2)]")

# Neighbouring windows share almost everything. To move one step, add the item
# that enters and subtract the item that leaves.

# ===========================================================================
# 2. A fixed-size window
# ===========================================================================
section("2. A fixed-size window")

size = 3
total = sum(downloads[:size])        # the first window, once
totals = [total]
for end in range(size, len(downloads)):
    total += downloads[end] - downloads[end - size]
    totals.append(total)
demo("totals")
note("Two operations per step, whatever the window size is.")

# ===========================================================================
# 3. A window that grows and shrinks
# ===========================================================================
section("3. A window that grows and shrinks")

# Question: what is the longest run of songs that fits in 10 minutes?
# The right edge moves on every step. The left edge moves only while the
# window breaks the rule.
minutes = [4, 3, 5, 2, 2, 1, 6]
start = used = longest = 0
for end, length in enumerate(minutes):
    used += length                   # the new song enters
    while used > 10:
        used -= minutes[start]       # the oldest song leaves
        start += 1
    longest = max(longest, end - start + 1)
demo("longest")

# This works because lengths are never negative: dropping a song can only
# make the total smaller. With negative numbers the rule breaks down.
# `while` matters too. One long song can push out several short ones.

# ===========================================================================
# 4. Windows that remember what is inside
# ===========================================================================
section("4. Windows that remember what is inside")

# Sometimes a total is not enough and you need to know which items are in the
# window. A dict of counts does that.
from collections import Counter

hits = ["a", "b", "a", "c", "c", "c", "b"]
inside = Counter(hits[:4])
demo("inside")
inside[hits[4]] += 1                 # enters
inside[hits[0]] -= 1                 # leaves
demo("inside")
demo("len(inside)")

# A count that drops to 0 stays as a key. Delete it if you use len().
inside["b"] -= 1
demo("inside['b'], len(inside)")
demo("len(+inside)")                 # unary + drops zero counts

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_window_averages(values: list[float], size: int) -> list[float]:
    """
    Return the average of every window of `size` items, left to right.
    1 <= size <= len(values). ex_window_averages([2, 4, 6, 8], 2) -> [3.0, 5.0, 7.0]
    """
    todo()


def ex_most_online(seen: str, size: int) -> int:
    """
    `seen` has one character per minute: "1" the host answered, "0" it did not.
    Return the most answered minutes in any `size` minutes in a row.
    1 <= size <= len(seen). ex_most_online("1101011", 3) -> 2
    """
    todo()


def ex_shortest_reaching(steps: list[int], goal: int) -> int:
    """
    All numbers are positive. Return the length of the shortest run of days
    whose total is at least `goal`, or 0 if no run reaches it.
    ex_shortest_reaching([2, 3, 1, 5, 4], 8) -> 2
    """
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

check("window_averages", ex_window_averages, [3.0, 5.0, 7.0], [2, 4, 6, 8], 2)
check("window_averages whole list", ex_window_averages, [2.0], [1, 2, 3], 3)
check("most_online", ex_most_online, 2, "1101011", 3)
check("most_online never", ex_most_online, 0, "0000", 2)
check("shortest_reaching", ex_shortest_reaching, 2, [2, 3, 1, 5, 4], 8)
check("shortest_reaching impossible", ex_shortest_reaching, 0, [1, 2], 10)
summary()
