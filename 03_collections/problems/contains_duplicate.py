"""
Contains Duplicate (LeetCode 217)
Pattern: Arrays and hashing

You get a list of integers `nums`. Return True if some value shows up two or
more times, and False if every value is different.

Examples:
    nums = [4, 8, 15, 4]   ->  True
    nums = [3, 1, 2]       ->  False

Constraints:
    1 <= len(nums) <= 100_000
    -1_000_000_000 <= nums[i] <= 1_000_000_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def contains_duplicate(nums: list[int]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: a value repeats", solve, True, [1, 2, 3, 1])
    check("example: all different", solve, False, [1, 2, 3, 4])
    check("one element", solve, False, [7])
    check("repeats far apart, not next to each other", solve, True, [5, 1, 2, 3, 4, 5])
    check("a repeated negative number", solve, True, [-1, 0, -1])
    check("x and -x are different values", solve, False, [-3, 3, 0])
    check("largest and smallest values", solve, False, [-10**9, 10**9])
    big = list(range(100_000))
    check_fast("largest input with no repeat", solve, False, big)


run_problem(tests, contains_duplicate)
