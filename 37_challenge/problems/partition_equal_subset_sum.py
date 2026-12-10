"""
Partition Equal Subset Sum (LeetCode 416)
Pattern: 1-D dynamic programming

You get a list of positive integers. Decide whether you can split it into two
groups that have the same sum. Every element goes into exactly one group.
Return True or False.

Examples:
    nums = [3, 1, 4, 2]   ->  True    ([3, 2] and [1, 4])
    nums = [2, 5, 9]      ->  False

Constraints:
    1 <= len(nums) <= 200
    1 <= nums[i] <= 100
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def can_partition(nums: list[int]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: can be split", solve, True, [3, 1, 4, 2])
    check("example: one value too large", solve, False, [2, 5, 9])
    check("one element", solve, False, [4])
    check("two equal elements", solve, True, [7, 7])
    check("odd total", solve, False, [1, 2, 4])
    check("even total but no split", solve, False, [2, 2, 2])
    check("largest-first greedy fails here", solve, True, [5, 5, 4, 3, 3])
    check_fast("200 values with no split", solve, False, [100] * 198 + [1, 99])


run_problem(tests, can_partition)
