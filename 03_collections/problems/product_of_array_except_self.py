"""
Product of Array Except Self (LeetCode 238)
Pattern: Arrays and hashing

You get a list of integers `nums`. Return a list of the same length where the
item at index i is the product of every number in `nums` except nums[i].

Solve it in O(n) time and without using division.

Examples:
    nums = [2, 3, 4, 5]   ->  [60, 40, 30, 24]
    nums = [4, 0, 5]      ->  [0, 20, 0]

Constraints:
    2 <= len(nums) <= 100_000
    -30 <= nums[i] <= 30
    the product of any prefix or suffix of nums fits in a 32-bit integer
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def product_except_self(nums: list[int]) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: no zeros", solve, [24, 12, 8, 6], [1, 2, 3, 4])
    check("example: one zero", solve, [0, 0, 9, 0, 0], [-1, 1, 0, -3, 3])
    check("two zeros make everything zero", solve, [0, 0, 0], [0, 4, 0])
    check("two elements swap places", solve, [7, 3], [3, 7])
    check("negative numbers", solve, [-12, 8, -6], [2, -3, 4])
    check("repeated values", solve, [25, 25, 25], [5, 5, 5])
    big = [1, -1] * 50_000
    check_fast("largest input", solve, [1, -1] * 50_000, big)


run_problem(tests, product_except_self)
