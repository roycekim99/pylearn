"""
Largest Rectangle in Histogram (LeetCode 84)
Pattern: Stack

You get a list `heights` for the bars of a histogram. The bars stand side by
side and each has width 1. Return the area of the biggest rectangle that fits
completely inside the bars.

Examples:
    [3, 4]         ->  6    (height 3 across both bars)
    [1, 7, 1]      ->  7    (the middle bar alone)

Constraints:
    1 <= len(heights) <= 100_000
    0 <= heights[i] <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def largest_rectangle_area(heights: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(heights):
        return solve(heights)

    check("example: shared height", run, 6, [3, 4])
    check("example: one tall bar wins", run, 7, [1, 7, 1])
    check("best rectangle in the middle", run, 10, [2, 1, 5, 6, 2, 3])
    check("one bar", run, 5, [5])
    check("one bar of height zero", run, 0, [0])
    check("a zero splits the bars", run, 4, [4, 0, 2, 2])
    check("rising bars, answered only at the end", run, 9, [1, 2, 3, 4, 5])
    check("falling bars", run, 9, [5, 4, 3, 2, 1])
    check("low bar spanning everything", run, 10, [9, 2, 2, 2, 2])
    check("equal bars", run, 12, [4, 4, 4])
    big = [i // 3 + 1 for i in range(30_000)]
    best = max(h * (30_000 - 3 * (h - 1)) for h in range(1, 10_001))
    check_fast("large rising histogram", run, best, big)


run_problem(tests, largest_rectangle_area)
