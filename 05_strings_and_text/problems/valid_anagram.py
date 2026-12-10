"""
Valid Anagram (LeetCode 242)
Pattern: Arrays and hashing

You get two strings `s` and `t`. Return True if `t` is an anagram of `s`,
meaning it uses exactly the same letters, each the same number of times.
Otherwise return False.

Examples:
    s = "night", t = "thing"   ->  True
    s = "moon",  t = "mono"    ->  True
    s = "moon",  t = "man"     ->  False

Constraints:
    1 <= len(s), len(t) <= 50_000
    s and t hold only lowercase English letters
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def valid_anagram(s: str, t: str) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: anagram", solve, True, "anagram", "nagaram")
    check("example: different letters", solve, False, "rat", "car")
    check("one letter each, the same", solve, True, "a", "a")
    check("same letters, different counts", solve, False, "aacc", "ccac")
    check("t is shorter but uses only letters of s", solve, False, "aab", "ab")
    check("t is longer than s", solve, False, "ab", "abb")
    check("same letter total, different letters", solve, False, "ad", "bc")
    s = "a" * 25_000 + "b" * 25_000
    check_fast("largest input", solve, True, s, s[::-1])


run_problem(tests, valid_anagram)
