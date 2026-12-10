"""
Find Minimum in Rotated Sorted Array (LeetCode 153)
Pattern: Binary search

A list of different integers was sorted from small to large and then rotated:
some number of items, between 1 and the length of the list, were moved one by
one from the end to the front. Return the smallest value. Aim for O(log n).

Examples:
    nums = [30, 40, 50, 10, 20]   ->  10
    nums = [10, 20, 30]           ->  10     (rotated all the way round)

Constraints:
    1 <= len(nums) <= 5_000
    -5_000 <= nums[i] <= 5_000
    all values are different
    nums is a sorted list rotated between 1 and len(nums) times
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_min(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: rotated three times", solve, 1, [3, 4, 5, 1, 2])
    check("example: smallest in the middle", solve, 0, [4, 5, 6, 7, 0, 1, 2])
    check("example: not visibly rotated", solve, 11, [11, 13, 15, 17])
    check("one element", solve, -5000, [-5000])
    check("two elements, rotated", solve, 1, [2, 1])
    check("two elements, in order", solve, 1, [1, 2])
    check("smallest is last", solve, 1, [2, 3, 4, 5, 1])
    check("smallest is second", solve, -9, [8, -9, -3, 0, 2])

    def every_rotation():
        base = [-7, -2, 0, 3, 8, 9, 12]
        return [solve(base[i:] + base[:i]) for i in range(len(base))]

    check("every rotation of seven values", every_rotation, [-7] * 7)


run_problem(tests, find_min)
