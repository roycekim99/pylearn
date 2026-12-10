"""
Two Sum (LeetCode 1)
Pattern: Arrays and hashing

You get a list of integers `nums` and an integer `target`. Return the indices
of the two numbers that add up to `target`, as a list of two indices in any
order. Exactly one such pair exists, and you cannot use the same element twice.

Examples:
    nums = [2, 7, 11, 15], target = 9   ->  [0, 1]
    nums = [3, 2, 4], target = 6        ->  [1, 2]

Constraints:
    2 <= len(nums) <= 10_000
    -1_000_000_000 <= nums[i], target <= 1_000_000_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def two_sum(nums: list[int], target: int) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def pair(nums, target):
        return sorted(solve(nums, target))

    check("example: pair at the start", pair, [0, 1], [2, 7, 11, 15], 9)
    check("example: pair not at index 0", pair, [1, 2], [3, 2, 4], 6)
    check("the same value twice", pair, [0, 1], [3, 3], 6)
    check("an element is half the target but cannot be used twice", pair, [1, 2], [3, 1, 5], 6)
    check("negative numbers", pair, [2, 4], [-1, -2, -3, -4, -5], -8)
    check("zeros adding to zero", pair, [0, 3], [0, 4, 3, 0], 0)
    check("opposite signs at the largest values", pair, [0, 2], [-10**9, 5, 10**9], 0)
    big = list(range(10_000))
    check_fast("largest input, answer at the very end", pair, [9998, 9999], big, 19997)


run_problem(tests, two_sum)
