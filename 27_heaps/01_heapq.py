"""
Heaps with heapq: always know the smallest

Covers heappush, heappop, heapify, max-heaps by negation and tuple priorities.
You should already know lists, tuples and while loops. Job queues and
schedulers use a heap whenever work arrives while other work is still waiting.
"""

import heapq

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why a heap
# ===========================================================================
section("1. Why a heap")

# You have response times coming in and you keep asking for the fastest one.
# min() looks at every item each time. A heap only looks at a few.
note("A heap is a normal list kept in a special order.",
     "heap[0] is always the smallest item. The rest is not fully sorted.")

pings: list[int] = []
for ms in [42, 7, 93, 15, 3]:
    heapq.heappush(pings, ms)          # O(log n)

demo("pings")                          # not sorted, and that is fine
demo("pings[0]")                       # the smallest, O(1) to look at

# ===========================================================================
# 2. Taking items out
# ===========================================================================
section("2. Taking items out")

# heappop removes and returns the smallest. Pop until empty and you get
# everything in sorted order.
demo("heapq.heappop(pings)")
demo("heapq.heappop(pings)")
demo("pings")

# heapify turns a list you already have into a heap, in place, in O(n).
temps = [61, 55, 70, 48, 66]
heapq.heapify(temps)
demo("temps[0]")

# heappushpop adds one item and removes the smallest in a single step.
demo("heapq.heappushpop(temps, 50)")   # 48 comes out, 50 goes in
demo("heapq.heappushpop(temps, 1)")    # 1 is the smallest, so it comes right back

# ===========================================================================
# 3. Largest first
# ===========================================================================
section("3. Largest first")

# heapq only gives you the smallest. To get the largest, store the negative of
# each number and negate it again when you read it.
scores = [310, 920, 450]
board = [-s for s in scores]
heapq.heapify(board)
demo("-board[0]")
note("Forgetting the second minus sign is the usual bug.")
demo("board[0]")

# ===========================================================================
# 4. Priorities with tuples
# ===========================================================================
section("4. Priorities with tuples")

# Tuples compare item by item, so (priority, name) sorts by priority first.
# Equal priorities fall through to the name, which gives alphabetical order.
jobs: list[tuple[int, str]] = []
heapq.heappush(jobs, (2, "rotate logs"))
heapq.heappush(jobs, (1, "restart nginx"))
heapq.heappush(jobs, (2, "backup vault"))

while jobs:
    priority, name = heapq.heappop(jobs)
    print(priority, name)

# Put a counter in the middle if ties should keep arrival order:
# (priority, arrival_number, name).

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_fastest(times: list[int], k: int) -> list[int]:
    """Return the k smallest times, smallest first, using a heap.
    Do not change `times`. ([30, 10, 20], 2) -> [10, 20]."""
    todo()


def ex_serve_order(jobs: list[tuple[int, str]]) -> list[str]:
    """jobs is a list of (priority, name) in arrival order. Return the names,
    lowest priority number first. Equal priorities keep arrival order.
    [(2, "b"), (1, "z"), (2, "a")] -> ["z", "b", "a"]."""
    todo()


def ex_join_cables(lengths: list[int]) -> int:
    """Joining two cables costs the sum of their lengths and makes one cable.
    Return the lowest total cost to join them all into one. Join the two
    shortest each time. [4, 3, 2] -> 14 (2+3=5, then 4+5=9). One cable -> 0."""
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("fastest", ex_fastest, [10, 20], [30, 10, 20], 2)
check("fastest with repeats", ex_fastest, [5, 5, 8], [9, 5, 8, 5], 3)
check("serve_order", ex_serve_order, ["z", "b", "a"], [(2, "b"), (1, "z"), (2, "a")])
check("serve_order empty", ex_serve_order, [], [])
check("join_cables", ex_join_cables, 14, [4, 3, 2])
check("join_cables new pieces compete", ex_join_cables, 40, [5, 5, 5, 5])
check("join_cables one cable", ex_join_cables, 0, [7])
summary()
