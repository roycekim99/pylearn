"""
Happy Number (LeetCode 202)
Pattern: Math and geometry

Take a positive integer and replace it with the sum of the squares of its
digits. Keep doing that. The number is happy if you eventually reach 1. If it is
not happy, the values start repeating and never reach 1. Return True or False.

Examples:
    n = 13   ->  True    (13, 10, 1)
    n = 4    ->  False   (4, 16, 37, ... and back to 4)

Constraints:
    1 <= n <= 2**31 - 1
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_happy(n: int) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: happy", solve, True, 13)
    check("example: falls into a loop", solve, False, 4)
    check("one", solve, True, 1)
    check("a single digit that is happy", solve, True, 7)
    check("a single digit that is not", solve, False, 2)
    check("power of ten", solve, True, 1_000_000_000)
    check("largest input", solve, False, 2**31 - 1)


run_problem(tests, is_happy)
