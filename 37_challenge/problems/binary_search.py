"""
Binary Search (LeetCode 704)
Pattern: Binary search

You get a list `nums` sorted from smallest to largest with no repeated values,
and an integer `target`. Return the index of `target`, or -1 if it is not in
the list. Your solution should take O(log n) time.

Examples:
    nums = [1, 4, 9, 12], target = 9   ->  2
    nums = [1, 4, 9, 12], target = 5   ->  -1

Constraints:
    1 <= len(nums) <= 10_000
    -10_000 < nums[i], target < 10_000
    all values in nums are different
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def binary_search(nums: list[int], target: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(nums, target):
        return solve(nums, target)

    def every_position(size):
        nums = list(range(-size, size, 2))
        found = [solve(nums, v) for v in nums] == list(range(size))
        missing = all(solve(nums, v + 1) == -1 for v in nums)
        return found and missing

    check("example: present", run, 2, [1, 4, 9, 12], 9)
    check("example: absent", run, -1, [1, 4, 9, 12], 5)
    check("one element, found", run, 0, [3], 3)
    check("one element, not found", run, -1, [3], -3)
    check("first element", run, 0, [-5, 0, 5], -5)
    check("last element", run, 2, [-5, 0, 5], 5)
    check("target smaller than everything", run, -1, [2, 4, 6], 1)
    check("target bigger than everything", run, -1, [2, 4, 6], 7)
    check("every value and every gap, even length", every_position, True, 8)
    check("every value and every gap, odd length", every_position, True, 9)
    check("values at the limits", run, 1, [-9999, 9999], 9999)


run_problem(tests, binary_search)
