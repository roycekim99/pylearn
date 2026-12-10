"""
Maximum Product Subarray (LeetCode 152)
Pattern: 1-D dynamic programming

Given a list of integers `nums`, pick a run of one or more neighbouring elements
and multiply them together. Return the largest product you can get.

Examples:
    nums = [2, 3, -2, 4]   ->  6     (2 * 3)
    nums = [-2, 0, -1]     ->  0     (-2 * -1 is not allowed, 0 is between them)

Constraints:
    1 <= len(nums) <= 20_000
    -10 <= nums[i] <= 10
    every prefix and suffix product fits in a 32-bit integer
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_product(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: stops before the negative", solve, 6, [2, 3, -2, 4])
    check("example: zero splits the list", solve, 0, [-2, 0, -1])
    check("one negative element", solve, -2, [-2])
    check("two negatives make a positive", solve, 24, [-2, 3, -4])
    check("odd count of negatives", solve, 24, [2, -5, -2, -4, 3])
    check("answer comes after a zero", solve, 2, [0, 2])
    check("a lone zero", solve, 0, [0])
    check("three negative ones", solve, 1, [-1, -1, -1])
    check_fast("largest input", solve, 2, [1] * 19_999 + [2])


run_problem(tests, max_product)
