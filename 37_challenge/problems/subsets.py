"""
Subsets (LeetCode 78)
Pattern: Backtracking

You get a list of different integers. Return every subset of it, including the
empty one and the whole list. No subset may appear twice. The order of the
subsets, and of the numbers inside each one, does not matter.

Examples:
    nums = [1, 2, 3]  ->  [[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]
    nums = [0]        ->  [[], [0]]

Constraints:
    1 <= len(nums) <= 10
    -10 <= nums[i] <= 10
    all values are different
"""
from itertools import combinations

from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def subsets(nums: list[int]) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(nums):
        return sorted(sorted(s) for s in solve(list(nums)))

    def every(nums):
        return sorted(sorted(c) for r in range(len(nums) + 1) for c in combinations(nums, r))

    check("example: three numbers", run, every([1, 2, 3]), [1, 2, 3])
    check("one element", run, [[], [0]], [0])
    check("two elements", run, [[], [4], [4, 7], [7]], [7, 4])
    check("negative numbers and zero", run, every([-10, 0, 10]), [-10, 0, 10])
    check("unsorted input", run, every([3, -1, 2, 8]), [3, -1, 2, 8])
    ten = [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4]
    check("ten elements give 1024 subsets", run, every(ten), ten)


run_problem(tests, subsets)
