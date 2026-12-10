"""
Container With Most Water (LeetCode 11)
Pattern: Two pointers

You get a list `height`. Each item is a vertical line of height height[i]
standing at position i. Pick two lines. Together with the floor they hold
water: the width is the distance between their positions and the water can
only reach the shorter of the two. Return the largest amount any pair can
hold. The lines in between do not get in the way.

Examples:
    height = [3, 9, 2, 8]   ->  16    (the 9 and the 8, two apart)
    height = [5, 5]         ->  5

Constraints:
    2 <= len(height) <= 100_000
    0 <= height[i] <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_area(height: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: mixed heights", solve, 49, [1, 8, 6, 2, 5, 4, 8, 3, 7])
    check("example: two short lines", solve, 1, [1, 1])
    check("one line has height zero", solve, 0, [0, 5])
    check("all zeros", solve, 0, [0, 0, 0])
    check("the two tallest are not the best pair", solve, 24, [6, 1, 9, 9, 6])
    check("the best pair is two neighbours", solve, 100, [1, 100, 100, 1])
    check("heights only rising", solve, 6, [1, 2, 3, 4, 5])
    check("heights only falling", solve, 6, [5, 4, 3, 2, 1])
    big = [10_000] * 100_000
    check_fast("largest input", solve, 999_990_000, big)


run_problem(tests, max_area)
