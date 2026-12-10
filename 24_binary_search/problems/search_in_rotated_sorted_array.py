"""
Search in Rotated Sorted Array (LeetCode 33)
Pattern: Binary search

A list of different integers was sorted from small to large and then possibly
rotated at some point, so that a block from the end now sits at the front. You
get that list and a `target`. Return the index of target in the list, or -1 if
it is not there. Aim for O(log n).

Examples:
    nums = [30, 40, 50, 10, 20], target = 10   ->  3
    nums = [30, 40, 50, 10, 20], target = 25   ->  -1

Constraints:
    1 <= len(nums) <= 5_000
    -10_000 <= nums[i], target <= 10_000
    all values are different
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def search(nums: list[int], target: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: found after the rotation point", solve, 4, [4, 5, 6, 7, 0, 1, 2], 0)
    check("example: missing value", solve, -1, [4, 5, 6, 7, 0, 1, 2], 3)
    check("example: one element, missing", solve, -1, [1], 0)
    check("one element, found", solve, 0, [1], 1)
    check("two elements, target on the right", solve, 1, [3, 1], 1)
    check("two elements, target on the left", solve, 0, [3, 1], 3)
    check("not rotated", solve, 3, [1, 3, 5, 7, 9], 7)
    check("target at the extreme values", solve, 2, [0, 10_000, -10_000], -10_000)

    base = [-7, -2, 0, 3, 8, 9, 12]
    turns = [base[i:] + base[:i] for i in range(len(base))]

    def find_all():
        return [[solve(nums, value) for value in base] for nums in turns]

    check("every value in every rotation", find_all,
          [[nums.index(value) for value in base] for nums in turns])

    def miss_all():
        return {solve(nums, value) for nums in turns for value in (-8, -1, 5, 13)}

    check("missing values in every rotation", miss_all, {-1})


run_problem(tests, search)
