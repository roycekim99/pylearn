"""
Single Number (LeetCode 136)
Pattern: Bit manipulation

In a list of integers, every value appears exactly twice, except one value that
appears once. Return that one. Try to do it in linear time with constant extra
memory.

Examples:
    nums = [6, 3, 6]          ->  3
    nums = [1, 9, 4, 9, 1]    ->  4

Constraints:
    1 <= len(nums) <= 30_000
    -30_000 <= nums[i] <= 30_000
    every value appears twice except one
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def single_number(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: in the middle", solve, 3, [6, 3, 6])
    check("example: pairs around it", solve, 4, [1, 9, 4, 9, 1])
    check("one element", solve, 8, [8])
    check("the answer is zero", solve, 0, [5, 0, 5])
    check("negative answer", solve, -7, [2, -7, 2])
    check("a value and its negative", solve, 3, [-3, 3, -3])
    pairs = list(range(-7500, 7499))
    check_fast("29 999 values", solve, 30_000, pairs + pairs + [30_000])


run_problem(tests, single_number)
