"""
Regular Expression Matching (LeetCode 10)
Pattern: 2-D dynamic programming

Write a small pattern matcher. In the pattern `p`, a `.` matches any one
character, and `x*` matches zero or more copies of the element x just before the
star (x may be `.`). The pattern has to match the whole of `s`, not only a part.
Return True or False. Do not use the `re` module.

Examples:
    s = "aaa", p = "a*"     ->  True
    s = "abc", p = "a.c"    ->  True
    s = "abc", p = "ab"     ->  False

Constraints:
    1 <= len(s) <= 20
    1 <= len(p) <= 20
    s has only lowercase English letters
    p has only lowercase letters, "." and "*"
    every "*" has a letter or "." before it
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_match(s: str, p: str) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: star repeats", solve, True, "aaa", "a*")
    check("example: dot", solve, True, "abc", "a.c")
    check("example: whole string required", solve, False, "abc", "ab")
    check("star can mean zero copies", solve, True, "b", "a*b")
    check("dot star matches anything", solve, True, "xyz", ".*")
    check("star must give a character back", solve, True, "aaa", "a*a")
    check("dot star then a letter", solve, False, "abcd", ".*c")
    check("pattern tail of empty stars", solve, True, "a", "ab*c*")
    check("a star in the middle of a long word", solve, False, "mississippi", "mis*is*p*.")
    check("the same word with one more letter allowed", solve, True, "mississippi", "mis*is*ip*.")
    check("stars that match nothing at the start", solve, True, "aab", "c*a*b")
    check_fast("many stars with no match", solve, False, "a" * 20, "a*" * 9 + "b")


run_problem(tests, is_match)
