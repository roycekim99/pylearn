"""
Merge Intervals (LeetCode 56)
Pattern: Intervals

Given a list of intervals [start, end] in any order, join every group of
overlapping intervals into one and return the resulting list. Intervals that
only touch at an end point overlap. The order of your result does not matter.

Examples:
    [[1, 3], [2, 6], [8, 10], [15, 18]]   ->  [[1, 6], [8, 10], [15, 18]]
    [[1, 4], [4, 5]]                      ->  [[1, 5]]

Constraints:
    1 <= len(intervals) <= 10_000
    0 <= start <= end <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def merge(intervals: list[list[int]]) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    def merged(intervals):
        return sorted(list(pair) for pair in solve(intervals))

    check("example: one pair overlaps", merged, [[1, 6], [8, 10], [15, 18]],
          [[1, 3], [2, 6], [8, 10], [15, 18]])
    check("example: touching end points", merged, [[1, 5]], [[1, 4], [4, 5]])
    check("one interval", merged, [[3, 3]], [[3, 3]])
    check("input is not sorted", merged, [[1, 6], [8, 10]], [[8, 10], [2, 6], [1, 3]])
    check("one interval holds the others", merged, [[1, 10]], [[1, 10], [2, 3], [4, 5]])
    check("a chain joins into one", merged, [[1, 9]], [[7, 9], [1, 4], [3, 8]])
    check("later start listed first", merged, [[0, 0], [1, 4]], [[1, 4], [0, 0]])
    points = [[i, i] for i in range(9999, -1, -1)]
    check_fast("largest input, nothing overlaps", merged, [[i, i] for i in range(10_000)], points)


run_problem(tests, merge)
