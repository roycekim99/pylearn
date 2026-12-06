"""
Sequence tricks: two-argument iter, rotation and zip puzzles

A few lines that look like riddles until someone explains them once. You
should have done slicing (Chapter 03) and Chapter 10. In real code you will
read these far more often than you write them.
"""

import functools
import io
import random

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. iter(function, stop_value)
# ===========================================================================
section("1. iter(function, stop_value)")

# With TWO arguments, iter() calls the function again and again until it
# returns the stop value.
stream = io.StringIO("storage-01,app-01")
read_five = functools.partial(stream.read, 5)
demo("list(iter(read_five, ''))")

rng = random.Random(7)                  # a seed makes the "dice" repeat
rolls = list(iter(lambda: rng.randint(1, 6), 6))
demo("rolls")                           # every roll before the first 6
note("For files, `while chunk := f.read(n):` (Chapter 02) says the same thing.")

# ===========================================================================
# 2. The zip(*[it] * n) puzzle
# ===========================================================================
section("2. The zip(*[it] * n) puzzle")

data = iter(range(7))
three_refs = [data] * 3                 # the SAME iterator, three times
demo("three_refs[0] is three_refs[2]")
# zip takes one item from each in turn, and each take moves the shared one.
demo("list(zip(*three_refs))")          # the leftover 6 is dropped
demo("list(zip(*[iter(range(7))] * 3))")
note("From 3.12, itertools.batched (Chapter 10) says this clearly and keeps",
     "the short last group. Use it, and recognise the old spelling.")

# ===========================================================================
# 3. Rotating a list
# ===========================================================================
section("3. Rotating a list")

queue = ["app-01", "build-01", "storage-01", "hv-01"]
demo("queue[1:] + queue[:1]")           # left by one
demo("queue[-1:] + queue[:-1]")         # right by one

def rotate(items, k):
    if not items:
        return items[:]
    k %= len(items)                     # any size of k, either direction
    return items[k:] + items[:k]

demo("rotate(queue, 6)")
demo("rotate(queue, -1)[0]")

# ===========================================================================
# 4. Turning a grid
# ===========================================================================
section("4. Turning a grid")

grid = [[1, 2, 3],
        [4, 5, 6]]
demo("[list(c) for c in zip(*grid)]")           # transpose (Chapter 03)
demo("[list(c) for c in zip(*grid[::-1])]")     # quarter turn clockwise
demo("[list(c) for c in zip(*grid)][::-1]")     # quarter turn the other way

# ===========================================================================
# 5. Slices that edit
# ===========================================================================
section("5. Slices that edit")

tasks = [1, 2, 3, 4, 5]
alias = tasks
tasks[:] = [t for t in tasks if t % 2]  # replace the CONTENTS, keep the object
demo("alias")
del tasks[1:]
demo("alias")

# Removing from a list while looping over it skips items.
bad = [2, 4, 6, 7]
for n in bad:
    if n % 2 == 0:
        bad.remove(n)
demo("bad")                             # 4 survived

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_read_until(fn, stop) -> list:
    """
    Call fn() until it returns stop, and return the earlier results. Use the
    two-argument iter().
    """
    todo()


def ex_rotate_right(items: list, k: int) -> list:
    """
    A new list rotated k places to the right. k may be larger than the list.
    ex_rotate_right([1, 2, 3], 1) -> [3, 1, 2].  [] stays [].
    """
    todo()


def ex_turn_clockwise(grid: list) -> list:
    """
    Quarter turn clockwise, returning a list of lists.
    ex_turn_clockwise([[1, 2], [3, 4]]) -> [[3, 1], [4, 2]].
    """
    todo()


def ex_remove_in_place(items: list, bad) -> list:
    """
    Remove every item equal to bad from the SAME list object and return it.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _same_object():
    items = [1, 0, 0, 2, 0]
    result = ex_remove_in_place(items, 0)
    return result is items, items


check("read_until", lambda: ex_read_until(iter([3, 4, 0, 9]).__next__, 0), [3, 4])
check("rotate_right", ex_rotate_right, [3, 1, 2], [1, 2, 3], 1)
check("rotate_right big", ex_rotate_right, [2, 3, 1], [1, 2, 3], 5)
check("rotate_right empty", ex_rotate_right, [], [], 3)
check("turn_clockwise", ex_turn_clockwise, [[3, 1], [4, 2]], [[1, 2], [3, 4]])
check("remove_in_place", _same_object, (True, [1, 2]))

summary()
