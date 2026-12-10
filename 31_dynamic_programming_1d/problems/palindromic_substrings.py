"""
Palindromic Substrings (LeetCode 647)
Pattern: 1-D dynamic programming

Count the pieces of the string `s` (characters next to each other) that read
the same forwards and backwards. Pieces that start or end at different positions
count separately, even when they spell the same thing.

Examples:
    s = "abc"   ->  3     ("a", "b", "c")
    s = "aaa"   ->  6     (three "a", two "aa", one "aaa")

Constraints:
    1 <= len(s) <= 1000
    s contains only lowercase English letters
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def count_substrings(s: str) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: only single characters", solve, 3, "abc")
    check("example: repeated letter counts every position", solve, 6, "aaa")
    check("one character", solve, 1, "z")
    check("even length palindromes", solve, 6, "abba")
    check("overlapping odd palindromes", solve, 6, "abab")
    check("two letters that differ", solve, 2, "ab")
    check("long run of one letter", solve, 20100, "a" * 200)


run_problem(tests, count_substrings)
