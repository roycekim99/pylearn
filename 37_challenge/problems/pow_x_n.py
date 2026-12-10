"""
Pow(x, n) (LeetCode 50)
Pattern: Math and geometry

Compute x raised to the integer power n, without using `**` or `pow`. A negative
n means one divided by the positive power. Small floating point differences are
accepted.

Examples:
    x = 3.0, n = 4    ->  81.0
    x = 2.0, n = -3   ->  0.125

Constraints:
    -100.0 < x < 100.0
    -2**31 <= n <= 2**31 - 1
    n is an integer
    x is not 0 when n <= 0
    -10_000 <= x**n <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def my_pow(x: float, n: int) -> float:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def near(expected):
        return lambda got: abs(got - expected) <= 1e-5 * max(1.0, abs(expected))

    check("example: positive power", solve, near(81.0), 3.0, 4)
    check("example: negative power", solve, near(0.125), 2.0, -3)
    check("power zero", solve, near(1.0), 7.5, 0)
    check("negative base, odd power", solve, near(-8.0), -2.0, 3)
    check("negative base, even power", solve, near(16.0), -2.0, 4)
    check("negative base, negative odd power", solve, near(-0.125), -2.0, -3)
    check("fraction", solve, near(9.261), 2.1, 3)
    check("zero to a positive power", solve, near(0.0), 0.0, 5)
    check_fast("the most negative exponent", solve, near(1.0), -1.0, -2**31)
    check_fast("the largest exponent", solve, near(8.563284), 1.000000001, 2**31 - 1)


run_problem(tests, my_pow)
