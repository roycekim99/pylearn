"""
Two Sum II - Input Array Is Sorted (LeetCode 167)
Pattern: Two pointers

You get a list of integers `numbers` sorted from smallest to largest, and an
integer `target`. Find the two numbers that add up to `target` and return their
positions as [i, j] with i < j. Positions start at 1 here, so the first element
is at position 1. Exactly one pair works, and you cannot use one element twice.
Try to use only a constant amount of extra memory.

Examples:
    numbers = [1, 4, 6, 9], target = 10   ->  [1, 4]
    numbers = [2, 3, 8], target = 11      ->  [2, 3]

Constraints:
    2 <= len(numbers) <= 30_000
    -1000 <= numbers[i] <= 1000
    -1000 <= target <= 1000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(numbers, target):
        return list(solve(numbers, target))

    check("example: first and last", run, [1, 4], [1, 4, 6, 9], 10)
    check("example: last two", run, [2, 3], [2, 3, 8], 11)
    check("only two elements", run, [1, 2], [-1, 0], -1)
    check("the same value twice", run, [2, 3], [1, 3, 3, 9], 6)
    check("half the target cannot be used twice", run, [1, 3], [1, 3, 5], 6)
    check("negative target", run, [1, 2], [-8, -5, 0, 4], -13)
    check("values at both limits", run, [1, 3], [-1000, 7, 1000], 0)
    big = [-1000] * 29_998 + [1, 2]
    check_fast("largest input, answer at the very end", run, [29_999, 30_000], big, 3)


run_problem(tests, two_sum_sorted)
