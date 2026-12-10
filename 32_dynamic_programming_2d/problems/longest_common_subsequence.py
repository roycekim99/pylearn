"""
Longest Common Subsequence (LeetCode 1143)
Pattern: 2-D dynamic programming

A subsequence of a string is what is left after you delete some characters
(possibly none) without reordering the rest. Given `text1` and `text2`, return
the length of the longest string that is a subsequence of both. Return 0 if
they share nothing.

Examples:
    text1 = "abcde", text2 = "ace"   ->  3     ("ace")
    text1 = "abc",   text2 = "def"   ->  0

Constraints:
    1 <= len(text1), len(text2) <= 1000
    both contain only lowercase English letters
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def longest_common_subsequence(text1: str, text2: str) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: characters with gaps", solve, 3, "abcde", "ace")
    check("example: identical strings", solve, 3, "abc", "abc")
    check("example: nothing shared", solve, 0, "abc", "def")
    check("one character each", solve, 1, "a", "a")
    check("repeated letters are used once each", solve, 2, "aaaa", "aa")
    check("order matters", solve, 1, "abc", "cba")
    check("taking the first match is wrong", solve, 3, "xabc", "abcx")
    check("shorter string first", solve, 5, "abcba", "abcbcba")
    check_fast("two strings of 200 letters", solve, 199, "ab" * 100, "ba" * 100)


run_problem(tests, longest_common_subsequence)
