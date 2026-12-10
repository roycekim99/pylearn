"""
Non-overlapping Intervals (LeetCode 435)
Pattern: Intervals

Given a list of intervals [start, end], return the smallest number of intervals
you have to remove so that none of the remaining ones overlap. Here, intervals
that only touch, such as [1, 2] and [2, 3], do not count as overlapping.

Examples:
    [[1, 2], [2, 3], [3, 4], [1, 3]]   ->  1     (remove [1, 3])
    [[1, 2], [1, 2], [1, 2]]           ->  2

Constraints:
    1 <= len(intervals) <= 100_000
    -50_000 <= start < end <= 50_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: remove the long one", solve, 1, [[1, 2], [2, 3], [3, 4], [1, 3]])
    check("example: three copies", solve, 2, [[1, 2], [1, 2], [1, 2]])
    check("example: touching is allowed", solve, 0, [[1, 2], [2, 3]])
    check("one interval", solve, 0, [[-50_000, 50_000]])
    check("the earliest start is the one to remove", solve, 1,
          [[0, 10], [1, 2], [3, 4], [5, 6]])
    check("the shortest is not always worth keeping", solve, 1, [[1, 5], [4, 6], [5, 9]])
    check("negative values", solve, 1, [[-5, -1], [-3, 0], [0, 2]])
    check("several to remove", solve, 2, [[1, 100], [11, 22], [1, 11], [2, 12]])
    chain = [[i, i + 1] for i in range(49_999, -50_001, -1)]
    check_fast("largest input, a chain that only touches", solve, 0, chain)


run_problem(tests, erase_overlap_intervals)
