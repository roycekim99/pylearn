"""
Jump Game II (LeetCode 45)
Pattern: Greedy

You stand on index 0 of a list. From index i you may jump forward by any
distance from 1 up to `nums[i]`. Return the smallest number of jumps that gets
you to the last index. The input always allows you to get there.

Examples:
    nums = [2, 4, 1, 1, 1]   ->  2    (0 to 1, then 1 to 4)
    nums = [1, 1, 1]         ->  2

Constraints:
    1 <= len(nums) <= 10_000
    0 <= nums[i] <= 1000
    the last index is always reachable
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def jump(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: short first jump", solve, 2, [2, 4, 1, 1, 1])
    check("example: all ones", solve, 2, [1, 1, 1])
    check("already at the end", solve, 0, [0])
    check("one jump covers everything", solve, 1, [9, 1, 1, 1])
    check("always jumping the full distance is wrong", solve, 2, [3, 1, 9, 1, 1, 1])
    check("jumping to the largest value is wrong", solve, 2, [4, 1, 1, 3, 1, 1, 1])
    check("zeros to jump over", solve, 2, [2, 0, 2, 0, 0])
    check_fast("10 000 positions", solve, 10, [1000] * 9999 + [0])


run_problem(tests, jump)
