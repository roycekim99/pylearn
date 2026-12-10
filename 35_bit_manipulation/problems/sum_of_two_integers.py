"""
Sum of Two Integers (LeetCode 371)
Pattern: Bit manipulation

Work out the sum of the integers `a` and `b` and return it. Your code may not
use the + or - operators. The checks cannot see which operators you use, so
that rule is on your honour.
Python integers have no fixed width, so think about what happens with negative
numbers.

Examples:
    a = 1, b = 2    ->  3
    a = 2, b = 3    ->  5

Constraints:
    -1000 <= a, b <= 1000
"""
from toolkit import check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def get_sum(a: int, b: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check_fast("example: 1 and 2", solve, 3, 1, 2)
    check_fast("example: 2 and 3", solve, 5, 2, 3)
    check_fast("both zero", solve, 0, 0, 0)
    check_fast("opposites cancel", solve, 0, -1, 1)
    check_fast("both negative", solve, -5, -2, -3)
    check_fast("negative result", solve, -3, 5, -8)
    check_fast("positive result from a negative", solve, 993, -7, 1000)
    check_fast("smallest values", solve, -2000, -1000, -1000)
    check_fast("largest values", solve, 2000, 1000, 1000)


run_problem(tests, get_sum)
