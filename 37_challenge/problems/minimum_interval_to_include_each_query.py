"""
Minimum Interval to Include Each Query (LeetCode 1851)
Pattern: Intervals

You get a list of intervals `[left, right]`, with both ends included, and a list
of query points. The size of an interval is `right - left + 1`. For each query,
find the smallest size among the intervals that contain it, or -1 if none does.
Return the answers in the same order as the queries.

Examples:
    intervals = [[1, 6], [2, 3]], queries = [3, 5, 9]   ->  [2, 6, -1]
    intervals = [[4, 4]], queries = [4]                 ->  [1]

Constraints:
    1 <= len(intervals), len(queries) <= 100_000
    1 <= left <= right <= 10_000_000
    1 <= queries[j] <= 10_000_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def min_interval(intervals: list[list[int]], queries: list[int]) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: smallest wins", solve, [2, 6, -1], [[1, 6], [2, 3]], [3, 5, 9])
    check("example: single point", solve, [1], [[4, 4]], [4])
    check("both ends count", solve, [4, 4, -1, -1], [[3, 6]], [3, 6, 2, 7])
    check("answers keep the query order", solve, [3, -1, 3], [[5, 7]], [7, 1, 5])
    check("repeated queries", solve, [2, 2], [[1, 2]], [2, 2])
    check("a short interval that has already ended", solve, [10], [[1, 2], [1, 10]], [5])
    check("latest start is not the smallest", solve, [4], [[1, 20], [3, 6], [4, 30]], [5])
    wide = [[i, 10_000_000 - i] for i in range(1, 5001)]
    check_fast("5000 intervals and 5000 queries", solve, [10_000_000 - 9999] * 5000,
               wide, list(range(6000, 11000)))


run_problem(tests, min_interval)
