"""
Number of 1 Bits (LeetCode 191)
Pattern: Bit manipulation

Given a positive integer `n`, return how many 1s appear when you write it in
binary.

Examples:
    n = 11    ->  3     (binary 1011)
    n = 128   ->  1     (binary 10000000)

Constraints:
    1 <= n <= 2**31 - 1
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def hamming_weight(n: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: 1011", solve, 3, 11)
    check("example: a single high bit", solve, 1, 128)
    check("example: almost all ones", solve, 30, 2147483645)
    check("smallest input", solve, 1, 1)
    check("largest input", solve, 31, 2147483647)
    check("highest power of two", solve, 1, 2**30)
    check("an even number", solve, 2, 6)


run_problem(tests, hamming_weight)
