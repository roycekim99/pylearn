"""
Subsets II (LeetCode 90)
Pattern: Backtracking

You get a list of integers that may contain repeated values. Return every
different subset. Two subsets with the same values in the same amounts count as
one, so [1, 2] is listed once even if there are two 2s to pick from. A subset
may still hold a value as many times as the list does. Any order is accepted.

Examples:
    nums = [1, 2, 2]  ->  [[], [1], [2], [1,2], [2,2], [1,2,2]]
    nums = [0]        ->  [[], [0]]

Constraints:
    1 <= len(nums) <= 10
    -10 <= nums[i] <= 10
"""
from itertools import combinations

from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(nums):
        return sorted(sorted(s) for s in solve(list(nums)))

    def every(nums):
        found = {tuple(c) for r in range(len(nums) + 1) for c in combinations(sorted(nums), r)}
        return sorted(list(c) for c in found)

    check("example: one repeated value", run, every([1, 2, 2]), [1, 2, 2])
    check("one element", run, [[], [0]], [0])
    check("all values equal", run, [[], [3], [3, 3], [3, 3, 3]], [3, 3, 3])
    check("repeats that are not next to each other", run, every([2, 1, 2]), [2, 1, 2])
    check("unsorted with several repeats", run, every([4, 4, 4, 1, 4]), [4, 4, 4, 1, 4])
    check("negative numbers", run, every([-1, -1, 10, -10]), [-1, -1, 10, -10])
    check("no repeats at all", run, every([1, 2, 3]), [1, 2, 3])
    ten = [5, 1, 5, 1, 5, 2, 2, 9, 9, 0]
    check("ten elements with repeats", run, every(ten), ten)


run_problem(tests, subsets_with_dup)
