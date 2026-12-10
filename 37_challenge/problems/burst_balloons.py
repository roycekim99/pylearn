"""
Burst Balloons (LeetCode 312)
Pattern: 2-D dynamic programming

Balloons stand in a row and balloon i has the number `nums[i]`. You pop all of
them, one at a time. When you pop a balloon you earn its number times the numbers
of the balloons that are its neighbours at that moment. A missing neighbour at
either end counts as 1. Popped balloons leave the row, so their neighbours become
adjacent. Return the most you can earn.

Examples:
    nums = [2, 3]      ->  9     (pop 2 for 1*2*3, then 3 for 1*3*1)
    nums = [4, 1, 5]   ->  45

Constraints:
    1 <= len(nums) <= 300
    0 <= nums[i] <= 100
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_coins(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: two balloons", solve, 9, [2, 3])
    check("example: pop the middle first", solve, 45, [4, 1, 5])
    check("one balloon", solve, 7, [7])
    check("only zero", solve, 0, [0])
    check("zeros between values", solve, 30, [5, 0, 5])
    check("popping the smallest first is not always best", solve, 167, [3, 1, 5, 8])
    check_fast("50 balloons", solve, 48 * 1_000_000 + 10_000 + 100, [100] * 50)


run_problem(tests, max_coins)
