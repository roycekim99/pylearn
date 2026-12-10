"""
Find the Duplicate Number (LeetCode 287)
Pattern: Linked list

You get a list `nums` of n + 1 integers, each between 1 and n. Exactly one
value appears more than once, and it may appear many times. Return that value.
Do not change the list, and try to use only a constant amount of extra memory.

Examples:
    [2, 1, 3, 2]      ->  2
    [4, 4, 4, 4, 4]   ->  4

Constraints:
    1 <= n <= 100_000
    len(nums) == n + 1
    1 <= nums[i] <= n
    only one value is repeated
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_duplicate(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(nums):
        given = list(nums)
        found = solve(given)
        return found if given == nums else "the list was changed"

    check("example: one extra copy", run, 2, [2, 1, 3, 2])
    check("example: every entry is the same", run, 4, [4, 4, 4, 4, 4])
    check("smallest input", run, 1, [1, 1])
    check("repeat next to the other values", run, 2, [1, 3, 4, 2, 2])
    check("many copies, so some values are missing", run, 3, [3, 3, 3, 3, 1])
    check("the repeated value is n", run, 4, [1, 4, 2, 4, 3])
    check("the repeated value is 1", run, 1, [3, 1, 2, 1])
    big = list(range(1, 100_001)) + [100_000]
    check_fast("largest input, repeat at the very end", run, 100_000, big)


run_problem(tests, find_duplicate)
