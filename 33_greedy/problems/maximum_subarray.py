"""
Maximum Subarray (LeetCode 53)
Pattern: Greedy

Given a list of integers `nums`, find the run of one or more neighbouring
elements with the largest sum, and return that sum.

Examples:
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]   ->  6     (4, -1, 2, 1)
    nums = [5, 4, -1, 7, 8]                  ->  23

Constraints:
    1 <= len(nums) <= 100_000
    -10_000 <= nums[i] <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_sub_array(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: run in the middle", solve, 6, [-2, 1, -3, 4, -1, 2, 1, -5, 4])
    check("example: nearly the whole list", solve, 23, [5, 4, -1, 7, 8])
    check("one element", solve, 1, [1])
    check("all negative: the run cannot be empty", solve, -1, [-3, -1, -2])
    check("the smallest value alone", solve, -10_000, [-10_000])
    check("worth crossing a negative", solve, 21, [8, -19, 5, -4, 20])
    check("best run at the start", solve, 9, [4, 5, -20, 3])
    check_fast("largest input", solve, 50_001, [2, -1] * 49_999 + [1, 1])


run_problem(tests, max_sub_array)
