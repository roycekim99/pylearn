"""
Plus One (LeetCode 66)
Pattern: Math and geometry

A large non-negative integer is given as a list of its digits, most significant
first. Add one to it and return the digits of the result.

Examples:
    [4, 1, 7]   ->  [4, 1, 8]
    [2, 9]      ->  [3, 0]

Constraints:
    1 <= len(digits) <= 100
    0 <= digits[i] <= 9
    no leading zeros, except for the number 0 itself
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def plus_one(digits: list[int]) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: no carry", solve, [4, 1, 8], [4, 1, 7])
    check("example: one carry", solve, [3, 0], [2, 9])
    check("zero", solve, [1], [0])
    check("a single nine grows", solve, [1, 0], [9])
    check("all nines grow", solve, [1, 0, 0, 0], [9, 9, 9])
    check("carry stops in the middle", solve, [1, 3, 0, 0], [1, 2, 9, 9])
    check("100 digits stay exact", solve, [1] * 99 + [2], [1] * 100)


run_problem(tests, plus_one)
