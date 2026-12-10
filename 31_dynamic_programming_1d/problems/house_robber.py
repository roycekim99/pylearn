"""
House Robber (LeetCode 198)
Pattern: 1-D dynamic programming

A row of houses each holds some amount of money, given as the list `nums`. You
may take the money from any houses you like, except that you can never take
from two houses that are next to each other. Return the largest total you can
collect.

Examples:
    nums = [1, 2, 3, 1]      ->  4     (houses 0 and 2)
    nums = [2, 7, 9, 3, 1]   ->  12    (houses 0, 2 and 4)

Constraints:
    1 <= len(nums) <= 100
    0 <= nums[i] <= 400
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def rob(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: take every other house", solve, 4, [1, 2, 3, 1])
    check("example: three houses", solve, 12, [2, 7, 9, 3, 1])
    check("one house", solve, 5, [5])
    check("two houses: take the larger", solve, 9, [4, 9])
    check("best choice skips two houses in a row", solve, 4, [2, 1, 1, 2])
    check("taking the biggest value first is wrong", solve, 18, [9, 10, 9])
    check("all zeros", solve, 0, [0, 0, 0])
    check_fast("largest input", solve, 20000, [400] * 100)


run_problem(tests, rob)
