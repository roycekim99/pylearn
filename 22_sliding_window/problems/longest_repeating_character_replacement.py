"""
Longest Repeating Character Replacement (LeetCode 424)
Pattern: Sliding window

You get a string `s` of capital letters and a number `k`. You may change at
most k characters of s into any other capital letters. Return the length of the
longest piece made of one single letter that you can get this way.

Examples:
    s = "XXYXZZ", k = 1   ->  4     (change the Y: "XXXX")
    s = "QRST", k = 0     ->  1

Constraints:
    1 <= len(s) <= 100_000
    s holds only uppercase English letters
    0 <= k <= len(s)
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def character_replacement(s: str, k: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: two changes", solve, 4, "ABAB", 2)
    check("example: one change", solve, 4, "AABABBA", 1)
    check("one letter", solve, 1, "A", 0)
    check("no changes allowed", solve, 3, "AABBBCC", 0)
    check("k equals the length", solve, 4, "ABCD", 4)
    check("the changes are in the middle", solve, 5, "AABAA", 1)
    check("the best letter is not the first one", solve, 5, "ABCBBBCB", 1)
    check("the longest run is not the most common letter", solve, 4, "ACACACABBBB", 0)
    big = "A" * 50_000 + "B" * 50_000
    check_fast("largest input", solve, 50_100, big, 100)


run_problem(tests, character_replacement)
