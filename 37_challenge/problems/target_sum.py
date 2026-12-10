"""
Target Sum (LeetCode 494)
Pattern: 2-D dynamic programming

You get a list of non-negative integers and a `target`. Put a `+` or a `-` in
front of every number and add them up. Return how many different ways of
choosing the signs give `target`. Signs on different positions count as
different ways, even when the numbers are equal.

Examples:
    nums = [2, 2, 2], target = 2   ->  3
    nums = [5], target = 3         ->  0

Constraints:
    1 <= len(nums) <= 20
    0 <= nums[i] <= 1000
    0 <= sum(nums) <= 1000
    -1000 <= target <= 1000
"""
from math import comb

from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_target_sum_ways(nums: list[int], target: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: three equal numbers", solve, 3, [2, 2, 2], 2)
    check("example: unreachable", solve, 0, [5], 3)
    check("negative target", solve, 1, [4], -4)
    check("a zero counts twice", solve, 2, [0], 0)
    check("several zeros", solve, 8, [0, 0, 0, 1], 1)
    check("target larger than the total", solve, 0, [1, 2], 100)
    check("wrong parity", solve, 0, [1, 2], 2)
    def sweep():
        return [solve([50] * 20, t) for t in range(-1000, 1001, 100)]

    check_fast("20 numbers, 21 different targets", sweep, [comb(20, k) for k in range(21)])


run_problem(tests, find_target_sum_ways)
