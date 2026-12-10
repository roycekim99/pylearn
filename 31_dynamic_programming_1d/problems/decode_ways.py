"""
Decode Ways (LeetCode 91)
Pattern: 1-D dynamic programming

Letters are written as numbers: A is "1", B is "2", and so on up to Z which is
"26". You get a string of digits `s` with no separators. Return how many ways it
can be split into valid numbers and read back as letters. A number with a
leading zero such as "06" is not valid. Return 0 if there is no way.

Examples:
    s = "12"    ->  2     ("AB" or "L")
    s = "226"   ->  3     ("BZ", "VF" or "BBF")
    s = "06"    ->  0

Constraints:
    1 <= len(s) <= 100
    s contains only digits and may start with zeros
    the answer fits in a 32-bit integer
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def num_decodings(s: str) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: two readings", solve, 2, "12")
    check("example: three readings", solve, 3, "226")
    check("example: leading zero", solve, 0, "06")
    check("a single zero", solve, 0, "0")
    check("zero must join the digit before it", solve, 1, "10")
    check("two zeros in a row", solve, 0, "100")
    check("30 is too big to use the zero", solve, 0, "30")
    check("27 cannot be one letter", solve, 1, "27")
    check("zeros in the middle", solve, 2, "11106")
    check("a 10 in the middle cannot be split", solve, 1, "2101")
    check_fast("many ones", solve, 1836311903, "1" * 45)


run_problem(tests, num_decodings)
