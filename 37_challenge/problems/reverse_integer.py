"""
Reverse Integer (LeetCode 7)
Pattern: Bit manipulation

Reverse the digits of a signed integer and keep its sign. If the result does not
fit in the signed 32-bit range, from -2**31 to 2**31 - 1, return 0.

Examples:
    x = 481     ->  184
    x = -250    ->  -52

Constraints:
    -2**31 <= x <= 2**31 - 1
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def reverse(x: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: positive", solve, 184, 481)
    check("example: trailing zero disappears", solve, -52, -250)
    check("zero", solve, 0, 0)
    check("negative single digit", solve, -7, -7)
    check("overflow above the range", solve, 0, 1534236469)
    check("overflow below the range", solve, 0, -1563847412)
    check("largest input", solve, 0, 2**31 - 1)
    check("smallest input", solve, 0, -2**31)
    check("just inside the range", solve, 2147483641, 1463847412)
    check("just inside the negative range", solve, -2147483641, -1463847412)


run_problem(tests, reverse)
