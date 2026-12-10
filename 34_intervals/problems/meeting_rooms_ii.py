"""
Meeting Rooms II (LeetCode 253)
Pattern: Intervals

You get meeting times as [start, end] pairs. Return the smallest number of rooms
needed so that no room holds two meetings at once. A room freed at time t can
take a meeting that starts at time t.

Examples:
    [[0, 30], [5, 10], [15, 20]]   ->  2
    [[7, 10], [2, 4]]              ->  1

Constraints:
    1 <= len(intervals) <= 10_000
    0 <= start < end <= 1_000_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def min_meeting_rooms(intervals: list[list[int]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: two rooms", solve, 2, [[0, 30], [5, 10], [15, 20]])
    check("example: one room", solve, 1, [[7, 10], [2, 4]])
    check("one meeting", solve, 1, [[1, 2]])
    check("back to back shares a room", solve, 1, [[5, 10], [1, 5]])
    check("three at the same time", solve, 3, [[1, 5], [1, 5], [1, 5]])
    check("a long meeting clashes with many that do not clash", solve, 2,
          [[1, 10], [2, 3], [4, 5], [6, 7]])
    check("reuse the room that frees up first", solve, 2, [[0, 5], [1, 10], [6, 7]])
    check("same start, different ends", solve, 2, [[9, 10], [4, 9], [4, 17]])
    nested = [[i, 20_000 - i] for i in range(10_000)]
    check_fast("largest input, all at once", solve, 10_000, nested)


run_problem(tests, min_meeting_rooms)
