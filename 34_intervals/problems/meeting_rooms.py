"""
Meeting Rooms (LeetCode 252)
Pattern: Intervals

You get meeting times as [start, end] pairs. Return True if one person could
attend all of them. A meeting that starts exactly when another ends is fine.

Examples:
    [[0, 30], [5, 10], [15, 20]]   ->  False
    [[7, 10], [2, 4]]              ->  True

Constraints:
    0 <= len(intervals) <= 10_000
    0 <= start < end <= 1_000_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def can_attend_meetings(intervals: list[list[int]]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: two meetings inside a long one", solve, False, [[0, 30], [5, 10], [15, 20]])
    check("example: not sorted, no clash", solve, True, [[7, 10], [2, 4]])
    check("no meetings", solve, True, [])
    check("one meeting", solve, True, [[1, 2]])
    check("back to back is fine", solve, True, [[5, 10], [1, 5]])
    check("same start time", solve, False, [[1, 3], [1, 2]])
    check("clash between meetings that are not neighbours in the input", solve, False,
          [[4, 6], [8, 9], [1, 5]])
    day = [[2 * i, 2 * i + 1] for i in range(9999, -1, -1)]
    check_fast("largest input", solve, True, day)


run_problem(tests, can_attend_meetings)
