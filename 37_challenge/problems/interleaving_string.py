"""
Interleaving String (LeetCode 97)
Pattern: 2-D dynamic programming

You get three strings. Decide whether `s3` can be built by merging `s1` and
`s2`: you repeatedly take the next unused character from either one, until both
are used up. The characters of each string keep their own order. Return True or
False.

Examples:
    s1 = "abc", s2 = "xy", s3 = "axbyc"   ->  True
    s1 = "abc", s2 = "xy", s3 = "acbxy"   ->  False

Constraints:
    0 <= len(s1), len(s2) <= 100
    0 <= len(s3) <= 200
    all three contain only lowercase English letters
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_interleave(s1: str, s2: str, s3: str) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: valid merge", solve, True, "abc", "xy", "axbyc")
    check("example: order inside s1 broken", solve, False, "abc", "xy", "acbxy")
    check("all empty", solve, True, "", "", "")
    check("one side empty", solve, True, "", "dog", "dog")
    check("s3 too long", solve, False, "a", "b", "abb")
    check("s3 too short", solve, False, "ab", "c", "ab")
    check("both could supply the next letter", solve, True, "aab", "aac", "aacaab")
    check("right letters, impossible order", solve, False, "ab", "cd", "dcab")
    check_fast("long strings of the same letter", solve, False,
               "a" * 100, "a" * 98 + "bc", "a" * 198 + "cb")


run_problem(tests, is_interleave)
