"""
Longest Increasing Subsequence (LeetCode 300)
Pattern: 1-D dynamic programming

Given a list of integers `nums`, you may delete any elements and keep the rest
in their original order. Return the length of the longest result in which every
element is strictly larger than the one before it.

Examples:
    nums = [10, 9, 2, 5, 3, 7, 101, 18]   ->  4     (2, 3, 7, 101)
    nums = [7, 7, 7]                      ->  1

Constraints:
    1 <= len(nums) <= 2500
    -10_000 <= nums[i] <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def length_of_lis(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: gaps are allowed", solve, 4, [10, 9, 2, 5, 3, 7, 101, 18])
    check("example: restarts lower", solve, 4, [0, 1, 0, 3, 2, 3])
    check("equal values do not count", solve, 1, [7, 7, 7, 7])
    check("one element", solve, 1, [5])
    check("decreasing list", solve, 1, [5, 4, 3, 2])
    check("negative values", solve, 3, [-10, -5, -20, 0])
    check("starting at the smallest value is wrong", solve, 3, [4, 10, 1, 8, 9])
    check("longer mixed list", solve, 6, [3, 5, 6, 2, 5, 4, 19, 5, 6, 7, 12])
    check_fast("a hundred increasing values", solve, 100, list(range(100)))


run_problem(tests, length_of_lis)
