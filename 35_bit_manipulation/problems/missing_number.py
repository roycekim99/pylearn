"""
Missing Number (LeetCode 268)
Pattern: Bit manipulation

The list `nums` holds n different numbers, all taken from 0 to n. Exactly one
number from that range is not in the list. Return it.

Examples:
    nums = [3, 0, 1]   ->  2
    nums = [0, 1]      ->  2

Constraints:
    1 <= n == len(nums) <= 10_000
    0 <= nums[i] <= n
    all numbers are different
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def missing_number(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: gap in the middle", solve, 2, [3, 0, 1])
    check("example: the largest is missing", solve, 2, [0, 1])
    check("example: unsorted", solve, 8, [9, 6, 4, 2, 3, 5, 7, 0, 1])
    check("zero is missing", solve, 0, [1])
    check("one element, one is missing", solve, 1, [0])
    check("zero is missing from a longer list", solve, 0, [3, 1, 2])
    check("largest input", solve, 1234, [i for i in range(10_000, -1, -1) if i != 1234])


run_problem(tests, missing_number)
