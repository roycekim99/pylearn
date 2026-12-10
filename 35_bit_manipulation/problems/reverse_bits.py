"""
Reverse Bits (LeetCode 190)
Pattern: Bit manipulation

Treat `n` as a 32-bit unsigned integer, with leading zeros filling it up to 32
bits. Reverse the order of those bits and return the resulting number.

Examples:
    n = 1          ->  2147483648    (the lowest bit becomes the highest)
    n = 43261596   ->  964176192

Constraints:
    0 <= n <= 2**32 - 1
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def reverse_bits(n: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: lowest bit moves to the top", solve, 2147483648, 1)
    check("example: mixed bits", solve, 964176192, 43261596)
    check("example: nearly all ones", solve, 3221225471, 4294967293)
    check("zero", solve, 0, 0)
    check("all 32 bits set", solve, 4294967295, 4294967295)
    check("highest bit moves to the bottom", solve, 1, 2147483648)
    check("leading zeros are part of the number", solve, 1073741824, 2)


run_problem(tests, reverse_bits)
