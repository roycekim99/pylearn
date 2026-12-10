"""
Insert Interval (LeetCode 57)
Pattern: Intervals

You get a list of intervals [start, end] that is sorted by start and has no
overlaps, plus one new interval. Add the new one so that the list is still
sorted and still has no overlaps, joining intervals where needed, and return it.
Intervals that only touch at an end point, such as [1, 5] and [5, 7], overlap.

Examples:
    intervals = [[1, 3], [6, 9]], new = [2, 5]   ->  [[1, 5], [6, 9]]
    intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], new = [4, 8]
                                                 ->  [[1, 2], [3, 10], [12, 16]]

Constraints:
    0 <= len(intervals) <= 10_000
    0 <= start <= end <= 100_000
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def insert(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: joins one interval", solve, [[1, 5], [6, 9]], [[1, 3], [6, 9]], [2, 5])
    check("example: joins several intervals", solve, [[1, 2], [3, 10], [12, 16]],
          [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8])
    check("empty list", solve, [[5, 7]], [], [5, 7])
    check("goes before everything", solve, [[0, 1], [3, 4]], [[3, 4]], [0, 1])
    check("goes after everything", solve, [[3, 4], [8, 9]], [[3, 4]], [8, 9])
    check("fits in a gap", solve, [[1, 2], [4, 5], [8, 9]], [[1, 2], [8, 9]], [4, 5])
    check("touching end points are joined", solve, [[1, 7]], [[1, 5]], [5, 7])
    check("touching the start of the next interval", solve, [[3, 8]], [[6, 8]], [3, 6])
    check("inside an existing interval", solve, [[1, 5]], [[1, 5]], [2, 3])
    check("swallows every interval", solve, [[0, 20]], [[1, 2], [4, 5], [8, 9]], [0, 20])


run_problem(tests, insert)
