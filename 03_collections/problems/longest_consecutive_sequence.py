"""
Longest Consecutive Sequence (LeetCode 128)
Pattern: Arrays and hashing

You get an unsorted list of integers `nums`. Find the longest run of values
that follow each other with a step of 1 (such as 7, 8, 9) and return how many
values are in it. The values can sit anywhere in the list, in any order, and a
repeated value counts once. Aim for O(n) time.

Examples:
    nums = [10, 4, 12, 3, 11, 5, 13]   ->  4     (10, 11, 12, 13)
    nums = []                          ->  0

Constraints:
    0 <= len(nums) <= 100_000
    -1_000_000_000 <= nums[i] <= 1_000_000_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def longest_consecutive(nums: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: run of four", solve, 4, [100, 4, 200, 1, 3, 2])
    check("example: long run with a repeat", solve, 9, [0, 3, 7, 2, 5, 8, 4, 6, 0, 1])
    check("empty list", solve, 0, [])
    check("one element", solve, 1, [5])
    check("repeats do not lengthen or break a run", solve, 3, [1, 2, 2, 2, 3])
    check("a run that crosses zero", solve, 5, [2, -2, 0, -1, 1])
    check("no neighbours at the extreme values", solve, 1, [-10**9, 10**9])
    check("the longest run is not the first one", solve, 4, [1, 2, 10, 11, 12, 13, 20])
    big = list(range(99_999, -1, -1))
    check_fast("largest input that is one long run", solve, 100_000, big)


run_problem(tests, longest_consecutive)
