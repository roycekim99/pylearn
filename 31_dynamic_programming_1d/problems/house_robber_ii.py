"""
House Robber II (LeetCode 213)
Pattern: 1-D dynamic programming

The houses now stand in a circle, so the first and the last house are next to
each other. `nums[i]` is the money in house i. You still cannot take from two
neighbouring houses. Return the largest total you can collect.

Examples:
    nums = [2, 3, 2]      ->  3     (houses 0 and 2 touch, so take house 1)
    nums = [1, 2, 3, 1]   ->  4

Constraints:
    1 <= len(nums) <= 100
    0 <= nums[i] <= 1000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def rob_circle(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: first and last are neighbours", solve, 3, [2, 3, 2])
    check("example: four houses", solve, 4, [1, 2, 3, 1])
    check("one house", solve, 5, [5])
    check("two houses", solve, 2, [1, 2])
    check("best total uses the last house", solve, 12, [1, 2, 1, 10])
    check("best total uses the first house", solve, 12, [10, 1, 2, 1])
    check("skips two houses in a row", solve, 103, [1, 3, 1, 3, 100])
    check_fast("largest input", solve, 50000, [1000] * 100)


run_problem(tests, rob_circle)
