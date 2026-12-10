"""
Permutations (LeetCode 46)
Pattern: Backtracking

You get a list of different integers. Return every possible ordering of all of
them. Each ordering appears once. The orderings can be returned in any order.

Examples:
    nums = [1, 2]  ->  [[1,2], [2,1]]
    nums = [5]     ->  [[5]]

Constraints:
    1 <= len(nums) <= 6
    -10 <= nums[i] <= 10
    all values are different
"""
from itertools import permutations

from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def permute(nums: list[int]) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(nums):
        return sorted(list(p) for p in solve(list(nums)))

    def every(nums):
        return sorted(list(p) for p in permutations(nums))

    check("example: two numbers", run, [[1, 2], [2, 1]], [1, 2])
    check("one element", run, [[5]], [5])
    check("three numbers", run, every([1, 2, 3]), [1, 2, 3])
    check("zero and negative numbers", run, every([0, -1, 1]), [0, -1, 1])
    check("four numbers at the extremes", run, every([10, -10, 3, -3]), [10, -10, 3, -3])
    check("six numbers give 720 orderings", run, every(range(6)), [0, 1, 2, 3, 4, 5])


run_problem(tests, permute)
