"""
Counting Bits (LeetCode 338)
Pattern: Bit manipulation

For every whole number from 0 up to `n`, count the 1s in its binary form.
Return the counts as a list of length n + 1, so the entry at index i belongs to
the number i.

Examples:
    n = 2   ->  [0, 1, 1]
    n = 5   ->  [0, 1, 1, 2, 1, 2]

Constraints:
    0 <= n <= 100_000
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def count_bits(n: int) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: n is 2", solve, [0, 1, 1], 2)
    check("example: n is 5", solve, [0, 1, 1, 2, 1, 2], 5)
    check("n is 0", solve, [0], 0)
    check("n is 1", solve, [0, 1], 1)
    check("ends on a power of two", solve, [0, 1, 1, 2, 1, 2, 2, 3, 1], 8)
    check("ends just before a power of two", solve, [0, 1, 1, 2, 1, 2, 2, 3], 7)
    check("largest input", solve, [bin(i).count("1") for i in range(100_001)], 100_000)


run_problem(tests, count_bits)
